"""Fase-2b-strategie: Firecrawl — externe scrape-dienst met residentiële proxies.

Voor bronnen die het datacenter-IP van GitHub Actions categorisch weren (bv.
Wibra, HEMA): een eigen headless browser helpt daar niet, want het probleem is
het herkenbare server-IP, niet de browser. Firecrawl draait de scrape vanaf
roterende residentiële IP's en geeft gerenderde HTML terug, waarna we dezelfde
JSON-/DOM-extractie toepassen als altijd.

BEWUSTE AFWEGING (zie PLAN.md §8):
- Kost geld: gratis start (~500 pagina's eenmalig), daarna ±€16/mnd hobby-tier.
- Stuurt de te scrapen product-URL's naar een derde partij.
- Alleen actief met FIRECRAWL_API_KEY; zonder key blijft de bron eerlijk rood.
Daarom is dit een aparte, expliciet te kiezen strategie (`strategy: firecrawl`),
geen automatische stap in de waterval.
"""
from __future__ import annotations

import html as html_lib
import json
import os
import re
import time
from urllib.parse import urljoin, urlsplit

import requests

from .. import discover
from ..config import RetailerCfg
from ..http import Http
from ..jsonscan import product_from_meta, products_from_html, url_key
from ..models import Product, ScrapeResult
from .listing_crawl import _voeg_samen
from .render_listing import cards_from_html, lees_ankers
from .sitemap_pages import _eigen_product

# v2 sinds 25-11-2026: v1 geeft vanaf 10-12-2026 16:00 NL alleen nog HTTP 410.
FIRECRAWL_ENDPOINT = "https://api.firecrawl.dev/v2/scrape"

# Het gratis tier staat ±10 scrapes per minuut toe. Zonder tempo eronder
# kaatste elke categoriefetch op HTTP 429 (validatierun 18: 19 van de 20).
PAUZE_TUSSEN_CALLS = 6.5
WACHT_BIJ_429 = (12, 30)
_laatste_call = [0.0]

# HEMA's productraster laadt lui: zonder scrollen bevat de snapshot alleen de
# promoblokken erboven (run 19 las koffie en koekjes als 'bodywear').
# Zelfde recept als onze eigen browser bij Action/C&A: scrollen en wachten.
ACTIES_SCROLL = [
    {"type": "wait", "milliseconds": 1500},
    {"type": "scroll", "direction": "down"},
    {"type": "wait", "milliseconds": 1200},
    {"type": "scroll", "direction": "down"},
    {"type": "wait", "milliseconds": 1200},
]

# Minder tegels dan dit op een lijstpagina = laatste pagina (KiK toont er 24+
# per volle pagina; een categorie met 11 artikelen past op één pagina).
VOLLE_PAGINA = 16

_PRIJS_LOS_RE = re.compile(r"(?<![\d.,])\d{1,4}[.,]\d{2}(?![.,]?\d)")
_API_HINT_RE = re.compile(
    r"https?://[^\s\"'<>\\]{6,140}(?:api|graphql|search|catalog)[^\s\"'<>\\]{0,80}",
    re.I)


def _signalen(html: str) -> str:
    """Compacte meting van een pagina die niets opleverde: waar zou extractie
    op kúnnen aanhaken? Elke fetch kost een credit, dus meet meteen mee in
    plaats van later een aparte diagnoserit te rijden."""
    apis: list[str] = []
    for m in _API_HINT_RE.finditer(html):
        u = m.group(0).split("?")[0][:90]
        if u not in apis:
            apis.append(u)
        if len(apis) >= 3:
            break
    jsonld = html.count("application/ld+json")
    jscripts = html.count("application/json") - jsonld
    return (f"{len(html)} tekens, {html.count('€')}×€, "
            f"{len(_PRIJS_LOS_RE.findall(html))} prijsachtig, "
            f"jsonld={jsonld}, jsonscripts={jscripts}, "
            f"dataLayer={'ja' if 'dataLayer' in html else 'nee'}, "
            f"nextdata={'ja' if '__NEXT_DATA__' in html else 'nee'}"
            + (f", api-hints: {apis}" if apis else ""))


