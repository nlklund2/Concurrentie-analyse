# Review v7 — Maandagcockpit

Onafhankelijke review zonder bouwcontext, volgens `versions/SCORING.md`. Beoordeeld: de werkende pagina
`versions/v7/index.html` in Chromium (Playwright), desktop 1440×900 en mobiel 390×844, licht en donker,
plus 768 en 360 px, print (PDF) en alle acht demoweken. Eerdere reviews en scores zijn niet gelezen.

## Uitkomst

| # | Criterium | Gewicht | Score | Gewogen |
|---|---|---:|---:|---:|
| a | Besluitkracht | 25% | 8,5 | 2,125 |
| b | Informatiehiërarchie & 60-secondentest | 20% | 8,5 | 1,700 |
| c | Analytische juistheid | 20% | 8,0 | 1,600 |
| d | Visueel design | 15% | 8,5 | 1,275 |
| e | Vertrouwen | 10% | 9,0 | 0,900 |
| f | Performance & techniek | 10% | 8,5 | 0,850 |
| | **Gewogen totaal** | | | **8,45 → 8,5** |

Het totaal is exact 8,45 en ligt dus op de afrondgrens; half omhoog afgerond is het 8,5.
**Definition of done niet gehaald**: totaal < 9,0. Geen criterium onder 8, R1–R6 pass.

## Harde randvoorwaarden

| # | Uitkomst | Waarneming |
|---|---|---|
| R1 | pass | Wk 50: 3 weekacties, 4 kerncijfers, signalen op prioriteit, heatmap (terStal = 100), prijzenladder met berekend onbezet veld, 2 trendlijnen, instroom-etalage, explorer, bronnentabel, roadmap. In rustige weken (wk 43–49) staan er 1–2 acties met de expliciete melding "Geen derde actie deze week … een actie verzinnen doen we niet"; dat is eerlijk en geen fail. |
| R2 | pass | "Alle velden" toont 14 kolommen plus link (url); de CSV bevat alle 15 velden van `v_artikelen_week` in de volgorde van `sql/schema.sql`, plus `telt_mee` en `demodata`. |
| R3 | pass | Alleen `retailers`, `weekly_stats`, `v_artikelen_week`, `price_events`, `scrape_runs`. Demolabel in banner, badge, eyebrow, elke bronregel, voettekst, CSV-naam (`DEMO-…`), besluitenlog en printvoet op alle 5 pagina's. |
| R4 | pass | Kleur per bron is in elke view dezelfde `--s1…--s8` (gecontroleerd in de DOM: één kleur per bron), gelijk aan `color_slot` in `scraper/retailers.yml`. Selectie verandert alleen gewicht/rand. Geen dubbele assen. |
| R5 | pass | `git status` schoon; laatste commit op `dashboard/` en `netlify.toml` is van vóór de cockpit. |
| R6 | pass | 0 console-errors, 0 warnings, 0 paginafouten, 0 mislukte verzoeken op 1440, 768, 390 (licht en donker) en in alle 8 weken. |

## Fouten op desktop/mobiel

- Desktop 1440×900: geen fouten, geen horizontale scroll, laden 0,2–0,4 s (5 runs, `load` + eerste actiekaart).
- Mobiel 390×844: geen fouten, geen horizontale scroll, laden 0,16–0,29 s.
- 768 px: geen fouten, geen horizontale scroll.
- 360 px (buiten de eis): 10 px horizontale paginascroll (themaknop tot 370 px, kerncijfertegels tot 363 px).
- `?data=live` vanaf `file:`: valt netjes terug op demo met melding in de banner; daarbij één verwachte console-error (config.js niet gevonden).

## 60-secondentest (alleen het eerste scherm, vóór de code)

