"""Страницы консульств Шенгена для органики: числа Еврокомиссии за год на каждой.

python _tools/consulate_pages.py <docs/база/знания.sql> <куда.jsonl>
знания.sql — база знаний visa_bot_italy, таблица schengen_consulates; куда.jsonl — те же строки с page и no_page_reason для задания upsert. Порядок — плейбук visa_bot_italy
«Разбор спроса 30 направлений», «Страницы всех консульств». Свои страницы узнаёт по строке mass: true и собирает заново.
"""
import json
import re
import sqlite3
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

from consulate_names import CITY, COUNTRY_EN, DEST, LANG, LOCAL

W = Path(__file__).resolve().parent.parent
SRC = "https://home-affairs.ec.europa.eu/policies/schengen/visa-policy/short-stay-visas-issued-schengen-countries_en"
MIN = 500
YEAR = 2025  # стоит и в текстах T: новый год — поправить их вместе
LAW = {"TÜRKIYE": "дела о торговле записью", "MOROCCO": "дела о торговле записью", "ALGERIA": "дела о торговле записью", "IRAN": "оплату из страны не принять"}
# у этих городов уже есть страница итальянской визы (Prenot@mi)
IT_DONE = {"ASHGABAT", "SYDNEY", "MELBOURNE", "CANBERRA", "BELGRADE", "COLOMBO", "DAKAR", "DUBLIN", "JERUSALEM", "TEL AVIV", "MINSK", "NICOSIA", "BEIJING", "PODGORICA", "QUITO",
           "SEOUL", "SINGAPORE", "TBILISSI", "TOKYO", "WELLINGTON", "ABU DHABI"}


def q(s):
    return json.dumps(s, ensure_ascii=False)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s.replace("'", "")).strip("-")


def city_en(raw):
    if raw in CITY:
        return CITY[raw]
    name = re.sub(r", [A-Z]{2}$", "", raw).title()
    return slug(name), name


def num(n, lang):
    s = f"{n:,}"
    return s.replace(",", "\u00a0") if lang in ("ru", "fr") else s.replace(",", ".") if lang in ("es", "pt") else s


def zayav(n):
    if n % 100 in (11, 12, 13, 14) or n % 10 in (0, 5, 6, 7, 8, 9):
        return "заявлений"
    return "заявление" if n % 10 == 1 else "заявления"


def pct(x, lang):
    s = f"{x * 100:.1f}"
    return (s if lang in ("en", "ar", "zh") else s.replace(".", ",")) + ("\u00a0%" if lang in ("ru", "fr") else "%")


def forms(lang, state, raw):
    """slug города, город, slug страны, h1, title, place, service"""
    en, portal, ru, fr, es, pt, ar, zh = DEST[state]
    cs, city = LOCAL.get(lang, {}).get(raw) or city_en(raw)
    the = "the " if state in ("Netherlands", "Czech Republic") else ""
    if lang == "en":
        h = f"{en} visa appointment in {city}"
        return f"en/{cs}/{slug(en)}-visa", city, h, f"{h} — Schengen visa booking help", f"Consulate of {the}{en} in {city}", "Schengen visa"
    if lang == "ru":
        h = f"Запись на визу {ru[2]} — {city}"
        return f"ru/{cs}/viza-{ru[0]}", city, h, f"{h}: поможем поймать место", f"Консульство {ru[1]} ({city})", "Шенгенская виза"
    if lang == "fr":
        h = f"Rendez-vous visa {fr[1]} à {city}"
        return f"fr/{cs}/visa-{fr[0]}", city, h, f"{h} — aide à la réservation", f"Consulat {fr[2]} à {city}", "Visa Schengen"
    if lang == "es":
        h = f"Cita para la visa de {es[-1]} en {city}"
        return f"es/{cs}/visa-{es[0]}", city, h, f"{h} — ayuda con la cita", f"Consulado de {es[-1]} en {city}", "Visa Schengen"
    if lang == "pt":
        em = "na" if raw in ("CIDADE DA PRAIA", "BEIRA") else "em"
        h = f"Agendamento de visto para {pt[2]} {em} {city}"
        return f"pt/{cs}/visto-{pt[0]}", city, h, f"{h} — ajuda com a vaga", f"Consulado {pt[1]} {em} {city}", "Visto Schengen"
    if lang == "ar":
        h = f"موعد تأشيرة {ar} في {city}"
        return f"ar/{cs}/{slug(en)}-visa", city, h, f"{h} — مساعدة في الحجز", f"قنصلية {ar} في {city}", "تأشيرة شنغن"
    h = f"{zh}签证预约 — {city}"
    return f"zh/{cs}/{slug(en)}-visa", city, h, f"{h}｜申根签证预约协助", f"{zh}驻{city}领事馆", "申根签证"


