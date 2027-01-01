"""Breed assortiment (fase 1, 01-2027): lijstkaarten, scope, kern apart, meetbreuk."""
import re
from datetime import date
from pathlib import Path

import pytest

from scraper import report, weekmail
from scraper.__main__ import _beoordeel
from scraper.config import (RetailerCfg, focus_product_types, load_retailers, meetbreuken,
                            run_groepen)
from scraper.jsonscan import lijst_teller, products_from_html
from scraper.kern import KernDb
from scraper.models import Product, ScrapeResult
from scraper.normalize import apply_scope, map_category, to_staging_rows
from scraper.strategies import listing_crawl

KERN = {"ondergoed", "nachtmode", "sokken & panty's"}


def _kaart(sku, titel, oud, nu, kleur="Zwart", voorraad="Op voorraad"):
    return f'''
<form method="post" action="https://www.terstal.nl/checkout/cart/add/product/1/"
      class="item form-1 product product-item" data-variant-card="334356" data-sku="{sku}">
  <a href="https://www.terstal.nl/{titel.replace(" ", "-")}-{sku}.html" title="{titel}"
     data-name="{titel}" data-price="{nu}" data-dimension1="{voorraad}" data-category="dames"></a>
  <div class="flex" x-data="{{ oldPrice: {oud}, finalPrice: {nu}, qty: 1 }}"></div>
  <li class="variant " ><span class="color-rood" title="Rood"></span></li>
  <li class="variant selected" ><span class="color-zwart" title="{kleur}"></span></li>
</form>'''


def _lijst(*kaarten, totaal):
    return f"<html><body><p>{totaal} resultaten</p>{''.join(kaarten)}</body></html>"


# --- lijstkaarten terStal ------------------------------------------------
def test_hyva_kaart_geeft_sleutel_prijzen_kleur_en_voorraad():
    html = _lijst(_kaart("3113580-671", "straight fit broek", "64.99", "19.5"),
                  _kaart("4100475-503", "basic top", "15.99", "15.99", "Blauw &amp; wit", "Uitverkocht"),
                  totaal="1.166")
    a, b = products_from_html(html, "https://www.terstal.nl/dames")
    assert (a.key, a.price, a.was_price, a.color, a.in_stock) == \
        ("3113580-671", 19.5, 64.99, "Zwart", True)
    assert a.url == "https://www.terstal.nl/straight-fit-broek-3113580-671.html"
    assert (b.price, b.was_price, b.color, b.in_stock) == (15.99, None, "Blauw & wit", False)
    assert lijst_teller(html) == {"total": 1166, "totalPages": 583}


def test_teller_alleen_op_een_pagina_met_kaarten():
    assert lijst_teller("<p>12 resultaten</p>") == {}


# --- crawl: brede categorieën laten de kern met rust ----------------------
class _Fetch:
    def __init__(self, paginas):
        self.paginas, self.gevraagd = paginas, []

    def html(self, url):
        self.gevraagd.append(url)
        return self.paginas.get(url)


def test_breed_crawl_pagineert_en_verandert_geen_kernpad():
    p = "https://x.nl/"
    slip, trui, jas = (_kaart(f"100000{i}-1", t, "5.0", "5.0")
                       for i, t in enumerate(("slip", "trui", "jas")))
    f = _Fetch({p + "kind/ondergoed": _lijst(slip, totaal=1),
                p + "kind/meisjeskleding": _lijst(slip, trui, totaal=3),
                p + "kind/meisjeskleding?p=2": _lijst(jas, totaal=3)})
    cfg = RetailerCfg(id="x", name="X", base=p, page_pattern="?p={n}",
                      seeds_breed=[p + "kind/meisjeskleding"])
    res = ScrapeResult(retailer_id="x")
    listing_crawl._crawl(cfg, f, res, [p + "kind/ondergoed"], None)
    pad = {q.title: q.category_raw for q in res.products}
    assert pad["slip"] == "kind > ondergoed"            # niet alsnog 'meisjes'
    assert pad["trui"] == pad["jas"] == "kind > meisjeskleding"
    assert res.coverage["kind > meisjeskleding"] == (3, 3)
    assert not [u for u in f.gevraagd if "?page=" in u]
    assert {q.title: q.breed for q in res.products} == {"slip": False, "trui": True, "jas": True}


def test_artikel_uit_brede_categorie_komt_nooit_in_de_kern():
    def ptype(titel, breed):
        p = Product(key=titel, title=titel, category_raw="dames > dameskleding", breed=breed)
        return to_staging_rows("zeeman", [p])[0]["product_type"]
    assert ptype("Singlet - Wit", False) == "ondergoed"
    assert ptype("Singlet - Wit", True) == "shirts & tops"
    assert ptype("Zwemboxer - Blauw", True) == "badmode"