1. **Wat veranderde er?** KiK zet sale in op dames/ondergoed (+22,5 %-pt), KiK verlaagt de prijs in heren/ondergoed (−13%), Primark bouwt meisjes/nachtmode uit (54 → 64). Bij 6 bewegingen niets doen. Te beantwoorden uit de regel onder de kop.
2. **Wat betekent dat?** Drie bedreigingen op 47% van ons assortiment, twee kansen geparkeerd. Per kaart: prijsindex 75 → 62 en 67 → 58, aandeel 11,0% → 10,4%.
3. **Welke 3 acties?** Tegenactie €5,99 → €4,99 dames/ondergoed (Inkoper dames, hoog, wo 09-12); actieprijs €5,99 → €4,99 heren/ondergoed (Inkoper heren, hoog, wo 09-12); instroom meisjes/nachtmode vervroegen (Inkoper kids & baby, middel, ma 14-12).

De test slaagt binnen de minuut. Kanttekeningen: de kop telt in plaats van te concluderen, de eigenaar is een rol ("rol, nog geen naam"), en actie 3 heeft geen omvang.

## Scores met onderbouwing

### a. Besluitkracht — 8,5

Gehaald:
- Elke rij in de signalentabel heeft wat → voor ons → voorgestelde actie, met oordeel-chip. "Niets doen" heeft altijd een reden (bv. "Zeeman gaat omhoog, maar Wibra blijft de bodem van het veld op 50").
- Oordelen zijn herleidbaar tot regels in Definities (bedreiging = index < 95 na verlaging of sale, of uitbouw in een groep met ≥ 8 eigen artikelen).
- De so-what gebruikt de eigen positie: 115 eigen artikelen (31%), eigen prijspunt €5,99 (38 art.), eigen sale-druk 35,6% → 13,0%.
- Impact is blootstelling in artikelen en aandeel, met de expliciete zin "geen omzetdata gekoppeld, dus geen €-prognose".
- Besluit is vast te leggen en terug te lezen: optie kiezen, Akkoord/Aanpassen/Verwerp, log in de notatie van `reports/besluiten.md`, "Opvolging" in de week erna met "markeer gedaan". Een verworpen onbezet veld komt 4 weken niet terug ("Al besloten … wk 49: verworpen").
- Persistentie: nieuw / houdt aan / trend, en het voorstel verandert mee (wk 48 "één week afwachten", wk 49 "Vervroeg instroom").
- "Waarom deze drie?" legt de selectie uit.

Gaten:
- De onderbouwing van de doelprijs klopt niet in actie 2 en wringt in actie 1 (zie c).
- Actie 3 mist omvang: "Vervroeg onze geplande instroom in meisjes / nachtmode; wij staan op 19 artikelen" zegt niet hoeveel artikelen of welke week. De cockpit kent de geplande instroom niet.
- Acties 1 en 2 zijn dezelfde bron, dezelfde categorie, hetzelfde prijspunt en dezelfde actieprijs. Twee van de drie plekken gaan naar wat een MT als één besluit ziet (KiK-ondergoed), terwijl het vrije veld dames/nachtmode (prioriteit 118) geparkeerd staat.
- Impact "hoog · 115 art. · 31%" staat naast een voorstel dat 38 artikelen raakt. De kaart zegt niet dat het eerste de groep is en het tweede de actie.
- De keuze van vorige week komt niet terug in het nieuwe voorstel. Getest: wk 49 akkoord op "Bijkopen €9,00"; wk 50 stelt weer "Vervroegen" voor met "Bijkopen €12,00" als alternatief. De kaart zegt alleen "wk 49: akkoord, nog niet als gedaan gemeld".
- De kaartkop volgt de gekozen optie niet. Na akkoord op "Afwachten" blijft de kop "Tegenactie €5,99 → €4,99 in dames / ondergoed" boven "Besloten: deze week niets doen" staan, ook in print.
- Eigenaar is een rol; een naam vraagt een handmatige stap per doelgroep.

### b. Informatiehiërarchie & 60-secondentest — 8,5

