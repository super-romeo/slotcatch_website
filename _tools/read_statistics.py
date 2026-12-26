"""Файл Еврокомиссии «Visa statistics for consulates» (xlsx) → строки jsonl для задания upsert, таблица schengen_consulates.

python -I _tools/read_statistics.py <файл.xlsx> <год> <куда.jsonl>; page и no_page_reason потом проставит
consulate_pages.py: загрузить эти строки в базу, поправить YEAR и год в текстах, запустить его и загрузить его ответ.
"""
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as E

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
z = zipfile.ZipFile(sys.argv[1])
strings = ["".join(t.text or "" for t in si.iter(M + "t")) for si in E.fromstring(z.read("xl/sharedStrings.xml"))]


def column(ref):
    n = 0
    for c in re.match(r"[A-Z]+", ref)[0]:
        n = n * 26 + ord(c) - 64
    return n - 1


rows = []
for r in E.fromstring(z.read("xl/worksheets/sheet2.xml")).iter(M + "row"):
    row = {}
    for c in r:
        v = c.find(M + "v")
        if v is not None:
            row[column(c.get("r"))] = strings[int(v.text)] if c.get("t") == "s" else v.text or ""
    rows.append(row)
head = {i: rows[0].get(i, "").strip() for i in (0, 1, 2, 8, 9, 13)}
want = {0: "Schengen State", 1: "Country where consulate is located", 2: "Consulate", 8: "Uniform visas applied for", 9: "Total uniform visas issued", 13: "Uniform visas not issued"}
for i, w in want.items():
    assert head[i].startswith(w), f"столбец {i}: ждали «{w}», стоит «{head[i]}»"
out = []
for r in rows[1:]:
    name = [str(r.get(i, "")).strip() for i in (0, 1, 2)]
    if all(name) and "otal" not in name[0]:
        a, b, c = (int(float(r.get(i) or 0)) for i in (8, 9, 13))
        out.append(dict(state=name[0], country=name[1], city=name[2], year=int(sys.argv[2]), applied=a, issued=b, refused=c, page="", no_page_reason="страницы ещё не собраны"))
Path(sys.argv[3]).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out), encoding="utf-8")
print(len(out))
