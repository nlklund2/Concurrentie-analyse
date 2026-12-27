# Review v2 — onafhankelijke reviewer (verse subagent, geen bouwcontext)

**Gewogen totaal 8,1 — niet done** (c < 8). R1–R6: pass.

| a Besluitkracht | b Hiërarchie | c Analytisch | d Design | e Vertrouwen | f Techniek |
|---:|---:|---:|---:|---:|---:|
| 8,0 | 8,5 | 7,5 | 8,0 | 8,5 | 8,5 |

60-secondentest: desktop alle drie vragen boven de vouw (kerncijfers net, onderrand ±898 px); kaarten tekstzwaar.
Mobiel: vraag 1 en 2 in het eerste scherm, eigenaar/impact/deadline van actie 1 net eronder; header 138 px sticky.
Alle nagerekende cijfers kloppen; drempels gelijk aan `scraper/signals.py`.

## Top-3 verbeterpunten
1. **Onbezet veld multipack-bestendig; signaal en ladder één berekening** (a, c, e): gat op beide prijsbases
   toetsen (82% multipacks in dames/ondergoed, per stuk verdwijnt het gat); bewijsknop alleen meetellende
   bronnen + prijsfilter.
2. **Derde bedreiging en eigenaren sluiten** (a): elke bedreiging met hoge blootstelling in een actie
   (KiK dames + heren samenvoegen); structureel gat alleen in top-3 als er geen zwaarder weeksignaal is;
   eigenaren instelbaar en bewaard.
3. **Grafiekkoppen en assen** (c): koppen alleen op meetellende bronnen, week tegen vorige week;
   "per stuk" in de kop; as-ticks met juiste decimalen; sparklines met referentie.

## Bugs
1. Hoog — onbezet veld verdwijnt per stuk, actie 3 blijft staan.
2. Middel — HEMA (telt niet mee) in grafiekkop "HEMA −8% deze week"; kop zegt "Mediaanprijs" in stuk-modus.
3. Middel — "Bekijk artikelen" bij actie 3 zet Action/HEMA aan, geen prijsfilter.
4. Middel — dubbele as-labels (100, 100, 99, 99) in indexmodus omvangtrend.
5. Middel — `aria-sort` kapot; focus valt op BODY na Akkoord, sorteren, filterchip.
6. Laag/middel — verworpen kaart op 45% dekking (contrast 1,9–2,9:1).
7. Laag — eerste week: "0 van 7 concurrenten … met –", "over 1 weken", "1 bewegingen".
8. Laag — etalagekop noemt alleen Zeeman bij gelijke stand met Primark.
9. Laag/middel — rustige weken: 1–2 acties, steeds hetzelfde structurele gat.
10. Laag — mobiele header 138 px sticky.
11. Laag — bronnentabel Action 78 tegenover 90 artikelen in de explorer.
12. Laag — print: demoregel overlapt definities p4, p5 vrijwel leeg.
13. Laag — thema-knop alleen glyph.

## Overig
Heatmapcellen en ladderstippen focusbaar; kaarten inkorten ("Voor ons" ≤ 2 regels, rest achter "meer");
mobiel: eigenaar/impact/deadline direct onder kaartkop, header één regel; heatmapschaal weg van KiK-rood en
terStal-blauw; "Breedte-check" in gewone taal; tikdoelen checkboxen/bronpil/ranglinks ≥ 40 px;
`config.js`-fout afvangen bij live-terugval; etiket-koppen omschrijven tot beweringen; besluiten exporteerbaar;
compositiebreuk veldindex in de tegel; opvolging vorige week als status per besluit; geraakte eigen
artikelen concreet aanwijzen.
