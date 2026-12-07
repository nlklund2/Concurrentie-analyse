# Weekrapport concurrentiemonitor — week 50, 2026

*Peildatum: maandag 07-12-2026. Cijfers betreffen het online assortiment (trend-indicatie, geen winkeltelling).*

*Scope: ondergoedmode — ondergoed, nachtmode, sokken & panty's.*

## 1. Gezondheid van de bronnen

| Bron | Strategie | Deze run | In database | t.o.v. vorige week | Status |
|---|---|---:|---:|---:|---|
| Action | render | 212 | 212 | -0% | 🟢 ok — {"new": 1, "back": 1, "gone": 3, "price_up": 0, "products": 212, "promo_end": 0, "price_down": 0, "promo_start": 0} |
| C&A | render | 833 | 833 | +1% | 🟢 ok — {"new": 31, "back": 69, "gone": 93, "price_up": 6, "products": 833, "promo_end": 6, "price_down": 10, "promo_start": 8} |
| HEMA | firecrawl | 122 | 122 | +14% | 🟢 ok — {"new": 39, "back": 20, "gone": 44, "price_up": 4, "products": 122, "promo_end": 0, "price_down": 0, "promo_start": 0} · 24 Firecrawl-credits |
| KiK | firecrawl | 633 | 633 | -2% | 🟢 ok — {"new": 16, "back": 9, "gone": 41, "price_up": 0, "products": 633, "promo_end": 0, "price_down": 0, "promo_start": 0} · 44 Firecrawl-credits |
| Primark | listing | 1379 | 1379 | – | 🟢 ok — {"new": 548, "back": 110, "gone": 431, "price_up": 0, "products": 1379, "promo_end": 0, "price_down": 0, "promo_start": 0} |
| terStal familiemode | sitemap_pages | 414 | 414 | -2% | 🟢 ok — {"new": 0, "back": 2, "gone": 9, "price_up": 83, "products": 414, "promo_end": 82, "price_down": 0, "promo_start": 0} |
| Wibra | firecrawl | 119 | 119 | +8% | 🟢 ok — {"new": 21, "back": 3, "gone": 15, "price_up": 0, "products": 119, "promo_end": 0, "price_down": 1, "promo_start": 0} · 12 Firecrawl-credits |
| Zeeman | listing+firecrawl | 1005 | 1005 | +5% | 🟢 ok — {"new": 58, "back": 51, "gone": 65, "price_up": 0, "products": 1005, "promo_end": 0, "price_down": 0, "promo_start": 0} · 49 Firecrawl-credits |

> 🟠/🔴: cijfers van die bron deze week niet gebruiken voor besluiten.
> *Deze run* is wat de scraper deze week ophaalde, *in database* de laatst verwerkte stand. Lopen die uiteen, dan heeft de kwaliteitspoort deze week tegengehouden en staat er nog oudere data.

## 2. Signalen van de week

- **HEMA** · dames / sokken & panty's: breidt uit van 2 naar 23 artikelen (+1050%)
- **HEMA** · meisjes / nachtmode: breidt uit van 4 naar 17 artikelen (+325%)
- **C&A** · onbekend / sokken & panty's: instapniveau omhoog van €2,99 naar €7,99 (+167%)
- **HEMA** · kinderen / sokken & panty's: mediaanprijs omhoog van €3,49 naar €8,69 (+149%)
- **HEMA** · jongens / nachtmode: saneert van 16 naar 0 artikelen (-100%)
- **HEMA** · meisjes / sokken & panty's: saneert van 11 naar 0 artikelen (-100%)
- **HEMA** · heren / nachtmode: saneert van 9 naar 0 artikelen (-100%)
- **terStal familiemode** · baby / sokken & panty's: instapniveau omhoog van €2,79 naar €3,99 (+43%)
- **C&A** · baby / sokken & panty's: mediaanprijs omhoog van €6,99 naar €9,99 (+43%)
- **C&A** · onbekend / sokken & panty's: mediaanprijs omhoog van €5,99 naar €7,99 (+33%)
- **terStal familiemode** · baby / sokken & panty's: sale-druk daalt van 40% naar 0%
- **C&A** · onbekend / sokken & panty's: saneert van 25 naar 13 artikelen (-48%)
- **Zeeman** · dames / sokken & panty's: breidt uit van 106 naar 136 artikelen (+28%)
- **KiK** · jongens / nachtmode: instapniveau omhoog van €5,24 naar €6,74 (+29%)
- **C&A** · onbekend / ondergoed: instapniveau omhoog van €7,99 naar €9,99 (+25%)

