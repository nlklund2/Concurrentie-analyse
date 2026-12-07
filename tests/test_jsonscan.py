from pathlib import Path

from scraper.jsonscan import deep_find_products, products_from_html, url_key

FIXTURE = (Path(__file__).parent / "fixtures" / "listing.html").read_text(encoding="utf-8")
BASE = "https://www.voorbeeldshop.nl/dames"


def test_products_from_html_combineert_jsonld_en_nextdata():
    products = products_from_html(FIXTURE, BASE)
    by_key = {p.key: p for p in products}
    assert set(by_key) == {"123", "456", "789"}

    pyjama = by_key["123"]
    assert pyjama.title == "Dames pyjama flanel"
    assert pyjama.price == 12.99
    assert pyjama.url == "https://www.voorbeeldshop.nl/p/dames-pyjama-123"

    assert pyjama.color == "roze"

    sokken = by_key["789"]
    assert sokken.price == 3.99
    assert sokken.was_price == 5.99
    assert sokken.category_raw == "Kinderen > Sokken"
    assert sokken.color == "blauw"
    assert sokken.sizes == "23-26, 27-30, 31-34"

    # dubbel aanwezig (JSON-LD én __NEXT_DATA__) → één product met prijs
    assert by_key["456"].price == 7.99


def test_deep_find_products_geneste_prijsvelden():
    data = {"resultaten": [{"productId": "x1", "title": "Legging",
                            "prices": {"sellingPrice": "6,99"},
                            "oldPrice": "9,99"}]}
    found = deep_find_products(data, "https://x.nl")
    assert len(found) == 1
    assert found[0].price == 6.99
    assert found[0].was_price == 9.99


def test_url_key_negeert_querystring():
    assert url_key("https://x.nl/p/abc?kleur=rood") == url_key("https://x.nl/p/abc")
    assert url_key("https://x.nl/p/abc/") == url_key("https://x.nl/p/abc")


def test_products_from_js_state_datalayer():
    """Wibra-hypothese: naam en prijs staan alleen in dataLayer.push(...) —
    gewone JS, geen JSON-script. Moet toch gevonden worden."""
    from scraper.jsonscan import products_from_html
    html = """<html><head><script>
      window.x = 1; dataLayer.push({"event":"productDetail","ecommerce":{
        "detail":{"products":[{"name":"Dames hipster 2-pack","id":"W-77",
                               "price":"3.99"}]}}});
    </script></head><body><div id="app"></div></body></html>"""
    prods = products_from_html(html, "https://www.wibra.nl/assortiment/x")
    assert len(prods) == 1
    assert prods[0].title == "Dames hipster 2-pack"
    assert prods[0].price == 3.99


def test_products_from_js_state_initial_state():
    from scraper.jsonscan import products_from_html
    html = """<script>window.__INITIAL_STATE__ = {"product":
      {"name":"Herensok 5-pack","sku":"H1","price":4.49}};</script>"""
    prods = products_from_html(html, "https://voorbeeld.nl/p/h1")
    assert [p.title for p in prods] == ["Herensok 5-pack"]


def test_js_state_slikt_geen_js_expressies():
    """Blokken met echte JS (functies, variabelen) zijn geen JSON en moeten
    stil afvallen, niet crashen of halve producten opleveren."""
    from scraper.jsonscan import products_from_html
    html = """<script>dataLayer.push({event: getEvent(), fn: function(){
      return {name: 'nep', price: 1.00};}});</script>"""
    assert products_from_html(html, "https://voorbeeld.nl") == []


def test_products_from_escaped_attrs_hema_tegel():
    """HEMA-meting 10-08: de tegel draagt zijn productdata als HTML-ge-escapete
    JSON in een attribuut — &quot;price&quot;:&quot;8.69&quot;. Geen script,
    geen dataLayer, geen tekstprijs."""
    from scraper.jsonscan import products_from_html
    html = ('<div class="product-tile" data-gtm="{&quot;name&quot;:'
            '&quot;niet-voorgevormde top zonder beugel&quot;,'
            '&quot;masterSKU&quot;:&quot;HEM2228294&quot;,'
            '&quot;price&quot;:&quot;8.69&quot;,'
            '&quot;stockStatus&quot;:&quot;IN_STOCK&quot;}">'
            '<a href="/dames/lingerie/bh/top"></a></div>')
    prods = products_from_html(html, "https://www.hema.nl/dames/lingerie")
    assert len(prods) == 1
    assert prods[0].title == "niet-voorgevormde top zonder beugel"
    assert prods[0].price == 8.69
    # De tegel-JSON draagt zelf geen URL; het anker in dezelfde tegel wel.
    assert prods[0].url == "https://www.hema.nl/dames/lingerie/bh/top"


