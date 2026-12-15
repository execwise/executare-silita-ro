#!/usr/bin/env python3
"""Generează fișierele derivate din sursele JSON ale repo-ului.

Din date/glosar.json și date/termene.json produce:
  date/glosar.csv, date/termene.csv, ghid/glosar.md
și actualizează tabelul din ghid/02-termene.md, între markerii
<!-- termene:start --> și <!-- termene:end -->.

Verifică și că fiecare intrare are toate câmpurile, că data verificării
are forma AAAA-LL-ZZ și că fișierele din index.json există.

Rulare, din rădăcina repo-ului:  python3 scripts/build.py
Doar biblioteca standard Python 3.
"""

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATE = ROOT / "date"
GHID = ROOT / "ghid"

LUNI = ["ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie",
        "august", "septembrie", "octombrie", "noiembrie", "decembrie"]

GLOSAR_CAMPURI = ["id", "termen", "sinonime", "definitie", "definitie_en",
                  "temei", "sursa_url", "verificat_la"]
TERMENE_CAMPURI = ["id", "termen", "durata", "de_cand_curge", "temei",
                   "observatii", "sursa_url", "verificat_la"]
# Câmpurile care pot fi șiruri goale (restul trebuie completate).
PERMIS_GOL = {"sinonime", "observatii"}

MARKER_START = "<!-- termene:start -->"
MARKER_END = "<!-- termene:end -->"


def incarca(nume):
    with open(DATE / nume, encoding="utf-8") as f:
        return json.load(f)


def verifica(intrari, campuri, nume):
    erori = []
    ids = set()
    for i, intrare in enumerate(intrari, start=1):
        eticheta = f"{nume} #{i} ({intrare.get('id', '?')})"
        extra = set(intrare) - set(campuri)
        if extra:
            erori.append(f"{eticheta}: câmpuri necunoscute {sorted(extra)}")
        for camp in campuri:
            if camp not in intrare:
                erori.append(f"{eticheta}: lipsește câmpul „{camp}”")
                continue
            val = intrare[camp]
            if camp == "sinonime":
                if not isinstance(val, list) or not all(
                        isinstance(x, str) and x.strip() for x in val):
                    erori.append(f"{eticheta}: „sinonime” trebuie să fie listă de texte")
            elif not isinstance(val, str):
                erori.append(f"{eticheta}: „{camp}” trebuie să fie text")
            elif not val.strip() and camp not in PERMIS_GOL:
                erori.append(f"{eticheta}: câmpul „{camp}” e gol")
        if intrare.get("id") in ids:
            erori.append(f"{eticheta}: id duplicat")
        ids.add(intrare.get("id"))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(intrare.get("id", ""))):
            erori.append(f"{eticheta}: id care nu e slug ASCII")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(intrare.get("verificat_la", ""))):
            erori.append(f"{eticheta}: verificat_la nu are forma AAAA-LL-ZZ")
        if not str(intrare.get("sursa_url", "")).startswith("https://execwise.ro/"):
            erori.append(f"{eticheta}: sursa_url nu e o pagină execwise.ro")
    return erori


