# Weekrapport concurrentiemonitor — week 49, 2026

*Peildatum: maandag 30-11-2026. Cijfers betreffen het online assortiment (trend-indicatie, geen winkeltelling).*

*Scope: ondergoedmode — ondergoed, nachtmode, sokken & panty's.*

## 1. Gezondheid van de bronnen

| Bron | Strategie | Deze run | In database | t.o.v. vorige week | Status |
|---|---|---:|---:|---:|---|
| Action | render | 213 | 213 | +14% | 🟢 ok — {"new": 0, "back": 32, "gone": 6, "price_up": 3, "products": 213, "promo_end": 0, "price_down": 0, "promo_start": 0} |
| C&A | render | 826 | 826 | -7% | 🟢 ok — {"new": 39, "back": 30, "gone": 134, "price_up": 15, "products": 826, "promo_end": 13, "price_down": 39, "promo_start": 33} |
| HEMA | firecrawl | 107 | 107 | -7% | 🟢 ok — {"new": 3, "back": 7, "gone": 18, "price_up": 1, "products": 107, "promo_end": 0, "price_down": 14, "promo_start": 0} · 24 Firecrawl-credits |
| KiK | firecrawl | 649 | 649 | +5% | 🟢 ok — {"new": 27, "back": 27, "gone": 24, "price_up": 0, "products": 649, "promo_end": 0, "price_down": 0, "promo_start": 0} · 43 Firecrawl-credits |
| Primark | auto | 0 | – | – | 🔴 fout — HTTP 403 op https://www.primark.com/nl-nl/products.json?limit=1 — onbekende weigering (HTTP 403, server: ?, 4.0k tekens, titel 'Planned  |
| terStal familiemode | sitemap_pages | 421 | 421 | -1% | 🟢 ok — {"new": 3, "back": 6, "gone": 14, "price_up": 277, "products": 421, "promo_end": 0, "price_down": 0, "promo_start": 150} |
| Wibra | firecrawl | 110 | 110 | -6% | 🟢 ok — {"new": 4, "back": 3, "gone": 14, "price_up": 0, "products": 110, "promo_end": 0, "price_down": 0, "promo_start": 0} · 12 Firecrawl-credits |
| Zeeman | listing | 961 | 961 | -2% | 🟢 ok — {"new": 24, "back": 14, "gone": 56, "price_up": 0, "products": 961, "promo_end": 0, "price_down": 0, "promo_start": 0} |

> 🟠/🔴: cijfers van die bron deze week niet gebruiken voor besluiten.
> *Deze run* is wat de scraper deze week ophaalde, *in database* de laatst verwerkte stand. Lopen die uiteen, dan heeft de kwaliteitspoort deze week tegengehouden en staat er nog oudere data.

## 2. Signalen van de week

- **HEMA** · kinderen / sokken & panty's: breidt uit van 5 naar 17 artikelen (+240%)
- **terStal familiemode** · meisjes / nachtmode: sale-druk stijgt van 0% naar 90%
- **HEMA** · meisjes / sokken & panty's: mediaanprijs omhoog van €5,29 naar €8,69 (+64%)
- **HEMA** · meisjes / sokken & panty's: instapniveau omhoog van €4,99 naar €7,99 (+60%)
- **terStal familiemode** · dames / nachtmode: sale-druk stijgt van 0% naar 72%
- **terStal familiemode** · meisjes / ondergoed: instapniveau omhoog van €2,09 naar €2,99 (+43%)
- **terStal familiemode** · jongens / ondergoed: mediaanprijs omhoog van €2,79 naar €3,99 (+43%)
- **terStal familiemode** · jongens / ondergoed: instapniveau omhoog van €2,79 naar €3,99 (+43%)
- **terStal familiemode** · baby / sokken & panty's: mediaanprijs omhoog van €2,79 naar €3,99 (+43%)
- **terStal familiemode** · onbekend / sokken & panty's: mediaanprijs omhoog van €3,49 naar €4,99 (+43%)
- **terStal familiemode** · meisjes / sokken & panty's: instapniveau omhoog van €3,49 naar €4,99 (+43%)
- **terStal familiemode** · heren / sokken & panty's: mediaanprijs omhoog van €3,49 naar €4,99 (+43%)
- **terStal familiemode** · heren / sokken & panty's: instapniveau omhoog van €3,49 naar €4,99 (+43%)
- **terStal familiemode** · dames / sokken & panty's: mediaanprijs omhoog van €3,49 naar €4,99 (+43%)
- **terStal familiemode** · meisjes / sokken & panty's: mediaanprijs omhoog van €4,19 naar €5,99 (+43%)

