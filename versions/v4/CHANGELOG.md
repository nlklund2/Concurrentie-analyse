# v4 — changelog

Basis: v3 (8,5; geen criterium onder 8). Elke wijziging volgt uit `v3/REVIEW.md`. v1–v3 zijn niet aangeraakt.

## 1. Bewijs en besluit sluitend (a, b)
| Wat | Waarom |
|---|---|
| Explorer-filter "prijs gewijzigd deze week" met kolommen *vorige prijs* en *Δ prijs* uit `price_events.prev_price`; "Bekijk artikelen" bij een prijssignaal zet dit filter aan, alleen de concurrent, op prijspunt gesorteerd | v3 toonde 106 rijen; de 29 verlaagde artikelen waren niet te isoleren. Nu: 29 rijen = het getal in het signaal |
| Regel "Geparkeerd" onder de acties: bedreigingen en kansen die niet in de top-3 passen, met link naar het bewijs; in de signalenlijst het label "geparkeerd — volgende week opnieuw" | kop zei "2 kansen", boven de vouw was er geen te zien; filter "Actie nodig (5)" naast 3 acties |
| Filter heet "Bedreiging of kans (5)"; tabel staat eerst op top-3-rang (1, 2, 3), daarna op prioriteit | rangnummers stonden door elkaar |
| Opvolging over 4 weken: alles van vorige week plus wat daarvoor nog open of verlopen is, met week erbij | een open besluit van twee weken terug verdween uit beeld |
| Terugkerende actie toont "Eerder: wk 49 akkoord, gedaan — wat leverde het op, en is bijsturen nodig?" | dezelfde actie kwam zonder verwijzing terug |
| Aanpassen + Opslaan heet "Akkoord (aangepast)" in kaart en log | onderscheid met gewoon akkoord |
| Bewijs landt bovenaan het scherm | landde halverwege |

## 2. Geen misleiding in grafieken en per-stuk-cijfers (c)
| Wat | Waarom |
|---|---|
| Labelverbinders in neutraal grijs, gestippeld en eerst horizontaal; alleen getekend als het label verschoven is | bronkleurige schuine lijn las als een daling |
| Trendkop volgt het signaal: "C&A −8% — mixeffect, 0 van 17 artikelen veranderden van prijs" of "(31 artikelen verlaagd of afgeprijsd)" | kop sprak het signaal tegen |
| Per stuk altijd van → naar ("per stuk 58 → 56") | losse waarde verborg dat de sale per stuk nauwelijks beweegt |
| Eigen sprong in mediaan per stuk (≥ 5%) staat als eigen beweging in de onderbouwing; label "let op: eigen beweging" op de kaart | index per stuk verschoof deels door onszelf |
| Elke tegel zegt "(zelfde 5 bronnen)" | like-for-like stond alleen in de voetregel |
| Demo: geen `weekly_stats` voor een afgekeurde run | datalaag hield zich niet volledig aan de kwaliteitspoort |

## 3. Mobiel en print (d, f)
| Wat | Waarom |
|---|---|
| Mobiele tegels: waarde + eenheid op één regel, sparkline eronder over de volle breedte | "83 / terStal / = 100" brak over drie regels |
| Mobiel: actie 1 volledig in het eerste scherm; actie 2 en 3 compact (kop + eigenaar/impact/deadline + knoppen), uitklapbaar | actietekst van kaart 1 was afgekapt; acties 2–3 stonden ruim twee schermen verder |
| Print: 4 pagina's A4, heatmap op volle breedte binnen de kaart, geen lege pagina | 6 pagina's, kolom buiten de kaart |
| Vier tegels gelijk opgebouwd; heatmaplegenda met rand (donker) | tegel 1 week af; twee stalen niet te onderscheiden |
| Tooltips ook via tik; skip-link zet focus op de inhoud; tikdoelen bannerlink en tekstlinks ≥ 40 px | touch en toetsenbord |
| Explorer opent alleen `http(s)`-links; CSV begint met de kopregel (kolom `demodata` i.p.v. een regel erboven) | schemacontrole; Excel las de kolomnamen niet |

## Ongewijzigd
Datacontract, drempels uit `scraper/signals.py` en `scraper/report.py`, kwaliteitspoort, live-adapter, demolabels. Niets buiten `/versions`.

## Getest
- `node tools/screenshots.js v4`: 0 console-fouten, geen horizontale scroll (1440×900, 390×844, donker), laadtijd ±0,3 s; kerncijfers eindigen op 891 px (1440×900).
- `node tools/test-live-adapter.js v4`: live-pad gelijk aan demo; zonder login terugval op demo met melding.
- Alle 8 weken zonder fouten; bewijs prijsactie = 29 rijen (gelijk aan signaal); trendkoppen jongens/ondergoed en baby/nachtmode melden mixeffect; focus blijft na Akkoord, Opslaan, sorteren, filter; print 4 pagina's.

## Bekende beperkingen
- `?data=live` zonder `config.js` geeft één netwerkfout in de console vóór de terugval op demo.
- Besluiten, opvolging en eigenaren staan in `localStorage` (per browser); export via JSON.
- Eigenaar is standaard een rol; een naam wordt onthouden zodra hij één keer via Aanpassen is gezet.
- Impact = blootstelling in artikelen; geen omzetdata gekoppeld.
- Geparkeerde kansen hebben geen eigenaar of deadline tot ze in de top-3 komen.
