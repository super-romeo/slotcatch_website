"""lists.py: страницы-списки, чтобы до каждой страницы можно было дойти с главной: главная → /<язык>/all/ → /<язык>/<услуга>/ → город.

Запускать после всех сборщиков, до google_open.py и lastmod.py. Пишет страницы с `tool: lists` и _data/lists.json (шаблон direction.html
берёт оттуда ссылку на список своей услуги); имя услуги — list_names.json, нет там — общий кусок заголовков. Услуга — последняя часть адреса; одна страница у услуги — ссылка прямо в /<язык>/all/.
Проверка — check_links.py на собранном сайте.
"""
import json
import re
from collections import Counter, defaultdict
from html import escape
from pathlib import Path

W = Path(__file__).resolve().parent.parent
FIELD = {k: re.compile(rf'^{k}: *"?(.*?)"?$', re.M) for k in ("h1", "service", "lang", "tool")}
# заголовок списка языка, «все города» у списка услуги, «все услуги» — ссылка со страницы направления
WORDS = {
    "en": ("All appointments and exams we help with", "all cities", "All services"),
    "it": ("Tutti gli appuntamenti e gli esami che seguiamo", "tutte le città", "Tutti i servizi"),
    "es": ("Todas las citas y los exámenes con los que ayudamos", "todas las ciudades", "Todos los servicios"),
    "pt": ("Todos os agendamentos e exames em que ajudamos", "todas as cidades", "Todos os serviços"),
    "fr": ("Tous les rendez-vous et examens que nous suivons", "toutes les villes", "Tous les services"),
    "de": ("Alle Termine und Prüfungen, bei denen wir helfen", "alle Städte", "Alle Leistungen"),
    "nl": ("Alle afspraken en examens waarbij wij helpen", "alle steden", "Alle diensten"),
    "ru": ("Все записи и экзамены, с которыми мы помогаем", "все города", "Все услуги"),
    "ar": ("جميع المواعيد والامتحانات التي نساعد فيها", "جميع المدن", "جميع الخدمات"),
    "zh": ("我们协助预约的全部服务和考试", "全部城市", "全部服务"),
    "tr": ("Yardımcı olduğumuz tüm randevular ve sınavlar", "tüm şehirler", "Tüm hizmetler"),
    "he": ("כל התורים והבחינות שאנו מסייעים בהם", "כל הערים", "כל השירותים"),
}
EDGE = set("""a al an and at in the of for to on by with from de del della di da do das dos du des la le les los las el em en em no na nos nas à aux au
 y e et und oder in im am bei beim der die das dem den für zur zum von vom mit pour chez con per il i gli nel nella presso op voor het een van bij
 в во на по для и у с из к до при — – - : , · | في من إلى على""".split())


def read(p):
    head = p.read_text(encoding="utf-8").split("\n---\n", 1)[0]
    return {k: (m.group(1).replace('\\"', '"') if (m := r.search(head)) else "") for k, r in FIELD.items()}


def common(titles):
    """Самый длинный кусок из целых слов, который есть хотя бы у двух третей заголовков."""
    seen = Counter()
    for t in titles:
        w = t.split()
        seen.update({" ".join(w[i:j]) for i in range(len(w)) for j in range(i + 1, len(w) + 1)})
    best = ""
    for s, n in seen.items():
        if n * 3 >= len(titles) * 2:
            w = s.split()
            while w and w[-1].lower().rstrip(":,") in EDGE:
                w.pop()
            while w and w[0].lower().rstrip(":,") in EDGE:
                w.pop(0)
            best = max(best, " ".join(w).strip(":,–—- "), key=lambda x: (len(x), x))
    return best


def head(**f):
    return "---\n" + "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in f.items()) + "mass: true\ntool: lists\n---\n"


def short(title):
    return title if len(title) > 53 else f"{title} — SlotCatch"


def ul(items):
    return '<ul class="directions">\n' + "".join(f'<li><a href="{u}">{escape(t, quote=False)}</a></li>\n' for u, t in items) + "</ul>\n"


