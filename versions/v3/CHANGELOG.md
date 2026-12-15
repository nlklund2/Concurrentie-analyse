# v3 — changelog

Basis: v2 (8,1; analytische juistheid 7,5). Elke wijziging volgt uit `v2/REVIEW.md`. v1 en v2 zijn niet aangeraakt.

## 1. Onbezet veld: één berekening, multipack-bestendig (a, c, e)
| Wat | Waarom |
|---|---|
| Het gat wordt per groep één keer berekend (`M.gaps`), per artikel én per stuk; signaal en prijzenladder lezen dezelfde uitkomst | v2: ladder zei per stuk "geen onbezet veld" terwijl actie 3 bleef staan |
| Bij ≥ 10% multipacks is het alleen een kans als het gat ook per stuk bestaat; anders "niets doen — verpakkingseffect" | dames/ondergoed is 76% multipack: het gat €6,99–€10 was een verpakkingseffect |
| "Bekijk artikelen" bij een onbezet veld: alleen bronnen die meetellen, prijsfilter op het gat, gesorteerd op prijs | bewijs moet het signaal reproduceren en mag geen afgekeurde bron aanzetten |
| Demodata: een afgekeurde run levert geen weekfoto en geen price_events (zoals de kwaliteitspoort het doet); dames/nachtmode heeft een echt gat €14,99–€19,99 | Action stond met 78 "gevonden" naast 90 artikelen in de explorer; de kans-regel moet ook een echt geval tonen |

## 2. Alle zware bedreigingen in de acties (a)
| Wat | Waarom |
|---|---|
| Top-3: eerst elke bedreiging die ≥ 10% van ons assortiment raakt, daarna op prioriteit; max. één per bron **per groep** | v2 liet KiK heren/ondergoed (42 artikelen, 11%) zonder eigenaar omdat KiK al een actie had |
| Kop meldt het als niet alle bedreigingen in de acties zitten | kop en acties moeten optellen |
| Eigenaar met naam: via Aanpassen vast te leggen per hoofdcategorie, onthouden voor volgende acties | rollen zijn geen eigenaren |
| Opvolging vorige week per besluit: open / verlopen / gedaan, met "markeer gedaan" | besluiten zonder opvolging zijn geen besluitritme |
| Geen opvulactie: bij minder dan 3 betrouwbare signalen blijven de plekken leeg, met reden | drie acties verzinnen is erger dan er één tonen |

## 3. Kaarten in vijf seconden (b)
| Wat | Waarom |
|---|---|
| "Voor ons" is één kernzin (index-beweging + geraakte eigen artikelen); de rest staat onder "Onderbouwing" met onze drukste prijspunten, n en de opbouw van de prioriteit | kaart 1 had 12 regels lopende tekst |
| Mobiel: eigenaar, impact en deadline direct onder de kaartkop; header op één regel; sectienavigatie niet meer sticky | het eerste scherm toont nu oordeel + complete actie 1 |
| Koppen zijn beweringen: verdieping ("4 van 5 concurrenten zitten meer dan 5 punten onder onze prijs"), besluitenlog ("1 van 3 acties besloten") | etiket-koppen |
| "Breedte-check" → "Primark bouwt … uit (+10): instroom vervroegen?" | jargon |

## 4. Grafieken en kerncijfers (c)
| Wat | Waarom |
|---|---|
| Grafiekkoppen rekenen alleen met bronnen die deze week meetellen, week tegen vorige week; "Mediaan per stuk" in stuk-modus | v2 zette HEMA (afgekeurd) in een kop |
| As-ticks met het aantal decimalen van de stap; indexwaarden op één decimaal | dubbele labels 100, 100, 99, 99 |
| Sparklines met vaste referentie: index t.o.v. de 100-lijn, overige vanaf 0 | −1 pt oogde als een val |
| Tegel prijsindex toont de breuk: "−1 pt op dezelfde 5 bronnen · wk 49 met alle 7 bronnen: 98 — niet vergelijkbaar" | het niveauverschil komt door uitval van bronnen, niet door de markt |
| Heatmap: gedempte warm/koel-schaal | rood/blauw lag te dicht bij KiK-rood en terStal-blauw |

## 5. Toetsenbord, contrast, print (d, f)
| Wat | Waarom |
|---|---|
| Focus blijft na Akkoord, sorteren, filteren en groepskeuze op hetzelfde element; `aria-sort` geldig | focus viel op BODY, sorteerstatus bereikte geen schermlezer |
| Heatmapcellen en ladderstippen focusbaar (tooltip op focus) | alleen de ⓘ-knoppen hadden dat |
| Verworpen kaart op volle dekking, kop doorgehaald | contrast 1,9–2,9:1 |
| Tikdoelen ≥ 42 px voor checkbox-labels, bronpil, onderbouwing; ranglinks met vergroot raakvlak | review mat 18–29 px |
| Print: demolabel in de paginamarge van elke pagina; definities compacter | label overlapte de definities |
| Mobiel korter: etalage 4 kaarten, explorer 10 rijen per pagina | pagina was ±19 schermen |
| Besluiten en eigenaren te downloaden als JSON | deelbaar zolang centrale opslag ontbreekt |

## Ongewijzigd
Datacontract, drempels uit `scraper/signals.py` en `scraper/report.py`, kwaliteitspoort, live-adapter, demolabels. Niets buiten `/versions`.

## Getest
- `node tools/screenshots.js v3`: 0 console-fouten, geen horizontale scroll (1440×900, 390×844, donker), laadtijd ±0,3 s.
- `node tools/test-live-adapter.js v3`: live-pad gelijk aan demo; zonder login terugval op demo met melding.
- Alle 8 weken doorlopen zonder fouten; toetsenbordstroom (Akkoord, Aanpassen, sorteren, filter), bewijs onbezet veld, per-stuk-schakelaar en opvolging gecontroleerd.

## Bekende beperkingen
- Print is 5 pagina's A4; de laatste bevat alleen het slot van de definities.
- `?data=live` zonder `config.js` geeft één netwerkfout in de console vóór de terugval op demo.
- Besluiten, opvolging en eigenaren staan in `localStorage` (per browser); export via JSON.
- Impact = blootstelling in artikelen; geen omzetdata gekoppeld.
- In rustige demoweken is de enige actie het structurele gat in dames/nachtmode, tot erover besloten is.