## 3. Grootste prijsverlagingen deze week

| Bron | Artikel | Van | Naar | Verschil |
|---|---|---:|---:|---:|
| C&A | String | €7,99 | €5,99 | -25% |
| C&A | donkerblauw | €7,99 | €5,99 | -25% |
| C&A | Braziliaans bikinibroekje | €7,99 | €5,99 | -25% |
| C&A | donkerbruin | €7,99 | €5,99 | -25% |
| C&A | crème wit | €12,99 | €9,99 | -23% |
| Wibra | Jog jeans zwart maat 74 – 86 | €11,99 | €10,00 | -17% |

## 4. Assortimentsomvang per groep (verschil t.o.v. vorige week)

| Groep | terStal familiemode | Action | C&A | HEMA | KiK | Primark | Wibra | Zeeman |
|---|---|---|---|---|---|---|---|---|
| dames / ondergoed | 115 | 7 (+2) | 250 (+2) | 1 | 207 (-6) | 611 | 41 (+1) | 252 (+2) |
| dames / nachtmode | 38 (-1) | 2 | 8 | 2 | 28 (-1) | 281 | 3 (+1) | 33 (+2) |
| dames / sokken & panty's | 35 | 4 | – | 23 (+21) | 1 | 143 | 10 (+4) | 136 (+30) |
| heren / ondergoed | 43 (-2) | 3 | 17 (+2) | 6 (+6) | 67 (+1) | 100 | 5 (-1) | 62 (-1) |
| heren / nachtmode | 7 (-1) | 4 (+1) | 18 (-8) | 0 (-9) | 13 (-2) | 180 | 1 | 18 (+2) |
| kinderen / ondergoed | – | 1 | – | – | – | – | – | 230 (+6) |
| heren / sokken & panty's | 14 (-3) | 2 | 30 (-1) | 7 | 65 | 64 | – | 39 (-2) |
| kinderen / nachtmode | – | 1 | 109 (+8) | 1 | – | – | – | 97 (+1) |
| onbekend / ondergoed | – | 92 (-3) | 85 (+11) | – | 27 (-2) | – | – | – |
| baby / nachtmode | – | – | 118 (+4) | 9 (+1) | 16 (+1) | – | 3 (-2) | 43 (+3) |
| baby / sokken & panty's | 10 | – | 35 | 13 (-3) | 34 (-2) | – | 29 (+3) | 29 (+3) |
| meisjes / ondergoed | 17 | 1 | 9 (-1) | 10 (+1) | 80 (-1) | – | 8 (+2) | – |
| onbekend / sokken & panty's | 16 | 63 (-1) | 13 (-12) | – | – | – | 1 | – |
| meisjes / sokken & panty's | 45 | – | – | 0 (-11) | 41 (-3) | – | 3 (+1) | – |

## 5. Prijsindex t.o.v. terStal (mediaan; terStal = 100)

