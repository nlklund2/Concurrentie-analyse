# Review v8 — Maandagcockpit

Onafhankelijke review volgens `versions/SCORING.md`. Beoordeeld: `versions/v8/index.html` + `CHANGELOG.md`.
Niet gelezen: `SCORES.md`, v1–v7, git-historie.

**Methode.** Pagina geopend in Chromium (Playwright) op 1440×900 licht en donker, 768×1024, 390×844 en 360×740.
Alle 8 weken doorlopen, opties/akkoord/aanpassen/verwerpen/opvolging/besluitenlog getest, "Bekijk artikelen" voor alle
3 acties en 2 geparkeerde signalen incl. herladen van de URL, filters, per-stuk-schakelaar, toetsenbord, print (PDF),
contrastscan over alle zichtbare tekst, laadtijd 8 runs per viewport. Cijfers nagerekend op de ruwe artikelrijen
(`v_artikelen_week`-demodata) en `price_events`, los van de rekenfuncties van de pagina.

## 60-secondentest (vóór drill-down en broncode)

| Vraag | Antwoord na ± 40 s, zonder scrollen op 1440×900 |
|---|---|
| Wat veranderde er? | KiK zet sale in op dames / ondergoed (+22,5 %-pt), KiK verlaagt prijs heren / ondergoed (−13%), Primark bouwt meisjes / nachtmode uit (54 → 64). 6 bewegingen zonder gevolg. |
| Wat betekent het? | 3 bedreigingen op 47% van ons assortiment; KiK-index 75 → 62 en 67 → 58. |
| Welke 3 acties? | (1) tegenactie €5,99 → €5,49 dames / ondergoed, Inkoper dames, wo 09-12; (2) actieprijs €5,99 → €5,49 heren / ondergoed, Inkoper heren, wo 09-12; (3) instroom meisjes / nachtmode vervroegen, Inkoper kids & baby, ma 14-12. |

Geslaagd. Wat ik in die 60 seconden níet begreep: de regel "Gat −3% per stuk: kleiner dan één prijsstap, dus de kleinste"
op kaart 1, en waarom een gat van 3% een verlaging van 8% oplevert.

## Scores

| # | Criterium | Gewicht | Score |
|---|---|---:|---:|
| a | Besluitkracht | 25% | 8,5 |
| b | Informatiehiërarchie & 60-secondentest | 20% | 8,5 |
| c | Analytische juistheid | 20% | 8,5 |
| d | Visueel design | 15% | 8,5 |
| e | Vertrouwen | 10% | 9,0 |
| f | Performance & techniek | 10% | 9,0 |

**Gewogen totaal: 8,6** (2,125 + 1,70 + 1,70 + 1,275 + 0,90 + 0,90 = 8,60)

### a. Besluitkracht — 8,5

Gehaald:
- Keten wat → voor ons → voorstel op elke kaart en in elke signaalrij; "niets doen" steeds met reden
  (mixeffect 0 van 63, "Wibra blijft de bodem op 50", verpakkingseffect 76% multipacks).
- Oordeel via vaste regel, terug te lezen onder Definities (Bedreiging / Kans / Niets doen).
- Precies 3 acties in wk 50 met eigenaar, impact (115 art. · 31%), deadline als datum, bewijs op één klik.
  In wk 43–49 één of twee acties met de tekst "Een actie verzinnen om de drie vol te maken doen we niet" — juist.
- Eigen positie zit in de so-what: eigen aantal, eigen prijspunten (€5,99 × 38), eigen sale-druk 35,6% → 13,0%.
- Prioriteit uitlegbaar ("Waarom deze drie?", prioriteit 282 = 111 × 2,5), geparkeerde signalen benoemd.
- Impact eerlijk: blootstelling, expliciet "geen omzetdata, dus geen €-prognose".
- Besluit vastleggen werkt en blijft na herladen staan; opvolging in de week erna met "markeer gedaan";
  kaart 3 toont in wk 50 "Eerder: wk 49 akkoord … wat leverde het op". Persistentie nieuw / houdt aan / trend zichtbaar.

