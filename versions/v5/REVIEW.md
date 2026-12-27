# Review v5 — Maandagcockpit

Onafhankelijke review zonder bouwcontext, volgens `versions/SCORING.md`. Beoordeeld is de
werkende pagina (`versions/v5/index.html`, demomodus) in Chromium via Playwright, niet de
meegeleverde screenshots. Eerdere reviews en `SCORES.md` zijn niet gelezen.

**Uitkomst: gewogen totaal 8,6 — R1–R6 pass — niet "done" (norm ≥ 9,0).**

| # | Criterium | Gewicht | Score | Bijdrage |
|---|---|---:|---:|---:|
| a | Besluitkracht | 25% | 8,5 | 2,125 |
| b | Informatiehiërarchie & 60-secondentest | 20% | 8,5 | 1,700 |
| c | Analytische juistheid | 20% | 9,0 | 1,800 |
| d | Visueel design | 15% | 8,0 | 1,200 |
| e | Vertrouwen | 10% | 9,0 | 0,900 |
| f | Performance & techniek | 10% | 9,0 | 0,900 |
| | **Gewogen totaal** | | | **8,625 → 8,6** |

Geen criterium onder 8, maar het totaal haalt 9,0 niet. De grootste hefboom zit in a en b
(samen 45%): beide op 9,0 en d op 9,0 geeft 9,0.

## Hoe getest

- Desktop 1440×900, 1280, 1100; tablet 768×1024; mobiel 390×844 en 360×740; licht en donker.
- Eerste scherm en volledige pagina bekeken; alle 8 weken doorlopen (wk 43 t/m wk 50).
- Getallen nagerekend tegen de artikel- en eventdata in de pagina (`D.artikelen`, `D.events`),
  los van de eigen rekenfuncties van de pagina.
- Interactie: weekwissel, groepskeuze, prijsbasis, signaalfilters, explorer (filters, zoeken,
  sorteren, alle velden, CSV), akkoord / aanpassen / verwerp en het effect een week later,
  toetsenbord, thema, deeplinks, print (`page.pdf`, 3 varianten).
- Drempels en veldnamen vergeleken met `scraper/report.py`, `scraper/signals.py`,
  `scraper/__main__.py` en `sql/schema.sql`.

### Fouten op desktop en mobiel

| Meting | Desktop 1440 | Mobiel 390 | Tablet 768 |
|---|---|---|---|
| Console-/paginafouten, mislukte verzoeken | 0 | 0 | 0 |
| Horizontale paginascroll (alle 8 weken) | nee | nee (ook 360) | nee |
| `load` (5 runs) | 139–299 ms | 167–316 ms | 137–224 ms |
| First contentful paint | 180 ms | 176 ms | 176 ms |
| Layout shift (CLS) | 0 | – | – |
| Paginahoogte | 6.996 px | 9.405 px | 11.315 px |

Enige console-melding in de hele test: `?data=live` vanaf `file://` geeft één
`ERR_FILE_NOT_FOUND` (config.js), waarna de pagina netjes terugvalt op demodata met een
aangepaste banner. In de standaardmodus is de console leeg.

## 60-secondentest (alleen eerste scherm, 1440×900, vóór het lezen van de code)

1. **Wat veranderde er?** KiK zet sale in op dames/ondergoed (+22,5 %-pt), KiK verlaagt de
   prijs in heren/ondergoed (−13%), Primark bouwt meisjes/nachtmode uit (54 → 64 art.).
   Beantwoord door de kop en de feitenregel, binnen ± 15 seconden.
2. **Wat betekent het?** Drie bedreigingen op 47% van ons assortiment, twee kansen
   geparkeerd, bij zes bewegingen niets doen. Beantwoord.
3. **Welke 3 acties?** Eigenaar (rol), impact (hoog/middel met aantal eigen artikelen en
   aandeel) en deadline (vr 11-12, vr 11-12, ma 14-12) staan per kaart in beeld.
   Beantwoord — maar de actietekst zelf lees je niet in de resterende tijd: de drie kaarten
   tellen 121, 102 en 108 woorden, de hele exec-laag 567. En twee van de drie acties eindigen
   op een open keuze ("volgen, actieprijs of vasthouden", "vervroegen of bijkopen").

