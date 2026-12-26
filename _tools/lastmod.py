"""lastmod.py: даты последней правки страниц из git — в _data/lastmod.json для sitemap.xml; языковые версии (одинаковый group) — в _data/versions.json.

Запускать после коммита страниц, перед публикацией. Страница без записи в git даты не получает.
"""
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

W = Path(__file__).resolve().parent.parent
log = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--format=@%cs", "--name-only", "--", "*index.html"],
                     cwd=W, capture_output=True, check=True, encoding="utf-8").stdout
dates, day = {}, ""
for line in log.splitlines():
    if line.startswith("@"):
        day = line[1:]
    elif line and (W / line).exists():
        dates.setdefault("/" + line.removesuffix("index.html"), day)
common = max(set(dates.values()), key=list(dates.values()).count)
short = {"all": common, **{u: d for u, d in dates.items() if d != common}}  # all — день большинства страниц, остальные поимённо
(W / "_data" / "lastmod.json").write_text(json.dumps(short, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
groups = defaultdict(list)
for f in sorted(W.rglob("index.html")):
    head = f.read_text(encoding="utf-8").split("\n---\n")[0]
    group, lang = (re.search(rf'^{k}: "?([^"\n]+?)"?$', head, re.M) for k in ("group", "lang"))
    if group and lang:
        groups[group[1]].append({"lang": lang[1], "url": "/" + f.relative_to(W).as_posix().removesuffix("index.html")})
groups = {g: v for g, v in groups.items() if len(v) > 1}
(W / "_data" / "versions.json").write_text(json.dumps(groups, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
print("страниц с датой:", len(dates), "| групп с языковыми версиями:", len(groups))