def scrape(cfg: RetailerCfg, http: Http, limit: int | None = None) -> ScrapeResult:
    res = ScrapeResult(retailer_id=cfg.id, strategy="firecrawl")
    api_key = os.environ.get("FIRECRAWL_API_KEY")
    if not api_key:
        res.error = ("FIRECRAWL_API_KEY niet gezet — deze bron blijft ongescrapet. "
                     "Zet de sleutel als GitHub-secret om Firecrawl te activeren "
                     "(betaalde dienst, zie PLAN.md §8).")
        return res

    session = requests.Session()
    session.headers.update({"Authorization": f"Bearer {api_key}",
                            "Content-Type": "application/json"})

    if cfg.firecrawl_mode == "wp_store":
        return _scrape_wp_store(session, cfg, res, limit)
    if cfg.firecrawl_mode == "pages":
        return _scrape_productpaginas(session, cfg, res, limit)

    cats = _category_urls(cfg, http, res)
    if not cats:
        # De sitemap is bij deze bronnen net zo geblokkeerd als de rest — maar
        # Firecrawl kan hem wél lezen. Dat is de betrouwbaarste bron: de
        # navigatie bleek bij Wibra alleen productteasers te bevatten.
        cats = _sitemap_via_firecrawl(session, cfg, res)
    if not cfg.seeds and len(cats) < 5 and not res.error:
        # Wibra's sitemap kent nauwelijks lijstpagina's (1 landingspagina);
        # de navigatie vult dan aan met de thema-/afdelingspagina's.
        # Expliciete seeds zijn een bewuste keuze en worden nooit aangevuld.
        extra = [c for c in _nav_via_firecrawl(session, cfg, res) if c not in cats]
        cats = cats + extra
    if not cats:
        # een al gezette fout (401/402) is de échte oorzaak — niet overschrijven
        res.error = res.error or (
            "geen categorie-URLs gevonden (sitemap én startpagina) — "
            "voeg `seeds` toe in retailers.yml om Firecrawl te sturen")
        return res
    cats = discover.spread_by_audience(cats, cfg.max_categories)
    res.categories_found = len(cats)
    res.notes.append("gecrawlde categorieën: " + ", ".join(
        urlsplit(u).path for u in cats[:10]))
    seen: dict[str, Product] = {}
    credits = res.requests_done   # navigatie-opvraag telt mee
    uit_kaarten = 0
    uit_json = 0
    missers = 0
    mislukt = 0
    extra_paginas = 0
    for n, cat_url in enumerate(cats, start=1):
        cat_path = urlsplit(cat_url).path.strip("/").replace("/", " > ")
        html = _firecrawl_html(session, cat_url, res, actions=ACTIES_SCROLL,
                               wait_ms=cfg.firecrawl_wait_ms, proxy=cfg.firecrawl_proxy)
        credits += 1
        if html is None:
            if res.error:      # sleutel ongeldig of credits op: stoppen
                break
            mislukt += 1
            continue
        found = products_from_html(html, cat_url)
        uit_json += len(found)
        if not found:
            # HEMA rendert de lijst wél maar sluit geen JSON in — dan is de
            # kaartweergave zelf de enige bron (zelfde vangnet als de DOM-scan).
            found = cards_from_html(html, cat_url)
            uit_kaarten += len(found)
            if not found and missers < 2:
                # Waaróm leeg? Meet het ter plekke — dat scheelt een aparte
                # diagnoserit van een credit per pagina (les van week 32).
                missers += 1
                res.notes.append(f"miss-signaal {cat_url[:70]}: {_signalen(html)}")
        for p in found:
            # crawlpad (doelgroep) én bron-categorie (producttype) allebei bewaren
            p.category_raw = _voeg_samen(cat_path, p.category_raw)
            seen.setdefault(p.key, p)
        # Doorbladeren (opt-in, firecrawl_pages > 1). KiK via de browser haalde
        # tot W45 214 artikelen uit dameskleding-ondergoed over meerdere
        # pagina's; alleen pagina 1 gaf 462 i.p.v. 661 (validatie 12-11).
        # Een pagina met minder dan VOLLE_PAGINA tegels is de laatste, dus
        # kleine categorieën kosten geen extra credit.
        cat_keys = {p.key for p in found}
        vorige = found
        for pagina in range(2, cfg.firecrawl_pages + 1):
            if len(vorige) < VOLLE_PAGINA or credits >= cfg.firecrawl_page_cap:
                break
            url = f"{cat_url}{'&' if '?' in cat_url else '?'}page={pagina}"
            html = _firecrawl_html(session, url, res, actions=ACTIES_SCROLL,
                                   wait_ms=cfg.firecrawl_wait_ms, proxy=cfg.firecrawl_proxy)
            credits += 1
            if html is None:
                break
            vorige = products_from_html(html, url) or cards_from_html(html, url)
            nieuw = [p for p in vorige if p.key not in cat_keys]
            if not nieuw:     # de bron negeert ?page= of de lijst is op
                break
            extra_paginas += 1
            for p in nieuw:
                cat_keys.add(p.key)
                p.category_raw = _voeg_samen(cat_path, p.category_raw)
                seen.setdefault(p.key, p)
        if (limit and len(seen) >= limit) or len(seen) >= cfg.max_products:
            break
        if credits >= cfg.firecrawl_page_cap:
            res.notes.append(f"Firecrawl-cap van {cfg.firecrawl_page_cap} pagina's bereikt "
                             f"na {n} van {len(cats)} categorieën")
            break
        # Kanarie: bij HEMA rendert het productraster niet altijd, en dan leest
        # het kaart-vangnet alleen de promoblokken eromheen (koffie, koekjes) —
        # een handvol per pagina. Een écht raster levert tientallen tegels; die
        # oogst mag de kanarie dus niet afkappen, promo-kruimels wel.
        if (cfg.firecrawl_canary and n >= cfg.firecrawl_canary
                and not uit_json and len(seen) < 15):
            res.notes.append(
                f"kanarie: {n} categorieën zonder ingebedde productdata — "
                f"gestopt vóór de volle {len(cats)} (bespaart credits; "
                "levert de kanarie wél data, dan loopt de run door)")
            break
    res.requests_done = credits
    if extra_paginas:
        res.notes.append(f"doorgebladerd: {extra_paginas} vervolgpagina('s) met nieuwe artikelen")
    if uit_kaarten:
        res.notes.append(f"kaart-vangnet: {uit_kaarten} artikelen uit de "
                         "gerenderde HTML (geen ingebedde JSON)")
    res.notes.append(f"{credits} Firecrawl-credits gebruikt (± {credits} pagina's)")
    res.products = list(seen.values())[: limit or cfg.max_products]
    if not res.products and not res.error and mislukt and mislukt == len(cats):
        res.error = (f"Firecrawl gaf op alle {mislukt} categoriepagina's een fout "
                     "(zie meldingen) — bron of Firecrawl onbereikbaar, geen extractieprobleem")
    if not res.products and not res.error:
        res.error = "Firecrawl leverde HTML maar geen producten — extractie nalopen"
    return res


