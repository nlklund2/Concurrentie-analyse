# SCORING.md — beoordelingskader Maandagcockpit

Doel: elke versie in `/versions/vN` objectief en herhaalbaar scoren (1–10) door een
**verse, onafhankelijke reviewer** — nooit door de bouwer. Het kader is opgesteld vóór v1
en verandert niet tussen versies (anders zijn scores niet vergelijkbaar).

## Waarop is dit kader gebaseerd

| Bron van de norm | Wat we eruit overnemen |
|---|---|
| MBB-rapportage (Minto-piramide, "answer first", action titles) | Conclusie boven, bewijs eronder; elke kop is een bewering, geen etiket; elk cijfer heeft een "so what" |
| Executive dashboards (Few, *Information Dashboard Design*; Tufte) | Eén scherm voor het besluit, hoge data-ink ratio, één meetlat per grafiek, geen decoratie |
| Best-in-class retail-BI / price intelligence (categorie-scorecards, prijsindex t.o.v. eigen formule, KVI-denken) | Eigen formule = 100; like-for-like vergelijken; drempels expliciet; uitzonderingen eerst (management by exception) |
| Product-design-norm Linear/Stripe | Rust, strak typografisch ritme, consistente tokens, toetsenbord + dark/light, snelle interactie |
| WCAG 2.2 AA | Contrast tekst ≥ 4,5:1, grafische elementen ≥ 3:1 of zichtbaar label, nooit kleur alleen |
| Huisregels van deze repo (`README.md`, `CLAUDE.md`, `scraper/report.py`, `scraper/signals.py`) | Kleur volgt de bron (color_slot 1–8); 🟠/🔴-bronnen tellen niet mee in besluiten; drempels uit de code; tijden in NL-tijd |

## Gebruiker en test

- **Gebruiker**: inkoopmanager + MT, maandag 09:00, 15 minuten.
- **60-secondentest**: een lezer die de pagina voor het eerst ziet, moet binnen 60 seconden
  — zonder te scrollen voorbij de exec-laag op desktop (1440×900) — kunnen antwoorden op:
  1. Wat veranderde er deze week bij de concurrent? (prijs, assortiment, sale, instroom)
  2. Wat betekent dat voor ons eigen assortiment? (bedreiging / kans / niets doen)
  3. Welke 3 acties nemen we, met eigenaar, verwachte impact en deadline?

## Criteria en gewichten

| # | Criterium | Gewicht |
|---|---|---:|
| a | Besluitkracht | 25% |
| b | Informatiehiërarchie & 60-secondentest | 20% |
| c | Analytische juistheid | 20% |
| d | Visueel design | 15% |
| e | Vertrouwen | 10% |
| f | Performance & techniek | 10% |

**Gewogen totaal** = 0,25·a + 0,20·b + 0,20·c + 0,15·d + 0,10·e + 0,10·f (afronden op 1 decimaal).

### Schaal (geldt voor elk criterium)

| Score | Betekenis |
|---:|---|
| 1–3 | Ontbreekt of misleidt; onbruikbaar voor een besluit |
| 4–5 | Aanwezig maar onvolledig of inconsistent; gebruiker moet zelf het werk doen |
| 6–7 | Degelijk; duidelijke gaten die een kritische MT-lezer opmerkt |
| 8 | Goed: alle "moet"-punten gehaald, hooguit cosmetische gaten |
| 9 | Zeer goed: ook de "onderscheidend"-punten grotendeels gehaald; geen inhoudelijke gaten |
| 10 | Referentieniveau: een MBB-partner of Linear/Stripe-designer zou niets wezenlijks toevoegen |

Scoor in hele of halve punten. Een 9 of 10 vraagt concreet bewijs (citeer het element);
een score < 8 vraagt een concreet, uitvoerbaar verbeterpunt.

---

### a. Besluitkracht (25%)

*Vraag: zet de pagina beweging bij de concurrent om in een besluit over ons eigen assortiment?*

**Moet (voor een 8)**
- Elk getoond signaal heeft de keten **signaal → so what voor terStal → voorgestelde actie**.
  "Niets doen" is een geldige uitkomst, maar mét reden.
- Elk signaal is geclassificeerd als **bedreiging / kans / niets doen**, herleidbaar tot een
  regel (geen losse mening).
- Precies **3 weekacties**, elk met: eigenaar, verwachte impact, deadline (datum), en het
  bewijs (welk signaal, welke cijfers) op één klik.
- De "so what" gebruikt de **eigen positie** (eigen aantal artikelen, eigen prijs/index in
  die groep) — niet alleen het cijfer van de concurrent.
- Acties zijn in inkoperstaal en concreet genoeg om maandag uit te zetten (werkwoord +
  object + omvang), geen "monitoren" als standaardantwoord.