def dest_name(lang, state):
    en, _, ru, fr, es, pt, ar, zh = DEST[state]
    return {"en": en, "ru": RU_NOM[state], "fr": fr[1], "es": es[1], "pt": PT_NOM[state], "ar": ar, "zh": zh}[lang]


RU_NOM = dict(zip(DEST, "Австрия Бельгия Болгария Хорватия Чехия Дания Эстония Финляндия Франция Германия Греция Венгрия Исландия Италия Латвия Литва Люксембург Мальта Нидерланды Норвегия Польша Португалия Румыния Словакия Словения Испания Швеция Швейцария".split()))
PT_NOM = {k: re.sub(r"^(a|os|o) ", "", v[5][2]) for k, v in DEST.items()}

T = {
    "en": dict(desc="{h1}: we watch the official site and book in your name. {n} applications in 2025. You pay only after the booking.",
               rel="The {place} received {n} Schengen visa applications in 2025 and refused {r} of them. New appointments and cancellations appear at different times, so once you order, we check the booking site all day. If this consulate gives out dates from a waiting list, we tell you before you order.",
               h="Largest Schengen consulates in {city}: applications and refusals in 2025", c=("Country", "Applications", "Refused"), src="Source: European Commission, visa statistics for consulates, 2025. Apply to the country that is the main destination of your trip.", more="{dest} visa in other cities"),
    "ru": dict(desc="{h1}: следим за официальным сайтом и записываем на ваше имя. {n} {zayav} за 2025 год. Оплата после записи.",
               rel="{place}: за 2025 год здесь приняли {n} {zayav} на шенгенскую визу, отказали в {r}. Новые места и отмены появляются в разное время, поэтому после вашей заявки мы проверяем сайт записи весь день. Если консульство назначает даты по листу ожидания, скажем об этом до заказа.",
               h="Крупнейшие консульства Шенгена, {city}: заявления и отказы за 2025 год", c=("Страна", "Заявлений", "Отказов"), src="Источник: Еврокомиссия, статистика виз по консульствам за 2025 год. Подавать нужно в страну, которая главная в вашей поездке.", more="Виза {acc} в других городах"),
    "fr": dict(desc="{h1} : nous surveillons le site officiel et réservons à votre nom. {n} demandes en 2025. Paiement après la réservation.",
               rel="Le {place} a reçu {n} demandes de visa Schengen en 2025 et en a refusé {r}. Les nouveaux créneaux et les annulations apparaissent à des heures variables : après votre demande, nous vérifions donc le site toute la journée. Si ce consulat attribue les dates par liste d'attente, nous vous le disons avant la commande.",
               h="Principaux consulats Schengen à {city} : demandes et refus en 2025", c=("Pays", "Demandes", "Refus"), src="Source : Commission européenne, statistiques des visas par consulat, 2025. Déposez la demande auprès du pays de destination principale.", more="Visa {dest} dans d'autres villes"),
    "es": dict(desc="{h1}: seguimos el sitio oficial y reservamos a su nombre. {n} solicitudes en 2025. Paga después de la reserva.",
               rel="El {place} recibió {n} solicitudes de visa Schengen en 2025 y rechazó el {r}. Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día. Si este consulado da fechas por lista de espera, se lo decimos antes de que pida el servicio.",
               h="Principales consulados Schengen en {city}: solicitudes y rechazos en 2025", c=("País", "Solicitudes", "Rechazos"), src="Fuente: Comisión Europea, estadísticas de visas por consulado, 2025. La solicitud se presenta ante el país que es el destino principal del viaje.", more="Visa de {es} en otras ciudades"),
    "pt": dict(desc="{h1}: acompanhamos o site oficial e agendamos em seu nome. {n} pedidos em 2025. Pagamento só depois do agendamento.",
               rel="O {place} recebeu {n} pedidos de visto Schengen em 2025 e recusou {r}. Vagas novas e canceladas aparecem em horários diferentes, por isso, depois do seu pedido, verificamos o site o dia todo. Se este consulado dá datas por lista de espera, avisamos antes de você contratar.",
               h="Principais consulados Schengen {em} {city}: pedidos e recusas em 2025", c=("País", "Pedidos", "Recusas"), src="Fonte: Comissão Europeia, estatísticas de vistos por consulado, 2025. O pedido é feito ao país que é o destino principal da viagem.", more="Visto para {para} em outras cidades"),
    "ar": dict(desc="{h1}: نراقب الموقع الرسمي ونحجز باسمك. عدد الطلبات في 2025: {n}. الدفع بعد الحجز.",
               rel="بلغ عدد طلبات تأشيرة شنغن لدى {place} في عام 2025: {n}، وبلغت نسبة الرفض {r}. تظهر المواعيد الجديدة والملغاة في أوقات مختلفة، لذلك نراقب موقع الحجز طوال اليوم بعد استلام طلبك. إذا كانت القنصلية تمنح المواعيد من قائمة انتظار فسنخبرك قبل الطلب.",
               h="أكبر قنصليات شنغن في {city}: الطلبات والرفض في 2025", c=("الدولة", "الطلبات", "الرفض"), src="المصدر: المفوضية الأوروبية، إحصاءات التأشيرات حسب القنصلية، 2025. يُقدَّم الطلب إلى الدولة التي هي الوجهة الرئيسية لرحلتك.", more="تأشيرة {dest} في مدن أخرى"),
    "zh": dict(desc="{h1}：我们关注官方网站，并以您的姓名预约。2025年申请{n}份。预约成功后付款。",
               rel="{place}2025年共收到{n}份申根签证申请，拒签率为{r}。新名额和取消的名额会在不同时间出现，因此您下单后，我们会全天查看预约网站。如果该领事馆按候补名单分配日期，我们会在您下单前告知。",
               h="{city}申请量最大的申根领事馆：2025年申请量与拒签率", c=("国家", "申请量", "拒签率"), src="来源：欧盟委员会2025年各领事馆签证统计。请向行程主要目的地国家提交申请。", more="其他城市的{dest}签证"),
}
OTHER = {
    "es": dict(sub="Seguimos el sitio oficial de citas y reservamos a su nombre una cita que se libere. Paga solo después de la reserva.",
               private_text="Sin relación con embajadas, consulados, centros de visas ni gobiernos. La reserva en el sitio oficial está abierta a todos: puede reservar usted mismo; la información oficial está en [portal]. Nos paga por seguir el sitio y reservar por usted.",
               honest_title="Cita a su nombre.", honest_text="No vendemos citas ya hechas: la cita se reserva a su nombre, con sus datos. Paga solo después de la reserva.",
               step1="Escríbanos: qué servicio, qué fechas le sirven y cuántas personas. Le decimos el precio y qué datos hacen falta para la reserva.",
               step2="Seguimos el sitio oficial y, cuando se abre una cita que le sirve, la reservamos a su nombre.", step3="Recibe la fecha, la hora y la confirmación, y va a la cita con sus documentos.",
               h_when="Cuándo aparecen citas", price="Escríbanos: le decimos el precio de su caso antes de empezar. Paga solo después de la reserva, cuando ya ha visto la confirmación.", note="Indique el servicio, las fechas y cuántas personas."),
    "zh": dict(sub="我们关注官方预约网站，一有空出的名额就以您的姓名预约。预约成功后才付款。",
               private_text="我们与任何使馆、领事馆、签证中心或政府机构无关。官方网站的预约对所有人开放，您可以自行预约，官方信息见 [portal]。您支付的是我们关注网站并代您预约的费用。",
               honest_text="我们不出售现成的名额：预约使用您的姓名和资料。预约成功后才付款。", step1="请告诉我们：需要什么业务、哪些日期合适、共几人。我们会告知价格以及预约所需的资料。",
               step2="我们关注官方网站，出现合适的名额时，以您的姓名预约。", step3="您会收到日期、时间和确认信息，然后携带材料前往办理。", h_when="何时出现名额",
               price="请联系我们：开始之前，我们会告知您的具体价格。看到预约确认后才付款。", note="请告诉我们业务类型、日期和人数。"),
}
# общий портал страны — это справка, а не сам календарь: своя строка «частная услуга»
PRIV = {
    "en": "Not affiliated with any embassy, consulate, visa centre or government. Booking is open to everyone: you can book yourself, and the official information is at [portal]. Our fee is for watching the booking site and booking for you.",
    "ru": "Мы не связаны с посольствами, консульствами, визовыми центрами и госорганами. Запись открыта всем: вы можете записаться сами, официальные сведения — на [portal]. Вы платите нам за то, что мы следим за сайтом записи и записываем вас.",
    "fr": "Sans lien avec une ambassade, un consulat, un centre de visas ou une administration. La réservation est ouverte à tous : vous pouvez réserver vous-même, les informations officielles sont sur [portal]. Vous nous payez pour la surveillance du site et la réservation.",
    "pt": "Sem vínculo com embaixadas, consulados, centros de vistos ou governos. O agendamento é aberto a todos: você pode agendar por conta própria; as informações oficiais estão em [portal]. Você nos paga por acompanhar o site e fazer o agendamento.",
    "ar": "لا علاقة لنا بأي سفارة أو قنصلية أو مركز تأشيرات أو جهة حكومية. الحجز متاح للجميع: يمكنك الحجز بنفسك، والمعلومات الرسمية على [portal]. أجرنا مقابل مراقبة موقع الحجز والحجز نيابةً عنك.",
}


