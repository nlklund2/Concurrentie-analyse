# REVIEW v6 — Maandagcockpit

Onafhankelijke review zonder bouwcontext, volgens `versions/SCORING.md`. Beoordeeld: de werkende pagina
`versions/v6/index.html` in Chromium (Playwright), demomodus, peilweek wk 50 (ma 07-12-2026).
Niet gelezen: `SCORES.md`, v1–v5.

## Uitkomst in één oogopslag

| # | Criterium | Gewicht | Score | Bijdrage |
|---|---|---:|---:|---:|
| a | Besluitkracht | 25% | 8,5 | 2,125 |
| b | Informatiehiërarchie & 60-secondentest | 20% | 8,5 | 1,700 |
| c | Analytische juistheid | 20% | 8,5 | 1,700 |
| d | Visueel design | 15% | 8,5 | 1,275 |
| e | Vertrouwen | 10% | 9,0 | 0,900 |
| f | Performance & techniek | 10% | 8,5 | 0,850 |
| | **Gewogen totaal** | | | **8,55 → 8,6** |

- Harde randvoorwaarden R1–R6: **alle pass** (zie onder).
- Geen criterium < 8. Totaal 8,6 < 9,0 → **definition of done niet gehaald**.
- Fouten op desktop/mobiel: **geen** console-, pagina- of netwerkfouten in demomodus; geen horizontale
  scroll op 1440, 1280, 1100, 1024, 768 en 390 px.

## Hoe getest

- Desktop 1440×900 en mobiel 390×844 (touch), licht en donker, plus 1280/1100/1024/768/360 px.
  Eerste scherm en volledige pagina als screenshot bekeken.
- Laadtijd, 5 runs per viewport: `load` 123–154 ms, first contentful paint 136–188 ms, traagste
  volledige navigatie 324 ms. Eén verzoek (het HTML-bestand zelf). CLS 0.
- Cijfers nagerekend met `page.evaluate` tegen `D.artikelen()`, `D.events()` en `D.weekly_stats`.
- Interactie: alle 8 weken, groepskeuze (heatmap en select), filters, sorteren, zoeken, CSV, optie
  kiezen / akkoord / aanpassen / verwerpen / herzien, opvolging in de week erna, deeplinks en herladen,
  toetsenbord, thema, print (`page.pdf` + `pdftoppm`), kapotte localStorage, onzin in URL-parameters,
  `?data=live` zonder config.
- Scripts en beelden: `/tmp/claude-0/s/452419935064/scratchpad/review-v6/`.

## 60-secondentest (alleen eerste scherm, vóór code en drill-down)

1. **Wat veranderde er?** KiK zet sale in op dames/ondergoed (11,6% → 34,1% afgeprijsd, +22,5 %-pt);
   KiK verlaagt de mediaanprijs in heren/ondergoed (€3,99 → €3,49, −13%); Primark bouwt
   meisjes/nachtmode uit (54 → 64 artikelen, derde week).
2. **Wat betekent dat?** 3 bedreigingen op 47% van ons assortiment, 2 kansen (geparkeerd), bij 6
   bewegingen niets doen. Per kaart de eigen positie: prijsindex 75 → 62, 115 eigen artikelen (31%).
3. **Welke 3 acties?** (1) Tijdelijke tegenactie op prijspunt €5,99 (38 art.) t/m zo 13-12 — Inkoper
   dames — hoog, 115 art. · 31% — vr 11-12. (2) Actieprijs op prijspunt €5,99 (16 art.) — Inkoper heren —
   hoog, 42 art. · 11% — vr 11-12. (3) Instroom meisjes/nachtmode vervroegen — Inkoper kids & baby —
   middel, 19 art. · 5% — ma 14-12.

Gehaald binnen 60 seconden, zonder scrollen (kerncijfers eindigen op 867 van 900 px). Twee dingen kostten
tijd: de kop is een telling en geen conclusie, en ik kon uit het voorstel niet opmaken hoe diep de
tegenactie moet zijn.

## Scores per criterium

### a. Besluitkracht — 8,5

Wat klopt (getest):
- Keten signaal → voor ons → actie staat op elke kaart en in elke rij van de signalentabel (11 rijen);
  "niets doen" heeft steeds een reden (mixeffect, verpakkingseffect, bodem niet verschoven, op of boven
  ons niveau).
