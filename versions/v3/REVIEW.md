# Review v3 — onafhankelijke reviewer (verse subagent, geen bouwcontext)

**Gewogen totaal 8,5 — niet done** (eis ≥ 9,0). Geen criterium < 8. R1–R6: pass.

| a Besluitkracht | b Hiërarchie | c Analytisch | d Design | e Vertrouwen | f Techniek |
|---:|---:|---:|---:|---:|---:|
| 8,5 | 8,5 | 8,5 | 8,0 | 9,0 | 9,0 |

60-secondentest: desktop alle drie vragen boven de vouw; kansen uit de kop daar niet zichtbaar, eigenaar is een rol.
Mobiel: vraag 1 en 2 volledig, actietekst van kaart 1 afgekapt; acties 2–3 ruim 2 schermen verder.
Alle nagerekende cijfers kloppen; drempels gelijk aan `report.py` / `signals.py`; oordelen onafhankelijk van de prijsbasis.

## Top-3 verbeterpunten
1. **Bewijs en besluit sluitend** (a, b): explorer-filter "prijs gewijzigd" met vorige prijs en Δ uit `price_events`,
   automatisch bij prijssignalen; "Actie nodig (5)" naast 3 acties hernoemen en afgevallen kansen een parkeerstatus
   geven; opvolging over 4 weken.
2. **Misleiding uit grafieken en per-stuk-cijfers** (c): labelverbinders neutraal; trendkop volgt het signaaloordeel
   (mixeffect); per stuk altijd van → naar; eigen sprong in stukprijs melden.
3. **Mobiele tegels en print** (d): tegels breken rommelig op 390 px; print 6 pagina's, heatmap afgekapt, lege pagina's.

## Bugs
1. Middel — verbindingslijntjes naar labels in bronkleur lezen als daling.
2. Middel — trendkop "C&A −8%" terwijl het signaal "mixeffect" zegt.
3. Middel — per-stuk-index zonder vorige waarde; eigen stuk-mediaan +21% niet gemeld.
4. Middel — bewijs bij prijsactie: 106 rijen, de 29 verlaagde artikelen niet te isoleren.
5. Middel — "Actie nodig (5)" naast "3 acties"; kansen zonder eigenaar/deadline of parkeerstatus.
6. Laag — demo-`weekly_stats` bevat wk 50-rijen voor Action.
7. Middel — opvolging toont alleen de vorige week.
8. Middel — mobiele kerncijfertegels breken over 3–4 regels.
9. Middel — print 6 pagina's, heatmapkolom buiten de kaart.
10. Laag — explorer landt halverwege na "Bekijk artikelen".
11. Laag — signalentabel toont rang 1, 3, –, –, 2.
12. Laag — tegel in-/uitstroom vorige week wijkt af zonder like-for-like-vermelding in de tegel.
13. Laag — Aanpassen + Opslaan heet "Akkoord".
14. Laag — herhaalde Primark-actie zonder verwijzing naar vorige uitkomst.
15. Laag — heatmaplegenda donker: twee stalen nauwelijks te onderscheiden.
16. Laag — CSV begint met DEMODATA-regel vóór de kopregel.

## Overig
URL-schemacontrole in explorer; tikdoelen bannerlink/"definities"/skip-link; mobiel kaart 2–3 compact;
tooltips via tik; skip-link zet focus op main; vier gelijk opgebouwde tegels; kansen in de exec-laag.