def _category_urls(cfg: RetailerCfg, http: Http, res: ScrapeResult) -> list[str]:
    """Categorieën uit seeds of sitemap. De sitemap zelf kan ook geblokkeerd
    zijn voor het datacenter-IP; dan zijn expliciete `seeds` nodig."""
    if cfg.seeds:
        return list(cfg.seeds)
    cats: list[str] = []
    try:
        for sm in discover.find_sitemaps(http, cfg.base):
            urls = discover.sitemap_urls(http, sm, cfg.url_filter)
            _, sm_cats = discover.split_product_category_urls(urls)
            cats.extend(sm_cats)
            if len(cats) >= cfg.max_categories * 3:
                break
    except Exception:
        pass
    if cats and cfg.focus_categories:
        rx = re.compile(cfg.focus_categories, re.I)
        focused = [u for u in cats if rx.search(u)]
        if focused:
            cats = focused
    return cats


def _focus_smal(cats: list[str], cfg: RetailerCfg) -> list[str]:
    """Versmal tot focus-categorieën, maar alleen als er dan iets overblijft."""
    if cats and cfg.focus_categories:
        rx = re.compile(cfg.focus_categories, re.I)
        focused = [u for u in cats if rx.search(u)]
        if focused:
            return focused
    return cats


def _sitemap_locs_via_firecrawl(session: requests.Session, cfg: RetailerCfg,
                                res: ScrapeResult,
                                voorkeur_subs: str = "categor|collection|listing"
                                ) -> list[str]:
    """Alle sitemap-URLs, opgehaald via Firecrawl (rawHtml — geen rendering
    nodig, dus goedkoop en betrouwbaar). Max ±5 credits."""
    root = discover.origin(cfg.base)
    for pad in ("/sitemap.xml", "/sitemap_index.xml", "/sitemap-index.xml"):
        xml = _firecrawl_html(session, root + pad, res, raw=True)
        res.requests_done += 1
        if not xml or "<loc" not in xml:
            if res.error:
                return []
            continue
        locs = discover.sitemap_locs(xml)
        if re.search(r"<sitemap[\s>]", xml, re.I):
            # index: alleen de meest belovende sub-sitemaps ophalen
            subs = sorted(locs, key=lambda u: 0 if re.search(
                voorkeur_subs, u, re.I) else 1)[:3]
            locs = []
            for sm in subs:
                sub = _firecrawl_html(session, sm, res, raw=True)
                res.requests_done += 1
                if sub:
                    locs.extend(discover.sitemap_locs(sub))
        if cfg.url_filter:
            locs = [u for u in locs if cfg.url_filter in u]
        if locs:
            return list(dict.fromkeys(locs))
    return []