Gehaald:
- Desktop: kop, feitenregel, 3 actiekaarten (215–663 px) en 4 kerncijfers (onderrand 867 px) staan boven de vouw van 900 px.
- Mobiel 390: kop, actie 1 met eigenaar/impact/deadline, voorstel en de knoppen Akkoord/Aanpassen/Verwerp (onderrand 744 px) in het eerste scherm; de onderbouwing van actie 2 en 3 is ingeklapt.
- Koppen zijn beweringen met cijfers ("In 46 van 62 groep-broncombinaties zit de concurrent meer dan 5 punten onder ons", "6 van 8 bronnen tellen mee; Action en HEMA zijn uit alle cijfers gehouden").
- Bewijs op één klik, en de aantallen kloppen met de bewering: 31 / 29 / 10 rijen voor de acties, 17 voor het vrije veld, ook na herladen van de deeplink.
- Groepskeuze werkt door in ladder, trends, etalage en explorer; de focus gaat na "Bekijk artikelen" naar de explorerkop.

Gaten:
- De hoofdkop is een telling: "3 bedreigingen op 47% van ons assortiment, 2 kansen — 3 acties deze week". De inhoud (KiK zet prijsdruk op ondergoed) staat pas in de regel eronder.
- Het eerste scherm is vol. Elke kaart heeft kop, wat, voor ons, voorstel, toelichting, drie optieknoppen, drie metavelden en vier knoppen: 8 bedieningselementen per kaart, 24 in beeld, plus de parkeerregel en vier tegels. De marge tot de vouw is 33 px; de bronregel van de kerncijfers valt er al half onder.
- "ingang donder…" is afgekapt in de deadlinecel van actie 1 en 2 op 1440 px.
- De feitenregel herhaalt de drie kaartkoppen.

### c. Analytische juistheid — 8,0

Nagerekend tegen de demodata in de pagina (`page.evaluate`), alles klopt tenzij vermeld:

| Getal op de pagina | Herberekening |
|---|---|
| 47% van ons assortiment | (115 + 42 + 19) / 372 = 47,3% |
| Prijsindex veld 83, −1 pt | gewogen 83,3 over 62 combinaties; wk 49 zelfde 5 bronnen 84 |
| Omvang 2.784, −0,4% | 2.784 tegen 2.795 |
| Sale-druk 6,6%, +1,1 %-pt | 6,645% tegen 5,546% |
| 44 in · 55 uit | 44 `new` en 55 `gone` in `price_events` bij de 5 bronnen |
| KiK dames/ondergoed index 75 → 62 | €4,49 / €5,99 = 75; €3,74 / €5,99 = 62 |
| Sale-druk KiK 11,6% → 34,1%, 31 nieuw afgeprijsd | 16/138 → 47/138; 31 × `promo_start` |
| Eigen sale-druk 35,6% → 13,0% | 41/115 → 15/115; 26 × `promo_end` |
| KiK heren index 67 → 58, 29 verlaagd | €3,99 → €3,49 op €5,99; 29 × `price_down` |
| Primark 54 → 64, aandeel 11,0% → 10,4% | klopt, 10 × `new` |
| Heatmap 46 van 62; "4 van 5 concurrenten" | klopt (67, 67, 62, 83 onder; C&A 117) |
| Vrij veld €14,99–€19,99, 17 artikelen | klopt; explorer toont 17 |
| Actieprijs actie 1: €4,99 (−17%) | €5,99 × 62/75 = €4,95 → €4,99; klopt |
| **Actieprijs actie 2: "−17% is het gat van deze week (prijsindex 67 → 58)"** | **fout: 58/67 = −13,4%. €5,99 × 58/67 = €5,19; de afronding op ,49/,99 maakt er €4,99 van. De −17% is afronding, niet het gat.** |

