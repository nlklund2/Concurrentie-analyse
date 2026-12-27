# Review v4 — onafhankelijke reviewer (verse subagent, geen bouwcontext)

**Gewogen totaal 8,7 — niet done** (eis ≥ 9,0). Geen criterium < 8. R1–R6: pass.

| a Besluitkracht | b Hiërarchie | c Analytisch | d Design | e Vertrouwen | f Techniek |
|---:|---:|---:|---:|---:|---:|
| 8,5 | 8,5 | 9,0 | 8,5 | 9,0 | 9,0 |

60-secondentest: desktop alle drie vragen boven de vouw (tegels tot 891 px).
Mobiel: vraag 1 en 2 ja; knoppen van kaart 1 op 927 px (scherm 844) — "volledig in het eerste scherm" klopte niet.
Alle nagerekende cijfers kloppen; bewijs actie 2 = 29 rijen = signaal; beide prijsbases consistent.

## Top-3 verbeterpunten
1. **Acties prijspunt-concreet, sale-bewijs sluitend** (a, c): werkelijke prijspunten uit `price_events` in de
   kaart; "maximaal 5" zonder regel weg; sale-bewijs filtert op `promo_start` van deze week (31 rijen).
2. **Besluitlogica-teksten** (a): signaal met eerder besluit heet "al besloten in wk X", niet "geparkeerd";
   lege kaart noemt de echte reden; bij "verworpen" een passende tekst.
3. **Print pagina 1 en mediaangrafiek** (d): tegeltekst afgekapt, sparklines over de rand, geparkeerde regel
   zonder omschrijving; in de mediaangrafiek is de beweging uit de kop een paar pixels.

## Bugs
1. Middel — lege actieplek zegt "geen ander signaal" terwijl er één geparkeerd staat (in werkelijkheid al besloten).
2. Middel — "wat leverde het op" bij een verworpen actie.
3. Middel — print pagina 1 (afkap, overloop, labels zonder tekst, losse kop).
4. Middel/laag — sale-bewijs: 62 rijen op bron gesorteerd, nieuwe afprijzingen niet te onderscheiden.
5. Laag — definitie "per stuk" geldt in de code niet voor sale-bedreigingen.
6. Laag — eerste week "0 in · 0 uit" zonder "geen meting".
7. Laag — bronfilter blijft hangen na bewijs + handmatige groepswissel; geen reset-knop.
8. Laag — mobiel: knoppen kaart 1 onder de vouw.
9. Laag — tikdoelen: ranglinks 18×18; knoppen 28–33 px op 768 px.
10. Laag — "Wis besluiten" zonder bevestiging.
11. Laag — bannerlink dood onder file://.
12. Laag — explorer met prijskolommen: linkkolom buiten de kaart op 1440 px.
13. Laag — tooltip bij focus buiten beeld wordt door scroll gesloten.

## Overig
Heatmapkolommen even breed; koppen h1 → h3; opvolging onder de tegels of inklapbaar; "Waarom" en "Geparkeerd"
samenvoegen; mobiele pagina 16 schermen (verdieping inklappen); lege kaart in rustige weken oogt onaf;
prijspunten van nieuwe artikelen bij uitbouw-signaal.
