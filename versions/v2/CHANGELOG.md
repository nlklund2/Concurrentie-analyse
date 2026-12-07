# v2 — changelog

Basis: v1 (7,7). Elke wijziging volgt uit `v1/REVIEW.md`; niets uit v1 is overschreven.

## 1. Regelmotor: mix-bestendig en veld-bewust (criteria a, c)
| Wat | Waarom |
|---|---|
| Prijssignalen worden bevestigd met `price_events`; verschuift de mediaan zonder prijswijzigingen, dan heet het **mixeffect** en volgt geen prijsactie | v1 las een assortimentswissel als prijsverlaging |
| Mix + omvang/instroom van dezelfde bron en groep is één signaal; mediaan + instap in dezelfde richting ook | dubbeltelling in de signalenlijst en in het oordeel |
| Bij ≥ 10% multipacks telt de prijsindex **per stuk** mee; bedreiging alleen als beide indexen < 95 | 3-pack tegen los artikel is geen prijsgat |
| "Concurrent verhoogt prijs = kans" alleen als die bron de bodem van het veld was | anders verandert er voor ons niets |
| Eigen beweging in dezelfde groep staat in de so-what ("Let op, eigen beweging…") | de index verschuift ook door wat wij zelf deden |
| Prijsindex veld gewogen naar eigen artikelen per groep | ongewogen gemiddelde liet kleine groepen het kerncijfer bepalen |
| Top-3: twee weeksignalen (max. één per bron en per groep) + sterkste kans; onbezet veld alleen op de kans-plek en niet opnieuw als het in de laatste 4 weken al is besloten | v1 kon drie keer dezelfde concurrent tonen en herhaalde een structureel gat elke week |
| Deadline per actietype: prijs/sale vrijdag, assortiment volgende maandag; in te stellen met datumveld | één vaste deadline zei niets |

## 2. De eerste 60 seconden (criteria a, b)
| Wat | Waarom |
|---|---|
| Kop ís het oordeel: "3 bedreigingen op 47% van ons assortiment, 2 kansen — 3 acties deze week" | vraag 2 moest zonder scrollen beantwoord zijn |
| Feitenregel onder de kop, genummerd zoals de acties | vraag 1 in één zin |
| "Besluiten vorige week" onder de acties | opvolging hoort in hetzelfde ritme |
| Signalentabel opent op "actie nodig"; chips tonen aantallen; "x van y getoond" | "niets doen"-ruis stond tussen de bedreigingen |
| Header en kaarten compacter: acties + kerncijfers binnen 900 px op 1440 breed | boven de vouw |

## 3. Mobiel, toetsenbord, print (criteria d, f)
| Wat | Waarom |
|---|---|
| Navigatie blijft op mobiel (scrollbaar), tikdoelen ≥ 42 px, eerste heatmapkolom sticky | review: nav weg, kleine doelen, groepnaam scrolde uit beeld |
| Skip-link, rijkoppen als `th scope=row`, sorteren met toetsenbord, tooltip ook op focus | toetsenbordgebruik |
| Print-stylesheet: A4, pagina 1 = oordeel + 3 acties + kerncijfers, demolabel op elke pagina | MT-stuk moet uit te delen zijn |

## 4. Kleur en grafieken (criteria c, d)
| Wat | Waarom |
|---|---|
| Status en oordeel in inkt + icoon + woord; kleur alleen nog voor de bron (en de divergerende indexschaal) | rood "bedreiging" botste met rood KiK — "kleur volgt de bron" |
| Grafieken op echte pixelbreedte, y-as vanaf 0 (indexmodus: as zichtbaar als afgekapt gemarkeerd) | geschaalde SVG gaf onleesbare tekst op mobiel; afgekapte as overdreef beweging |
| Lijnlabels met bronstip en verbindingslijn, "t/m wk" bij een reeks die stopt | overlappende labels, onduidelijk waarom een lijn ophield |
| "Toon als tabel" bij ladder en beide trends | tabelalternatief |

## 5. Vertrouwen en explorer (criterium e)
| Wat | Waarom |
|---|---|
| Explorer toont standaard alleen bronnen die meetellen; CSV heeft kolom `telt_mee` | afgekeurde bron mocht niet ongemerkt in een export |
| "Bekijk artikelen" bij een sale-signaal zet het filter "alleen afgeprijsd"; filters staan in de URL | bewijs moet het signaal exact reproduceren en deelbaar zijn |
| Definities aangevuld: mixeffect, per stuk, deadline, kans, niets doen | nieuwe regels moeten navolgbaar zijn |

## Ongewijzigd
Datacontract (`retailers`, `weekly_stats`, `scrape_runs`, `price_events`, `v_artikelen_week`), drempels uit `scraper/signals.py`, kwaliteitspoort, live-adapter (`?data=live`), demodata gelabeld. Geen wijziging buiten `/versions`.

## Getest
- `node tools/screenshots.js v2`: 0 console-fouten, geen horizontale scroll (1440×900, 390×844, donker), laadtijd < 0,3 s.
- `node tools/test-live-adapter.js v2`: live-pad geeft dezelfde uitkomst als demo; zonder login terugval op demo met melding.
- Alle 8 weken doorlopen: 0–3 acties, geen fouten; print = 5 pagina's A4.

## Bekende beperkingen
- Onbezet veld blijft elke week terugkomen tot er een besluit is vastgelegd (bewust).
- Besluiten staan in `localStorage` van één browser, niet gedeeld.
- Impact = blootstelling in artikelen; geen omzet gekoppeld.
- Print: de demoregel onderaan kan de laatste regel definities raken.