def _sitemap_via_firecrawl(session: requests.Session, cfg: RetailerCfg,
                           res: ScrapeResult) -> list[str]:
    """Categorie-URLs uit de via Firecrawl gelezen sitemap."""
    locs = _sitemap_locs_via_firecrawl(session, cfg, res)
    locs = _zonder_productnamespace(locs)
    _, cats = discover.split_product_category_urls(locs)
    cats = _focus_smal(list(dict.fromkeys(cats)), cfg)
    if cats:
        res.notes.append("categorieën uit de sitemap via Firecrawl")
    return cats


def _wp_store_product(item: dict) -> Product | None:
    """Eén artikel uit de WooCommerce Store-API. Prijzen staan er in
    minor units ('599' met currency_minor_unit 2 = € 5,99)."""
    naam = html_lib.unescape(item.get("name") or "").strip()
    url = item.get("permalink") or ""
    prijzen = item.get("prices") or {}
    try:
        deler = 10 ** int(prijzen.get("currency_minor_unit", 2))
        prijs = int(prijzen.get("price")) / deler
    except (TypeError, ValueError):
        return None
    if not naam or not url:
        return None
    was = None
    try:
        regulier = int(prijzen.get("regular_price")) / deler
        if regulier > prijs:
            was = regulier
    except (TypeError, ValueError):
        pass
    cats = " > ".join(c.get("name", "") for c in item.get("categories") or [])
    kleur, maten = "", ""
    for attr in item.get("attributes") or []:
        attr_naam = (attr.get("name") or "").lower()
        termen = ", ".join(t.get("name", "") for t in attr.get("terms") or [])
        if not termen:
            continue
        if "maat" in attr_naam or "size" in attr_naam:
            maten = termen[:200]
        elif "kleur" in attr_naam or "colour" in attr_naam or "color" in attr_naam:
            kleur = termen[:200]
    return Product(key=url_key(url), title=naam[:200], url=url,
                   price=prijs, was_price=was,
                   category_raw=html_lib.unescape(cats), color=kleur, sizes=maten)