def scrie_csv(cale, intrari, campuri):
    with open(cale, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(campuri)
        for intrare in intrari:
            rand = []
            for camp in campuri:
                val = intrare[camp]
                rand.append("; ".join(val) if isinstance(val, list) else val)
            w.writerow(rand)


def data_ro(iso):
    a, l, z = iso.split("-")
    return f"{int(z)} {LUNI[int(l) - 1]} {a}"


def escape_celula(text):
    return text.replace("|", "\\|").replace("\n", " ")


def genereaza_glosar(intrari):
    cea_mai_noua = max(i["verificat_la"] for i in intrari)
    rand = [
        "# Glosar de executare silită",
        "",
        f"Actualizat la {data_ro(cea_mai_noua)} · ExecWise",
        "",
        "Glosarul explică, în limbaj de birou, termenii pe care îi folosește un executor "
        "judecătoresc în executarea silită: de la titlul executoriu până la distribuirea sumelor. "
        "Fiecare definiție are articolul din Codul de procedură civilă sau din Legea nr. 188/2000.",
        "",
        "Fișierul este generat din [date/glosar.json](../date/glosar.json) cu "
        "`python3 scripts/build.py`. Nu îl modificați de mână.",
        "",
        "## Ce termeni explică glosarul?",
        "",
        f"Glosarul explică {len(intrari)} termeni de lucru din executarea silită, în ordine alfabetică, "
        f"de la {intrari[0]['termen'].lower()} până la {intrari[-1]['termen'].lower()}. "
        "Fiecare definiție are articolul din Codul de procedură civilă sau din Legea nr. 188/2000 "
        "pe care se sprijină și, acolo unde există, trimite la pagina de pe execwise.ro care detaliază subiectul.",
        "",
    ]
    rand += [f"- {i['termen']}" for i in intrari]
    rand.append("")
    for i in intrari:
        rand += [
            f"## Ce înseamnă „{i['termen'].lower()}”?",
            "",
            i["definitie"],
            "",
            f"Temei: {i['temei']}.",
            "",
        ]
        if i["sinonime"]:
            rand += [f"Se mai spune: {', '.join(i['sinonime'])}.", ""]
        rand += [f"Pe execwise.ro: <{i['sursa_url']}>", ""]
    rand += [
        "## În aplicație",
        "",
        "Termenii din glosar apar în dosarele din ExecWise: termenele de perimare se calculează "
        "pe fiecare dosar, iar actele rezultate se completează din datele dosarului. "
        "Executorul le verifică și decide.",
        "",
        "Glosarul pe site: <https://execwise.ro/ghiduri/glosar-executare-silita>",
        "",
    ]
    return "\n".join(rand)


def genereaza_tabel_termene(intrari):
    rand = [
        "| Termen | Durată | De când curge | Temei | Observații |",
        "| --- | --- | --- | --- | --- |",
    ]
    for i in intrari:
        rand.append("| " + " | ".join(escape_celula(i[c]) for c in
                    ["termen", "durata", "de_cand_curge", "temei", "observatii"]) + " |")
    return "\n".join(rand)


def actualizeaza_termene_md(intrari):
    cale = GHID / "02-termene.md"
    text = cale.read_text(encoding="utf-8")
    if MARKER_START not in text or MARKER_END not in text:
        sys.exit(f"EROARE: lipsesc markerii {MARKER_START} / {MARKER_END} în {cale}")
    inainte, rest = text.split(MARKER_START, 1)
    _, dupa = rest.split(MARKER_END, 1)
    nou = f"{inainte}{MARKER_START}\n{genereaza_tabel_termene(intrari)}\n{MARKER_END}{dupa}"
    cale.write_text(nou, encoding="utf-8")


def verifica_index():
    erori = []
    cale = ROOT / "index.json"
    if not cale.exists():
        return ["index.json lipsește"]
    with open(cale, encoding="utf-8") as f:
        index = json.load(f)
    for fisier in index.get("fisiere", []):
        for camp in ("cale", "titlu", "descriere", "pagina_execwise"):
            if not fisier.get(camp):
                erori.append(f"index.json: {fisier.get('cale', '?')} nu are „{camp}”")
        if fisier.get("cale") and not (ROOT / fisier["cale"]).exists():
            erori.append(f"index.json: fișierul {fisier['cale']} nu există")
    return erori


def main():
    glosar = incarca("glosar.json")
    termene = incarca("termene.json")

    erori = verifica(glosar, GLOSAR_CAMPURI, "glosar.json")
    erori += verifica(termene, TERMENE_CAMPURI, "termene.json")
    if erori:
        print("Verificarea a eșuat:")
        for e in erori:
            print("  -", e)
        sys.exit(1)

    scrie_csv(DATE / "glosar.csv", glosar, GLOSAR_CAMPURI)
    scrie_csv(DATE / "termene.csv", termene, TERMENE_CAMPURI)
    (GHID / "glosar.md").write_text(genereaza_glosar(glosar), encoding="utf-8")
    actualizeaza_termene_md(termene)

    erori_index = verifica_index()
    if erori_index:
        print("Index:")
        for e in erori_index:
            print("  -", e)
        sys.exit(1)

    print(f"OK: {len(glosar)} termeni în glosar, {len(termene)} termene.")
    print("Generate: date/glosar.csv, date/termene.csv, ghid/glosar.md, tabelul din ghid/02-termene.md")


if __name__ == "__main__":
    main()