# запись у каждого консульства устроена по-своему: сперва проверяем, можно ли там записать
CUT = {"en": ". ", "ru": ". ", "fr": ". ", "es": ". ", "pt": ". ", "ar": ". ", "zh": "。"}  # конец первого предложения rel


def cell(x, d, lg):
    name = dest_name(lg, x["state"])
    return f"<b>{name}</b>" if x is d else f'<a href="/{x["path"][lg]}/">{name}</a>' if lg in x["path"] else name


STEP1 = {
    "en": "Write to us: which dates suit you and how many people. We first check how this consulate gives out appointments and whether we can book there, then tell you the price and which details the booking needs.",
    "ru": "Напишите нам, какие даты подходят и сколько человек. Сначала мы проверим, как это консульство раздаёт места и можем ли мы вас там записать, затем назовём цену и скажем, какие данные нужны.",
    "fr": "Écrivez-nous : quelles dates vous conviennent et combien de personnes. Nous vérifions d'abord comment ce consulat attribue les rendez-vous et si nous pouvons y réserver, puis nous vous indiquons le prix et les données nécessaires.",
    "es": "Escríbanos: qué fechas le sirven y cuántas personas. Primero comprobamos cómo da las citas este consulado y si podemos reservar allí; después le decimos el precio y qué datos hacen falta.",
    "pt": "Escreva para nós: quais datas servem e quantas pessoas. Primeiro verificamos como este consulado distribui as vagas e se podemos agendar lá; depois informamos o preço e os dados necessários.",
    "ar": "راسلنا واذكر التواريخ المناسبة وعدد الأشخاص. نتحقق أولًا من طريقة توزيع المواعيد في هذه القنصلية ومن إمكانية الحجز فيها، ثم نخبرك بالسعر وبالبيانات اللازمة.",
    "zh": "请告诉我们哪些日期合适、共几人。我们先确认该领事馆如何分配名额、能否代为预约，然后告知价格和所需资料。",
}
# сравнение с городом: своё у каждой страницы
RANK = {
    "en": ("This is the lowest refusal rate among the {k} Schengen consulates in {city} listed below.", "This is the highest refusal rate among the {k} Schengen consulates in {city} listed below.", "Across the {k} Schengen consulates in {city} listed below, the average refusal rate is {avg}."),
    "ru": ("Это самая низкая доля отказов среди консульств Шенгена в таблице ниже (их {k}).", "Это самая высокая доля отказов среди консульств Шенгена в таблице ниже (их {k}).", "Средняя доля отказов по консульствам Шенгена из таблицы ниже (их {k}) — {avg}."),
    "fr": ("C'est le taux de refus le plus bas parmi les {k} consulats Schengen à {city} indiqués ci-dessous.", "C'est le taux de refus le plus élevé parmi les {k} consulats Schengen à {city} indiqués ci-dessous.", "Le taux de refus moyen des {k} consulats Schengen à {city} indiqués ci-dessous est de {avg}."),
    "es": ("Es la tasa de rechazo más baja entre los {k} consulados Schengen de {city} de la tabla.", "Es la tasa de rechazo más alta entre los {k} consulados Schengen de {city} de la tabla.", "La tasa de rechazo promedio de los {k} consulados Schengen de {city} de la tabla es del {avg}."),
    "pt": ("É a menor taxa de recusa entre os {k} consulados Schengen de {city} da tabela.", "É a maior taxa de recusa entre os {k} consulados Schengen de {city} da tabela.", "A taxa média de recusa dos {k} consulados Schengen de {city} da tabela é de {avg}."),
    "ar": ("وهي أدنى نسبة رفض بين قنصليات شنغن المذكورة في الجدول أدناه وعددها {k}.", "وهي أعلى نسبة رفض بين قنصليات شنغن المذكورة في الجدول أدناه وعددها {k}.", "ويبلغ متوسط الرفض في قنصليات شنغن المذكورة في الجدول أدناه، وعددها {k}، نسبة {avg}."),
    "zh": ("在下表列出的{k}家申根领事馆中，这是最低的拒签率。", "在下表列出的{k}家申根领事馆中，这是最高的拒签率。", "下表列出的{k}家申根领事馆的平均拒签率为{avg}。"),
}