def _scrape_wp_store(session: requests.Session, cfg: RetailerCfg,
                     res: ScrapeResult, limit: int | None) -> ScrapeResult:
    """firecrawl_mode 'wp_store': de publieke WooCommerce Store-API, per 100
    artikelen per opvraging — gemeten 10-08 bij Wibra (762 producten ≈ 8
    credits voor de complete catalogus, mét maten en kleuren). De productpagina-
    route bleef daar leeg: de pagina's dragen geen machineleesbare data, de
    API wél."""
    basis = cfg.base.rstrip("/")
    per = 100
    gezien: dict[str, Product] = {}
    for pagina in range(1, 13):     # 12 × 100 — ruim boven Wibra's 762
        url = f"{basis}/wp-json/wc/store/v1/products?per_page={per}&page={pagina}"
        tekst = _firecrawl_html(session, url, res, raw=True)
        res.requests_done += 1
        if tekst is None:
            break                   # fout staat al in res.error/notes
        try:
            start = tekst.find("[")
            data = json.loads(tekst[start:]) if start >= 0 else None
        except ValueError:
            data = None
        if not isinstance(data, list):
            res.error = res.error or ("Store-API gaf geen JSON-lijst terug — "
                                      "endpoint dicht of vorm gewijzigd")
            break
        for item in data:
            p = _wp_store_product(item) if isinstance(item, dict) else None
            if p is not None:
                gezien.setdefault(p.key, p)
        if len(data) < per or (limit and len(gezien) >= limit):
            break
    res.products = list(gezien.values())[: limit or cfg.max_products]
    res.notes.append(f"Store-API: {len(res.products)} artikelen in "
                     f"{res.requests_done} opvragingen")
    if not res.products and not res.error:
        res.error = "Store-API bereikbaar maar zonder artikelen — vorm nalopen"
    return res


