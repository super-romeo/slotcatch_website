"""check_links.py <собранный сайт> [кликов]: каждый адрес карты сайта достижим ссылками с главной не дальше чем за 4 клика, битых внутренних ссылок нет.

Падает с кодом 1, если нет. Сборка — образом GitHub Pages, как написано в «_Что здесь лежит.md».
"""
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

HREF = re.compile(r'<a\s[^>]*href="(?:https://slotcatch\.app)?(/[^"#?]*)', re.I)
HIDDEN = {"/pay/"}  # страница оплаты: у заказа своя закрытая ссылка, с сайта на неё не ведёт ничто
LOC = re.compile(r"<loc>https?://[^/<]+(/[^<]*)</loc>")


def depths(site):
    """Адрес → число кликов от главной; и ссылки, за которыми нет страницы."""
    far, broken, wave = {"/": 0}, Counter(), ["/"]
    while wave:
        new = []
        for u in wave:
            for link in set(HREF.findall((site / u.strip("/") / "index.html").read_text(encoding="utf-8"))):
                link = unquote(link)
                if link in far:
                    continue
                if (site / link.strip("/") / "index.html").exists() and link.endswith("/"):
                    far[link] = far[u] + 1
                    new.append(link)
                elif not (site / link.strip("/")).is_file():
                    broken[link] += 1
        wave = new
    return far, broken


def main():
    site, limit = Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 4
    far, broken = depths(site)
    urls = [unquote(u) for u in LOC.findall((site / "sitemap.xml").read_text(encoding="utf-8"))]
    built = {f"/{p.parent.relative_to(site).as_posix()}/".replace("/./", "/") for p in site.rglob("index.html")} - HIDDEN
    lost = [u for u in sorted(built | set(urls)) if far.get(u, 99) > limit]
    unlisted = sorted(built - set(urls))
    print("адресов в карте:", len(urls), "| кликов → страниц:", dict(sorted(Counter(far.values()).items())))
    print("дальше", limit, "кликов или недостижимы:", len(lost), lost[:20])
    print("собраны, но не в карте сайта:", len(unlisted), unlisted[:20])
    print("битых ссылок:", len(broken), list(broken)[:20])
    sys.exit(bool(lost or broken or unlisted or not urls))


if __name__ == "__main__":
    main()
