"""De kernreeks (ondergoedmode) apart houden van het brede assortiment.

Sinds fase 1 (01-2027) meten sommige bronnen ook de overige mode. Weekrapport
en weekmail rekenen op de kern; zonder dit filter zou een bron die breder gaat
meten ogen als een winkel die zijn ondergoed verviervoudigt. `KernDb` zit als
leeslaag om `Db` heen en geeft alleen kernrijen door.

Daarnaast bewaakt hij de meetbreuk: verandert de meetwijze van een bron
(`meetbreuk` in retailers.yml), dan verdwijnen zijn weken van vóór de breuk uit
elke vergelijking. Geen cijfer is hier eerlijker dan een verkeerd cijfer.
"""
from __future__ import annotations

from datetime import date


def totalen_uit_stats(rows: list[dict]) -> dict[str, dict]:
    """Zelfde som als de view v_retailer_week_totals, over de gegeven rijen."""
    uit: dict[str, dict] = {}
    for r in rows:
        t = uit.setdefault(r["retailer_id"], {
            "retailer_id": r["retailer_id"], "week": r.get("week"),
            "active_count": 0, "new_count": 0, "gone_count": 0, "_sale": 0.0})
        t["active_count"] += r["active_count"]
        t["new_count"] += r.get("new_count") or 0
        t["gone_count"] += r.get("gone_count") or 0
        t["_sale"] += float(r.get("sale_share") or 0) * r["active_count"]
    for t in uit.values():
        sale = t.pop("_sale")
        t["sale_share"] = round(sale / t["active_count"], 4) if t["active_count"] else None
    return uit


class KernDb:
    def __init__(self, db, week: date, kern: set[str], breuken: dict[str, date] | None = None):
        self._db, self._week, self._kern = db, week, kern
        # alleen breuken die op deze rapportweek al zijn ingegaan
        self._breuken = {r: d for r, d in (breuken or {}).items() if d <= week}
        self._breed: set[tuple[str, str]] | None = None

    def __getattr__(self, naam):            # alles wat geen filter nodig heeft
        return getattr(self._db, naam)

    def _is_kern(self, r: dict) -> bool:
        return not self._kern or r.get("product_type") is None or r["product_type"] in self._kern

    def _voor_breuk(self, rid: str, week: date) -> bool:
        return rid in self._breuken and week < self._breuken[rid]

    def breuk_deze_week(self) -> set[str]:
        return {r for r, d in self._breuken.items() if d == self._week}

    def _totalen(self, week: date, uit_view: dict[str, dict], stats: list[dict]) -> dict[str, dict]:
        breed = {r["retailer_id"] for r in stats if not self._is_kern(r)}
        eigen = totalen_uit_stats([r for r in stats
                                   if r["retailer_id"] in breed and self._is_kern(r)])
        uit = {}
        for rid in set(uit_view) | set(eigen):
            if self._voor_breuk(rid, week) or (rid in breed and rid not in eigen):
                continue
            t = dict(eigen[rid] if rid in breed else uit_view[rid])
            if self._breuken.get(rid) == week:      # alles oogt 'nieuw': geen tempo
                t["new_count"] = t["gone_count"] = None
            uit[rid] = t
        return uit

    # -- weekstanden ---------------------------------------------------
    def weekly_stats(self, week: date) -> list[dict]:
        return [r for r in self._db.weekly_stats(week)
                if self._is_kern(r) and not self._voor_breuk(r["retailer_id"], week)]

    def week_totals(self, week: date) -> dict[str, dict]:
        return self._totalen(week, self._db.week_totals(week), self._db.weekly_stats(week))

    def weekly_stats_range(self, start: date) -> list[dict]:
        return [r for r in self._db.weekly_stats_range(start) if self._is_kern(r)
                and not self._voor_breuk(r["retailer_id"], date.fromisoformat(r["week"]))]

    def week_totals_range(self, start: date) -> dict[date, dict[str, dict]]:
        stats: dict[date, list[dict]] = {}
        for r in self._db.weekly_stats_range(start):
            stats.setdefault(date.fromisoformat(r["week"]), []).append(r)
        return {w: self._totalen(w, t, stats.get(w, []))
                for w, t in self._db.week_totals_range(start).items()}

    # -- mutaties en titels --------------------------------------------
    def _breed_keys(self) -> set[tuple[str, str]]:
        if self._breed is None:
            self._breed = self._db.breed_keys(sorted(self._kern)) if self._kern else set()
        return self._breed

    def events(self, week: date, kinds: list[str]) -> list[dict]:
        breed = self._breed_keys()
        return [e for e in self._db.events(week, kinds)
                if (e["retailer_id"], e["product_key"]) not in breed]

    def count_events(self, week: date, kind: str) -> int:
        if not self._breed_keys():
            return self._db.count_events(week, kind)
        return len(self.events(week, [kind]))

    def new_titles(self, week: date) -> list[dict]:
        # in de breukweek is alles wat de oude route miste 'nieuw' — geen instroom
        weg = {r for r, d in self._breuken.items() if d == week}
        return [r for r in self._db.new_titles(week)
                if self._is_kern(r) and r["retailer_id"] not in weg]

    def recent_titles(self, start: date, before: date) -> list[dict]:
        return [r for r in self._db.recent_titles(start, before) if self._is_kern(r)]