def _scrape_productpaginas(session: requests.Session, cfg: RetailerCfg,
                           res: ScrapeResult, limit: int | None) -> ScrapeResult:
    """firecrawl_mode 'pages': focus-gefilterde productpagina's uit de sitemap,
    stuk voor stuk — voor sites zonder bruikbare lijstpagina's (Wibra: de
    sitemap kent duizenden /assortiment/<artikel>/ maar amper lijstpagina's).
    Kost 1 credit per pagina; de cap begrenst het weekverbruik."""
    locs = _sitemap_locs_via_firecrawl(session, cfg, res,
                                       voorkeur_subs="product|assortiment")
    if not locs:
        res.error = res.error or "geen sitemap bereikbaar voor productpagina's"
        return res
    if cfg.focus_categories:
        rx = re.compile(cfg.focus_categories, re.I)
        urls = [u for u in locs if rx.search(urlsplit(u).path)]
    else:
        urls = list(locs)
    if not urls:
        res.error = "geen productpagina's binnen focus in de sitemap"
        return res
    # vaste (gesorteerde) steekproef: week-op-week vergelijkbaar, zoals bij Zeeman
    urls.sort()
    cap = min(limit or cfg.firecrawl_page_cap, cfg.firecrawl_page_cap)
    res.notes.append(f"{len(urls)} sitemap-URLs binnen focus; vaste steekproef "
                     f"van {min(cap, len(urls))} productpagina's (1 credit per stuk)")

    credits = res.requests_done
    gemist = herhaald = 0
    gezien: dict[str, str] = {}
    for n, url in enumerate(urls[:cap], start=1):
        # Kanarie: Wibra gaf in week 32 op alle 38 productpagina's niets prijs.
        # De bron blijft wekelijks meelopen, maar zodra de eerste handvol
        # pagina's opnieuw leeg is heeft doorgaan geen zin — dat scheelt
        # credits die anders binnen een maand op zijn.
        if (cfg.firecrawl_canary and n > cfg.firecrawl_canary
                and not res.products):
            res.notes.append(
                f"kanarie: eerste {cfg.firecrawl_canary} productpagina's zonder "
                f"leesbare data — gestopt vóór de volle {min(cap, len(urls))} "
                "(bespaart credits; levert de kanarie wél data, dan loopt de "
                "run door tot de cap)")
            break
        html = _firecrawl_html(session, url, res, wait_ms=cfg.firecrawl_wait_ms)
        credits += 1
        if html is None:
            if res.error:
                break
            continue
        p = _eigen_product(products_from_html(html, url), url) \
            or product_from_meta(html, url)
        if p is None:
            gemist += 1
            if gemist <= 2:
                # Waaróm onleesbaar? Meet het ter plekke, mét de URL — zo is
                # het pad naar een echte productpagina meteen bekend voor een
                # gerichte vervolg-diagnose.
                res.notes.append(f"miss-signaal {url[:80]}: {_signalen(html)}")
            continue
        if p.key in gezien:     # gedeeld blok i.p.v. eigen artikel (Zeeman-les)
            herhaald += 1
            continue
        gezien[p.key] = p.title
        # Bij Wibra draagt de artikelslug zelf de categorie ('baby-pyjama-…');
        # het volledige pad dus meenemen, niet alleen de mapstructuur erboven.
        segs = [s for s in urlsplit(url).path.split("/") if s]
        p.category_raw = _voeg_samen(
            p.category_raw, " ".join(s.replace("-", " ") for s in segs))
        if not p.url:
            p.url = url
        res.products.append(p)
        if limit and len(res.products) >= limit:
            break
    res.requests_done = credits
    if gemist:
        res.notes.append(f"{gemist} productpagina's zonder leesbare productdata")
    if herhaald:
        res.notes.append(f"{herhaald} pagina's leverden een al gezien artikel")
    res.notes.append(f"{credits} Firecrawl-credits gebruikt (± {credits} pagina's)")
    if not res.products and not res.error:
        res.error = "Firecrawl leverde HTML maar geen producten — extractie nalopen"
    return res


def _zonder_productnamespace(locs: list[str]) -> list[str]:
    """Padsegmenten waar vrijwel álle sitemap-URLs onder hangen zijn het
    productnamespace (Wibra: duizenden /assortiment/<artikel>/). Die URLs
    zien er voor de padheuristiek uit als categorie ('baby-pyjama-…') maar
    zijn productpagina's; de échte lijstpagina's staan in de rest."""
    from collections import Counter

    def eerste_seg(u: str) -> str:
        segs = [s for s in urlsplit(u).path.split("/") if s]
        return segs[0].lower() if segs else ""

    telling = Counter(eerste_seg(u) for u in locs)
    totaal = len(locs) or 1
    massa = {s for s, n in telling.items() if n > 100 and n / totaal > 0.5}
    return [u for u in locs if eerste_seg(u) not in massa] if massa else locs