Verder gehaald: drempels gelijk aan `scraper/report.py` (8, ±15%, ±5%, ±8%, ±10 %-pt, multipack 10%) en `scraper/signals.py` (15, persistentie 1/1,5/2, opruiming 60%, omvang ≥ 10); eenheden consequent (%-pt bij sale, index dimensieloos); bron en week onder elke view; like-for-like expliciet ("zelfde 5 bronnen", "met alle 7 bronnen was wk 49 98: niet vergelijkbaar"); afgekapte as gemarkeerd; mixeffect, verpakkingseffect en kleine groepen benoemd; onbezet veld is één berekening voor signaal en ladder.

Gaten:
- De fout hierboven staat op het eerste scherm, in de regel die v7 juist toevoegde. Op dezelfde kaart staat "(−13%)" bij Wat. Definities belooft "precies het gat dat deze week ontstond"; door de afronding kan dat tot ruim 4 punten afwijken.
- De actieprijs rekent met de index per artikel in groepen met 73–82% multipacks. De cockpit zegt elders zelf dat daar per stuk geldt (ladder: "het gat verdwijnt per stuk, 76% multipacks"). Per stuk bewoog KiK dames/ondergoed 58 → 56 (ongeveer −3%), in heren 65 → 57 door KiK (−12%). De voorgestelde −17% is dus groter dan de beweging op de basis die de pagina zelf leidend noemt.
- "Index per stuk 65 → 47" in heren/ondergoed komt voor het grootste deel uit een sprong van onze eigen mediaan per stuk (€2,30 → €2,79) bij 1 in en 1 uit op 42 artikelen. Dat is correct als mixeffect gelabeld, maar het laat zien dat de mediaan per stuk in kleine groepen op één artikel kantelt; er staat geen waarschuwing bij.
- Bewijs bij een sanering sluit niet: "C&A saneert 42 → 31" opent 41 rijen (31 C&A + 10 terStal); de 11 verdwenen artikelen zijn niet te zien.
- De trendkop "KiK −17% t.o.v. wk 49 (31 artikelen verlaagd of afgeprijsd)" is juist, maar gebruikt hetzelfde getal −17% als de eigen actieprijs; in actie 1 vallen ze toevallig samen, in actie 2 niet.

### d. Visueel design — 8,5

Gehaald: rustige, bijna monochrome opzet; kleur alleen voor bronnen; oordeel via vorm en label (▲ Bedreiging, ◆ Kans); één typografische schaal; `tabular-nums`; directe labels aan de lijneinden; recessief raster; tabelalternatief per grafiek; tooltip op hover én focus (heatmapcel: "index 67 = €3,99 ÷ €5,99 × 100, n = 150 vs. terStal 115"); donker thema volledig verzorgd via systeemvoorkeur en schakelaar; zichtbare focusring (2 px) op alle 26 geteste tabstops; `lang="nl"`, één h1, captions en `scope` op alle tabellen. Contrastmeting: geen tekst onder 4,5:1 in licht of donker.

Gaten:
- Eerste scherm is dicht (zie b); de kaarten leunen op kaders en scheidingslijnen.
- Afgekapte tekst "ingang donder…".
- Print: 5 pagina's A4, elk voor 40–50% leeg. In de parkeerregel op pagina 1 staan de linkteksten in 14 px tussen tekst van 8 px; de paneelkoppen op pagina 3 zijn groter dan de sectiekop.
- Mobiele heatmap toont 2 van de 7 bronkolommen; de groepskolom neemt ruim de helft van de breedte.
- Bronkleuren Wibra, Primark en Action halen op licht 2,8 / 2,2 / 2,7 : 1 tegen het vlak. Toegestaan omdat de naam erbij staat, maar de kleinste stippen in de ladder (8–10 px) zijn zwak.
- Indexgrafiek omvang: zes labels gestapeld op 100 met verbindingslijntjes, as 96–100 voor een beweging van 3 punten.

### e. Vertrouwen — 9,0