**Onderscheidend (voor 9–10)**
- Prioritering is uitlegbaar (waarom deze 3 en niet de andere).
- Impact is eerlijk gekwantificeerd binnen de beschikbare data (bv. blootstelling in eigen
  artikelen, prijsgat in indexpunten) en zegt expliciet wat het níet is (geen omzetprognose
  zonder omzetdata).
- Besluit is vast te leggen (akkoord / aanpassen / verwerpen) en terug te lezen, zodat de
  cockpit een besluitritme ondersteunt en geen rapport blijft.
- Persistentie zichtbaar: nieuw vs. houdt aan vs. trend.

**Aftrek**: actie zonder eigenaar/impact/deadline (max. 6); signalen zonder so-what (max. 6);
verzonnen €-impact zonder databasis (max. 5).

### b. Informatiehiërarchie & 60-secondentest (20%)

**Moet (voor een 8)**
- Exec-laag bovenaan beantwoordt de 3 vragen; drill-down staat eronder en is optioneel.
- Op desktop (1440×900) staan conclusie + 3 acties zonder scrollen in beeld; op mobiel
  (390 breed) staan conclusie + eerste actie in het eerste scherm en de rest in logische
  volgorde.
- Koppen zijn **action titles** (bewering met cijfer), geen etiketten.
- Van elke actie/elk signaal kom je in ≤ 2 klikken bij de onderliggende artikelen.
- Navigatie tussen lagen is duidelijk (ankers/secties), weekkeuze is vindbaar.

**Onderscheidend**
- Eén samenvattende zin ("de week in één regel") die klopt met de cijfers eronder.
- Progressive disclosure: details pas zichtbaar als je erom vraagt; geen concurrerende
  aandachtstrekkers; consistente leesrichting (wat → so what → nu wat).
- Selectie in één view (bv. groep) werkt door in de drill-down-views.

**Aftrek**: lange inleidende tekst boven de acties; exec-laag die uitleg nodig heeft;
meer dan één "hoofdzaak" per scherm.

### c. Analytische juistheid (20%)

**Moet (voor een 8)**
- Elke maat heeft één definitie en één eenheid, overal gelijk: **index** (terStal = 100,
  dimensieloos), **mediaan** (€), **aandeel** (%), **verschil in aandeel** (%-pt),
  **relatieve verandering** (%). Nooit "%" waar "%-pt" bedoeld is.
- Definities en **drempels** zijn op de pagina terug te vinden en komen overeen met de repo
  (`report.py`: omvang ±15%, mediaan ±5%, instap ±8%, sale ±10 %-pt, min. groep 8;
  `signals.py`: betrouwbaar vanaf 15 artikelen).
- Getallen zijn **onderling consistent**: tegels, signalen, heatmap, ladder en explorer
  rekenen aan elkaar (zelfde week, zelfde bronnen, zelfde filter). Steekproef: reken
  minstens 3 getallen na.
- Elke view noemt **bron/view + week** (bv. `weekly_stats`, `v_artikelen_week`, wk 50).
- **Eén meetlat per grafiek**, geen dubbele assen; assen gelabeld met eenheid; een
  afgekapte as is gemarkeerd.
- Week-op-week-vergelijkingen zijn like-for-like (zelfde set bronnen in beide weken).

**Onderscheidend**
- Valkuilen zijn afgevangen en benoemd: multipacks (prijs per stuk vs. per artikel),
  kleine groepen, verpakkingswissel, online ≠ schap.
- Onzekerheid is zichtbaar (n per cel/groep, "te klein" i.p.v. een getal).
- Onbezet veld in de prijzenladder is een berekening met zichtbare regel, geen tekening.

**Aftrek**: inconsistent getal tussen twee views (max. 6); eenheid fout (max. 7);
ontbrekende drempels/definities (max. 7).

### d. Visueel design (15%)

**Moet (voor een 8)**
- Rust: duidelijke witruimte, één typografische schaal, uitgelijnde cijfers
  (tabular-nums), geen decoratieve elementen zonder functie.
- **Vaste kleur per bron**, in elke view dezelfde, ongeacht selectie of filter; bron is
  nooit alleen via kleur herkenbaar (naam erbij).
- Statuskleuren (goed/waarschuwing/kritiek) zijn gereserveerd en niet hergebruikt als
  bronkleur; altijd met label of icoon.
- WCAG AA: tekstcontrast ≥ 4,5:1 (klein) in **licht én donker**; zichtbare focus;
  toetsenbord bedienbaar; semantische koppen/tabellen; `lang="nl"`.
- Dark én light werken (systeemvoorkeur + handmatige schakelaar), beide verzorgd.