def _nav_via_firecrawl(session: requests.Session, cfg: RetailerCfg,
                       res: ScrapeResult) -> list[str]:
    """Categorieën uit de door Firecrawl gerenderde startpagina (1 credit)."""
    html = _firecrawl_html(session, cfg.base, res)
    res.requests_done += 1
    if not html:
        return []
    cats = discover.categories_from_html(html, cfg.base, cfg.url_filter,
                                         cfg.max_categories)
    # Een 'navigatielink' mét prijs in de kaart eromheen is een productteaser,
    # geen categorie — bij Wibra wonnen pyjama-teasers het zo van de echte
    # afdelingen (de prijs staat er búiten het anker, dus kijk naar de kaart).
    met_prijs = set()
    for a in lees_ankers(html):
        if a["href"] and "€" in a["kaart"]:
            p = urlsplit(urljoin(cfg.base, a["href"]))
            met_prijs.add(f"{p.scheme}://{p.netloc}{p.path}")
    cats = [c for c in cats if c not in met_prijs]
    if cfg.focus_categories and cats:
        # focus vooraan sorteren maar niets wegfilteren: bij Wibra droeg geen
        # enkele echte afdeling een focuswoord, en een lege lijst is erger
        # dan een paar credits aan bredere categorieën
        rx = re.compile(cfg.focus_categories, re.I)
        cats.sort(key=lambda u: 0 if rx.search(u) else 1)
    if cats:
        res.notes.append("categorieën via de Firecrawl-gerenderde startpagina "
                         "(sitemap onbereikbaar voor het datacenter-IP)")
    return cats


def _foutdetail(r: requests.Response) -> str:
    """Firecrawls eigen foutmelding (kort), zodat een 5xx te duiden is."""
    try:
        body = r.json()
        tekst = body.get("error") or body.get("message") or "" if isinstance(body, dict) else ""
    except ValueError:
        tekst = r.text or ""
    tekst = " ".join(str(tekst).split())[:140]
    return f" — {tekst}" if tekst else ""


def _firecrawl_html(session: requests.Session, url: str, res: ScrapeResult,
                    raw: bool = False, actions: list | None = None,
                    wait_ms: int = 0, proxy: str = "") -> str | None:
    """raw=True haalt de onbewerkte bron op (sitemap-XML) zonder rendering;
    actions (scrollen/wachten) laten lui ladende rasters eerst renderen;
    wait_ms > 0 vervangt de standaard-rendertijd van 5000 ms."""
    html, _ = _firecrawl_fetch(session, url, res, raw=raw, actions=actions,
                               wait_ms=wait_ms, proxy=proxy)
    return html


# v2 kent alleen basic/enhanced/auto; 'stealth' was de v1-naam voor enhanced.
# Een oude config met 'stealth' wordt bij een 400 alsnog 'enhanced'; wordt
# ook dat geweigerd, dan zonder keuze (v2-standaard bij een NL-locatie: auto).
_PROXY_ALIAS = {"stealth": "enhanced"}