Bewijs:
- Exec-laag: pil "6/8 bronnen tellen mee · ✕ Action, HEMA" en onder de kerncijfers "niet meegeteld: Action, HEMA (kwaliteitspoort)".
- Bronnentabel per bron: status met icoon en tekst, historie ("7/8"), deze run tegen "in cijfers" (Action 78 → 0, HEMA 31 → 0), strategie, laatste run in NL-tijd ("ma 07-12, 02:07 NL-tijd"), reden ("tellercontrole: 78 van 131 … <95%").
- Aantoonbaar uitgesloten: Action en HEMA hebben in wk 50 geen rijen in `weekly_stats`, artikelen of events; heatmap toont ×, explorerknoppen staan uit met "× telt niet mee", trendlijnen eindigen "t/m 49".
- Wat uitval doet met de cijfers staat erbij: "met alle 7 bronnen was wk 49 98: niet vergelijkbaar".
- Demo reist mee: banner, badge, eyebrow, elke bronregel, printvoet op alle 5 pagina's ("DEMODATA — gesimuleerd, niet gebruiken voor besluiten"), CSV-kolom en bestandsnaam, kop van de besluitenlog ("# DEMO — niet overnemen").
- Beperkingen benoemd: online ≠ schap, geen omzetdata, marge niet gekoppeld, "kompas, geen rechter".

Gaten (klein): de overgang van index 98 (wk 49 bekeken) naar 83 (wk 50) bij weekwissel verklaart zich alleen via de kleine grijze regel in de tegel; de eigenaar-rol is een voorstel van de cockpit en geen brondata (wel zo gelabeld).

### f. Performance & techniek — 8,5

Gehaald: laden 0,16–0,40 s over 30 runs; weekwissel 42 ms, groepswissel 28 ms; geen fouten; statisch bestand zonder build of afhankelijkheden in demomodus; datalaag gescheiden met de veldnamen van de echte tabellen en een live-adapter met terugval; toestand in de URL (week, groep, basis, filters, bron, prijsband), ongeldige waarden vallen terug op de standaard; invoer wordt ge-escaped (notitie met `<img onerror>` blijft tekst); focus blijft na her-render op hetzelfde element.

Gaten:
- Tikdoelen onder 40 px tussen 721 en 1100 px breed: groepsknoppen in de heatmap 28 px hoog, bronpil 29 px, "Onderbouwing" 15 px hoog, link "definities" 17 px. Op 390 px zijn de echte knoppen wel ≥ 40 px.
- 360 px: 10 px horizontale scroll.
- Deadline vóór de peildatum wordt geaccepteerd (01-11 ingevuld in wk 50; `min` wordt niet afgedwongen).
- `sowhat` gaat als HTML de pagina in met bron- en groepsnamen uit de database zonder escaping; laag risico (eigen tabel), maar inconsequent.
- Na "Herzie" blijven aangepaste eigenaar en deadline staan zonder dat de kaart dat zegt, behalve "aangepast" onder de deadline.

## Gebreken, gerangschikt op impact op de score