def test_escaped_attrs_anker_dat_de_tegel_omsluit():
    """Variant waarin de productlink vóór het attribuut staat: het anker
    omsluit de hele tegel. Zonder link in de buurt blijft de url leeg."""
    from scraper.jsonscan import products_from_html
    html = ('<a href="/dames/slips/hipster-456">'
            '<div data-gtm="{&quot;name&quot;:&quot;hipsters katoen&quot;,'
            '&quot;masterSKU&quot;:&quot;HEM1111111&quot;,'
            '&quot;price&quot;:&quot;6.00&quot;}"></div></a>')
    prods = products_from_html(html, "https://www.hema.nl")
    assert prods[0].url == "https://www.hema.nl/dames/slips/hipster-456"

    kaal = ('<div data-gtm="{&quot;name&quot;:&quot;hipsters katoen&quot;,'
            '&quot;masterSKU&quot;:&quot;HEM1111111&quot;,'
            '&quot;price&quot;:&quot;6.00&quot;}"></div>')
    assert products_from_html(kaal, "https://www.hema.nl")[0].url == ""


def test_escaped_attrs_slikt_kapotte_json_stil():
    from scraper.jsonscan import products_from_html
    html = '<div data-x="{&quot;price&quot;:&quot;8.69&quot;">'   # niet afgesloten
    assert products_from_html(html, "https://www.hema.nl") == []


def test_availability_uit_jsonld_offers():
    """terStal (W36): verlopen artikelen blijven als pagina bestaan met
    OutOfStock + prijs 0.00 — de voorraadstatus moet dus meekomen, zodat
    sitemap_pages ze buiten het actieve assortiment kan houden."""
    from scraper.jsonscan import products_from_jsonld

    def obj(offers):
        return [{"@type": "Product", "name": "funny sokken", "sku": "1235365-002",
                 "url": "https://voorbeeld.nl/funny-sokken.html", "offers": offers}]

    uit = products_from_jsonld(obj({"availability": "http://schema.org/OutOfStock",
                                    "price": "0.00", "priceCurrency": "EUR"}))
    assert uit[0].in_stock is False and uit[0].price is None

    aan = products_from_jsonld(obj({"availability": "https://schema.org/InStock",
                                    "price": "7.99", "priceCurrency": "EUR"}))
    assert aan[0].in_stock is True and aan[0].price == 7.99

    onbekend = products_from_jsonld(obj({"price": "7.99", "priceCurrency": "EUR"}))
    assert onbekend[0].in_stock is None

    # meerdere offers: één maat leverbaar = artikel leverbaar
    deels = products_from_jsonld(obj([
        {"availability": "http://schema.org/OutOfStock", "price": "7.99"},
        {"availability": "http://schema.org/InStock", "price": "7.99"}]))
    assert deels[0].in_stock is True


def test_primark_tweede_urlvorm_is_geen_tweede_artikel():
    """Primark W50: hetzelfde artikel als /p/<slug> (eigen sleutel, €9,00) én als
    /c/<cat>/<slug> (URL-hash, prijs in centen). Eén artikel, de eigen sleutel wint."""
    from scraper.jsonscan import zonder_slugdubbelen
    from scraper.models import Product
    slug = "geribde-sokken-5-paar-zwart-991183086804"
    goed = Product(key="212136310", title="Geribde sokken, 5 paar",
                   url=f"https://www.primark.com/nl-nl/p/{slug}", price=9.0)
    c_url = f"https://www.primark.com/nl-nl/c/mannen/{slug}"
    dubbel = Product(key=url_key(c_url), title="Geribde sokken, 5 paar", url=c_url,
                     brand="primark", price=900.0)
    los = Product(key=url_key("https://x.nl/c/a/ander-artikel-123456789"), title="Ander",
                  url="https://x.nl/c/a/ander-artikel-123456789", price=4.0)
    uit = zonder_slugdubbelen([goed, dubbel, los])
    assert [p.key for p in uit] == ["212136310", los.key]
    assert uit[0].price == 9.0 and uit[0].brand == "primark"


def test_zonder_artikelnummer_in_slug_blijft_alles_staan():
    from scraper.jsonscan import zonder_slugdubbelen
    from scraper.models import Product
    a = Product(key="1", title="A", url="https://x.nl/p/pyjama", price=5.0)
    b = Product(key=url_key("https://x.nl/c/dames/pyjama"), title="B",
                url="https://x.nl/c/dames/pyjama", price=6.0)
    assert len(zonder_slugdubbelen([a, b])) == 2