# дату назначает центр по очереди: текст страниц правлен руками, сборщик их не трогает
QUEUE = {"en/london/france-visa", "en/london/germany-visa"}


def main():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript(Path(sys.argv[1]).read_text(encoding="utf-8"))
    data = [dict(r) for r in con.execute("SELECT state, country, city, year, applied, issued, refused FROM schengen_consulates WHERE year = ? ORDER BY state, country, city", (YEAR,))]
    assert data, f"в базе нет строк за {YEAR} год"
    for d in data:
        d["rate"] = d["refused"] / (d["issued"] + d["refused"]) if d["issued"] + d["refused"] else None
    for lang in OTHER:
        (W / f"_data/texts/other-{lang}.yml").write_text("".join(f"{k}: {q(v)}\n" for k, v in OTHER[lang].items()), encoding="utf-8", newline="\n")
    live = []
    for d in data:
        italy = d["state"] == "Italy"
        d["why"] = (LAW.get(d["country"]) or ("консульство Италии грозит посредникам" if italy and d["city"] == "PRISTINA" else "")
                    or ("своя страница Prenot@mi" if italy and d["city"] in IT_DONE else "") or ("меньше 500 заявлений" if d["applied"] < MIN else "")
                    or ("нет счёта выданных и отказов" if d["rate"] is None else ""))
        d["langs"] = [] if d["why"] else ["en"] + ([LANG[d["country"]]] if d["country"] in LANG else [])
        if d["country"] == "CANADA" and d["city"] == "MONTREAL" and not d["why"]:
            d["langs"].append("fr")
        d["path"] = {lg: forms(lg, d["state"], d["city"])[0] for lg in d["langs"]}
        if d["langs"]:
            live.append(d)
    in_city, in_country = defaultdict(list), defaultdict(list)
    for d in live:
        in_city[d["country"], d["city"]].append(d)
        in_country[d["country"], d["state"]].append(d)
    for d in data:
        if d["rate"] is not None and d["country"] not in LAW and not (d in live):
            in_city[d["country"], d["city"]].append(d)  # в таблице города — и те, у кого страницы нет
    mine = {p for p in W.rglob("index.html") if ".git" not in p.parts and "\nmass: true\n" in (t := p.read_text(encoding="utf-8")) and "\ntool: " not in t and p.relative_to(W).parent.as_posix() not in QUEUE}
    seen, n, kept, made = {}, 0, 0, {}
    for d in live:
        portal = DEST[d["state"]][1]
        for lg in d["langs"]:
            path, city, h1, title, place, service = forms(lg, d["state"], d["city"])
            assert path not in seen, (path, d, seen[path])
            seen[path] = (d["state"], d["city"])
            f = W / path / "index.html"
            if f.exists() and f not in mine:
                kept += 1
                continue
            t = T[lg]
            v = dict(h1=h1, n=num(d["applied"], lg), r=pct(d["rate"], lg), place=place if lg not in ("fr", "es", "pt") else place[0].lower() + place[1:],
                     city=city, dest=dest_name(lg, d["state"]), acc=DEST[d["state"]][2][2], para=DEST[d["state"]][5][2], es=DEST[d["state"]][4][-1],
                     em="na" if d["city"] in ("CIDADE DA PRAIA", "BEIRA") else "em", zayav=zayav(d["applied"]))
            near = sorted(in_city[d["country"], d["city"]], key=lambda x: -x["applied"])[:12]
            if d not in near:
                near[-1] = d
            rows = "".join(
                f'<tr><td>{cell(x, d, lg)}</td>'
                f'<td>{num(x["applied"], lg)}</td><td>{pct(x["rate"], lg)}</td></tr>\n' for x in near)
            body = (f'<h2>{t["h"].format(**v)}</h2>\n<table class="stat">\n<tr><th>{t["c"][0]}</th><th>{t["c"][1]}</th><th>{t["c"][2]}</th></tr>\n{rows}</table>\n'
                    f'<p class="dim"><a href="{SRC}" rel="nofollow noopener">{t["src"]}</a></p>\n')
            others = [x for x in sorted(in_country[d["country"], d["state"]], key=lambda x: -x["applied"]) if x is not d and lg in x["path"]][:10]
            if others:
                body += f'<h2>{t["more"].format(**v)}</h2>\n<ul class="directions">\n' + "".join(
                    f'<li><a href="/{x["path"][lg]}/">{forms(lg, x["state"], x["city"])[2]}</a></li>\n' for x in others) + "</ul>\n"
            rates = [x["rate"] for x in near]
            avg = sum(x["refused"] for x in near) / sum(x["issued"] + x["refused"] for x in near)
            rank = ""
            if len(near) > 2:
                rank = " " + RANK[lg][0 if d["rate"] == min(rates) else 1 if d["rate"] == max(rates) else 2].format(k=len(near), city=city, avg=pct(avg, lg))
            first, rest = t["rel"].format(**v).split(CUT[lg], 1)
            hand = W / d["path"]["en"] / "index.html"
            own = re.search(r'^group: "(.+)"$', hand.read_text(encoding="utf-8"), re.M) if hand.exists() and hand not in mine else None
            head = dict(layout="direction", lang=lg, title=title, description=t["desc"].format(**v), place=place, service=service, h1=h1, goal="visa_page",
                        group=own[1] if own else d["path"]["en"].replace("/", "_"), variant=f"other-{lg}", portal=portal,
                        step1=STEP1[lg], release=first + CUT[lg].rstrip() + (rank + " " + rest if lg != "zh" else rank.strip() + rest))
            if d["state"] == "Spain" and d["country"] == "UNITED ARAB EMIRATES":  # запрет страницу не отменяет, но сказан прямо
                head["release"] += {"en": " The visa centre checks that applicants booked for themselves and may refuse a booking made by someone else.", "ar": " يتحقق مركز التأشيرات من أن مقدم الطلب حجز الموعد بنفسه، وقد يرفض حجزًا أجراه شخص آخر."}[lg]
            if lg in PRIV:
                head["private_text"] = PRIV[lg]
            made[f] = "---\n" + "".join(f"{k}: {q(x)}\n" for k, x in head.items()) + "mass: true\n---\n" + body
            n += 1
    # оглавление: все консульства по странам
    order = defaultdict(lambda: defaultdict(list))
    for d in live:
        order[d["country"]][d["city"]].append(d)
    name = lambda c: COUNTRY_EN.get(c, c.title())
    body = ""
    for c in sorted(order, key=name):
        body += f"<details><summary>{name(c)}</summary><div>\n"
        for t in sorted(order[c]):
            body += f"<h3>{city_en(t)[1]}</h3>\n<p>" + " · ".join(f'<a href="/{x["path"]["en"]}/">{x["state"]}</a>' for x in sorted(order[c][t], key=lambda x: -x["applied"])) + "</p>\n"
        body += "</div></details>\n"
    hub = W / "en/schengen-visa-appointments/index.html"
    made[hub] = ("---\nlayout: base\nlang: en\ngroup: schengen_hub\ntitle: \"Schengen visa appointments by city — SlotCatch\"\n"
                   f"description: \"Schengen visa appointments at {len(live)} consulates in {len(order)} countries: applications and refusals in 2025, booking help.\"\nh1: \"Schengen visa appointments by city\"\nmass: true\n---\n"
                   f"<h1>Schengen visa appointments by city</h1>\n<p>{len(live)} consulates in {len(order)} countries. Each page shows how many applications the consulate received in 2025 and how many it refused.</p>\n{body}")
    made = {p: t for p, t in made.items() if not p.exists() or "\ntool: lang\n" not in p.read_text(encoding="utf-8")}  # поправлены руками
    for p in mine - set(made):
        p.unlink()
        for x in (p.parent, p.parent.parent):
            if not any(x.iterdir()):
                x.rmdir()
    for p, text in made.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    base = [dict(state=d["state"], country=d["country"], city=d["city"], year=YEAR, applied=d["applied"], issued=d["issued"], refused=d["refused"],
                 page=" ".join(f"/{p}/" for p in d["path"].values()), no_page_reason=d["why"]) for d in data]
    # страница на сайте одна, строк по годам несколько: адрес держит только последний год
    base += [dict(state=r["state"], country=r["country"], city=r["city"], year=r["year"], page="", no_page_reason="прежний год")
             for r in con.execute("SELECT state, country, city, year FROM schengen_consulates WHERE year <> ? AND page <> ''", (YEAR,))]
    Path(sys.argv[2]).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in base), encoding="utf-8")
    print(f"консульств в базе {len(base)}, со страницей {len(live)}, страниц новых {n}, оставлено прежних {kept}, по языкам",
          {lg: sum(p.startswith(lg + "/") for p in seen) for lg in T})


if __name__ == "__main__":
    main()
