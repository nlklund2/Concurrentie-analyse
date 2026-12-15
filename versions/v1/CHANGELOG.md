# v1 — CHANGELOG

Eerste volledig nieuwe opzet van de Maandagcockpit. Uitgangspunt: `dashboard/mockup.html`
(ongewijzigd gelaten). Beoordelingskader: `../SCORING.md`.

## Wat

| Onderdeel | Wat er nu staat |
|---|---|
| Exec-laag | Eén zin "de week in één regel" + 3 actiekaarten + 4 kerncijfers, op desktop zonder scrollen |
| Actiekaart | Vaste keten **Wat → Voor ons → Actie**, met oordeel (bedreiging/kans), eigenaar, impact, deadline en knoppen Akkoord / Aanpassen / Verwerp |
| Signalen | Elk signaal boven de drempel: wat veranderde, oordeel + so-what vanuit onze eigen positie, voorgestelde actie, doorklik naar artikelen. Filter op oordeel en type (prijs/assortiment/sale/instroom) |
| Regelmotor | Port van `scraper/signals.py` (drempels, persistentie, score) + so-what-regels; "niets doen" is een uitkomst mét reden |
| Verdieping | Eén groepkeuze stuurt heatmap, prijzenladder, trends, instroom-etalage en explorer |
| Prijzenladder | Onbezet veld is een berekening (gat ≥ 30% tussen concurrent-prijspunten waar wij met ≥ 15 artikelen staan), geen tekening |
| Explorer | Alle 15 velden van `v_artikelen_week`, zoeken, sorteren, filteren, pagineren, CSV-export |
| Vertrouwen | Brontabel uit `scrape_runs` (status, run, in cijfers, NL-tijd, reden), besluitenlog, definities en drempels, roadmap |
| Datalaag | Eén contract met de echte tabel-/veldnamen; demo-adapter (gesimuleerd) en live-adapter (Supabase, `?data=live`) |

## Waarom

- **Besluit boven bewijs.** De mockup opende met uitleg en liet de vertaling naar het eigen
  assortiment aan de lezer. Nu staat het besluit bovenaan en is elk signaal al vertaald.
- **Oordeel via regels, niet via tekst.** Bedreiging/kans/niets doen volgt uit de eigen positie
  (eigen aantal artikelen, index t.o.v. terStal = 100): herleidbaar en live bruikbaar.
- **Impact eerlijk.** Er is geen omzetdata; impact = blootstelling (eigen artikelen, % assortiment),
  expliciet géén €-prognose.
- **Kwaliteitspoort zichtbaar.** Bronnen met status afwijkend/fout zijn uit kerncijfers, signalen,
  index, ladder en acties gehouden; week-op-week is like-for-like. In de demo staan HEMA (fout)
  en Action (afwijkend) uit om dat te laten zien.
- **Eén meetlat.** Omvang en prijs in aparte grafieken; index-schakelaar i.p.v. tweede as.
  Sale-verschillen in %-pt, relatieve verschillen in %.
- **Kleur volgt de bron.** De `color_slot`-kleuren uit de repo, gevalideerd op kleurenblind-afstand;
  status- en oordeelkleuren dragen altijd een label of icoon. Knoppen en selectie zijn neutraal (inkt).
- **Zelfde stack.** Eén statisch HTML-bestand, geen build; demomodus zonder externe afhankelijkheden.

## Getest

- Chromium desktop 1440×900 (licht/donker) en mobiel 390×844: 0 console-errors, geen horizontale
  scroll (`../tools/screenshots.js v1`).
- Live-adapter tegen een nagebootste Supabase gevuld met dezelfde data: identieke uitkomst
  (`../tools/test-live-adapter.js v1`). **Niet getest tegen de productiedatabase.**

## Bekende beperkingen

- Demodata is gesimuleerd; verhaallijnen zijn gescript om alle regels te tonen.
- Besluiten staan in localStorage van de browser, niet centraal.
- Eigenaren zijn rollen als voorstel (geen eigenarentabel in de data).
