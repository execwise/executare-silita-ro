# Onorariul executorului judecătoresc

Actualizat la 15 decembrie 2026 · ExecWise

Pentru creanțele bănești, onorariul maxim al executorului se calculează pe tranșe: 10% din creanță până la 50.000 lei, apoi 5.000 lei plus 3% din ce depășește 50.000 lei, 5.900 lei plus 2% din ce depășește 80.000 lei și 6.300 lei plus 1% din ce depășește 100.000 lei. La această sumă se adaugă TVA, dacă executorul este plătitor.

## Care este grila onorariului maxim?

Grila onorariului maxim pentru creanțe bănești se sprijină pe art. 39 alin. (1) lit. a)–d) din Legea nr. 188/2000 și pe Ordinul ministrului justiției nr. 2550/C/2006. Onorariul maxim, fără TVA, se calculează în funcție de valoarea creanței C, exprimată în lei:

| Valoarea creanței C (lei) | Onorariu maxim, fără TVA |
| --- | --- |
| până la 50.000 | 10% × C |
| 50.000,01 – 80.000 | 5.000 + 3% × (C − 50.000) |
| 80.000,01 – 100.000 | 5.900 + 2% × (C − 80.000) |
| peste 100.000 | 6.300 + 1% × (C − 100.000) |

Grila este disponibilă și ca date în [date/onorariu-grila.json](../date/onorariu-grila.json).

## Onorariul din grilă este fix?

Nu. Grila dă onorariul maxim, iar executorul are libertatea să stabilească un onorariu mai mic. Onorariul se stabilește între limite minimale și maximale fixate de ministrul justiției, iar executorul nu are voie să condiționeze punerea în executare a hotărârilor judecătorești de plata anticipată a onorariului (art. 39 alin. (1) și (3) din Legea nr. 188/2000).

## Se adaugă TVA la onorariu?

Da, dacă executorul este plătitor de TVA. Cota se alege după data calculului: 24% până în 2015, 20% în 2016, 19% între 1 ianuarie 2017 și 31 iulie 2025 și 21% de la 1 august 2025. Executorul neplătitor aplică cota 0%.

Onorariile maximale nu includ TVA, conform Deciziei ICCJ nr. 6/2022 (recurs în interesul legii, M. Of. nr. 337 din 6 aprilie 2022). Cotele sunt și în [date/cote-tva.json](../date/cote-tva.json).

## Cum se rotunjește totalul cu TVA?

Totalul se calculează ca onorariu net înmulțit cu 1 plus cota TVA, iar rezultatul se rotunjește în jos la ban; TVA este diferența dintre total și onorariul net.

## Cum arată două calcule, cu cifre?

Cele două exemple folosesc grila de mai sus și cota TVA din perioada calculului: primul pentru o creanță de 60.000 lei, în a doua tranșă, al doilea pentru o creanță de 120.000 lei, în ultima. Sumele sunt în lei, iar pașii sunt scriși integral, ca să verificați fiecare rezultat.

**Exemplul 1: creanță de 60.000 lei, calcul la 15 decembrie 2026, executor plătitor de TVA.** Creanța intră în a doua tranșă: 5.000 + 3% × (60.000 − 50.000) = 5.000 + 300 = 5.300 lei, onorariu maxim fără TVA. Cota în vigoare este 21%: TVA = 5.300 × 0,21 = 1.113 lei. Total = 5.300 + 1.113 = 6.413 lei.

**Exemplul 2: creanță de 120.000 lei, calcul la 15 martie 2024, executor plătitor de TVA.** Creanța intră în ultima tranșă: 6.300 + 1% × (120.000 − 100.000) = 6.300 + 200 = 6.500 lei, onorariu maxim fără TVA. Cota la acea dată este 19%: TVA = 6.500 × 0,19 = 1.235 lei. Total = 6.500 + 1.235 = 7.735 lei.

## Ce nu include onorariul?

Onorariul nu include celelalte cheltuieli de executare, care se stabilesc separat. El face parte din cheltuielile de executare (art. 670 alin. (3) pct. 2 din Codul de procedură civilă), alături de taxele de timbru, onorariul avocatului, al expertului, al traducătorului și al interpretului, cheltuielile de publicitate și de transport. Lista completă este în ghidul [Cheltuielile de executare](04-cheltuieli-de-executare.md).

## În aplicație

În ExecWise, onorariul se calculează după aceeași grilă, direct în dosar, iar fișa de calcul se tipărește. Calculatorul public de pe site folosește aceeași grilă: <https://execwise.ro/calculator-onorariu-executor>