# --- scope ---------------------------------------------------------------
def _rij(ptype, pad=""):
    return {"product_type": ptype, "category_raw": pad}


def test_scope_zonder_breed_is_alleen_de_kern():
    cfg = RetailerCfg(id="x", name="X", base="https://x.nl", focus_product_types=sorted(KERN))
    assert len(apply_scope([_rij("ondergoed"), _rij("jassen", "Kleding")], cfg)) == 1


def test_wibra_breed_neemt_kleding_mee_maar_geen_huishoud():
    cfg = load_retailers(["wibra"])[0]
    rijen = [_rij("ondergoed", "Huishoud"),                       # kern gaat altijd mee
             _rij("truien & vesten", "dames kleding > Kleding"),
             _rij("overig", "Huishoud > schoonmaken"),
             _rij("overig", "Alles voor de keuken > jongens kleding")]
    assert apply_scope(rijen, cfg) == rijen[:2]


def test_sokregel_geldt_alleen_voor_terstal():
    assert map_category("kinderkleding", "funny socks", "", "terstal")[1] == "sokken & panty's"
    assert map_category("kinderkleding", "funny socks", "", "primark")[1] == "overig"


def test_vangregels_raken_de_kern_niet():
    assert map_category("dames ondergoed", "slips set 3 stuks")[1] == "ondergoed"
    assert map_category("dames", "gilet teddy")[1] == "jassen"


# --- kwaliteitspoort -----------------------------------------------------
def test_poort_houdt_bron_tegen_als_alleen_de_kern_wegvalt():
    class Db:
        def last_ok_count(self, rid):
            return 2400
    cfg = RetailerCfg(id="x", name="X", base="https://x.nl", focus_product_types=sorted(KERN),
                      min_products_expected=100, min_kern_expected=50)
    status, note = _beoordeel(Db(), cfg, [_rij("jassen")] * 2400 + [_rij("ondergoed")] * 10, "")
    assert status == "fout" and "kern" in note
    assert _beoordeel(Db(), cfg, [_rij("jassen")] * 2350 + [_rij("ondergoed")] * 50, "")[0] == "ok"


# --- kern apart in rapport en weekmail -----------------------------------
W1, W2 = date(2027, 1, 4), date(2027, 1, 11)


def _stat(rid, week, ptype, n, **kw):
    return {"retailer_id": rid, "week": week.isoformat(), "audience": "dames", "product_type": ptype,
            "active_count": n, "new_count": n, "gone_count": 0, "price_median": 10.0, "price_p25": 8.0,
            "sale_share": 0.0, "unit_price_median": 10.0, "multipack_share": 0.0, **kw}


class FakeDb:
    def __init__(self):
        self.stats = [
            _stat("terstal", W1, "ondergoed", 100), _stat("zeeman", W1, "ondergoed", 200, new_count=5),
            _stat("terstal", W2, "ondergoed", 160), _stat("zeeman", W2, "ondergoed", 202, new_count=4),
            _stat("terstal", W2, "jassen", 300, sale_share=0.5, price_median=39.99, price_p25=19.5),
            _stat("zeeman", W2, "jassen", 90, price_median=14.99, price_p25=9.99)]

    def retailers(self):
        return {"terstal": {"name": "terStal"}, "zeeman": {"name": "Zeeman"}}

    def weeks(self):
        return [W2, W1]

    def weekly_stats(self, week):
        return [s for s in self.stats if s["week"] == week.isoformat()]

    def weekly_stats_range(self, start):
        return [s for s in self.stats if s["week"] >= start.isoformat()]

    def week_totals(self, week):
        from scraper.kern import totalen_uit_stats
        return totalen_uit_stats(self.weekly_stats(week))

    def week_totals_range(self, start):
        return {w: self.week_totals(w) for w in (W1, W2) if w >= start}

    def runs(self, week):
        return [{"retailer_id": r, "status": "ok", "note": ""} for r in ("terstal", "zeeman")]

    def events(self, week, kinds):
        return [{"retailer_id": "zeeman", "product_key": k, "event": "price_down",
                 "price": 1.0, "prev_price": 2.0} for k in ("jas", "slip")]

    def count_events(self, week, kind):
        return 99

    def breed_keys(self, kern):
        assert set(kern) == KERN
        return {("zeeman", "jas")}

    def products_by_keys(self, rid, keys):
        return {k: {"title": f"titel-{k}"} for k in keys}

    def new_titles(self, week):
        return [{"retailer_id": "zeeman", "title": "a", "product_type": "jassen"},
                {"retailer_id": "terstal", "title": "b", "product_type": "ondergoed"},
                {"retailer_id": "zeeman", "title": "c", "product_type": "nachtmode"}]

    def recent_titles(self, start, before):
        return []

    def load_weekmail(self, week):
        return None


