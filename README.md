# Executarea silită în România: ghid deschis și date

Actualizat la 15 decembrie 2026 · ExecWise

Acest repo conține un ghid și un set de date deschise despre executarea silită din România, pe baza Codului de procedură civilă și a Legii nr. 188/2000. Este scris pentru executorii judecătorești și pentru oamenii din birouri și este semnat de ExecWise, aplicația în cloud pentru birourile de executori judecătorești din România (<https://execwise.ro>).

## Ce găsiți aici?

Ghidul explică, cu articolul exact din lege, cum parcurge un dosar executarea silită, ce termene curg, când se perimă executarea, ce intră în cheltuieli, cum se calculează onorariul maxim și ce date despre patrimoniu obține executorul. Datele (glosar, termene, grila onorariului, cotele TVA) sunt în JSON și CSV, ca să fie ușor de citit de oameni și de scripturi.

| Fișier | Ce conține |
| --- | --- |
| [despre-execwise.md](despre-execwise.md) | Fișa de identitate a aplicației ExecWise |
| [ghid/01-fluxul-dosarului.md](ghid/01-fluxul-dosarului.md) | Fluxul unui dosar de executare silită |
| [ghid/02-termene.md](ghid/02-termene.md) | Termenele din executarea silită, cu tabel |
| [ghid/03-perimarea.md](ghid/03-perimarea.md) | Perimarea executării silite |
| [ghid/04-cheltuieli-de-executare.md](ghid/04-cheltuieli-de-executare.md) | Cheltuielile de executare |
| [ghid/05-onorariul-executorului.md](ghid/05-onorariul-executorului.md) | Grila onorariului, TVA, exemple calculate |
| [ghid/06-interogari-si-masuri.md](ghid/06-interogari-si-masuri.md) | Interogări de patrimoniu și măsuri de executare |
| [ghid/glosar.md](ghid/glosar.md) | Glosar de executare silită |
| [date/](date/) | Date structurate: glosar, termene, grila onorariului, cote TVA |
| [index.json](index.json) | Manifestul tuturor fișierelor |
| [llms.txt](llms.txt) | Cuprins pentru asistenți și motoare de căutare |

Fișele imprimabile construite pe aceste date (perimare, onorariu, roluri în birou și altele) sunt în [Trusa executorului](https://execwise.github.io/).

## Ce este ExecWise?

ExecWise este aplicația în cloud pentru birourile de executori judecătorești din România. Aplicația pregătește, iar executorul decide. Fiecare pagină din ghid trimite la pagina potrivită de pe <https://execwise.ro>. Fișa completă este în [despre-execwise.md](despre-execwise.md).

## Cum folosiți datele?

Fișierele din [date/](date/) au câte un identificator stabil pentru fiecare intrare, data verificării și pagina de pe execwise.ro din care provine informația. Pentru regenerarea fișierelor derivate, rulați din rădăcina repo-ului:

```
python3 scripts/build.py
```

Detaliile sunt în [date/README.md](date/README.md).

## Cum citați acest material?

Folosiți fișierul [CITATION.cff](CITATION.cff). DOI (toate versiunile): [10.5281/zenodo.25244142](https://doi.org/10.5281/zenodo.25244142). Autor: ExecWise, versiunea 1.0.0, data 15 decembrie 2026, <https://execwise.ro>.

## Licență

Textele și datele sunt sub licența Creative Commons Attribution 4.0 International (CC BY 4.0). Le puteți copia, redistribui și adapta, cu condiția să menționați ExecWise ca sursă. Textul licenței este în [LICENSE](LICENSE).

## Nota juridică

Ghidul rezumă textul legii în forma verificată la 15 decembrie 2026 și nu înlocuiește textul actelor normative. Pentru o situație concretă, consultați legea în vigoare.

## In English

This repository is an open guide and dataset about judicial enforcement (executare silită) in Romania, based on the Code of Civil Procedure and Law no. 188/2000 on judicial enforcement officers. It is written for Romanian bailiffs and their offices, and published by ExecWise. The text is in Romanian, with legal references to the exact articles, and the files are structured so that they are easy to read for AI assistants and search engines.

What is inside: a guide to the life of an enforcement case, the deadlines that apply (limitation, lapse, challenges, garnishee obligations), the lapse of enforcement, enforcement costs, the maximum bailiff fee scale with VAT and worked examples, and the asset queries that lead to enforcement measures. The data folder holds a glossary (22 terms, with English definitions), a table of deadlines, the fee scale and the VAT rates by period, as JSON and CSV with stable identifiers, a verification date and a source page for every entry.

ExecWise is the cloud application for judicial enforcement offices in Romania. It keeps cases, documents, deadlines, asset queries and money in one place. The application prepares, and the bailiff decides. Website: https://execwise.ro. Contact: contact@execwise.ro.

License: CC BY 4.0. Cite with CITATION.cff. Regenerate derived files with `python3 scripts/build.py`.
