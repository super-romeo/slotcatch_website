"""lastmod.py: даты последней правки страниц из git — в _data/lastmod.json для sitemap.xml.

Запускать после коммита страниц, перед публикацией. Страница без записи в git даты не получает.
"""
import json
import subprocess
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
(W / "_data" / "lastmod.json").write_text(json.dumps(dates, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
print("страниц с датой:", len(dates))
