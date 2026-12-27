# Changelog v5 — Maandagcockpit

Basis: v4. Alle wijzigingen komen 1-op-1 uit `../v4/REVIEW.md` (score 8,7; done = nee).
Datacontract, drempels en regelmotor zijn ongewijzigd, tenzij hieronder genoemd.

## Top-3 uit de review

| # | Wat | Waarom |
|---|-----|--------|
| 1 | **Acties noemen de prijspunten.** Prijs: "KiK: 22× €4,49 → €3,89, 7× €4,99 → €4,29. Wij: €5,99 (16 art.) en €8,99 (9 art.)". Sale: welke artikelen nieuw afgeprijsd zijn en op welke eigen prijspunten de tegenactie moet. Uitbouw: op welke prijzen de concurrent instroomt en hoeveel onder onze laagste prijs. | Review: actie was een richting, geen besluit. De inkoper moet zonder doorklikken weten óp welke prijs hij beslist. |
| 2 | **Bewijs sluit op het signaal.** "Bekijk artikelen" filtert bij sale op `promo_start` van alleen de concurrent (31 rijen = 31 in de actietekst), bij prijs op de 29 verlaagde artikelen, bij uitbouw op de 10 nieuwe. Explorer toont bij prijswijziging vorige prijs en Δ; chip "alleen nieuw afgeprijsd deze week ✕" en knop "Wis filters". | Review: het aantal in de kaart en het aantal in de tabel liepen uiteen; dat kost vertrouwen. |
| 3 | **Besluitlogica uitgelegd.** Een kans waarover al besloten is komt niet terug als actie: de lege kaart zegt "al besloten wk X: akkoord/verworpen", de signalentabel tagt hem zo, en een verworpen besluit krijgt "opnieuw wegen?". "Waarom deze drie?" staat inklapbaar bij Geparkeerd. | Review: onduidelijk waarom een zichtbaar signaal geen actie werd. |

## Analytische juistheid

- Sale-bedreiging vereist nu ook een per-stuk-index < 95; anders heet het "verpakkingseffect" en is het geen bedreiging. Definitie aangepast.
- In-/uitstroomtegel in de eerste week: "–" met "eerste week: geen meting" i.p.v. een schijn-nul.
- Mediaangrafiek: alleen bronnen die meetellen, as ingezoomd met gemarkeerde afkap ("as begint bij €3,00"), bron van het signaal dikker en met "€4,49 → €3,74" bij het label. Eén meetlat, kleur volgt de bron.

## Hiërarchie en 60 seconden

- Opvolging vorige week staat onder de kerncijfers; Geparkeerd + "Al besloten" direct onder de drie acties.
- Mobiel: korte feitenregel, eigenaar/impact/deadline bovenaan de kaart, knoppen van actie 1 op het eerste scherm; etalage, explorer, definities en roadmap inklapbaar. Paginahoogte 13.698 → 9.405 px.
- Print: 4 pagina's A4 (besluit · signalen · verdieping · vertrouwen + besluitenlog + definities), grafieken schalen mee.

## Techniek en toegankelijkheid

- Bevestiging bij "Wis besluiten"; tooltip blijft staan bij toetsenbordfocus; focus blijft op de knop na "markeer gedaan".
- Knoppen en ranglinks ≥ 40 px raakvlak onder 1100 px; heatmap met vaste kolombreedte.
- Bannerlink werkt ook vanaf `file://`.

## Getest

- 0 console-/paginafouten, geen horizontale scroll (desktop 1440, mobiel 390, donker), laadtijd ± 0,3 s.
- Alle weken doorlopen, besluiten opslaan/aanpassen/verwerpen, opvolging, toetsenbord, print (4 pagina's), live-adapter (zelfde inhoud als demo, terugval op demo zonder login).

## Niet gewijzigd / open

- Demodata blijft gelabeld (banner, badge, printvoet). Geen nieuwe databronnen.
- Eigenaren zijn rollen; namen vult de gebruiker zelf in (localStorage).
- Omzet-/marge-impact ontbreekt bewust: die data zit niet in de bronnen. Impact = geraakte eigen artikelen en aandeel assortiment.
