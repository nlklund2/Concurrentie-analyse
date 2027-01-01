# Breed assortiment, fase 1: terStal, Zeeman en Wibra (01-01-2027)

**Besluit eigenaar:** naast ondermode ook de overige mode meten bij terStal, Zeeman en Wibra.
Fase 2 (HEMA, KiK, Action, daarna C&A en Primark) volgt pas na 3 à 4 goede weken.

## Meting

terStal en Zeeman zijn live gemeten met de nieuwe code (proefrun zonder database). Wibra is
doorgerekend op de ruwe data van W53: daar kwam de hele catalogus al binnen.

| Bron | Kern W53 | Kern nieuw | Totaal nieuw | Tellercontrole | Duur |
|---|---:|---:|---:|---:|---|
| terStal | 421 | 665 | 2.450 | 99% | 1:48 (was ±18,5 min) |
| Zeeman | 1.011 | 979 | 2.157 | 98% | 1:11 via HTTP; via Firecrawl langer |
| Wibra | 115 | 115 | 266 | n.v.t. | ongewijzigd |

Controle op sleutels: alle 421 kernartikelen van terStal uit W53 komen met dezelfde sleutel
terug, zonder prijsverschillen. Van Zeeman kwamen er 973 van de 1.011 terug, één daarvan buiten de
kern. De mapping levert voor de andere vijf bronnen met data exact dezelfde kern op als voorheen;
KiK had in W53 geen data en is dus niet getoetst.

## Meetbreuk terStal

De ondermode van terStal springt van 421 naar ±665. Dat is dekking, geen uitbreiding: de
oude route via productpagina's zag ruim een derde niet, vooral sokken. De mediaan verschuift mee (dames/sokken
€ 4,99 → € 3,99, dames/nachtmode € 18,99 → € 15,99), en daarmee ook de **prijsindex van alle
concurrenten** in die groepen. Vergelijk de index van vóór en na de breuk dus niet.

Rapport, weekmail en dashboard laten verschillen over de breuk heen weg voor terStal. De
datum staat op **11-01-2027** (`meetbreuk` in `retailers.yml`, `MEETBREUK` in
`dashboard/index.html`). Gaat de eerste brede run in een andere week live, pas dan beide aan.

## Kosten en duur

- Firecrawl: Zeeman van 48 naar ±104 pagina's per week als de bron alleen via Firecrawl
  binnenkomt, dus ±56 credits per week (±240 per maand) extra. Wibra en terStal: 0 extra.
- Weekrun: twee parallelle jobs (`direct` en `firecrawl`), daarna één rapportjob. Bronnen die
  Firecrawl kunnen gebruiken blijven na elkaar lopen.

## Bekende beperkingen

- Artikelen uit een brede Zeeman-categorie tellen nooit als ondermode, zodat de lopende reeks niet
  optilt. Singlets onder dameskleding staan dus bij shirts & tops.
- Sneakersokken, tennissokken en footies vallen bij Zeeman, Wibra en Primark nog buiten de kern
  (±60 artikelen). Rechtzetten verschuift die reeksen en vraagt dus een eigen meetbreuk.
- De weekrun met parallelle jobs is vóór livegang niet tegen de productiedatabase getest.