Waarom geen 9:
- **Actie 1 stelt −8% voor tegen een gemeten gat van −3%.** De hoogst geprioriteerde actie van de week is daarmee de
  zwakst onderbouwde. De kaart zegt het eerlijk, maar een inkoper zet dit zo niet uit (zie c).
- Kaart 1 en 2 komen op exact hetzelfde voorstel uit (€5,99 → €5,49, −8%) bij een gat van −3% en −13%.
  Op een raster van 50 cent bepaalt het gat de uitkomst nauwelijks; dat ondermijnt het gevoel van een berekend voorstel.
- De kop volgt de keuze niet: kies "Afwachten" op kaart 1 en de kop blijft "Tegenactie €5,99 → €5,49 …",
  ook na Akkoord ("✓ Akkoord: Afwachten" onder een kop die het tegendeel zegt).
- Actie 3 mist omvang: "Vervroeg onze geplande instroom" zegt niet hoeveel artikelen of welke prijspunten
  (het alternatief "Bijkopen €12,00" is concreter dan het voorstel).
- Eigenaar is een rol ("rol, nog geen naam"). Eerlijk gelabeld, maar maandag moet er een naam staan.

### b. Informatiehiërarchie & 60-secondentest — 8,5

Gehaald:
- Exec-laag beantwoordt de drie vragen; conclusie + 3 acties + 4 kerncijfers binnen 900 px op 1440×900.
- Mobiel 390×844: conclusie + actie 1 inclusief Akkoord/Aanpassen/Verwerp in het eerste scherm.
- Van elke actie in 1 klik bij de artikelen; aantallen kloppen met de kaart en blijven kloppen na herladen
  (31 / 29 / 10 rijen; geparkeerd 17 en 41).
- Groepskeuze werkt door in heatmap, ladder, trends, etalage en explorer. Sectiekoppen zijn beweringen met cijfer
  ("6 van 8 bronnen tellen mee; Action en HEMA zijn uit alle cijfers gehouden").

Waarom geen 9:
- De hoofdkop telt, hij concludeert niet: "3 bedreigingen op 47% van ons assortiment, 2 kansen — 3 acties deze week".
  De eigenlijke boodschap (KiK zet ondergoed onder druk op dames én heren) staat een regel lager in kleine letters.
- Het eerste scherm is vol: drie kaarten met elk vier tekstblokken, zes knoppen en drie metavelden. De kerncijfers
  eindigen precies op de vouw (onderrand ± 900 px), zonder marge; één regel extra tekst duwt ze eruit.
- De regel onder het voorstel op kaart 1 vraagt uitleg (zie 60-secondentest). Een exec-laag die uitleg nodig heeft, is
  een aftrekpunt in het kader.
- Bewijs bij de sanering van C&A baby / nachtmode (42 → 31) toont 41 artikelen (C&A 31 + terStal 10); de 11
  verdwenen artikelen zijn niet te zien.

### c. Analytische juistheid — 8,5

Nagerekend op de ruwe rijen (alles klopt met de pagina, tenzij vermeld):

| Getal op de pagina | Eigen berekening | Oordeel |
|---|---|---|
| Prijsindex veld 83 (−1 pt) | gewogen 83,3; wk 49 zelfde 5 bronnen 84 | klopt |
| Omvang veld 2.784 (−0,4%) | 2.784 vs. 2.795 = −0,39% | klopt |
| Sale-druk veld 6,6% (+1,1 %-pt) | 6,65% vs. 5,55% | klopt |
| In / uit 44 · 55 | 44 `new`, 55 `gone` in price_events | klopt |
| "47% van ons assortiment" | (115 + 42 + 19) ÷ 372 = 47,3% | klopt |
| KiK dames / ondergoed index 75 → 62 | €4,49 ÷ €5,99 = 75; €3,74 ÷ €5,99 = 62 | klopt |
| idem per stuk 58 → 56 | €1,75 ÷ €3,00; €1,69 ÷ €3,00 | klopt |
| KiK sale 11,6% → 34,1%, 31 nieuw afgeprijsd | 16/138 → 47/138; 31 × promo_start | klopt |
| KiK heren mediaan €3,99 → €3,49 (−13%) | −12,5%; 29 × price_down (22× €4,49 → €3,89, 7× €4,99 → €4,29) | klopt |
| Per stuk 65 → 47, waarvan 65 → 57 door KiK | €1,50 ÷ €2,30 = 65; €1,30 ÷ €2,30 = 57; €1,30 ÷ €2,795 = 47 | klopt |
| Primark 54 → 64 (+19%), 10 nieuw | +18,5%; 10 × new | klopt |
| Heatmap per stuk KiK dames / ondergoed 56 | 56 | klopt |

