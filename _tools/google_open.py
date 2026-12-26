"""google_open.py: какие массовые страницы открыты Google — в _data/google_open.yml (ключи group).

python _tools/google_open.py [сколько страниц | all; по умолчанию all — слово Владельца 26.12.2026 «Делай все сейчас»]
Остальным массовым страницам (mass: true) head.html ставит googlebot noindex, карта сайта их не называет; Яндекс и Bing видят всё.
Порядок: оглавления, одиночные страницы с выгодой от 3 в passport_extra.py, затем визовые страницы консульств по числу заявлений.
Материковый Китай пропущен: Google там закрыт. Открытое остаётся открытым: список только дополняется до нужного числа. Открыть следующую часть — запустить с большим числом
после сборщиков страниц. Очереди (QUEUE в consulate_pages.py) числом не открываются: ловить там нечего; all открывает и их — текст там честный.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

from consulate_pages import QUEUE
from passport_extra import EXTRA

W = Path(__file__).resolve().parent.parent
ALL = sys.argv[1:] in ([], ["all"])
LIMIT = 10**9 if ALL else int(sys.argv[1])
CHINA = set("beijing shanghai guangzhou chengdu wuhan shenyang chongqing shenzhen hangzhou jinan nanjing xian xi-an changsha kunming fuzhou".split())
pages, applied = defaultdict(list), {}
for p in W.rglob("index.html"):
    text = p.read_text(encoding="utf-8")
    group = re.search(r'^group: "?([^"\n]+)', text, re.M)
    if "\nmass: true\n" not in text or not group or "_site" in p.parts:
        continue
    path = p.relative_to(W).parent.as_posix()
    pages[group[1]].append(path)
    n = re.search(r"([\d,]+) applications in 2025\.", text.split("\n---\n")[0])
    if n and path.startswith("en/") and path.split("/")[1] not in CHINA and path not in QUEUE:
        applied[group[1]] = int(n[1].replace(",", ""))
scarce = [f"{x[1]}_{x[0]}".replace("-", "_") for x in sorted(EXTRA, key=lambda x: -x[13]) if x[13] >= 3]
hubs = sorted(g for g in pages if g.endswith("_hub"))
LIST = W / "_data" / "google_open.yml"
before = re.findall(r"^- (\S+)", LIST.read_text(encoding="utf-8"), re.M) if LIST.exists() else []
chosen = [g for g in before if g in pages]
count = sum(len(pages[g]) for g in chosen)
for g in dict.fromkeys(hubs + scarce + sorted(applied, key=lambda g: -applied[g]) + (sorted(pages) if ALL else [])):
    if g in pages and g not in chosen and count + len(pages[g]) <= LIMIT:
        chosen.append(g)
        count += len(pages[g])
LIST.write_text("# пишет _tools/google_open.py; руками не править; all — открыто всё\n" + ("- all\n" if ALL else "".join(f"- {g}\n" for g in chosen)), encoding="utf-8", newline="\n")
print("открыто страниц", count, "| оглавлений", len(hubs), "| с нехваткой", sum(g in chosen for g in scarce), "| консульств", sum(g in chosen for g in applied), "| массовых всего", sum(map(len, pages.values())))
print("без страницы:", [g for g in scarce if g not in pages])
print("консульства:", [(g, applied[g]) for g in chosen if g in applied])