Conclusie: de drie vragen zijn binnen 60 seconden te beantwoorden op het niveau "wat en wie
en wanneer". Het "wat precies doen we" kost meer dan een minuut en blijft deels open.

## a. Besluitkracht — 8,5

Alle moet-punten gehaald, en het meeste van onderscheidend.

- Keten signaal → so what → actie staat op elke kaart (Wat / Voor ons / Actie) en in elke rij
  van de signalentabel. "Niets doen" heeft steeds een reden (bv. Zeeman instap +25%: "Wibra
  blijft de bodem van het veld op 50").
- Oordeel is herleidbaar tot een regel; de regels staan onder Definities (Bedreiging, Kans,
  Niets doen) en kloppen met de code.
- Eigen positie zit in elke so-what: eigen artikelen, aandeel assortiment, index, index per
  stuk, eigen prijspunten ("Wij: €5,99 (16 art.) en €8,99 (9 art.)").
- Prioritering uitlegbaar: "Waarom deze drie?" plus per kaart "prioriteit 282 =
  signaalsterkte 111 × blootstelling 2,5".
- Impact eerlijk: blootstelling in eigen artikelen, expliciet "geen omzetdata gekoppeld, dus
  geen €-prognose". Geen verzonnen euro's.
- Besluit vastleggen werkt en leest terug. Getest: akkoord in wk 49 → in wk 50 staat op de
  kaart "Eerder: wk 49: akkoord, nog niet als gedaan gemeld — wat leverde het op, en is
  bijsturen nodig?" en onder de kerncijfers "Opvolging: 0 van 2 akkoord-acties gedaan,
  1 verlopen" met "markeer gedaan". Verwerp in wk 48 → wk 49 "verworpen. De beweging houdt aan
  (2 weken) — opnieuw wegen?". Onbezet veld komt na een besluit 4 weken niet terug en dat
  staat erbij.
- Persistentie zichtbaar: nieuw / houdt aan / trend / structureel.

Waarom geen 9:

1. **De acties zijn keuzemenu's, geen voorstel.** Actie 1: "Kies een tijdelijke tegenactie".
   Actie 2: "Besluit per prijspunt … Volgen, actieprijs of vasthouden met
   kwaliteitsargument". Actie 3: titel is een vraag ("instroom vervroegen?") en de tekst
   "Besluit of wij instroom vervroegen of bijkopen". De cockpit zegt óver welke prijspunten
   besloten moet worden, niet wát hij voorstelt.
2. **"Akkoord" legt daardoor niets vast.** Het besluitenlog schrijft na akkoord op actie 2
   letterlijk "Besluit per prijspunt … Volgen, actieprijs of vasthouden" weg. Welke van de drie
   het werd, staat nergens tenzij iemand via Aanpassen een notitie typt.
3. **Het belangrijkste feit bij actie 1 zit achter een label.** Wij beëindigden deze week
   zelf onze actie in dames/ondergoed (sale-druk 35,6% → 13,0%, 41 → 15 artikelen) terwijl
   KiK er een begon. Op de kaart staat alleen het label "let op: eigen beweging"; de cijfers
   staan pas onder Onderbouwing. Voor het besluit "tegenactie ja/nee" is dit de kern.
4. Eigenaar is een rol ("Inkoper dames — rol, zet naam via Aanpassen"). Eerlijk, maar het MT
   moet de naam elke eerste keer zelf invullen.

## b. Informatiehiërarchie & 60-secondentest — 8,5

- Exec-laag bovenaan, drill-down eronder en optioneel. Op 1440×900 eindigen de drie kaarten op
  y = 681 px; ook met een extra "Eerder"-regel (y ≈ 727) blijven kop en acties in beeld.
- Mobiel 390: kop, feitenregel en actie 1 met eigenaar/impact/deadline én Wat/Voor ons/Actie
  staan op het eerste scherm; actie 2 en 3 zijn ingeklapt tot kop + meta.
- Alle koppen zijn beweringen met een cijfer ("In 46 van 62 groep-broncombinaties zit de
  concurrent meer dan 5 punten onder ons", "6 van 8 bronnen tellen mee; Action en HEMA zijn
  uit alle cijfers gehouden") en ze veranderen mee met week en groep.
- Bewijs op één klik, en het sluit: actie 1 → 31 rijen (31 in de tekst), actie 2 → 29 (22 + 7),
  actie 3 → 10 (5 + 3 + 2). Focus gaat naar de explorerkop.
- Groepskeuze werkt door in heatmap, ladder, trends, etalage en explorer.

Waarom geen 9:

1. **Het eerste scherm is te vol om in 60 seconden te lezen.** 567 woorden in de exec-laag;
   de actietekst van kaart 1 bevat 6 bedragen en 4 aantallen in één alinea. De kop en de
   feitenregel doen het werk; de kaarten herhalen het en voegen er dan veel aan toe.
2. Vakjargon zonder uitleg op het eerste scherm: "per stuk 58 → 56", "let op: eigen
   beweging".
3. Mobiel: de knoppen van actie 1 beginnen op y = 826 van 844 px — er is 18 px van zichtbaar.
   De changelog noemt ze "op het eerste scherm"; dat klopt maar half.
4. Mobiel bewijs: na "Bekijk artikelen" vullen filters het hele scherm (tabel begint op
   y ≈ 580) en de kolommen vorige prijs / Δ / voor-prijs vallen rechts buiten beeld. Het
   bewijs zelf zie je dus pas na twee keer scrollen.

## c. Analytische juistheid — 9,0

Nagerekend tegen de ruwe demodata, allemaal kloppend:

| Bewering op de pagina | Nagerekend |
|---|---|
| KiK dames/ondergoed sale-druk 11,6% → 34,1% (+22,5 %-pt) | 16/138 → 47/138 |
| "31 artikelen nieuw afgeprijsd, vooral 12× €4,49 → €3,37 en 6× €4,99 → €3,74" | 31 promo_start; 12 en 6 kloppen (verder 6× €2,49, 4× €3,49, 3× €5,99) |
| Prijsindex KiK dames/ondergoed 75 → 62, per stuk 58 → 56 | €4,49 → €3,74 ÷ €5,99; €1,75 → €1,69 ÷ €3,00 |
| KiK heren/ondergoed mediaan €3,99 → €3,49 (−13%), 22× en 7× | −12,5%; 29 price_down, 22 + 7 |
| Index heren/ondergoed 67 → 58, per stuk 65 → 47 | klopt (eigen mediaan per stuk €2,30 → €2,79, gemeld) |
| Primark meisjes/nachtmode 54 → 64, 10 nieuw (5× €12, 3× €9, 2× €14), 3 onder €9,74 | klopt |
| "47% van ons assortiment" | (115 + 42 + 19) / 372 = 47,3% |
| Kerncijfers: index 83 (−1 pt), 2.784 art. (−0,4%), sale 6,6% (+1,1 %-pt), 44 in · 55 uit | 83,3 vs. 84,4; 2.784 vs. 2.795; 6,65% vs. 5,55%; 44 new / 55 gone |
| Heatmap "46 van 62" | 46 van 62 |
| Onbezet veld dames/nachtmode €14,99–€19,99, 17 eigen artikelen op €17,99, ook per stuk | concurrentpunten 14,99 (9) en 19,99 (10), niets ertussen; per stuk 16 eigen |
| Vertrouwen "in cijfers" 705 + 160 + 525 + 914 + 480 | = 2.784, gelijk aan de tegel |
| Runtijden (bv. KiK 02:49 UTC) | 03:49 NL-tijd, correct voor wintertijd |

- Eenheden overal juist: index dimensieloos met "pt", sale in % en verschil in %-pt,
  relatieve verandering in %, bedragen in €.
- Drempels op de pagina (omvang ±15% en ≥ 5 art., mediaan ±5%, instap ±8%, sale ±10 %-pt,
  groep ≥ 8, top-3 vanaf 15, omvangverschil ≥ 10, opruiming ≥ 60%, multipack ≥ 10%,
  persistentie ×1,5 / ×2) zijn identiek aan `report.py` en `signals.py`; ook de scoreformule
  `|Δ| × ln(n+1) × persistentie`.
- Elke view noemt bron/view en week. Eén meetlat per grafiek; de ingezoomde mediaan-as is
  gemarkeerd ("as begint bij €3,00") en in de tekst toegelicht.
- Like-for-like is expliciet en goed opgelost: "−1 pt t.o.v. wk 49 (zelfde 5 bronnen) … met
  alle 7 bronnen was wk 49 98: niet vergelijkbaar".
- Valkuilen afgevangen: multipacks (per-stuk-toets als voorwaarde voor bedreiging en voor
  onbezet veld), mixeffect via `price_events`, verpakkingswissel, kleine groepen ("–" met
  tooltip "te klein voor een index"), eerste week ("–, geen meting").

Kleine punten (houden het op 9,0 in plaats van hoger):

1. Bronnotitie Action in de demodata: "78 artikelen … waar de site er 131 meldt (<60%)". De
   poort in `scraper/__main__.py` werkt met 5% marge en schrijft "(<95%)".
2. "3 daarvan onder onze laagste prijs (€9,74)": €9,74 is een tijdelijk afgeprijsd artikel
   (€12,99 − 25%). Als ankerpunt voor een assortimentsbesluit is de laagste reguliere prijs
   zuiverder.
3. Mediaan €3,99 naast prijsstappen €4,49 → €3,89: de mediaan is een gemiddelde van twee
   middelste prijzen en bestaat niet als prijspunt. Klopt, maar staat nergens uitgelegd.
4. "Opvolging: 0 van 0 akkoord-acties gedaan" als vorige week alleen verworpen is.
5. De regel "uitbouw = bedreiging" kijkt niet naar prijspositie; C&A-sanering bij index 154
   telt als kans. Regelvast en gedocumenteerd, maar grof.

## d. Visueel design — 8,0

Wat goed is: rustig, bijna monochroom palet waarin alleen de bronnen kleur dragen; één
schaal; tabular-nums; oordeel via vorm en label (▲ zwart, ◆ omlijnd) in plaats van
rood/groen; bronkleur overal gelijk en altijd met naam; heatmap in een eigen gedempte schaal
los van de bronkleuren. Donker thema is volwaardig (systeemvoorkeur en schakelaar, onthouden
na herladen). Grafieken hebben directe labels, recessief raster, hover-detail en een
tabelalternatief. Focus is zichtbaar, de pagina is volledig met het toetsenbord te bedienen,
`lang="nl"`, koppen en tabellen semantisch (captions, `scope`, `aria-sort`).

Waarom 8 en geen 9:

1. **Heatmap: het aantal (n) verdwijnt achter de eerste cel** op het referentieformaat. Bij
   1440 px in 4 rijen ("dames / sokken & panty's 33": tekst loopt tot x = 286, cel begint op
   282; bij meisjes en jongens sokken is het getal half weg), bij 1280 px in 5 rijen. De
   kolomkoppen staan zonder tussenruimte tegen elkaar.
2. **Print is bruikbaar op pagina 1, slordig daarna.** 4 pagina's A4, DEMODATA-voet op elke
   pagina. Maar: labels en chips zijn groter dan de lopende tekst (9,5 px tekst naast
   11,5 px chips), "83 terStal = / 100" en "44 in · 55 / uit" breken af, in de heatmap
   overlappen namen en cellen, de legenda-vakjes zijn leeg (kleur wordt niet geprint), de
   trendlabels zijn nauwelijks leesbaar en de definities staan op 6,5 px. De besluitstatus
   (✓ Akkoord) staat niet op de geprinte kaart, alleen in het log op pagina 4. Pagina 1 is
   voor een derde leeg.
3. Niet-gekozen bronchips in de explorer staan op 55% dekking: tekstcontrast ≈ 2,8:1. Dit zijn
   werkende knoppen, geen uitgeschakelde.
4. Mobiel: brontabel met rijen van 77–136 px waarvan alleen bron en status zichtbaar zijn
   (tabel is 881 px breed in een scherm van 390); heatmap toont 2 van 7 bronnen zonder
   scrollen; KPI-tegel "Assortimentsomvang" heeft een gat boven de sparkline.
5. `summary`-elementen (Onderbouwing, Waarom deze drie?) krijgen de standaard-focusring van
   de browser, de rest de eigen 2 px-ring.

## e. Vertrouwen — 9,0

- Per bron: status met icoon en tekst, aantal in deze run, aantal in de cijfers, strategie,
  laatste run in NL-tijd en reden ("HTTP 403 op 9 van 12 categoriepagina's").
- Samengevat in de exec-laag: "6/8 bronnen tellen mee · ✕ Action, HEMA" in de vaste kopbalk.
- Aantoonbaar uitgesloten: de artikel- en eventdata van wk 50 bevatten geen Action of HEMA;
  kerncijfers rekenen met 5 concurrenten en zeggen dat; heatmap toont "×"; explorerchips zijn
  uitgeschakeld met "× telt niet mee"; de mediaangrafiek meldt "niet getoond: Action, HEMA".
- Demo is niet te missen en reist mee: banner, DEMO-badge in de vaste kopbalk, "demodata" in
  de regel boven de kop en in elke bronregel, printvoet op alle 4 pagina's, CSV heet
  `DEMO-artikelen-…` met een kolom `demodata`, het log begint met "# DEMO — niet overnemen".
- Beperkingen benoemd: online ≠ schap, geen omzetdata, index is "kompas, geen rechter".
- Per cijfer herleidbaar: heatmap-tooltip "index 62 = €3,74 ÷ €5,99 × 100, n = 138 vs.
  terStal 115"; KPI-definities onder ⓘ, ook met toetsenbord.
- Effect van uitval zichtbaar: "met alle 7 bronnen was wk 49 98: niet vergelijkbaar".

Waarom geen 9,5: alleen de status van de gekozen week is zichtbaar, niet hoe vaak een bron
de afgelopen weken uitviel; op mobiel staat de reden van uitval buiten beeld; de
drempel in de Action-notitie wijkt af van de repo (zie c.1).

## f. Performance & techniek — 9,0

- Laadtijd ruim binnen de norm (slechtste run 316 ms), geen netwerkverzoeken in demomodus,
  geen build-stap, geen afhankelijkheden.
- Interacties: weekwissel 39–56 ms, groepswissel 26 ms, sorteren 2 ms. CLS 0.
- Geen horizontale paginascroll op 360, 390, 768, 1440; tabellen scrollen binnen hun kader.
- Datalaag gescheiden, veldnamen gelijk aan `weekly_stats`, `v_artikelen_week`,
  `price_events`, `scrape_runs`; live-adapter aanwezig met nette terugval.
- Escaping getest: `<b>` en `<img onerror>` in eigenaar en notitie worden als tekst getoond.
- Robuust: eerste week, weken met 1 of 2 acties ("een actie verzinnen doen we niet"),
  kleine groep, lege filters, ongeldige `?wk=` en `?groep=` vallen terug op de standaard.

Waarom geen 9,5 of 10:

1. Deeplink reproduceert het bewijs niet: "Bekijk artikelen" bij actie 1 toont 31 rijen, de
   URL die daarbij ontstaat (`…&prijs=1`) toont na herladen 57 — bronfilter en "alleen nieuw
   afgeprijsd" zitten niet in de URL.
2. Tikdoelen: op 390 px bijna alles ≥ 40 px (uitzondering "Waarom deze drie?", 109×15). Op
   768 px zijn navigatie (30 px), "Bekijk artikelen" (19 px), ⓘ (16×18), sorteerknoppen
   (21 px) en heatmaprijen (28 px) te klein voor een tablet.
3. Onderhoudbaarheid: één bestand van 136 kB met regels van meer dan 1.000 tekens; de
   kopcommentaar zegt nog "Maandagcockpit v2".
4. "Wis besluiten van deze week" laat onthouden eigenaarsnamen staan; die zijn alleen via
   Aanpassen te overschrijven.

## Harde randvoorwaarden

| # | Uitkomst | Bewijs |
|---|---|---|
| R1 | pass | 3 weekacties (wk 50), 4 kerncijfers, signalen op prioriteit, heatmap terStal = 100, prijzenladder met berekend onbezet veld, 2 trendgrafieken, instroom-etalage, explorer, bronstatus, roadmap |
| R2 | pass | "alle velden" toont 15 kolommen; CSV bevat alle 15 veldnamen van `v_artikelen_week` plus `telt_mee` en `demodata` |
| R3 | pass | alleen bestaande tabellen/views; demo gelabeld in elke view, in print en in exports |
| R4 | pass | kleur via vaste `SLOTS` per bron (gelijk aan `color_slot` in `retailers.yml`); selectie = vet/dikkere lijn, nooit andere kleur; geen dubbele assen |
| R5 | pass | `dashboard/` en `netlify.toml` komen in geen van de versions-commits voor; werkmap schoon |
| R6 | pass | 0 fouten op 1440, 768, 390, 360, licht en donker |

Definition of done: totaal 8,6 < 9,0 → **niet done**.

## Gebreken, gerangschikt op effect op de score

| # | Crit. | Wat er mis is | Wat er moet veranderen voor ≥ 9 |
|---|---|---|---|
| 1 | a | Acties zijn keuzemenu's ("volgen, actieprijs of vasthouden"; "vervroegen of bijkopen"; "kies een tegenactie"). Actie 3 heeft een vraag als titel. | Laat de regelmotor per actie één voorstel doen en noem de alternatieven daarna. Bijvoorbeeld bij een prijsverlaging: stel het eigen prijspunt met de meeste artikelen voor als actieprijs-kandidaat en zeg waarom; bij sale: "Tijdelijke actie op 38 art. van €5,99 t/m [datum]"; bij uitbouw: "Vervroeg instroom" of "Koop bij op €9–€12", afhankelijk van of de nieuwe artikelen onder of binnen ons prijsbereik vallen. Titels zonder vraagteken. |
| 2 | a | Akkoord legt niet vast welke optie gekozen is; het log herhaalt het menu. | Toon de opties als keuze (bv. Volgen / Actieprijs / Vasthouden) op de kaart; Akkoord = akkoord met de gekozen of voorgestelde optie. Schrijf die optie in het log en in de opvolgregel van de week erna. |
| 3 | a, b | Bij actie 1 staat de eigen beweging (onze sale-druk 35,6% → 13,0%, wij stopten zelf net onze actie) alleen als label op de kaart. | Zet het feit in de "Voor ons"-regel: "Wij beëindigden deze week zelf onze actie (41 → 15 art. afgeprijsd)". Verwijder het losse label. |
| 4 | b | Exec-laag 567 woorden; kaarten 102–121 woorden. Niet te lezen in 60 seconden. | Maximaal ± 45 woorden per kaart in de eerste weergave: Wat (1 regel), Voor ons (1 regel), Actie (1 zin, ≤ 20 woorden). Prijspunten als twee korte regels ("KiK: 12× €4,49 → €3,37 · 6× €4,99 → €3,74" / "Wij: 38× €5,99 · 37× €8,99") of onder Onderbouwing. Leg "per stuk" één keer uit of laat het weg als het de conclusie niet verandert. |
| 5 | d | Heatmap: n valt achter de eerste cel bij 1440 en 1280 px; kolomkoppen tegen elkaar. | Eerste kolom breder (≥ 36%) of n in een eigen rechts uitgelijnde kolom; lange groepsnamen afkappen met ellips en volledige naam in `title`; 6 px ruimte tussen kolomkoppen. Controleer op 1280 en 1440. |
| 6 | d | Print: gemengde lettergroottes, afbrekende kerncijfers, overlappende heatmap, lege legenda, definities op 6,5 px, besluitstatus ontbreekt. | In `@media print`: chips, tags, `code`, bronpil en kpi-eenheden meeschalen (em in plaats van px); `white-space:nowrap` op kpi-waarden; `print-color-adjust:exact` op `.legend i`; definities ≥ 8 px (desnoods op een vijfde pagina of weglaten met verwijzing); toon de regel "✓ Akkoord / ✕ Verworpen · eigenaar · deadline" op de kaart. |
| 7 | b, d | Mobiel: knoppen van actie 1 voor 18 px in beeld; bewijs toont eerst een scherm filters en verbergt de prijskolommen; brontabel 881 px breed met lege hoge rijen. | Kaart 1 ± 30 px korter (bv. feitenregel weglaten op mobiel, die herhaalt de kaarten). Na "Bekijk artikelen" op mobiel de filters ingeklapt tonen en de kolommen in de volgorde artikel · vorige → voor · Δ. Brontabel op mobiel als kaartjes: bron, status, aantal, reden onder elkaar. |
| 8 | f | Deeplink na "Bekijk artikelen" geeft 57 in plaats van 31 rijen. | Neem bronfilter, `evt` en prijsbereik op in de URL (bv. `&bron=kik&evt=promo_start`) en lees ze bij het laden terug. |
| 9 | d | Niet-gekozen bronchips 2,8:1. | Geen dekking verlagen; gebruik een omlijnde variant met volle tekstkleur (≥ 4,5:1) en een gevulde variant voor "aan". |
| 10 | f | Tikdoelen < 40 px op 768 px; "Waarom deze drie?" 15 px hoog op mobiel. | Regels voor ≤ 1100 px uitbreiden met `.nav a`, `.link`, `.info`, `summary`, `.expl th button`, `.heat td.l button` (min-height 40 px). |
| 11 | c, e | Action-notitie "(<60%)" tegenover "(<95%)" in de poort; "laagste prijs €9,74" is een actieprijs; "0 van 0 akkoord-acties". | Notitie in het format van `_beoordeel` ("78 van 131 vermeldingen (<95%)"); vergelijk met de laagste reguliere prijs (van-prijs als die er is); toon bij alleen verworpen besluiten "Opvolging: 2 verworpen, geen open acties". |
| 12 | e | Geen historie van bronbetrouwbaarheid. | Kolom "ok in x van 8 weken" in de brontabel, uit `scrape_runs`. |
| 13 | d, f | Standaard-focusring op `summary`; kopcommentaar "v2"; eigenaarsnamen niet te wissen. | `summary` toevoegen aan de focus-selector; commentaar bijwerken; "Wis" ook de onthouden namen laten aanbieden. |

## Top-3 verbeteringen

1. **Maak van elke actie een voorstel en leg de keuze vast** (gebreken 1–3). Eén voorgestelde
   optie per actie, alternatieven als keuze op de kaart, de keuze in log en opvolging, en de
   eigen beweging als feit in "Voor ons". Dit brengt a naar 9 of hoger.
2. **Halveer de tekst op het eerste scherm** (gebrek 4 en het mobiele deel van 7). Kaarten
   van ± 45 woorden, prijspunten als korte regels, knoppen van actie 1 volledig in beeld op
   390 px. Dit brengt b naar 9.
3. **Werk de heatmap en de print af** (gebreken 5, 6, 9). Geen overlappende cijfers op 1280
   en 1440 px, een printversie met één lettergrootte-systeem, gevulde legenda, leesbare
   definities en de besluitstatus op de kaart. Dit brengt d naar 9.

Met a = 9, b = 9, d = 9 en de rest gelijk komt het totaal op 9,0.