Sterk: eenheden zuiver (%-pt bij sale, pt bij index, % bij relatieve verandering), drempels gelijk aan
`report.py` / `signals.py` (gecontroleerd), like-for-like expliciet ("zelfde 5 bronnen", "met alle 7 bronnen was wk 49
98: niet vergelijkbaar"), afgekapte as gemarkeerd, mixeffect getoetst met price_events, eigen mixeffect uit de
per-stuk-index gesplitst, onbezet veld als berekening met per-stuk-toets, n bij elke cel.

**De doelprijsregel (scope van v8).** De sommen op de kaart kloppen met mijn eigen berekening:

| Actie | Gat per artikel | Gat per stuk | Regel kiest | Som | Voorstel |
|---|---|---|---|---|---|
| 1 KiK dames | €4,49 → €3,74 = −16,7% | €1,75 → €1,69 = −3,4% | −3% per stuk | €5,99 × 0,966 = €5,79 → afronden omhoog = €5,99 → geen verlaging → kleinste stap | €5,49 (−8%) |
| 2 KiK heren | €3,99 → €3,49 = −12,5% | €1,50 → €1,30 = −13,3% | −12,5% per artikel | €5,99 × 0,875 = €5,24 → €5,49 | €5,49 (−8%) |

De rekenfout uit de changelog (gat en afronding door elkaar) is weg; gat en afronding staan nu apart. Inhoudelijk
blijven er vier punten waarop een inkoper de regel onderuit haalt:

1. **Stap 3 breekt het eigen principe.** De regel belooft "nooit dieper dan het gat", maar stelt bij actie 1 −8% voor
   tegen een gat van −3%: 2,4 keer zo diep, op 38 artikelen, als nummer 1 van de week. Als het gat kleiner is dan één
   prijsstap, is de verdedigbare uitkomst "geen prijsactie op deze basis" (afwachten of een ander mechaniek), niet de
   kleinste stap.
2. **Trigger en diepte gebruiken een verschillende basis.** De tegenactie wordt voorgesteld omdat de index per artikel
   onder 70 zakt (62). De diepte wordt per stuk bepaald (−3%). Per stuk stond KiK vorige week al op 58; daar is deze
   week vrijwel niets veranderd (58 → 56). De drempel 70 meet dus een structureel niveau, geen beweging van deze week.
3. **De mediaan is een springerige maat voor een sale.** Dezelfde gebeurtenis (31 van 138 artikelen −25%) geeft −17%
   per artikel en −3% per stuk, puur door discrete prijspunten. Het gewogen effect is ± −5,6%. Een maat die een factor
   vijf verschilt naar gelang de basis is geen stevige grond voor een actieprijs; de daling op de geraakte artikelen
   zelf (uit price_events, die er al zijn) is robuuster.
4. **Het percentage landt op "ons drukste prijspunt"**, niet op de artikelen die tegenover de verlaagde KiK-artikelen
   staan (verpakkingsgrootte, type). Benoemd in de roadmap (KVI-lijst), maar het voorstel leest stelliger dan het is.

Kleiner:
- De som op kaart 2 toont "€5,99 × (1 − 13%) = €5,24". Met 13% is dat €5,21; de pagina rekent met 12,5% en toont 13%.
  Wie narekent, komt niet uit.
- Definities: "Ons prijspunt × (1 − gat)" terwijl het gat overal negatief wordt getoond ("Gat −13%"); de changelog
  schrijft "× (1 + gat)". Eén schrijfwijze kiezen.
- Geen margedata: correct vermeld ("marge-effect is niet gekoppeld en toets je zelf").

Geen inconsistent getal tussen twee views gevonden. De regel is transparant en klopt rekenkundig, maar is als
besluitregel nog niet verdedigbaar in het sale-geval. Daarom 8,5 en geen 9.

### d. Visueel design — 8,5

Gehaald:
- Rustige typografie, tabular-nums, één schaal; vaste bronkleur met naam in elke view; selectie in inkt, nooit in een
  bronkleur. Statussen met icoon + tekst (▲ Bedreiging, ◆ Kans, ✕ fout — telt niet mee).
- Contrastscan over alle zichtbare tekst: 0 overtredingen van 4,5:1 in licht en donker.
- Zichtbare focus op alle 28 geteste tabstops, skiplink, focus blijft na her-render op dezelfde knop, `lang="nl"`,
  tabellen met caption en scope.
- Grafieken: directe labels ("KiK €4,49 → €3,74"), recessief raster, "Toon als tabel", hover met formule en n.
- Donker thema verzorgd (heatmap en ladder blijven leesbaar). Print: 5 pagina's A4, exec-laag op pagina 1.

Waarom geen 9:
- Eerste scherm is dicht (zie b); de kaarten leunen op kaders en veel 12–13 px-tekst in plaats van op hiërarchie.
- Print heeft slordigheden: deadline breekt als "wo 09- / 12", de geparkeerd-regel valt uit elkaar met een te grote
  linktekst, halve pagina wit onder de kerncijfers.
- De ladder toont de band "gat per artikel" ook als de conclusie "geen vrij veld" is; gelabeld, maar het
  oog leest eerst een gat.

### e. Vertrouwen — 9,0

- Demo is niet te missen: zwarte balk, DEMO-pil in de (sticky) kop, "demodata" in de eyebrow en in elke bronregel,
  `DEMO-` in CSV- en JSON-bestandsnaam, "# DEMO — niet overnemen" in het besluitenlog, voettekst op elke printpagina.
- Kwaliteitspoort aantoonbaar: Action (afwijkend) en HEMA (fout) hebben 0 artikelen "in cijfers", × in de heatmap,
  uitgeschakeld in de explorer, eindigen in de trend op wk 49, en staan in de pil rechtsboven (6/8).
  In de artikelrijen van wk 50 komen ze niet voor (explorerknoppen uitgeschakeld; filter in de datalaag gelezen).
- Effect van uitval zichtbaar op het cijfer zelf: "met alle 7 bronnen was wk 49 98: niet vergelijkbaar".
- Per bron: status, ok in 7/8 weken, deze run vs. in cijfers, strategie, laatste run, reden.
- Tijden in NL-tijd ("ma 07-12, 02:07 NL-tijd" voor 01:07 UTC). Beperkingen benoemd (online ≠ schap, geen omzet,
  geen marge, kwaliteit onzichtbaar).

Geen 9,5: `?data=live` valt netjes terug op demo met melding, maar is hier niet op productiedata te toetsen; de
doelprijsregel is "niet met inkoop getoetst" (staat in de changelog, niet op de pagina).

### f. Performance & techniek — 9,0

- Laadtijd (`load`-event) 8 runs: desktop 198–344 ms, mobiel 200–302 ms; exec-laag staat er binnen ± 420 ms.
- 0 console-errors, 0 warnings, 0 mislukte verzoeken in demomodus op alle viewports; CLS 0.
- Weekwissel 45–60 ms, per-stuk-schakelaar 35 ms.
- Geen horizontale scroll op 1440, 768 en 390. Toestand in de URL (week, groep, basis, filters, bron, prijsband).
- Eén statisch bestand, geen build; datalaag met de echte veldnamen; live-adapter aanwezig.
- Escaping getest met `<img onerror>` in eigenaar en notitie: wordt als tekst getoond.

Minpunten: op 360 px breed 10 px horizontale overloop; heatmapcellen zijn 32 px hoog op mobiel (62 tikdoelen onder
40 px, alleen voor tooltips); sortering en pagina zitten niet in de URL; `?data=live` zonder config geeft één
console-error (verwacht, buiten demomodus).

## Harde randvoorwaarden

| # | Oordeel | Bewijs |
|---|---|---|
| R1 | pass | 3 acties (wk 50), 4 kerncijfers, signalen op prioriteit, heatmap, ladder met onbezet veld, 2 trends, etalage, explorer, bronstatus, roadmap |
| R2 | pass | "alle velden" toont alle 15 velden; CSV-export bevat ze ook |
| R3 | pass | alleen bestaande tabellen/views; demo op elke view, in export en print |
| R4 | pass | bronkleur overal gelijk en los van selectie; elke grafiek één as |
| R5 | pass | werkboom schoon voor `dashboard/` en `netlify.toml` (alleen `git status` bekeken, geen historie) |
| R6 | pass | 0 fouten op 1440, 768 en 390, licht en donker |

## Done?

**Nee.** Gewogen totaal 8,6 (< 9,0). Geen criterium onder 8 en R1–R6 pass, maar de drempel van 9,0 is niet gehaald.

## Top-3 verbeterpunten

1. **Maak stap 3 van de doelprijsregel verdedigbaar** (a +0,5, c +0,5 → totaal ± +0,2).
   Is het gat kleiner dan één prijsstap, stel dan "afwachten" voor en toon de kleinste stap als alternatief, niet
   andersom. Bepaal trigger en diepte op dezelfde basis (per stuk als de groep multipacks voert). Meet het gat bij een
   sale op de geraakte artikelen uit price_events in plaats van op de mediaansprong. Toon de som met het percentage
   waarmee gerekend is (12,5%, niet 13%).
2. **Laat de kop concluderen en de kaart de keuze volgen** (a +0,25, b +0,5 → totaal ± +0,15).
   Hoofdkop: de boodschap ("KiK zet ondergoed onder druk bij dames en heren; 42% van ons assortiment geraakt"),
   de telling eronder. Kaartkop meebewegen met de gekozen optie, zodat "Akkoord: Afwachten" niet onder "Tegenactie"
   staat. Geef actie 3 een omvang (aantal artikelen, prijspunt).
3. **Geef het eerste scherm lucht** (b +0,25, d +0,5 → totaal ± +0,1).
   Eén regel "voor ons" per kaart, de rekenregel onder het voorstel naar Onderbouwing, kerncijfers met marge boven de
   vouw. Herstel de printfoutjes (deadline-afbreking, geparkeerd-regel) en de 360 px-overloop; heatmapcellen 40 px op
   mobiel.

Met alle drie komt v8 op ± 9,0–9,1; punt 1 is de voorwaarde, want de hoogste actie van de week rust erop.

## Overige bevindingen

- Bewijs C&A baby / nachtmode: 41 rijen bij een signaal "42 → 31". Toon de 11 verdwenen artikelen (price_events
  `gone`) of zet C&A-only aan.
- Geparkeerde signalen hebben een hogere prioriteit (118, 103) dan actie 2 (82). De regel "eerst elke bedreiging
  ≥ 10%" verklaart het, maar staat alleen achter "Waarom deze drie?".
- Besluiten staan alleen in localStorage van deze browser; voor een MT-ritueel met meerdere mensen is dat de
  eerstvolgende functionele beperking (staat op de roadmap).
- Deadline "wo 09-12 · ingang do" is nu duidelijk. De looptijd (do 10-12 t/m zo 20-12) staat alleen in de voorsteltekst.
- De doelprijsregel is volgens de changelog "niet met inkoop getoetst"; zet die zin ook op de pagina bij de definitie.
- Scratchmateriaal (scripts, screenshots, PDF): `/tmp/claude-0/s/452419935064/scratchpad/review-v8/`.