1. **Onderbouwing doelprijs is onjuist (c, a).** Actie 2 zegt "−17% is het gat van deze week (prijsindex 67 → 58)"; het gat is −13%. Oplossing: toon beide getallen apart, bv. "Gat deze week −13% (index 67 → 58) → €5,19; afgerond op prijspunt €4,99 (−17%)". Pas de zin in Definities aan ("afgerond naar het dichtstbijzijnde prijspunt; kan tot ± 4 punten afwijken"). Overweeg naar boven af te ronden als de afronding meer dan 2 punten dieper snijdt dan het gat.
2. **Actieprijs op de verkeerde basis in multipackgroepen (c, a).** Bij ≥ 10% multipacks moet de doelprijs uit de index per stuk komen (de regel die de pagina zelf hanteert voor oordeel en onbezet veld), of beide tonen: "per artikel −17%, per stuk −3%". Met de huidige data zou actie 1 dan een veel kleinere stap of "afwachten" worden; dat moet de regel dan ook zeggen.
3. **Kop concludeert niet (b).** Vervang de telling door de bewering van de week, bv. "KiK zet prijsdruk op ondergoed (42% van ons assortiment); Primark bouwt meisjesnachtmode verder uit". Zet de telling in de eyebrow. Laat de feitenregel dan vervallen of beperk hem tot "bij 6 bewegingen niets doen".
4. **Twee acties voor één besluit (a).** Voeg signalen van dezelfde bron in dezelfde categorie samen tot één actie met twee regels (dames 38 art., heren 16 art.), zodat de derde plek vrijkomt voor het vrije veld dames/nachtmode. Leg de regel vast in "Prioriteit en top-3".
5. **Eerste scherm te vol (b, d).** Toon per kaart alleen kop, één regel so-what, voorstel en eigenaar/impact/deadline; verplaats de optieknoppen achter "Aanpassen" of toon ze pas bij hover/focus; haal de parkeerregel onder de kerncijfers. Doel: ≥ 80 px lucht tot de vouw en hooguit 4 bedieningselementen per kaart.
6. **Actie 3 zonder omvang; impact en actie lopen door elkaar (a).** Geef het voorstel een maat uit de data ("Primark +10 per week, drie weken; ons aandeel terug naar 11% vraagt 2 extra artikelen rond €12,00") en schrijf in de impactcel "groep 115 art. · 31% — actie raakt 38 art.".
7. **Besluitritme niet gesloten (a).** Neem de gekozen optie van vorige week op in de kaart ("wk 49 gekozen: Bijkopen €9,00 — open") en laat het nieuwe voorstel daarop voortbouwen. Laat de kaartkop de gekozen optie volgen na akkoord ("Afwachten in dames / ondergoed: KiK zet sale in").
8. **Print (d).** Vul de pagina's: signalen direct onder de exec-laag, vertrouwen en definities samen op één pagina; doel 3 pagina's. Zet `.park .link` in print op dezelfde lettergrootte als de omringende tekst en de paneelkoppen op 11 px.
9. **Afgekapte deadlinetoelichting (d, b).** "ingang donder…": gebruik "ingang do 10-12" of laat de cel afbreken in plaats van afkappen.
10. **Tikdoelen en smalle schermen (f).** Geef `.heat td.l button`, `.src-pill`, `.meer summary` en `.sub a` een `min-height:40px` in de regel tot 1100 px (de `display:inline` van `.meer summary` verderop heft de bestaande regel op). Los de 10 px overloop op 360 px op (kerncijfers naar één kolom onder 380 px).
11. **Bewijs bij sanering (c).** Toon bij een sanering de `gone`-events van die bron en groep (artikel, laatste prijs) in plaats van het huidige assortiment, of zet het aantal erbij ("11 verdwenen, niet meer in de weekfoto").
12. **Mobiele heatmap (d).** Maak de groepskolom smaller (afkorten of twee regels) zodat minstens 4 bronkolommen in beeld staan, of draai de tabel voor de gekozen groep.
13. **Kleine robuustheidspunten (f).** Dwing `min` op de deadline af bij opslaan; escape bron- en groepsnamen in `sowhat`; waarschuw bij een mediaan per stuk in groepen onder ± 50 artikelen dat één artikel de mediaan kan kantelen.

## Top-3 verbeteringen

1. **Maak de doelprijs rekenkundig waar**: scheid gat en afronding in de tekst, en reken in multipackgroepen per stuk (gebreken 1 en 2). Dit is het enige inhoudelijke gat op het eerste scherm en houdt c op 8.
2. **Laat de kop concluderen en dun het eerste scherm uit** (gebreken 3 en 5). Daarmee gaan b en d naar 9.
3. **Sluit het besluitritme en voeg dubbele acties samen** (gebreken 4, 6 en 7): één actie per bron per categorie, omvang in elk voorstel, de keuze van vorige week zichtbaar in de kaart. Daarmee gaat a naar 9.
