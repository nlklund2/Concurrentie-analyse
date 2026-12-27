# Review v1 — onafhankelijke reviewer (verse subagent, geen bouwcontext)

**Gewogen totaal 7,7 — niet done.** R1–R6: pass.

| a Besluitkracht | b Hiërarchie | c Analytisch | d Design | e Vertrouwen | f Techniek |
|---:|---:|---:|---:|---:|---:|
| 7,5 | 8,0 | 7,5 | 7,5 | 8,5 | 7,5 |

60-secondentest: gehaald zonder scrollen; kop is een opsomming van drie feiten (beantwoordt alleen vraag 1), "Flankeer" is jargon.

## Top-3 verbeterpunten
1. **Regelmotor mix-bestendig en veld-bewust** (a, c): prijssignalen bevestigen met `price_events`
   (3 van 6 prijssignalen in wk 50 waren mixeffecten zonder één prijswijziging); omvang + mediaan van
   dezelfde bron/groep samenvoegen; "concurrent omhoog = kans" alleen als die concurrent de bodem van
   het veld was; eigen beweging opnemen in de so-what; per-stuk-index tonen bij ≥ 10% multipacks;
   terugkerende structurele actie markeren als eerder voorgelegd.
2. **Mobiel en toetsenbord afmaken** (f, d, b): tikdoelen ≥ 40 px; sectienavigatie op mobiel;
   grafiektekst leesbaar op mobiel; vaste eerste kolom heatmap; sorteerkoppen bereikbaar; skip-link;
   `scope`/caption op tabellen; tabelalternatief bij grafieken.
3. **Kleurconflict status/bron, grafieken en print** (d, c, e): statuskleur botst met HEMA-groen en
   KiK-rood; afgekapte y-as niet gemarkeerd; lijnlabels los van de lijn; print = 11 pagina's.

## Bugs en inconsistenties
1. Mix-artefact als prijssignaal (Primark heren/sokken instap +20% bij 0 price_up-events; C&A baby/nachtmode; C&A jongens/ondergoed).
2. Actie 3: "zonder de laagste in het veld te verliezen" terwijl Wibra (62) en KiK (75) lager zitten.
3. Brontabel Action: toelichting 78 artikelen, kolom "deze run" 90.
4. Mediaangrafiek: y-as start bij €2,50 zonder markering; labels Action/HEMA bij wk 50 terwijl de lijn bij wk 49 stopt; "onderbroken lijn" bestaat niet.
5. Sale-tegel "−0,0 %-pt"; wk 44 toont "vorige week 0 in · 0 uit".
6. Explorer-kop telt niet-meetellende bron (Action) mee.
7. Dubbel signaal C&A baby/nachtmode (omvang én mediaan).
8. Mobiel: geen sectienavigatie, grafiektekst ±5,7 px, tikdoelen < 40 px.
9. Sorteerkoppen explorer niet met toetsenbord bereikbaar.
10. Print: 11 pagina's, kerncijfers breken, heatmapkolommen vallen weg.
11. Deadlineveld accepteert vrije tekst.
12. Signaal-h2 volgt het filter niet.
13. Heatmap-tooltip bedekt kolomkoppen.

## Kleinere punten
Kop met oordeel i.p.v. drie feiten · bewijs-klik bij sale moet "alleen afgeprijsd" aanzetten + terug-link ·
prijsindex veld is ongewogen · sale-tegel op één decimaal · filterstatus in URL · uitleg niveausprong index
bij uitval bron · lege ruimte ladderkaart · openstaande besluiten vorige week · eigen sale-einde in
dames/ondergoed niet gekoppeld aan actie 1 · deadlines van 2 van 3 acties over twee weken · "5 lopers"
niet uit data aan te wijzen · CSV markeert niet-meetellende bronnen niet.