- Oordeel volgt uit vaste regels die in "Definities" staan (bedreiging: index < 95 na prijsverlaging of
  sale; uitbouw in een groep waar wij ≥ 8 artikelen voeren).
- Precies 3 acties in wk 50, elk met eigenaar, impact, datum en bewijs op één klik. De klik levert exact
  wat de kaart beweert: 31 nieuw afgeprijsde KiK-artikelen, 29 verlaagde KiK-artikelen, 10 nieuwe
  Primark-artikelen.
- Eigen positie zit in de so-what: eigen aantal, aandeel assortiment, eigen prijspunten ("€5,99 (38) ·
  €8,99 (37)"), eigen sale-druk.
- Onderscheidend: prioriteit is uitlegbaar ("prioriteit 282 = signaalsterkte 111 × blootstelling 2,5",
  "Waarom deze drie?"); impact is blootstelling met de expliciete zin "geen omzetdata gekoppeld, dus geen
  €-prognose"; besluit is vast te leggen en terug te lezen. Getest: in wk 49 optie "Bijkopen €9,00"
  gekozen en akkoord → in wk 50 "Opvolging: 0 van 1 akkoord-actie gedaan … keuze: Bijkopen €9,00 … markeer
  gedaan" en op de kaart "Eerder: wk 49: akkoord, nog niet als gedaan gemeld". Verworpen vrij veld komt
  4 weken niet terug. Persistentie zichtbaar als nieuw / houdt aan / trend.

Waarom geen 9:
1. **De omvang van de prijsactie ontbreekt.** "Tijdelijke tegenactie op ons drukste prijspunt €5,99 (38
   art.)" zegt niet naar welke prijs of met welk percentage. De KiK-stappen (12× €4,49 → €3,37) staan
   alleen onder "Onderbouwing". Een inkoper kan dit maandag niet uitzetten zonder zelf te rekenen.
2. **De titel is dubbelzinnig.** "Actieprijs op €5,99 in heren / ondergoed" leest als "actieprijs van
   €5,99", terwijl het prijspunt bedoeld is dat verlaagd moet worden.
3. **De eigen beweging wordt genoemd maar niet gewogen.** Actie 1 stelt een tegenactie voor in dezelfde
   groep waar onze eigen actie net afliep (35,6% → 13,0%). De regel houdt daar geen rekening mee; de
   kaart zegt alleen "Let op".
4. **Deadline en looptijd wringen.** Deadline "vr 11-12" voor een actie "t/m zo 13-12": in het slechtste
   geval loopt de actie twee dagen.
5. **De eerdere keuze stuurt het nieuwe voorstel niet.** Na akkoord op "Bijkopen" in wk 49 stelt wk 50
   opnieuw "Vervroegen" voor; de regel "Eerder" noemt de gekozen optie niet.
6. Kleiner: in "Aanpassen" is een deadline in het verleden toegestaan (do 03-12 bij peildatum 07-12,
   zonder melding); in wk 48 telt "één week afwachten" als actie met eigenaar en deadline; "Vervroeg onze
   geplande instroom" noemt geen aantal of week.

### b. Informatiehiërarchie & 60-secondentest — 8,5

Wat klopt:
- Exec-laag beantwoordt de drie vragen; alles daaronder is optioneel. Desktop: conclusie, 3 acties en 4
  kerncijfers boven de vouw. Mobiel: conclusie plus actie 1 met voorstel, opties en knoppen in het eerste
  scherm (knoppen tot ± 745 van 844 px).