@pytest.fixture
def breuk(monkeypatch):
    for m in (report, weekmail):
        monkeypatch.setattr(m, "meetbreuken", lambda: {"terstal": W2})


def test_kerndb_filtert_breed_en_weken_voor_de_breuk():
    db = KernDb(FakeDb(), W2, KERN, {"terstal": W2})
    assert {r["product_type"] for r in db.weekly_stats(W2)} == {"ondergoed"}
    assert [r["retailer_id"] for r in db.weekly_stats(W1)] == ["zeeman"]
    tot = db.week_totals(W2)
    assert tot["terstal"]["active_count"] == 160 and tot["terstal"]["new_count"] is None
    assert tot["zeeman"]["active_count"] == 202 and tot["zeeman"]["new_count"] == 4
    assert "terstal" not in db.week_totals_range(W1)[W1]
    assert db.count_events(W2, "price_down") == 1
    assert [t["title"] for t in db.new_titles(W2)] == ["c"]


def test_breuk_in_de_toekomst_doet_nog_niets():
    db = KernDb(FakeDb(), W1, KERN, {"terstal": W2})
    assert db.week_totals(W1)["terstal"]["active_count"] == 100


def test_rapport_toont_breed_alleen_in_eigen_sectie(monkeypatch, breuk):
    monkeypatch.setattr(report, "Db", FakeDb)
    md = report.build(W2)
    kern, breed = md.split("## 8. Breed assortiment")
    assert "jassen" not in kern and "titel-jas" not in kern and "titel-slip" in kern
    assert "Meetbreuk terStal" in kern and "breidt uit" not in kern
    assert "| terStal | 160 | geen vergelijkweek" in kern
    assert "€39,99 / €19,50 · 50% (300)" in breed and "€14,99 / €9,99 · 0% (90)" in breed


def test_weekmail_rekent_op_de_kern(monkeypatch, breuk):
    monkeypatch.delenv("SCRAPE_OUTCOME", raising=False)
    m = weekmail.build_model(W2, FakeDb())
    assert not m["sigs"]
    assert next(k for k in m["kaart"] if k["rid"] == "zeeman")["omvang"] == 202
    assert m["spiegel"]["regels"][0].startswith("Meetbreuk") and "160" in m["spiegel"]["regels"][0]


# --- configuratie die op twee plekken staat ------------------------------
def test_dashboard_kent_dezelfde_kern_en_meetbreuk():
    html = Path("dashboard/index.html").read_text(encoding="utf-8")
    kern = re.search(r"const KERN = \[(.*?)\];", html).group(1)
    assert set(re.findall(r'"([^"]+)"', kern)) == set(focus_product_types())
    breuk = re.search(r"const MEETBREUK = \{(.*?)\};", html).group(1)
    assert dict(re.findall(r'(\S+): "([\d-]+)"', breuk)) == \
        {r.replace("-", "_"): d.isoformat() for r, d in meetbreuken().items()}
    assert all(d.weekday() == 0 for d in meetbreuken().values())


def test_weekrun_groepen_dekken_elke_bron_precies_een_keer():
    groepen = run_groepen()
    ids = [r for g in groepen for r in g["retailers"].split()]
    assert sorted(ids) == sorted(c.id for c in load_retailers())
    # alles wat Firecrawl kan gebruiken deelt één limiet per minuut
    fc = {"kik"} | {c.id for c in load_retailers()
                    if "firecrawl" in c.strategy or "firecrawl" in (c.fetch_ladder or [])}
    assert len([g for g in groepen if fc & set(g["retailers"].split())]) == 1


def test_terstal_seeds_vallen_niet_buiten_de_cap():
    for c in load_retailers():
        assert len(c.seeds) <= c.max_categories, c.id


def test_staging_rij_van_kaart_past_op_bestaande_sleutel():
    rij = to_staging_rows("terstal", [Product(key="2101083-500", title="maximizer push-up beha",
                                              category_raw="dames > lingerie-ondermode", price=7.99)])[0]
    assert (rij["product_key"], rij["audience"], rij["product_type"]) == ("2101083-500", "dames", "ondergoed")
