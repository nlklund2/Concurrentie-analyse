# Changelog v6 — Maandagcockpit

Basis: v5. Alle wijzigingen komen 1-op-1 uit `../v5/REVIEW.md` (score 8,6; done = nee).
Datacontract en signaaldrempels zijn ongewijzigd. Nieuw is één cockpitregel voor het voorstel (zie Definities → "Voorstel en opties").

## Top-3 uit de review

| # | Wat | Waarom |
|---|-----|--------|
| 1 | **Elke actie is een voorstel, geen keuzemenu.** De regelmotor kiest één optie en zegt waarom; twee alternatieven staan als keuzeknoppen op de kaart. Titel is een opdracht ("Tegenactie op €5,99 in dames / ondergoed"), geen vraag. Akkoord legt de gekozen optie vast; status, besluitenlog en opvolging tonen "keuze: …" en melden als van het voorstel is afgeweken. | Review: "volgen, actieprijs of vasthouden" is geen besluit, en het log wist niet wat er gekozen was. |
| 2 | **Eerste scherm ingekort.** "Voor ons" is één regel met de index en de eigen beweging als feit ("Let op: onze eigen sale-druk daalde 35,6% → 13,0%"). Prijspunten van de concurrent staan onder Onderbouwing en achter "Bekijk artikelen". Kerncijfers staan weer volledig boven de vouw (onderrand 867 px op 1440×900). Mobiel: voorstel, opties en knoppen van actie 1 volledig in beeld (knoppen eindigen op 745 van 844 px). | Review: 567 woorden in de exec-laag; knoppen van actie 1 half buiten beeld op 390 px. |
| 3 | **Heatmap, print en chips afgewerkt.** Heatmap: aantal (n) in een eigen kolom, bronstip boven de naam. Print: chips en labels op tekstgrootte, kerncijfers breken niet meer af, legenda-vakjes gekleurd, besluitstatus en gekozen optie op de kaart, definities leesbaar (8 px) als bijlage op een eigen pagina. Niet-gekozen bronchips: volle tekstkleur met gestippelde rand en open stip i.p.v. 55% dekking. | Review: n viel achter de eerste cel, print was slordig na pagina 1, chipcontrast ± 2,8:1. |

## Voorstelregels (vast, uitlegbaar)

| Signaal | Voorstel | Alternatieven |
|---------|----------|---------------|
| Prijsverlaging, eerste week | Tijdelijke actieprijs op ons drukste prijspunt t/m zondag | Structureel volgen · Vasthouden |
| Prijsverlaging, ≥ 2 weken | Structureel volgen | Actieprijs · Vasthouden |
| Sale, prijsindex < 70 | Tijdelijke tegenactie op ons drukste prijspunt | Ook tweede prijspunt · Afwachten |
| Sale, prijsindex ≥ 70 | Eén week afwachten | Tegenactie (1 of 2 prijspunten) |
| Uitbouw, ≥ 2 weken op rij | Instroom vervroegen | Bijkopen op instroomprijspunt · Afwachten |
| Uitbouw, eerste week | Eén week afwachten | Vervroegen · Bijkopen |
| Sanering / vrij veld / bodem omhoog | Zichtbaarheid geven resp. prijsruimte toetsen | Uitbreiden · Afwachten |

Marge-effect is niet gekoppeld (geen databron); dat staat in de definitie en in de optietekst.

## Overige punten uit de review

- **Deeplink reproduceert het bewijs**: bronfilter, "alleen nieuw afgeprijsd" en prijsband staan in de URL (31 rijen na klik = 31 na herladen).
- **Mobiel**: explorer-filters inklapbaar ("Filters (2 actief)"), bewijstabel toont vorige prijs, voor-prijs en Δ zonder scrollen; brontabel als kaartjes met labels.
- **Vertrouwen**: kolom "Ok in weken" met een strip per bron (bv. 7/8). Action-notitie volgt de tekst van de kwaliteitspoort ("78 van 131 vermeldingen volgens de bron zelf (<95%)").
- **Tikdoelen**: onder 1100 px navigatie, links, ⓘ en sorteerknoppen ≥ 40 px; "Waarom deze drie?" ook.
- **Kleine teksten**: "onze laagste actuele prijs"; "geen akkoord-acties om op te volgen" i.p.v. "0 van 0"; "Wat"-rij blijft, eigen beweging is een feit in plaats van een label.
- **Afwerking**: focusring op `summary`, kopcommentaar en voettekst op v6, knop "Wis onthouden eigenaren".

## Getest

- 0 console-/paginafouten, geen horizontale scroll (desktop 1440, mobiel 390, donker), laadtijd ± 0,3 s.
- Alle 8 weken, optie kiezen → akkoord → log en opvolging, verwerpen, herzien, toetsenbordfocus, bewijs (31 / 29 / 10 rijen), deeplink na herladen, print (5 pagina's: besluit · signalen · verdieping · vertrouwen + log · definities), live-adapter (zelfde inhoud als demo, terugval op demo zonder login).

## Niet gewijzigd / open

- Eén bestand van ± 150 kB met lange regels: bewust geen build-stap (zelfde stack als het live dashboard).
- Eigenaren zijn rollen tot de gebruiker namen invult; besluiten staan per browser (localStorage).
- Geen omzet- of margedata: impact = geraakte eigen artikelen en aandeel assortiment.
- De voorsteldrempel (index 70) en "2 weken" zijn cockpitregels en moeten met inkoop worden gekalibreerd op echte data.