- Koppen zijn beweringen met een cijfer ("In 46 van 62 groep-broncombinaties zit de concurrent meer dan
  5 punten onder ons" — nagerekend: 46 van 62).
- Eén klik naar de artikelen; de explorer krijgt focus en de filters staan in de URL.
- Groepskeuze werkt door in de kop, ladder, trends en explorer; progressive disclosure via
  "Onderbouwing", "Toon als tabel" en inklapbare blokken op mobiel.

Waarom geen 9:
1. **De kop telt, maar concludeert niet.** "3 bedreigingen op 47% van ons assortiment, 2 kansen — 3
   acties deze week". De eigenlijke boodschap — KiK zet in één week prijsdruk op ondergoed bij dames én
   heren, samen 157 eigen artikelen (42%) — moet de lezer zelf uit twee kaarten samenstellen.
2. **Het eerste scherm is dicht.** De exec-laag telt ± 540 woorden, grotendeels in 11,5–13 px, met
   herhaling: de feitenregel onder de kop herhaalt de "Wat"-regel van elke kaart, en de kaarttitel
   herhaalt het voorstel.
3. **Twee regels vragen uitleg.** "Let op: onze mediaan per stuk €2,30 → €2,79" (kaart 2) en "met alle 7
   bronnen was wk 49 98: niet vergelijkbaar" (tegel prijsindex).
4. **Twee noemers naast elkaar.** "6/8 bronnen tellen mee" in de kopbalk tegenover "5 van 7
   concurrenten" onder de kerncijfers.
5. Mobiel: de heatmap toont 2 van de 7 bronkolommen zonder scrollhint (557 px inhoud in 324 px); de
   geparkeerd-regel breekt rommelig; de kaartvolgorde is daar nu-wat → wat → voor-ons (verdedigbaar, maar
   niet de leesrichting van desktop).

### c. Analytische juistheid — 8,5

Nagerekend en kloppend (wk 50, uit de artikelregels zelf):

| Getoond | Waar | Nagerekend |
|---|---|---|
| 47% van ons assortiment | kop | (115 + 42 + 19) / 372 = 47,3% |
| KiK dames/ondergoed 11,6% → 34,1%, +22,5 %-pt | kaart 1, signaal | 16/138 → 47/138 |
| Prijsindex 75 → 62 | kaart 1, heatmap (62) | €4,49 / €5,99 = 75; €3,74 / €5,99 = 62 |
| 31 artikelen nieuw afgeprijsd | kaart 1, explorer, trendkop | 31 `promo_start`-events |
| €3,99 → €3,49 (−13%), 29 verlaagd | kaart 2 | −12,5%; 29 `price_down`-events |
| Prijsindex veld 83, −1 pt | tegel | gewogen 83,3; wk 49 zelfde 5 bronnen 84 |
| 2.784 artikelen, −0,4% | tegel | 2.784 tegen 2.795 |
| Sale-druk 6,6%, +1,1 %-pt | tegel | 6,65% tegen 5,55% |
| 44 in · 55 uit | tegel, etalagekop (44) | 44 `new`, 55 `gone` bij de 5 bronnen |
| 46 van 62 combinaties | heatmapkop | 46 van 62 |
| Gat €6,99–€10,00, 40 eigen artikelen, 76% multipack | ladder | 37× €8,99 + 3× €9,74; 76,5% |

- Eenheden zijn overal juist: index in punten, sale-verschil in %-pt, relatieve verandering in %.
- Drempels op de pagina zijn gelijk aan de repo: omvang ±15% en ≥ 5 artikelen, mediaan ±5%, instap ±8%,
  sale ±10 %-pt, groep ≥ 8 (`scraper/report.py`); betrouwbaar vanaf 15, omvangverschil ≥ 10, opruiming
  ≥ 60%, persistentie ×1 / ×1,5 / ×2 (`scraper/signals.py`).
- Elke view noemt bron en week. Eén meetlat per grafiek; de ingezoomde prijs-as is gemarkeerd ("as
  begint bij €3,00"). Week-op-week is like-for-like (dezelfde 5 bronnen), met de breuk benoemd.
- Valkuilen afgevangen: mixeffect via `price_events`, per-stuk-controle bij ≥ 10% multipacks,
  verpakkingswissel, "–" bij n < 8, onbezet veld als berekening met zichtbare regel.

Waarom geen 9:
1. **Eigen cijfers krijgen de mixeffect-toets niet.** Kaart 2 meldt "onze mediaan per stuk €2,30 →
   €2,79" (+21%) als eigen beweging. terStal heren/ondergoed heeft deze week nul prijswijzigingen (42 → 42
   artikelen, één artikel gewisseld). Bij een concurrent zou de cockpit dit "mixeffect" noemen. Gevolg:
   "per stuk 65 → 47" komt grotendeels door onze eigen mixruis; KiK alleen brengt de index op 57.
2. **Bewijs achter het onbezette veld sluit niet.** "vrij veld €14,99–€19,99 in dames / nachtmode"
   beweert 17 eigen artikelen; de klik toont 40 artikelen, omdat het prijsfilter de randen meeneemt
   (4 terStal en 9 C&A op €14,99, 10 C&A op €19,99). De andere bewijslinks zijn wél exact.
3. Klein: de trendnotitie noemt per groep wisselend welke bronnen ontbreken ("Action, HEMA" tegenover
   alleen "HEMA"); het trendlijntje in de tegel in-/uitstroom toont alleen instroom.

### d. Visueel design — 8,5

Wat klopt:
- Rustige, zakelijke opmaak op desktop; tabular-nums; statussen in zwart-wit met icoon en label
  (▲ Bedreiging, ◆ Kans, ✓ ok, ✕ fout), dus geen botsing met bronkleuren.
- Bronkleur is in elke view dezelfde (per bron één kleurwaarde gemeten over de hele pagina) en gelijk
  aan de slots van het live dashboard; niet-gekozen bronchips worden hol, niet anders gekleurd.
- Contrast: automatische meting over alle zichtbare tekst, licht en donker, 1440 en 390 px — alleen
  uitgeschakelde knoppen zitten onder 4,5:1. Focusring 2 px op elk bedieningselement; `lang="nl"`, één
  h1, tabellen met caption en scope, skip-link.
- Donker thema volgt het systeem en heeft een schakelaar; beide verzorgd.
- Grafieken: directe labels, terughoudend raster, hover met formule ("index 67 = €3,99 ÷ €5,99 × 100,
  n = 150 vs. terStal 115"), tabelalternatief.
- Print: 5 A4-pagina's (besluit · signalen · verdieping · vertrouwen + log · definities), besluitstatus
  en gekozen optie staan op de kaart, verworpen kaart doorgestreept.

Waarom geen 9:
1. **Geen strakke typografische schaal.** 12 lettergroottes in gebruik (10,5 / 11 / 11,5 / 12 / 12,5 /
   13 / 14 / 15 / 16 / 17 / 20 / 26 px); het eerste scherm alleen al gebruikt er 10.
2. **Mobiel is minder af dan desktop.** Kerncijfertegels hebben een gat tussen waarde en trendlijn; de
   eyebrow is afgekapt ("… · DE…"); de geparkeerd-regel breekt rommelig; in de bewijstabel is de bron
   visueel alleen een gekleurde stip (naam alleen voor schermlezers).
3. **Print heeft slordigheden.** Op pagina 1 staan de geparkeerde signalen in een veel grotere letter
   dan de rest van de regel; kolomkoppen "Zeeman" en "Wibra" raken elkaar; de focusrand van de gekozen
   groep snijdt door de tekst; pagina 2, 4 en 5 zijn voor 40–45% leeg.
4. Cosmetisch: veel kaartranden waar gewicht en witruimte zouden volstaan; de rode KiK-stip direct naast
   "▲ Bedreiging" oogt als statuskleur.

### e. Vertrouwen — 9,0

Bewijs:
- Per bron: status, "ok in weken" (strip 7/8), deze run, in cijfers, strategie, laatste run in NL-tijd
  ("ma 07-12, 02:07 NL-tijd"), reden ("tellercontrole: 78 van 131 vermeldingen volgens de bron zelf
  (<95%); week niet verwerkt"). Samengevat in de kopbalk: "6/8 bronnen tellen mee · ✕ Action, HEMA".
- Rode en oranje bron tellen aantoonbaar niet mee: 0 "in cijfers", × in de heatmap, geen regels in
  `weekly_stats`, artikelen of events voor die week, en het staat onder de kerncijfers ("niet meegeteld:
  Action, HEMA (kwaliteitspoort)").
- Wat uitval doet met de cijfers staat erbij: "met alle 7 bronnen was wk 49 98: niet vergelijkbaar".
- Demo is niet te missen en reist mee: banner, DEMO-label, eyebrow, elke bronregel, voettekst op alle 5
  printpagina's ("DEMODATA — gesimuleerd, niet gebruiken voor besluiten"), CSV (bestandsnaam `DEMO-…` en
  kolom `demodata`), besluitenlog ("# DEMO — niet overnemen in reports/besluiten.md").
- Geen verzonnen bronnen; beperkingen benoemd (online ≠ schap, geen omzet- of margedata, eigenaar is
  "rol, nog geen naam").
- Per cijfer herleidbaar via ⓘ en hover (n, formule, bron, week).

Waarom geen 9,5 of 10: op mobiel staat in de kopbalk alleen "6/8" zonder woorden; op de actiekaart zelf
staat n pas onder "Onderbouwing"; niet per actie is zichtbaar of de uitgevallen bronnen in die groep
ertoe doen.

### f. Performance & techniek — 8,5

Wat klopt:
- Laadtijd ruim onder 3 s (zie boven); geen console-uitvoer; één bestand, geen build, geen externe
  afhankelijkheden in demomodus.
- Responsive op 390, 768 en 1440 px zonder horizontale paginascroll; tabellen scrollen binnen hun kader.
- Interacties 27–29 ms (weekwissel, groepswissel); CLS 0; toestand in de URL (week, groep, prijsbasis,
  oordeel, type, bron, event, prijsband) en reproduceerbaar na herladen (31 = 31, 29 = 29, 10 = 10).
- Datalaag gescheiden van weergave met de veldnamen van de bestaande tabellen (`weekly_stats` 18 velden,
  `v_artikelen_week` 15 velden, `price_events`, `scrape_runs`); live-adapter aanwezig.
- Escaping werkt: `<b>` en `<img onerror>` in eigenaar, notitie en URL-parameter worden als tekst getoond.
- Robuust: kapotte localStorage, onbekende week en onzinparameters geven geen fout; `?data=live` zonder
  config valt terug op demo met een duidelijke banner.

Waarom geen 9:
1. **Onderhoudbaarheid.** 150 kB in één bestand met zeer lange regels; CSS met gestapelde versie-patches,
   drie `@media print`-blokken en tientallen `!important`; inline stijlen op koppen.
2. **Tikdoelen niet overal ≥ 40 px op mobiel.** Heatmapcellen (focusbaar, 49×32 px), selectievakjes
   20×20 px, sorteerknoppen 36 px breed.
3. Op 360 px breed scrolt de pagina horizontaal (370 px) en wordt de eigenaar afgekapt ("Inkoper kids &
   ba…"). Valt buiten de eis van 390 px, maar het is wel een gangbare telefoonbreedte.
4. Sortering, zoekterm en pagina zitten niet in de URL; de live-adapter laadt supabase-js zonder vaste
   versie of integriteitscontrole en geeft bij de terugval één console-error; de deadline-invoer wordt
   niet gevalideerd.

## Harde randvoorwaarden

| # | Uitkomst | Bewijs |
|---|---|---|
| R1 | pass | 3 weekacties, 4 kerncijfers, signalen op prioriteit, heatmap (terStal = 100), ladder met berekend onbezet veld, 2 trendgrafieken, instroom-etalage, explorer, brontabel, roadmap — alle aanwezig |
| R2 | pass | "alle velden" toont 15 kolommen; CSV bevat alle 15 velden plus `telt_mee` en `demodata` |
| R3 | pass | alleen bestaande tabellen en views; demo gelabeld in elke view, in print en in exports |
| R4 | pass | één kleur per bron in alle views, ongewijzigd bij selectie; elke grafiek één as |
| R5 | pass | `git status` schoon; laatste commits op `dashboard/` en `netlify.toml` dateren van vóór de cockpit |
| R6 | pass | 0 fouten op 1440×900 en 390×844, licht en donker |

## Gebreken, gerangschikt op impact op de score

| # | Criterium | Wat is er mis | Wat moet er veranderen voor ≥ 9 |
|---|---|---|---|
| 1 | a | Prijsactie zonder diepte: geen doelprijs of percentage op de kaart | Reken uit de bestaande data een concreet niveau uit en zet het in het voorstel, bv. "€5,99 → €4,99 (38 art.) brengt de index terug van 62 naar 75" of "volg het modale KiK-prijspunt €3,37". Benoem dat marge niet gekoppeld is |
| 2 | b | Kop is een telling; het patroon "KiK drukt ondergoed bij dames en heren" wordt niet gelegd | Laat de kop de hoofdzaak noemen wanneer meerdere top-acties dezelfde bron of categorie delen ("KiK zet prijsdruk op ondergoed: 157 eigen artikelen (42%) — 3 acties"). Schrap de feitenregel of laat hem alleen de niet-in-de-kop-genoemde actie dragen |
| 3 | c, b | Eigen mediaan per stuk €2,30 → €2,79 staat als "eigen beweging" op kaart 2, terwijl het een mixeffect is (0 prijswijzigingen) | Pas dezelfde `price_events`-toets toe op terStal. Bij mix: toon "onze mix verschoof (1 artikel gewisseld), geen prijswijziging" en splits de index-verandering in het deel van de concurrent (65 → 57) en ons deel (57 → 47) |
| 4 | a | Tegenactie voorgesteld direct na afloop van onze eigen actie in dezelfde groep; regel weegt dat niet | Neem de eigen beweging op in de voorstelregel en in de "waarom"-zin ("onze actie liep af; KiK start: verlengen of herstarten op €5,99?"), of maak "eigen actie verlengen" een expliciete optie |
| 5 | a | Deadline vr 11-12 bij een actie t/m zo 13-12; eerdere keuze stuurt het nieuwe voorstel niet; deadline in het verleden mogelijk | Deadline voor prijsacties op di/wo of looptijd t/m de zondag erna; toon in "Eerder" de gekozen optie en zet die als voorstel voorop; weiger of markeer een deadline vóór de peildatum |
| 6 | b | Eerste scherm ± 540 woorden met herhaling; twee cryptische regels; twee noemers (6/8 en 5 van 7) | Kort in tot ± 350 woorden: titel = voorstel, "Wat" één regel, waarom-zin naar Onderbouwing. Herschrijf de breukregel ("vorige week met Action en HEMA erbij: 98"). Kies één noemer ("5 van 7 concurrenten tellen mee") |
| 7 | c | Bewijs onbezet veld toont 40 artikelen, de kaart zegt 17 | Filter strikt tussen de grenzen en alleen terStal voor de telling, en toon de randpunten van de concurrent apart ("grenzen: C&A 9× €14,99, 10× €19,99") |
| 8 | d | 12 lettergroottes; mobiele tegels, eyebrow en geparkeerd-regel onaf; bron alleen als stip in mobiele bewijstabel | Breng terug naar 6–7 stappen (bv. 11 / 12 / 13 / 15 / 17 / 20 / 26). Mobiel: trendlijn direct onder de waarde, eyebrow op twee regels, geparkeerd als lijst, bronnaam zichtbaar in de tabelkop of als afkorting naast de stip |
| 9 | d | Print: geparkeerd-links in afwijkende grootte, botsende kolomkoppen, focusrand door tekst, halflege pagina's | Zet `.park .link` op de regelgrootte, geef heatmapkoppen ruimte of een kleinere letter, verberg outline in print, voeg signalen en verdieping samen of vergroot de tekst zodat de pagina's gevuld zijn |
| 10 | f | Eén bestand met gestapelde CSS-patches en `!important`; tikdoelen < 40 px; overflow op 360 px | Consolideer de CSS per component en per mediaquery, zonder versie-aanhangsels; heatmapcellen en vakjes naar 40 px op mobiel; test op 360 px (eigenaar laten afbreken in plaats van afkappen) |
| 11 | b, d | Mobiele heatmap toont 2 van 7 bronnen zonder hint | Smallere cellen of een schaduwrand met "veeg →"; of op mobiel de gekozen groep als rij met alle bronnen onder elkaar |
| 12 | e | Mobiel "6/8" zonder woorden; n pas onder Onderbouwing | "6/8 bronnen" uitschrijven; n = … als kleine regel in de meta-rij van de kaart |
| 13 | f | Sortering en zoekterm niet in de URL; supabase-js zonder vaste versie | Voeg `sort`, `q` en `p` toe aan `urlState()`; pin de versie met `integrity` |

## Top-3 verbeteringen

1. **Maak het voorstel uitvoerbaar tot op de prijs.** Zet per prijsactie een doelprijs of percentage op de
   kaart, met het effect op de index, en maak de titel ondubbelzinnig ("Verlaag prijspunt €5,99 tijdelijk
   naar €4,99"). Weeg de eigen beweging mee in de regel en trek deadline en looptijd recht. Dit tilt a
   naar 9+.
2. **Laat de kop concluderen en dun het eerste scherm uit.** Eén zin die het patroon noemt (KiK, ondergoed,
   42% van ons assortiment), geen herhaling tussen kop, feitenregel, titel en voorstel, één noemer voor de
   bronnen. Dit tilt b naar 9.
3. **Behandel eigen cijfers even streng als die van de concurrent en sluit het laatste bewijs.**
   Mixeffect-toets op terStal, de index-verandering gesplitst in "door hen" en "door ons", en het
   onbezet-veld-bewijs dat precies de 17 geclaimde artikelen toont. Dit tilt c naar 9.

Daarna: typografische schaal en mobiele afwerking (d), CSS opruimen en tikdoelen (f).
