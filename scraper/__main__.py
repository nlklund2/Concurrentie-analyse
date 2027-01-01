"""CLI van de concurrentiemonitor.

  python -m scraper scrape [--retailer id ...] [--dry-run] [--limit N]
  python -m scraper probe  [--retailer id ...] [--limit N] [--out bestand.md]
  python -m scraper report [--week JJJJ-MM-DD] [--email]
  python -m scraper weekmail [--week JJJJ-MM-DD] [--dry-run] [--to adres]
  python -m scraper diagnose --url <url> [--url <url> ...] [--no-render]
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from datetime import date
from pathlib import Path

from . import strategies
from .config import OUT_DIR, load_retailers, week_monday
from .enrich import enrich_products
from .normalize import apply_scope, to_staging_rows


def cmd_scrape(args) -> int:
    week = week_monday()
    cfgs = load_retailers(args.retailer or None)
    db = None
    if not args.dry_run:
        from .db import Db
        db = Db()
        db.ensure_retailers(load_retailers(include_disabled=True))

    summary: list[tuple[str, str, int, str]] = []
    credits: dict[str, int] = {}
    for cfg in cfgs:
        print(f"→ {cfg.name} ({cfg.strategy}) …", flush=True)
        res = strategies.run(cfg, limit=args.limit)

        # verrijken (kleur/maten) — alleen artikelen binnen de focus, nieuwe eerst
        if cfg.enrich and not args.limit and res.products:
            focus_keys = None
            if cfg.focus_product_types:
                focus_keys = {r["product_key"] for r in apply_scope(
                    to_staging_rows(cfg.id, res.products), cfg)}
            known = None
            if db is not None:
                try:
                    known = db.product_keys(cfg.id)
                except Exception:
                    known = None
            enrich_products(cfg, res, known_keys=known, only_keys=focus_keys)

        all_rows = to_staging_rows(cfg.id, res.products)
        # Kanarie: veel gevonden producten die tot weinig sleutels samenvallen
        # betekent dat we steeds hetzelfde blok lezen. Zeeman week 32: 2.478
        # producten → 15 sleutels, en dat bleef een week lang onopgemerkt.
        if len(res.products) >= 50 and len(all_rows) < 0.6 * len(res.products):
            print(f"  ! {len(res.products)} gevonden producten vallen samen tot "
                  f"{len(all_rows)} unieke sleutels — vermoedelijk wordt een gedeeld "
                  "blok gelezen i.p.v. het artikel van de pagina")
        _dump_raw(week, cfg.id, all_rows)  # ruwe dump vóór het focusfilter
        rows = apply_scope(all_rows, cfg)
        if len(rows) != len(all_rows):
            print(f"  · focus: {len(rows)} van {len(all_rows)} artikelen binnen scope")
        for note in res.notes:
            print(f"  · {note}")

        if args.dry_run:
            status = "ok" if rows else f"fout: {res.error or 'geen artikelen'}"
            summary.append((cfg.id, res.strategy, len(rows), status))
            continue

        try:
            # Met --limit is de oogst bewust onvolledig; dan zegt de teller niets.
            status, note = _beoordeel(db, cfg, rows, res.error,
                                      coverage=None if args.limit else res.coverage)
            if status == "ok":
                db.replace_staging(cfg.id, rows)
                stats = db.process_week(cfg.id, week)
                note = json.dumps(stats, ensure_ascii=False)
                print(f"  ✓ verwerkt: {note}")
            else:
                print(f"  ✗ niet verwerkt ({status}): {note}")
        except Exception as e:  # databaseprobleem bij één bron ≠ einde weekrun
            status, note = "fout", f"verwerking mislukt: {e}"
            print(f"  ✗ {note}")
        # Firecrawl is de enige betaalde stap; het tegoed is eindig en raakt
        # anders ongemerkt op. Verbruik dus mee het weekrapport in.
        if res.credits_used:
            credits[cfg.id] = res.credits_used
            note = f"{note} · {res.credits_used} Firecrawl-credits"
        try:
            db.log_run(cfg.id, week, res.strategy or cfg.strategy, len(rows), status, note)
        except Exception as e:
            print(f"  ! run-log niet weggeschreven: {e}")
        summary.append((cfg.id, res.strategy, len(rows), status))

    print("\n=== Samenvatting ===")
    for rid, strat, n, status in summary:
        print(f"{rid:12s} {strat or '-':14s} {n:6d} artikelen  {status}")
    if credits:
        detail = ", ".join(f"{rid} {n}" for rid, n in sorted(credits.items()))
        print(f"Firecrawl: {sum(credits.values())} credits deze run ({detail}). "
              "Tegoed op? Dan melden beide bronnen 'HTTP 402'.")
    ok = [s for s in summary if s[3] == "ok"]
    if not ok:
        print("Geen enkele bron leverde bruikbare data op.", file=sys.stderr)
        return 1
    return 0


# Tellercontrole: de oogst mag hoogstens zoveel onder de eigen telling van
# de bron blijven (groencriterium 3, docs/validaties/2026-08-19-zeeman-paginering.md).
TELLER_MARGE = 0.05


def _beoordeel(db, cfg, rows, error: str,
               coverage: dict[str, tuple[int, int]] | None = None) -> tuple[str, str]:
    """Kwaliteitspoort: vervuil de trenddata niet met een halve scrape."""
    if error and not rows:
        return "fout", error
    if len(rows) < cfg.min_products_expected:
        return "fout", (f"slechts {len(rows)} artikelen "
                        f"(minimum {cfg.min_products_expected}); {error or 'bron gewijzigd?'}")
    if cfg.min_kern_expected:
        kern = set(cfg.focus_product_types)
        n_kern = sum(1 for r in rows if r["product_type"] in kern)
        if n_kern < cfg.min_kern_expected:
            return "fout", (f"slechts {n_kern} artikelen in de kern (minimum "
                            f"{cfg.min_kern_expected}) op {len(rows)} totaal; ondermode weggevallen?")
    if coverage:
        geoogst = sum(h for h, _ in coverage.values())
        verwacht = sum(t for _, t in coverage.values())
        if verwacht and geoogst < (1 - TELLER_MARGE) * verwacht:
            tekort = [f"{pad} {h}/{t}" for pad, (h, t) in coverage.items()
                      if t and h < (1 - TELLER_MARGE) * t]
            return "afwijkend", (f"tellercontrole: {geoogst} van {verwacht} vermeldingen "
                                 f"volgens de bron zelf (<{1 - TELLER_MARGE:.0%}); week niet "
                                 f"verwerkt — tekort in: {', '.join(tekort[:5])}")
    prev = db.last_ok_count(cfg.id)
    if prev > 0 and len(rows) < 0.5 * prev:
        return "afwijkend", (f"{len(rows)} artikelen is <50% van de laatste "
                             f"goedgekeurde meting ({prev}); week niet verwerkt "
                             "om de trend niet te vervuilen")
    if error:
        return "afwijkend", f"deels gelukt met fout: {error}"
    return "ok", ""


def _dump_raw(week: date, retailer_id: str, rows: list[dict]) -> None:
    raw_dir = OUT_DIR / "raw" / week.isoformat()
    raw_dir.mkdir(parents=True, exist_ok=True)
    with gzip.open(raw_dir / f"{retailer_id}.jsonl.gz", "wt", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def cmd_groepen(args) -> int:
    """JSON-matrix voor de parallelle weekrun (GitHub Actions)."""
    from .config import run_groepen
    print(json.dumps(run_groepen(args.retailer or None)))
    return 0


def cmd_probe(args) -> int:
    from .probe import probe_one, probe_report
    cfgs = load_retailers(args.retailer or None, include_disabled=True)
    probes = []
    for cfg in cfgs:
        print(f"→ proef {cfg.name} …", flush=True)
        probes.append(probe_one(cfg, limit=args.limit))
    md = probe_report(probes, args.limit)
    out = Path(args.out)
    out.write_text(md, encoding="utf-8")
    print(f"\nValidatierapport: {out}")
    print(md)
    return 0


def cmd_diagnose(args) -> int:
    from .diagnose import diagnose_rapport
    md = diagnose_rapport(args.url, render=not args.no_render)
    Path(args.out).write_text(md, encoding="utf-8")
    print(md)
    print(f"\nDiagnoserapport: {args.out}")
    return 0


def cmd_report(args) -> int:
    from .report import write_report
    week = date.fromisoformat(args.week) if args.week else week_monday()
    write_report(week, send=args.email)
    return 0


def cmd_weekmail(args) -> int:
    from .weekmail import write_weekmail
    week = date.fromisoformat(args.week) if args.week else week_monday()
    write_weekmail(week, send=not args.dry_run, to=args.to or None)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="scraper", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scrape", help="wekelijkse scrape + verwerking naar Supabase")
    s.add_argument("--retailer", action="append", help="alleen deze bron(nen)")
    s.add_argument("--dry-run", action="store_true", help="niet naar de database schrijven")
    s.add_argument("--limit", type=int, help="max artikelen per bron (testen)")
    s.set_defaults(fn=cmd_scrape)

    g = sub.add_parser("groepen", help="jobs van de parallelle weekrun als JSON")
    g.add_argument("--retailer", action="append")
    g.set_defaults(fn=cmd_groepen)

    p = sub.add_parser("probe", help="bronnen valideren zonder database")
    p.add_argument("--retailer", action="append")
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--out", default="probe-rapport.md")
    p.set_defaults(fn=cmd_probe)

    d = sub.add_parser("diagnose", help="waarom levert deze pagina niets op?")
    d.add_argument("--url", action="append", required=True, help="te onderzoeken pagina")
    d.add_argument("--no-render", action="store_true", help="alleen de HTTP-kant")
    d.add_argument("--out", default="diagnose-rapport.md")
    d.set_defaults(fn=cmd_diagnose)

    r = sub.add_parser("report", help="weekrapport genereren uit de database")
    r.add_argument("--week", help="maandag van de week (JJJJ-MM-DD), standaard deze week")
    r.add_argument("--email", action="store_true",
                   help="het volledige rapport óók als platte tekst mailen (normaal doet de weekmail dat)")
    r.set_defaults(fn=cmd_report)

    w = sub.add_parser("weekmail", help="weekmail (maandagsamenvatting van het dashboard) bouwen en versturen")
    w.add_argument("--week", help="maandag van de week (JJJJ-MM-DD), standaard deze week")
    w.add_argument("--dry-run", action="store_true", help="alleen schrijven naar reports/, niet versturen")
    w.add_argument("--to", help="proefmail: naar dit adres i.p.v. REPORT_EMAIL_TO")
    w.set_defaults(fn=cmd_weekmail)

    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