def _firecrawl_fetch(session: requests.Session, url: str, res: ScrapeResult,
                     raw: bool = False, actions: list | None = None,
                     wait_ms: int = 0, proxy: str = "",
                     _alias_geprobeerd: bool = False) -> tuple[str | None, int]:
    """Als _firecrawl_html, maar geeft ook de HTTP-status terug die de bron
    zélf aan Firecrawl gaf (data.metadata.statusCode). Zeeman 14-09: een
    403-pagina kwam als 'geslaagde' scrape binnen en las als challenge.

    proxy: '' (standaard), 'basic', 'enhanced' (residentieel IP — voor
    bronnen die datacenter-IP's weren, zoals Zeeman's WAF sinds 14-09) of
    'auto' (basic, en bij een weigering alsnog enhanced)."""
    payload = {
        "url": url,
        "formats": ["rawHtml"] if raw else ["html"],
        "onlyMainContent": False,
        # HEMA's raster rendert traag; bij 2500 ms was de lijst nog leeg
        "waitFor": 0 if raw else (wait_ms or 5000),
        "timeout": 30000 if not actions else 45000,
        "location": {"country": "NL", "languages": ["nl-NL"]},
        # v2 levert standaard een kopie uit de cache tot 2 dagen oud; een
        # weekmeting moet de pagina van vandaag zijn.
        "maxAge": 0,
    }
    if proxy:
        payload["proxy"] = proxy
    if actions:
        payload["actions"] = actions
    for poging in range(len(WACHT_BIJ_429) + 1):
        wacht = PAUZE_TUSSEN_CALLS - (time.monotonic() - _laatste_call[0])
        if wacht > 0:
            time.sleep(wacht)
        try:
            r = session.post(FIRECRAWL_ENDPOINT, json=payload, timeout=90)
        except requests.RequestException as e:
            _laatste_call[0] = time.monotonic()
            res.notes.append(f"Firecrawl-netwerkfout: {str(e)[:120]}")
            return None, 0
        _laatste_call[0] = time.monotonic()
        # 5xx is bij Firecrawl doorgaans tijdelijk: KiK-validatie 25-11 verloor
        # zo 7 pagina's (o.a. heren-ondergoed, 65 artikelen) die bij een
        # volgende poging gewoon laden. Zelfde backoff als bij 429. 408 is in
        # v2 Firecrawls eigen time-out (SCRAPE_TIMEOUT): ook tijdelijk.
        if r.status_code not in (408, 429) and r.status_code < 500:
            break
        if poging < len(WACHT_BIJ_429):
            time.sleep(WACHT_BIJ_429[poging])
    if r.status_code == 429:
        res.notes.append(f"Firecrawl-limiet (HTTP 429) hield aan op {url[:60]}")
        return None, 0
    if r.status_code == 400 and proxy and not _alias_geprobeerd:
        # de proxy-naam wordt op dit plan/deze API-versie niet geaccepteerd:
        # de andere naam proberen, daarna zonder keuze (standaardproxy)
        volgende = _PROXY_ALIAS.get(proxy, "")
        melding = f"Firecrawl-proxy '{proxy}' niet geaccepteerd → {volgende or 'standaard'}"
        if melding not in res.notes:
            res.notes.append(melding)
        return _firecrawl_fetch(session, url, res, raw=raw, actions=actions, wait_ms=wait_ms,
                                proxy=volgende, _alias_geprobeerd=not volgende or True)
    if r.status_code == 400 and actions:
        # acties niet beschikbaar op dit plan of afgekeurd: zonder proberen,
        # dan komt er in elk geval een snapshot (zonder scroll) terug
        if "acties niet geaccepteerd — zonder acties verder" not in res.notes:
            res.notes.append("acties niet geaccepteerd — zonder acties verder")
        return _firecrawl_fetch(session, url, res, raw=raw, actions=None,
                                wait_ms=wait_ms, proxy=proxy, _alias_geprobeerd=True)
    if r.status_code == 402:
        res.error = "Firecrawl-credits op (HTTP 402) — tegoed bijvullen of tier verhogen"
        return None, 0
    if r.status_code == 401:
        res.error = "Firecrawl-sleutel ongeldig (HTTP 401)"
        return None, 0
    if r.status_code >= 500 and actions:
        # KiK W53 (28/29-12): elke pagina gaf ná alle herhalingen HTTP 500
        # mét scroll-acties. Eén poging zonder acties levert dan in elk geval
        # een snapshot op (zelfde vangnet als bij een 400 hierboven).
        melding = "Firecrawl 5xx met acties — zonder acties opnieuw"
        if melding not in res.notes:
            res.notes.append(melding)
        return _firecrawl_fetch(session, url, res, raw=raw, actions=None,
                                wait_ms=wait_ms, proxy=proxy, _alias_geprobeerd=True)
    if r.status_code >= 400:
        res.notes.append(f"Firecrawl HTTP {r.status_code} op {url[:60]}"
                         f"{_foutdetail(r)}")
        return None, 0
    try:
        data = r.json()
    except ValueError:
        return None, 0
    d = data.get("data") or {}
    meta = d.get("metadata") if isinstance(d.get("metadata"), dict) else {}
    if meta.get("cacheState") == "hit" and "Firecrawl leverde een cachekopie" not in res.notes:
        res.notes.append("Firecrawl leverde een cachekopie")
    try:
        status = int(meta.get("statusCode") or 0)
    except (TypeError, ValueError):
        status = 0
    return d.get("rawHtml") or d.get("html"), status
