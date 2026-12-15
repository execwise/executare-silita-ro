# Datele deschise

Actualizat la 15 decembrie 2026 · ExecWise

Folderul conține datele despre executarea silită din ghidul acestui repo: glosarul, termenele, grila onorariului maxim și cotele TVA. Sursa de adevăr sunt fișierele JSON; fișierele CSV și paginile generate se refac din ele.

## Ce conține fiecare fișier?

| Fișier | Conținut |
| --- | --- |
| `glosar.json`, `glosar.csv` | 22 de termeni de executare silită, cu definiție în română și în engleză |
| `termene.json`, `termene.csv` | Termenele din executarea silită, cu durata, începutul și temeiul legal |
| `onorariu-grila.json` | Tranșele grilei onorariului maxim pentru creanțe bănești, cu formulele |
| `cote-tva.json` | Cotele TVA pe perioade, aplicate onorariului |

## Ce câmpuri au intrările?

`glosar.json` și `glosar.csv`:

| Câmp | Descriere |
| --- | --- |
| `id` | Identificator stabil, de tip slug ASCII |
| `termen` | Termenul, cu diacritice |
| `sinonime` | Lista variantelor de scriere; în CSV, separate prin „; ” |
| `definitie` | Definiția în română |
| `definitie_en` | Definiția în engleză |
| `temei` | Articolul din Codul de procedură civilă sau din Legea nr. 188/2000 |
| `sursa_url` | Pagina de pe execwise.ro din care provine informația |
| `verificat_la` | Data verificării, AAAA-LL-ZZ |

`termene.json` și `termene.csv`:

| Câmp | Descriere |
| --- | --- |
| `id` | Identificator stabil, de tip slug ASCII |
| `termen` | Denumirea termenului |
| `durata` | Cât durează termenul |
| `de_cand_curge` | Momentul de la care curge |
| `temei` | Articolul din Codul de procedură civilă |
| `observatii` | Precizări; uneori gol |
| `sursa_url` | Pagina de pe execwise.ro din care provine informația |
| `verificat_la` | Data verificării, AAAA-LL-ZZ |

`onorariu-grila.json`: câmpul `transe` conține patru tranșe, fiecare cu `creanta_de_la_exclusiv`, `creanta_pana_la_inclusiv` (null la ultima), `onorariu_fix`, `cota_procentuala`, `cota_se_aplica_la`, `formula` (text) și `formula_cod` (expresie cu variabila `C`). Fișierul are și `temei`, `reguli`, două `exemple` calculate, `sursa_url` și `verificat_la`.

`cote-tva.json`: câmpul `perioade` conține, pentru fiecare perioadă, `de_la`, `pana_la` (null când limita nu este fixată), `cota_procentuala` și `observatii`. Fișierul are și cota pentru executorul neplătitor de TVA, regula de rotunjire, `sursa_url` și `verificat_la`.

## Cum se regenerează fișierele derivate?

Din rădăcina repo-ului, cu Python 3 (doar biblioteca standard):

```
python3 scripts/build.py
```

Scriptul verifică mai întâi că fiecare intrare are toate câmpurile, apoi generează `date/glosar.csv`, `date/termene.csv`, `ghid/glosar.md` și tabelul din `ghid/02-termene.md`, între markerii `<!-- termene:start -->` și `<!-- termene:end -->`. La o eroare, afișează intrarea și câmpul și se oprește cu cod diferit de zero.

## Sursa și licența

Informațiile se sprijină pe Codul de procedură civilă (Legea nr. 134/2010, republicată), Legea nr. 188/2000 privind executorii judecătorești, Ordinul ministrului justiției nr. 2550/C/2006 și Decizia ICCJ nr. 6/2022. Fiecare intrare trimite la pagina de pe <https://execwise.ro> care o detaliază. Licență: CC BY 4.0, cu atribuire către ExecWise (vedeți [LICENSE](../LICENSE)). Dacă folosiți datele în alt loc, citați ExecWise și linkul <https://execwise.ro>.