**Onderscheidend**
- Niveau Linear/Stripe: consistente tokens, precieze uitlijning, subtiele hiërarchie in
  gewicht/kleur i.p.v. kaders, verzorgde lege/hover/focus-states.
- Grafieken: direct labels waar het kan, recessief raster, hover-detail, tabelalternatief.
- Print/presentatie-weergave bruikbaar voor het overleg.

**Aftrek**: kleur volgt selectie (max. 5); contrastfouten in hoofdtekst (max. 6);
druk/rommelig eerste scherm (max. 6).

### e. Vertrouwen (10%)

**Moet (voor een 8)**
- Datakwaliteit per bron zichtbaar (status, aantal artikelen, laatste run, reden) én
  samengevat in de exec-laag ("x/8 bronnen tellen mee").
- **Rode/oranje bronnen tellen aantoonbaar niet mee** in kerncijfers, signalen en acties,
  en dat staat erbij op de plek waar het ertoe doet.
- **Demo vs. live is niet te missen** en reist mee met elke view (ook in export/print).
- Geen verzonnen databronnen; beperkingen eerlijk benoemd (online ≠ schap, geen omzetdata).
- Tijden in Nederlandse tijd.

**Onderscheidend**
- Per cijfer herleidbaar: n, bron, week, definitie op hover/klik.
- Duidelijk wat er gebeurt als een bron uitvalt (welke cijfers veranderen daardoor).

**Aftrek**: demodata niet als demo gelabeld (max. 4); rode bron telt mee (max. 4).

### f. Performance & techniek (10%)

**Moet (voor een 8)**
- Laadtijd: P95 < 3 s tot bruikbare pagina (meet: `load`-event en eerste render van de
  exec-laag, meerdere runs, desktop en mobiel-viewport).
- **Geen console-errors of -warnings**, geen mislukte netwerkverzoeken.
- Responsive: bruikbaar op 390, 768 en 1440 px; geen horizontale paginascroll; tabellen
  scrollen binnen hun kader; tikdoelen ≥ 40 px op mobiel.
- Zelfde stack als het bestaande dashboard (statische HTML/CSS/JS, geen build-stap);
  werkt zonder externe afhankelijkheden in demomodus.

**Onderscheidend**
- Interacties < 100 ms; geen layout shift bij laden; toestand deelbaar via URL.
- Datalaag gescheiden van weergave, veldnamen identiek aan de bestaande tabellen/views
  (`weekly_stats`, `v_retailer_week_totals`, `v_artikelen_week`, `price_events`,
  `scrape_runs`), zodat live-koppeling geen herbouw vraagt.
- Geen XSS-risico bij tonen van bronteksten (escaping).

**Aftrek**: console-error (max. 6); horizontale scroll op mobiel (max. 6).

---

## Harde randvoorwaarden (pass/fail — bij fail is de versie niet "done")

| # | Randvoorwaarde |
|---|---|
| R1 | Alle bestaande bouwstenen aanwezig: 3 weekacties, 4 kerncijfers, signalen op impact, prijsindex-heatmap (terStal = 100), prijzenladder met onbezet veld, trendlijnen, instroom-etalage, artikel-explorer, databetrouwbaarheid per bron, roadmap |
| R2 | Alle velden van `v_artikelen_week` beschikbaar in de explorer (bron, week, artnr, artnaam, hoofdcategorie, categorie, bron_categorie, kleur, maten, stuks_per_verpakking, van_prijs, voor_prijs, prijs_per_stuk, actie, url) |
| R3 | Geen nieuwe databronnen verzonnen; demodata duidelijk gelabeld |
| R4 | Kleur volgt de bron, nooit de selectie; één meetlat per grafiek |
| R5 | Live dashboard en deploy-configuratie onaangeroerd (`dashboard/`, `netlify.toml`) |
| R6 | Pagina laadt foutloos op desktop en mobiel |

## Definition of done

Gewogen totaal **≥ 9,0** én **geen enkel criterium < 8** én R1–R6 pass. Maximaal 6 versies.

## Werkwijze reviewer

1. Lees dit kader; open de pagina in een echte browser (desktop 1440×900 en mobiel 390×844,
   licht en donker). Bekijk de screenshots, maar beoordeel de werkende pagina.
2. Doe de 60-secondentest vóórdat je de drill-down of de broncode bekijkt en noteer je
   antwoorden op de 3 vragen.
3. Reken minstens 3 getallen na tegen de onderliggende data in de pagina.
4. Meet laadtijd en console-uitvoer zelf.
5. Lever: score per criterium (met bewijs), gewogen totaal, R1–R6 pass/fail, en een
   **top-3 verbeterpunten** (concreet en uitvoerbaar). Wees streng: een 9 moet verdiend zijn.