| Groep | Action | C&A | HEMA | KiK | Primark | Wibra | Zeeman |
|---|---|---|---|---|---|---|---|
| dames / ondergoed | – | 163 | – | 75 | 113 | 87 | 62 |
| dames / nachtmode | – | 214 | – | 93 | 122 | – | 79 |
| dames / sokken & panty's | – | – | 100 | – | 100 | 55 | 70 |
| heren / ondergoed | – | 144 | – | 67 | 200 | – | 67 |
| heren / sokken & panty's | – | 217 | – | 67 | 3414 | – | 67 |
| baby / sokken & panty's | – | 250 | 175 | 75 | – | 125 | 87 |
| meisjes / ondergoed | – | 326 | 280 | 125 | – | 113 | – |
| onbekend / sokken & panty's | 56 | 160 | – | – | – | – | – |
| meisjes / sokken & panty's | – | – | – | 67 | – | – | – |

> Index < 100: concurrent is goedkoper dan terStal. Kompas, geen rechter — kwaliteitsverschil is online onzichtbaar (PLAN.md §6.5).

### 5b. Prijsindex per stuk (multipacks omgerekend; terStal = 100)

| Groep | Action | C&A | HEMA | KiK | Primark | Wibra | Zeeman |
|---|---|---|---|---|---|---|---|
| dames / ondergoed | – | 150 | – | 44 | 75 | 75 | 34 |
| dames / sokken & panty's | – | – | 261 | – | 150 | 91 | 100 |
| heren / ondergoed | – | 162 | – | 75 | 100 | – | 75 |
| heren / sokken & panty's | – | 284 | – | 97 | 3444 | – | 93 |
| baby / sokken & panty's | – | 183 | 125 | 75 | – | 250 | 55 |
| meisjes / ondergoed | – | 125 | 127 | 56 | – | 106 | – |
| onbekend / sokken & panty's | 223 | 160 | – | – | – | – | – |
| meisjes / sokken & panty's | – | – | – | 90 | – | – | – |

> Prijs per stuk = prijs ÷ aantal in de verpakking, afgeleid uit de artikelnaam (3-pack, 5 paar) of uit de stukprijs op de kaart (KiK '0,66 € / Stuk', Action '€ 2,48/st'). Alleen groepen waarin minstens één bron ≥10% multipacks voert. Aandeel multipacks in die groepen: terStal familiemode 64%, Action 0%, C&A 57%, HEMA 24%, KiK 66%, Primark 64%, Wibra 21%, Zeeman 48%.
> Wijkt deze index sterk af van §5, dan zit het prijsverschil in de verpakkingsgrootte en niet in de prijs per stuk.

## 6. Sale-druk per bron

| Bron | % afgeprijsd | t.o.v. vorige week |
|---|---:|---:|
| terStal familiemode | 15% | -21 pt |
| Action | 0% | +0 pt |
| C&A | 19% | -5 pt |
| HEMA | 0% | +0 pt |
| KiK | 15% | -2 pt |
| Primark | 0% | – |
| Wibra | 2% | -0 pt |
| Zeeman | 0% | +0 pt |

## 7. Vernieuwingstempo per bron

| Bron | Omvang | Instroom deze week | Uitstroom deze week |
|---|---:|---:|---:|
| terStal familiemode | 414 | 0 (0%) | 9 (2%) |
| Action | 212 | 1 (0%) | 3 (1%) |
| C&A | 833 | 31 (4%) | 93 (11%) |
| HEMA | 122 | 39 (32%) | 44 (36%) |
| KiK | 633 | 16 (3%) | 41 (6%) |
| Primark | 1379 | geen vergelijkweek | geen vergelijkweek |
| Wibra | 119 | 21 (18%) | 15 (13%) |
| Zeeman | 1005 | 58 (6%) | 65 (6%) |

> Instroom en uitstroom als aandeel van het eigen assortiment: wie hoog zit speelt op snelheid en nieuwheid, wie laag zit zit op voorraad. Ontbreekt de vorige week (eerste meting of tegengehouden door de kwaliteitspoort), dan zegt het percentage niets en blijft het leeg.


---
*Automatisch gegenereerd. Dashboard: zie Netlify-site. Ruwe data: Actions-artifact van deze run.*