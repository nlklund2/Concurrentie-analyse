# Changelog v8 — Maandagcockpit

Basis: v7. Tweede extra ronde op verzoek van de eigenaar, buiten de afgesproken zes versies.
Scope: alleen de doelprijsregel (punt 1 uit `../v7/REVIEW.md`). Verder niets gewijzigd.

| # | Wat | Waarom |
|---|-----|--------|
| 1 | **Gat en afronding staan apart.** De kaart zegt eerst hoe groot het gat is ("Gat −13% per artikel") en dan wat de afronding doet ("€5,49 blijft binnen het gat", −8%). De onderbouwing toont de som: €5,99 × (1 − 13%) = €5,24, naar boven afgerond op €5,49. | Review: v7 noemde "−17% is het gat" terwijl het gat −13% was; de 17% kwam uit de afronding. Een rekenfout op de besluitregel. |
| 2 | **Gat = de prijsdaling van de concurrent zelf.** Mediaan van de concurrent nu ÷ vorige week, niet meer de indexverhouding. | De index beweegt ook door onze eigen mix; dat deel hoort niet in een prijsvoorstel. |
| 3 | **Multipackgroepen: per stuk telt mee.** In groepen met multipacks geldt de kleinste daling van per artikel en per stuk. Dames / ondergoed: −3% per stuk in plaats van een gat op artikelprijs. | Review: de doelprijs stond op artikelbasis terwijl de groep per stuk vergeleken wordt. |
| 4 | **Afronden naar boven, nooit dieper dan het gat.** Prijspunten zijn ,49 en ,99. Is het gat kleiner dan één prijsstap, dan stelt de cockpit de kleinste stap voor en zegt dat erbij. | "Dichtstbijzijnde prijspunt" gaf een schijnbare gelijkstand (€5,24 tussen €4,99 en €5,49) en kon dieper gaan dan nodig. |
| 5 | **Deadline zegt wat hij is.** "wo 09-12 · ingang do". | Review: "besluit; ingang do" las als twee data. |

## Doelprijsregel (vast, uitlegbaar)

1. Gat = mediaan concurrent nu ÷ vorige week − 1. Met multipacks: de kleinste daling van per artikel en per stuk.
2. Doelprijs = ons prijspunt × (1 + gat), naar boven afgerond op ,49 of ,99.
3. Levert dat geen verlaging op, dan de kleinste prijsstap, met de melding dat het gat kleiner is dan één stap.

Staat in Definities → "Voorstel en opties". Uitkomst wk 50:

| Actie | Gat | Som | Voorstel |
|-------|-----|-----|----------|
| 1 · KiK sale, dames / ondergoed | −3% per stuk | kleiner dan één stap | €5,99 → €5,49 (−8%) |
| 2 · KiK prijs, heren / ondergoed | −13% per artikel | €5,99 × 0,87 = €5,24 | €5,99 → €5,49 (−8%) |

## Getest

- 0 console-/paginafouten, geen horizontale scroll (desktop 1440, mobiel 390, donker), laadtijd ± 0,3 s.
- Kerncijfers boven de vouw, zonder marge (onderrand 900 px op 1440×900; v7: 867). Mobiel knoppen actie 1 op 725 van 844 px.
- Bewijs 31 / 10 rijen, onbezet veld 18 rijen ook na herladen, print 5 pagina's, live-adapter met terugval op demo.

## Niet opgepakt / open

- De regel is een cockpitregel; niet met inkoop getoetst en zonder margedata.
- Overige punten uit review v7 (kop concludeert niet, vorige keuze komt niet terug, dicht eerste scherm, print, 360 px).
