# Changelog v7 — Maandagcockpit

Basis: v6. Extra fixronde op verzoek van de eigenaar, buiten de afgesproken zes versies.
Scope: de drie zwaarste punten uit `../v6/REVIEW.md`. Verder niets gewijzigd.

| # | Wat | Waarom |
|---|-----|--------|
| 1 | **Het voorstel noemt een doelprijs.** "Tijdelijke actieprijs €4,99 (−17%) op ons prijspunt €5,99 (38 art.), do 10-12 t/m zo 20-12." Titel en keuzeknop tonen "€5,99 → €4,99" in plaats van "op €5,99". De toelichting zegt waar het percentage vandaan komt ("−17% is het gat van deze week, index 75 → 62") en weegt de eigen beweging ("onze eigen actie liep net af: dit verlengt haar op één prijspunt"). Deadline en looptijd kloppen: besluit woensdag, ingang donderdag, t/m zondag van de week erna. | Review: "tegenactie op €5,99" zonder diepte is niet uitvoerbaar, de titel las als een actieprijs ván €5,99, en de deadline (vrijdag) viel ná de start van de actie. |
| 2 | **Mixeffect-toets ook op terStal.** Verschuift onze mediaan per stuk zonder eigen prijswijzigingen (`price_events`), dan heet dat mixeffect. De index per stuk is gesplitst: "per stuk 65 → 57 door KiK; de rest tot 47 is onze eigen mix, geen prijswijziging". | Review: de kaart noemde een eigen prijsbeweging terwijl wij nul prijzen wijzigden. |
| 3 | **Bewijs onbezet veld sluit.** "Bekijk artikelen" toont alleen de eigen artikelen ín het gat (strikt tussen de twee prijspunten), gelijk aan het aantal op de kaart; ook na herladen van de link. | Review: kaart zei 17, klik toonde 40 omdat de randprijzen meetelden. |

## Doelprijsregel (vast, uitlegbaar)

Actieprijs = ons prijspunt × (index nu ÷ index vorige week), afgerond op ,49 of ,99.
Dat is precies het gat dat deze week ontstond; geen marge-aanname. Staat in Definities → "Voorstel en opties".

## Bijvangst

- Prijsband in een deeplink bleef in v6 niet staan na herladen; hersteld.

## Getest

- 0 console-/paginafouten, geen horizontale scroll (desktop 1440, mobiel 390, donker), laadtijd ± 0,3–0,5 s.
- Kerncijfers boven de vouw (onderrand 867 px op 1440×900); mobiel knoppen actie 1 op 744 van 844 px.
- Bewijs: 31 / 29 / 10 rijen (acties wk 50), 18 rijen onbezet veld (wk 45) = aantal op de kaart, ook na herladen.
- Alle weken, besluitflow, print (5 pagina's), live-adapter met terugval op demo.

## Niet opgepakt (blijft open uit review v6)

- Kop concludeert nog niet ("KiK zet prijsdruk op ondergoed").
- Gekozen optie van vorige week komt niet terug in het nieuwe voorstel.
- Eerste scherm blijft dicht; print heeft halflege pagina's; horizontale scroll op 360 px.