## 3. Grootste prijsverlagingen deze week

| Bron | Artikel | Van | Naar | Verschil |
|---|---|---:|---:|---:|
| C&A | Set 3 - bloemetjes - rompertje | €15,99 | €9,99 | -38% |
| C&A | Set 2 - bloemetjes - rompertje | €11,99 | €7,99 | -33% |
| C&A | Set 10 paar - sneakersokken | €6,99 | €4,99 | -29% |
| C&A | String satijn | €7,99 | €5,99 | -25% |
| C&A | bordeaux | €7,99 | €5,99 | -25% |
| HEMA | nijntje pyjama velours gebroken wit | €16,00 | €10,00 | -38% |
| HEMA | Takkie en Siepie kindersokken Noors bruin | €4,99 | €3,49 | -30% |
| HEMA | Takkie en Siepie kindersokken cadeautjes beige | €4,99 | €3,49 | -30% |
| HEMA | Takkie kindersokken Noors beige | €4,99 | €3,49 | -30% |
| HEMA | Takkie en Siepie sokken sweaters grijsmelange | €4,99 | €3,49 | -30% |

## 4. Assortimentsomvang per groep (verschil t.o.v. vorige week)

| Groep | terStal familiemode | Action | C&A | HEMA | KiK | Wibra | Zeeman |
|---|---|---|---|---|---|---|---|
| dames / ondergoed | 115 (-2) | 5 (+2) | 248 (-11) | 1 (-2) | 213 (-1) | 40 (-7) | 250 (-17) |
| kinderen / ondergoed | – | 1 | – | – | – | – | 224 (+6) |
| heren / ondergoed | 45 | 3 (+1) | 15 (+1) | 0 (-3) | 66 (-1) | 6 (-1) | 63 (-7) |
| kinderen / nachtmode | – | 1 | 101 (-15) | – | – | – | 96 (+1) |
| onbekend / ondergoed | – | 95 (-2) | 74 (+11) | – | 29 (+29) | – | – |
| baby / nachtmode | – | – | 114 (-15) | 8 | 15 (-1) | 5 | 40 (+3) |
| heren / sokken & panty's | 17 (-3) | 2 (+1) | 31 (-3) | – | 65 (-1) | – | 41 |
| dames / sokken & panty's | 35 (+1) | 4 (+2) | – | 2 | 1 | 6 (-1) | 106 (-6) |
| baby / sokken & panty's | 10 | – | 35 (-12) | 16 (+1) | 36 (+3) | 26 | 26 (+3) |
| meisjes / ondergoed | 17 | 1 | 10 (+1) | 9 (-6) | 81 (+1) | 6 (-1) | – |
| dames / nachtmode | 39 | 2 | 8 (-2) | 2 | 29 (-1) | 2 (+1) | 31 (-1) |
| onbekend / sokken & panty's | 16 | 64 (+22) | 25 (-2) | – | – | 1 | – |
| meisjes / sokken & panty's | 45 (-1) | – | – | 11 (-11) | 44 (+1) | 2 (+1) | – |
| jongens / nachtmode | 2 (-1) | 2 | 59 (+1) | 16 (+1) | 14 | 2 | – |

## 5. Prijsindex t.o.v. terStal (mediaan; terStal = 100)

