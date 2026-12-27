"""Одна услуга во многих городах: страницы и строки базы из city_groups/*.json (пишется из итогов поиска, читает passport_pages.py).

Файлы порциями: тест visa_bot_italy не пускает файлы больше 200 КБ.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

import consulate_pages

FOLDER = Path(__file__).with_name("city_groups")


def load():
    return [f for p in sorted(FOLDER.glob("*.json")) for f in json.loads(p.read_text(encoding="utf-8"))]


def save(families, limit=170_000):
    FOLDER.mkdir(exist_ok=True)
    for p in FOLDER.glob("*.json"):
        p.unlink()
    part, size, n = [], 0, 0
    for f in [*families, None]:
        new = len(json.dumps(f, ensure_ascii=False, indent=0).encode()) if f else 0
        if part and (f is None or size + new > limit):
            (FOLDER / f"{n:02d}.json").write_text(json.dumps(part, ensure_ascii=False, indent=0) + "\n", encoding="utf-8", newline="\n")
            part, size, n = [], 0, n + 1
        if f:
            part.append(f)
            size += new


# чем кончается рассказ о выпуске мест
NEXT = {
    "en": "New appointments and cancellations appear at different times, so once you order, we check the booking site all day.",
    "es": "Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día.",
    "pt": "As vagas novas e as canceladas aparecem em horários diferentes, por isso, depois do seu pedido, verificamos o site o dia todo.",
    "fr": "Les nouveaux créneaux et les annulations apparaissent à des heures variables : après votre demande, nous vérifions donc le site toute la journée.",
    "de": "Neue und stornierte Termine erscheinen zu unterschiedlichen Zeiten, deshalb prüfen wir den Kalender nach Ihrer Anfrage den ganzen Tag.",
    "it": "I posti nuovi e quelli disdetti compaiono a orari diversi, perciò dopo la Sua richiesta controlliamo il sito tutto il giorno.",
    "ru": "Новые и отменённые места появляются в разное время, поэтому после вашей заявки мы проверяем сайт весь день.",
    "nl": "Nieuwe en geannuleerde afspraken verschijnen op verschillende momenten, daarom controleren wij de site na uw aanvraag de hele dag.",
    "ar": "تظهر المواعيد الجديدة والملغاة في أوقات مختلفة، لذلك نتابع موقع الحجز طوال اليوم بعد طلبك.",
    "zh": "新放出的名额和取消的名额会在不同时间出现，因此您下单后，我们会全天查看预约网站。",
}
TITLE = {
    "en": ("{h} — booking help", "{h}: we watch the official site and book in your name. You pay only after the booking."),
    "es": ("{h} — ayuda con la cita", "{h}: vigilamos la web oficial y reservamos a su nombre. Se paga solo después de la reserva."),
    "pt": ("{h} — ajuda com a vaga", "{h}: acompanhamos o site oficial e agendamos em seu nome. Pagamento só depois do agendamento."),
    "fr": ("{h} — aide à la réservation", "{h} : nous surveillons le site officiel et réservons à votre nom. Paiement après la réservation."),
    "de": ("{h} — Hilfe bei der Buchung", "{h}: Wir beobachten das offizielle Portal und buchen auf Ihren Namen. Zahlung erst nach der Buchung."),
    "it": ("{h} — aiuto con la prenotazione", "{h}: seguiamo il sito ufficiale e prenotiamo a Suo nome. Si paga solo dopo la prenotazione."),
    "ru": ("{h} — помощь с записью", "{h}: следим за официальным сайтом и записываем вас на ваше имя. Оплата только после записи."),
    "nl": ("{h} — hulp bij het boeken", "{h}: wij volgen de officiële site en boeken op uw naam. U betaalt pas na de boeking."),
    "ar": ("{h} — مساعدة في الحجز", "{h}: نتابع الموقع الرسمي ونحجز باسمك. تدفع بعد إتمام الحجز فقط."),
    "zh": ("{h} — 预约协助", "{h}：我们关注官方网站，并以您的名义预约。预约成功后才付款。"),
}

# выкладка в известный час: свободное между выкладками — только отмены
BETWEEN = {
    "en": "Cancelled appointments come back in between, so once you order, we check the booking site all day.",
    "es": "Entre una apertura y otra vuelven a salir citas canceladas, por eso, después de su pedido, revisamos el sitio todo el día.",
    "pt": "Entre uma abertura e outra voltam a aparecer vagas canceladas, por isso, depois do seu pedido, verificamos o site o dia todo.",
    "fr": "Entre deux ouvertures, des places annulées réapparaissent : après votre demande, nous vérifions donc le site toute la journée.",
    "de": "Dazwischen werden stornierte Termine wieder frei, deshalb prüfen wir den Kalender nach Ihrer Anfrage den ganzen Tag.",
    "it": "Tra un'apertura e l'altra tornano liberi i posti disdetti, perciò dopo la Sua richiesta controlliamo il sito tutto il giorno.",
    "ru": "Между открытиями возвращаются отменённые места, поэтому после вашей заявки мы проверяем сайт весь день.",
}
EXAM = {
    "en": "Registration opens on a set day, so write to us before it: we follow the opening and register you as soon as it starts.",
    "es": "La inscripción se abre un día fijo, por eso escríbanos antes: seguimos la apertura y le inscribimos en cuanto empiece.",
    "pt": "A inscrição abre num dia marcado, por isso escreva antes: acompanhamos a abertura e fazemos a inscrição assim que começar.",
    "fr": "Les inscriptions ouvrent à une date fixée : écrivez-nous avant, nous suivons l'ouverture et vous inscrivons dès qu'elle commence.",
    "de": "Die Anmeldung öffnet an einem festen Tag. Schreiben Sie uns deshalb vorher: Wir verfolgen den Start und melden Sie an, sobald sie öffnet.",
    "it": "Le iscrizioni aprono in un giorno stabilito: ci scriva prima, seguiamo l'apertura e La iscriviamo appena comincia.",
    "ru": "Запись открывается в назначенный день, поэтому напишите нам до него: мы следим за открытием и записываем вас, как только оно начнётся.",
    "ar": "يفتح التسجيل في يوم محدد، لذلك راسلنا قبله: نتابع موعد الفتح ونسجلك فور بدئه.",
    "zh": "报名在指定日期开放，请提前联系我们：我们会关注开放时间，一开始就为您报名。",
}
IS_EXAM = re.compile(r"jlpt|goethe|tcf|tef|celpip|ciple|esame|gosekzamen|einbuergerungstest")
AT_HOUR = re.compile(r"\d{1,2}[:.]\d{2}|\b(?:às|a las|alle|à|um|at) \d{1,2}\s?(?:h|Uhr|am|pm|a\.m\.|p\.m\.)?\b|\b\dh\b")

# предложения о запрете и отмене чужой записи: их нельзя потерять, когда вместо общего текста стоит факт города
BAN = re.compile(r"intermedia|third part|someone else|anyone else|another person|themselves|themself|resale|resell|agents|cancel(?:s|led)? .*(?:made|booked|obtained)|terceros|otra persona|gestores|tramitadores|personal e intransferible|outra pessoa|terceiros|"
                 r"tierce|autre personne|revente|Dritte|Vermittler|Zwischenhändler|nur sich selbst|persönliche Anmeldung|andere gebucht|terzi|altra persona|tussenpersoon|посредник|другого человек|друг(?:ому|им) (?:человеку|лицом)|через других|аннулир|сам заявитель|"
                 r"中介|他人|第三方|本人|وسطاء|شخص آخر", re.I)


def warned(fact, release):
    """Факт города и те предложения общего текста, где сказано о запрете, — если сам факт о нём молчит."""
    if BAN.search(fact):
        return fact
    lost = [s for s in re.split(r"(?<=[.!?。])\s*", release) if s and BAN.search(s)]
    return " ".join([fact, *lost])


def ending(part, lang, text):
    return EXAM[lang] if IS_EXAM.search(part) else BETWEEN[lang] if AT_HOUR.search(text) and lang in BETWEEN else NEXT[lang]


STEP1_NL = "Schrijf ons welke data passen en voor hoeveel personen. Wij kijken eerst hoe dit loket afspraken geeft en of wij daar voor u kunnen boeken; daarna noemen wij de prijs en de gegevens die nodig zijn."



def put(text, city, lang):
    """Имя города в текст: «à Le Havre» → «au Havre», «a Avellino» → «ad Avellino»."""
    text = text.replace("{city}", city)
    if lang == "fr":
        for a, b in ((" à Les ", " aux "), (" à Le ", " au "), (" de Les ", " des "), (" de Le ", " du ")):
            text = text.replace(a, b)
        text = re.sub(r"\bde (?=[AEIOUÉÈHY])(?=" + re.escape(city) + ")", "d'", text)
    if lang == "it" and city[0] in "Aa":
        text = text.replace(f" a {city}", f" ad {city}")
    return text


def build(taken, page, links, row, step1, today):
    """Страницы и строки базы: [(адрес, текст)], [строка]. taken — функция «такой адрес уже чей-то»."""
    pages, rows, used, skipped = [], [], set(), []
    steps = {**consulate_pages.STEP1, **step1, "nl": STEP1_NL}
    for lang, old, new in (("ru", "это консульство", "это учреждение"), ("de", "diese Vertretung", "diese Stelle"), ("es", "este consulado", "esta oficina"), ("fr", "ce consulat", "ce service"), ("it", "il Comune", "l'ufficio")):
        assert old in steps[lang], (lang, steps[lang])
        steps[lang] = steps[lang].replace(old, new)
    for f in load():
        lang, live, by_country = f["lang"], [], defaultdict(list)
        for c in f["cities"]:
            path = f"{lang}/{c['slug']}/{f['part']}"
            assert c["country"] not in ("Турция", "Марокко", "Алжир"), path  # за торговлю записью задерживают
            if path not in used and taken(path):
                skipped.append(path)
            if path not in used and not taken(path):
                used.add(path)
                live.append((path, c))
                by_country[c["country"]].append(path)
        h1, order = {path: put(f["h1"], c["name"], lang) for path, c in live}, [path for path, _ in live]
        title, desc = TITLE[lang]
        for i, (path, c) in enumerate(live):
            home = by_country[c["country"]]
            k = home.index(path)
            near = home[k + 1:] + home[:k]
            near = (near + [x for x in order[i + 1:] + order[:i] if x not in near][:10])[:10]
            h, url, text = h1[path], c.get("url") or f["portal_url"], warned(c["fact"], f["release"]) if c.get("fact") else f["release"]
            head = dict(layout="direction", lang="pt-BR" if lang == "pt" and c["country"] == "Бразилия" else lang, title=title.format(h=h), description=desc.format(h=h), place=put(f["place"], c["name"], lang), service=f["service"], h1=h,
                        goal="visa_page", group=re.sub(r"[^a-z0-9]+", "_", f"{lang}_{f['part']}_{c['slug']}"), variant=f"other-{lang}", portal=re.sub(r"^https?://([^/?#]+).*", r"\1", url), portal_url=url, step1=steps[lang],
                        release=f"{text} {ending(f['part'], lang, text)}")
            pages.append((path, page(head, links(lang, [(x, h1[x]) for x in near]))))
            rows.append(row(c["country"], f"{f['ru_office']}, {c['name']}", f["ru_service"], f["ru_client"], f["ru_scarcity"], f["ru_blockers"], f"адрес и услуга — из поиска {f.get('since', today)}, часть сайтов не открывали; выгода — оценка до замера спроса",
                            f"страница для органики slotcatch.app/{path}/ с {f.get('since', today)}; рекламы и ловли нет", " · ".join(dict.fromkeys(x for x in (url, c.get("source"), f.get("source")) if x)), f["profit"]))
    print("адрес занят прежней страницей:", len(skipped), skipped[:8])
    return pages, rows
