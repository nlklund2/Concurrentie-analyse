"""KiK W53: Firecrawl gaf HTTP 500 op elke pagina mét scroll-acties."""
from unittest import mock

from scraper.models import ScrapeResult
from scraper.strategies import firecrawl_api as f


class _R:
    def __init__(self, code, body):
        self.status_code, self._body, self.text = code, body, str(body)

    def json(self):
        return self._body


def _sessie(antwoord):
    s = mock.Mock()
    s.calls = []

    def post(url, json=None, timeout=None):
        s.calls.append(json)
        return antwoord(json)
    s.post = post
    return s


def test_5xx_met_acties_probeert_zonder_acties():
    s = _sessie(lambda p: _R(500, {"error": "All scraping engines failed"}) if p.get("actions")
                else _R(200, {"data": {"html": "<html>ok</html>", "metadata": {"statusCode": 200}}}))
    res = ScrapeResult(retailer_id="kik")
    with mock.patch.object(f.time, "sleep"):
        html, status = f._firecrawl_fetch(s, "https://www.kik.nl/c/x", res, actions=f.ACTIES_SCROLL)
    assert html == "<html>ok</html>" and status == 200
    assert "actions" not in s.calls[-1]
    assert any("zonder acties" in n for n in res.notes)


def test_5xx_zonder_acties_meldt_firecrawls_foutmelding():
    s = _sessie(lambda p: _R(500, {"success": False, "error": "All scraping engines failed"}))
    res = ScrapeResult(retailer_id="kik")
    with mock.patch.object(f.time, "sleep"):
        html, _ = f._firecrawl_fetch(s, "https://www.kik.nl/c/x", res, actions=f.ACTIES_SCROLL)
    assert html is None
    assert any("HTTP 500" in n and "All scraping engines failed" in n for n in res.notes)