| Groep | Action | C&A | HEMA | KiK | Wibra | Zeeman |
|---|---|---|---|---|---|---|
| dames / ondergoed | – | 163 | – | 62 | 87 | 62 |
| heren / ondergoed | – | 163 | – | 75 | – | 75 |
| heren / sokken & panty's | – | 260 | – | 80 | – | 80 |
| dames / sokken & panty's | – | – | – | – | – | 70 |
| baby / sokken & panty's | – | 175 | 175 | 75 | 138 | 87 |
| meisjes / ondergoed | – | 401 | 258 | 143 | – | – |
| dames / nachtmode | – | 214 | – | 93 | – | 71 |
| onbekend / sokken & panty's | 56 | 120 | – | – | – | – |
| meisjes / sokken & panty's | – | – | 145 | 62 | – | – |

> Index < 100: concurrent is goedkoper dan terStal. Kompas, geen rechter — kwaliteitsverschil is online onzichtbaar (PLAN.md §6.5).

### 5b. Prijsindex per stuk (multipacks omgerekend; terStal = 100)

| Groep | Action | C&A | HEMA | KiK | Wibra | Zeeman |
|---|---|---|---|---|---|---|
| dames / ondergoed | – | 143 | – | 50 | 86 | 39 |
| heren / ondergoed | – | 162 | – | 75 | – | 75 |
| heren / sokken & panty's | – | 278 | – | 97 | – | 111 |
| dames / sokken & panty's | – | – | – | – | – | 119 |
| baby / sokken & panty's | – | 220 | 160 | 90 | 331 | 113 |
| meisjes / ondergoed | – | 143 | 115 | 72 | – | – |
| onbekend / sokken & panty's | 223 | 160 | – | – | – | – |
| meisjes / sokken & panty's | – | – | 105 | 90 | – | – |

> Prijs per stuk = prijs ÷ aantal in de verpakking, afgeleid uit de artikelnaam (3-pack, 5 paar) of uit de stukprijs op de kaart (KiK '0,66 € / Stuk', Action '€ 2,48/st'). Alleen groepen waarin minstens één bron ≥10% multipacks voert. Aandeel multipacks in die groepen: terStal familiemode 64%, Action 0%, C&A 57%, HEMA 36%, KiK 66%, Wibra 21%, Zeeman 54%.
> Wijkt deze index sterk af van §5, dan zit het prijsverschil in de verpakkingsgrootte en niet in de prijs per stuk.

## 6. Sale-druk per bron

| Bron | % afgeprijsd | t.o.v. vorige week |
|---|---:|---:|
| terStal familiemode | 36% | +36 pt |
| Action | 0% | +0 pt |
| C&A | 24% | +2 pt |
| HEMA | 0% | +0 pt |
| KiK | 16% | -0 pt |
| Wibra | 2% | -2 pt |
| Zeeman | 0% | +0 pt |

## 7. Vernieuwingstempo per bron

| Bron | Omvang | Instroom deze week | Uitstroom deze week |
|---|---:|---:|---:|
| terStal familiemode | 421 | 3 (1%) | 14 (3%) |
| Action | 213 | 0 (0%) | 6 (3%) |
| C&A | 826 | 39 (5%) | 134 (16%) |
| HEMA | 107 | 3 (3%) | 18 (17%) |
| KiK | 649 | 27 (4%) | 24 (4%) |
| Wibra | 110 | 4 (4%) | 14 (13%) |
| Zeeman | 961 | 24 (2%) | 56 (6%) |

> Instroom en uitstroom als aandeel van het eigen assortiment: wie hoog zit speelt op snelheid en nieuwheid, wie laag zit zit op voorraad. Ontbreekt de vorige week (eerste meting of tegengehouden door de kwaliteitspoort), dan zegt het percentage niets en blijft het leeg.


---
*Automatisch gegenereerd. Dashboard: zie Netlify-site. Ruwe data: Actions-artifact van deze run.*