def main():
    old = {p for p in W.glob("*/*/index.html") if read(p)["tool"] == "lists"}
    own = json.loads((W / "_tools" / "list_names.json").read_text(encoding="utf-8"))
    pages, code = defaultdict(dict), {}
    for p in W.glob("*/*/*/index.html"):
        lang, city, part = p.relative_to(W).parts[:3]
        if lang[0] not in "_.":
            f = read(p)
            pages[lang, part][f"/{lang}/{city}/{part}/"] = f
            code.setdefault(lang, Counter())[f["lang"]] += 1
    # готовые списки (паспорта за рубежом): второй список той же услуги не заводим
    ready = {}
    for p in W.glob("*/*/index.html"):
        lang, name = p.relative_to(W).parts[:2]
        if lang[0] not in "_." and p not in old:
            ready[f"/{lang}/{name}/"] = (read(p)["h1"], set(re.findall(r'href="(/[^"]+/)"', p.read_text(encoding="utf-8"))))
    made, lists, count = {}, {"services": {}, "all": {}}, Counter()
    for lang in sorted(set(code) & set(WORDS)):  # у прочих языков одна–три страницы, они стоят на главной
        title, cities, every = WORDS[lang]
        tag = code[lang].most_common(1)[0][0]
        rows, names, used = [], Counter(), set()
        services = {part: v for (g, part), v in sorted(pages.items()) if g == lang}
        named = {}
        for part, v in services.items():
            if len(v) > 1:
                n = common([f["h1"] for f in v.values()])
                s = Counter(f["service"] for f in v.values()).most_common(1)[0][0]
                named[part] = own.get(f"{lang}/{part}") or (n if len(n) >= (6 if lang in ("zh", "ar", "he") else 14) and " : " not in n else s)
                names[named[part]] += 1
        for part, v in services.items():
            if len(v) == 1:
                rows += [(u, f["h1"]) for u, f in v.items()]
                continue
            url = next((u for u, (_, links) in ready.items() if u.startswith(f"/{lang}/") and u != "/en/schengen-visa-appointments/" and set(v) <= links), "")
            if url:
                name = ready[url][0]
            else:
                url, name = f"/{lang}/{part}/", named[part]
                if names[name] > 1 and f"{lang}/{part}" not in own:
                    s = Counter(f["service"] for f in v.values()).most_common(1)[0][0]
                    name = f"{name} ({s})" if s != name else f"{name} ({part.replace('-', ' ')})"
                if f"{lang}/{part}" not in own:
                    name = name[0].upper() + name[1:]
                assert name.casefold() not in used, (url, name)
                used.add(name.casefold())
                assert url not in ready and not any((W / lang / part).glob("*/index.html")), url
                items = sorted(((u, f["h1"]) for u, f in v.items()), key=lambda x: x[1])
                made[url] = head(layout="base", lang=tag, group=f"list_{lang}_{part}", title=short(f"{name}: {cities}"),
                                 description=f"{name}: {cities}, {len(items)}. " + "; ".join(t for _, t in items[:3]), h1=name) \
                    + f"<h1>{escape(name, quote=False)}: {cities}</h1>\n" + ul(items) + f'<p><a href="/{lang}/all/">{every} →</a></p>\n'
            lists["services"][f"{lang}/{part}"] = {"url": url, "name": f"{name}: {cities}"}
            rows.append((url, f"{name} ({len(v)})"))
        rows += [(u, h) for u, (h, _) in ready.items() if u.startswith(f"/{lang}/") and u not in {r[0] for r in rows}]
        rows.sort(key=lambda x: x[1])
        url = f"/{lang}/all/"
        assert url not in ready and (lang, "all") not in pages, url
        made[url] = head(layout="base", lang=tag, group=f"list_{lang}_all", title=short(title), description=f"{title}: " + ", ".join(t for _, t in rows[:4]), h1=title) \
            + f"<h1>{title}</h1>\n" + ul(rows)
        lists["all"][lang] = {"url": url, "name": every, "title": title}
        count[lang] = len(rows)
    for p in old:
        p.unlink()
    for u, text in made.items():
        p = W / u.strip("/") / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    (W / "_data" / "lists.json").write_text(json.dumps(lists, ensure_ascii=False, indent=0) + "\n", encoding="utf-8", newline="\n")
    print("страниц-списков:", len(made), "| строк в списке языка:", dict(count))


if __name__ == "__main__":
    main()
