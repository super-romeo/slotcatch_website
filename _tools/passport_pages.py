"""Страницы «паспорт своей страны за рубежом» и визовых центров, где нет статистики Еврокомиссии.

python _tools/passport_pages.py <куда.jsonl>
Пишет страницы (mass: true, tool: passport) и строки таблицы directions базы знаний visa_bot_italy. Свои страницы узнаёт по строке tool: passport и собирает заново; чужих
не трогает. Без страницы — города из NO: консульство само отменяет или не принимает запись через посредника, место раздаёт лист ожидания либо в стране судят за торговлю записью.
"""
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import city_groups
from consulate_names import DEST
from office_pages import NAMES, OFFICE_ASK, OFFICE_NEW, OFFICE_PRIV, OFFICES, RU_CITY, RU_VISAS
from passport_extra import EXTRA, NO_PAGE, RETURNED, ROWS
from post_cities import CITY, RU_SLUG

W = Path(__file__).resolve().parent.parent
TODAY = "26.12.2026"
LAW = "в стране дела о торговле записью"
LAW_COUNTRIES = {"Турция", "Марокко", "Алжир"}
TR = dict(zip("абвгдеёзиклмнопрстуфхцыэйьъ", "a b v g d e e z i k l m n o p r s t u f h c y e y  ".split(" ")), ж="zh", ч="ch", ш="sh", щ="shch", ю="yu", я="ya")
FR = {"abu-dhabi": "Abou Dabi", "riyadh": "Riyad", "new-york": "New York", "milan": "Milan", "rome": "Rome", "naples": "Naples", "genoa": "Gênes", "munich": "Munich", "frankfurt": "Francfort", "vienna": "Vienne", "palermo": "Palerme", "geneva": "Genève", "brussels": "Bruxelles", "barcelona": "Barcelone", "london": "Londres", "montreal": "Montréal", "quebec": "Québec", "san-francisco": "San Francisco",
      "new-orleans": "La Nouvelle-Orléans", "sao-paulo": "São Paulo", "dubai": "Dubaï", "jerusalem": "Jérusalem", "yaounde": "Yaoundé", "washington": "Washington", "los-angeles": "Los Angeles"}


def q(s):
    return json.dumps(s, ensure_ascii=False)


def slug(s):
    s = "".join(TR.get(c, c) for c in s.lower())
    for x, y in (("ß", "ss"), ("ø", "o"), ("æ", "ae"), ("å", "a"), ("ł", "l"), ("đ", "d"), ("ð", "d"), ("þ", "th"), ("ı", "i"), ("œ", "oe")):
        s = s.replace(x, y)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.replace("'", "")).strip("-")


IT_CITY = dict(milan="Milano", rome="Roma", naples="Napoli", turin="Torino", genoa="Genova", florence="Firenze")


def name(lang, c):
    if lang == "it":
        return IT_CITY.get(c, CITY[c]["en"])
    return FR.get(c, CITY[c]["en"]) if lang == "fr" else CITY[c][{"ru": "ru", "pt": "pt", "de": "de", "es": "es"}.get(lang, "en")]


def city_slug(lang, c):
    if lang == "ru":
        return RU_SLUG.get(c, slug(CITY[c]["ru"]))
    if (lang, c) == ("de", "cologne"):
        return "koeln"  # папка города уже есть
    return c if lang == "en" else slug(name(lang, c))


def vru(c):
    prep = CITY[c]["prep"]
    return ("на " if c == "phuket" else "во " if prep[:2] in ("Фр", "Фл", "Вр") else "в ") + prep


def afr(c):
    n = name("fr", c)
    return "à la " + n[3:] if n.startswith("La ") else "à " + n


def em(c):
    return {"porto": "no", "cairo": "no", "mexico-city": "na", "panama-city": "na", "cape-town": "na"}.get(c, "em")


# что пишет общая часть: язык → отдельные тексты
STEP1 = {
    "it": "Ci scriva quali date Le vanno bene e per quante persone. Prima verifichiamo come il Comune distribuisce i posti e se possiamo prenotare lì; poi Le diciamo il prezzo e i dati necessari.",
    "ru": "Напишите нам, какие даты подходят и сколько человек. Сначала мы проверим, как это консульство раздаёт места и можем ли мы вас там записать, затем назовём цену и скажем, какие данные нужны.",
    "pt": "Escreva para nós: quais datas servem e quantas pessoas. Primeiro verificamos como este órgão distribui as vagas e se podemos agendar lá; depois informamos o preço e os dados necessários.",
    "de": "Schreiben Sie uns, welche Tage passen und für wie viele Personen. Wir prüfen zuerst, wie diese Vertretung Termine vergibt und ob wir dort für Sie buchen können. Danach nennen wir Preis und nötige Angaben.",
    "es": "Escríbanos: qué fechas le sirven y cuántas personas. Primero comprobamos cómo da las citas este consulado y si podemos reservar allí; después le decimos el precio y qué datos hacen falta.",
    "fr": "Écrivez-nous : quelles dates vous conviennent et combien de personnes. Nous vérifions d'abord comment ce consulat attribue les rendez-vous et si nous pouvons y réserver, puis nous vous indiquons le prix et les données nécessaires.",
    "en": "Write to us: which dates suit you and how many people. We first check how this office gives out appointments and whether we can book there, then tell you the price and which details the booking needs.",
}
CLOSE = {
    "it": "Tra un'apertura e l'altra tornano liberi i posti disdetti, perciò dopo la vostra richiesta controlliamo il sito tutto il giorno.",
    "de": "Dazwischen werden stornierte Termine wieder frei, deshalb prüfen wir den Kalender nach Ihrer Anfrage den ganzen Tag.",
    "es": "Entre una apertura y otra vuelven a salir citas canceladas, por eso, después de su pedido, revisamos el sitio todo el día.",
    "fr": "Entre deux ouvertures, des places annulées réapparaissent : après votre demande, nous vérifions donc le site toute la journée.",
    "pt": "Entre uma abertura e outra voltam a aparecer vagas canceladas, por isso, depois do seu pedido, verificamos o site o dia todo.",
    "en": "Cancelled appointments come back in between, so once you order, we check the booking site all day.",
}
EXAM = dict(sub="We follow the opening day and register you in your name as soon as registration opens. You pay only after the registration is confirmed.",
            step2="On the opening day we register you in your name. If seats come back later, we try again.", step3="You get the date and the confirmation and go to the exam with your ID.")
EXAM_BACK = "So once you order, we check the booking site all day."
EXAM_OPEN = "Write to us and we will register you for a date that is still open."
EXAM_WATCH = dict(sub="We watch for returned seats and for the opening day and register you in your name. You pay only after the registration is confirmed.",
                  step2="When a seat comes back or registration opens, we register you in your name.", step3=EXAM["step3"])
EXTRA_CLOSE = {
    "it": "I posti disdetti tornano nel calendario: dopo la Sua richiesta controlliamo il sito tutto il giorno.",
    "pt": "Também voltam a aparecer vagas canceladas; depois do seu pedido, verificamos o site o dia todo.",
    "de": "Stornierte Termine werden wieder frei; nach Ihrer Anfrage prüfen wir den Kalender den ganzen Tag.",
    "es": "Las citas canceladas vuelven a salir; después de su pedido revisamos el sitio todo el día.",
}
EXAM_NEW = "Seats usually go on the opening day and rarely come back, so write to us before it."
DE_TEXT = dict(title="{h} — Hilfe bei der Buchung", desc="{h}: Wir beobachten das offizielle Portal und buchen auf Ihren Namen. Zahlung erst nach der Buchung.")
IT_TEXT = dict(title="{h} — aiuto con la prenotazione", desc="{h}: seguiamo il sito ufficiale e prenotiamo a Suo nome. Si paga solo dopo la prenotazione.")
ES_TEXT = dict(title="{h} — ayuda con la cita", desc="{h}: vigilamos la web oficial y reservamos a su nombre. Se paga solo después de la reserva.")
RU_TEXT = dict(title="{h} — помощь с записью", desc="{h}: следим за сайтом экзаменационного центра и записываем на ваше имя. Оплата только после записи.")
EXAM_RU = dict(sub="Следим за датой открытия записи и записываем вас, как только она откроется. Оплата только после подтверждения.",
               step2="В день открытия записываем вас на ваше имя. Если места вернутся позже, пробуем ещё раз.",
               step3="Вы получаете дату и подтверждение и идёте на экзамен со своим документом.")
EXAM_NEW_RU = "Места обычно уходят в день открытия и возвращаются редко, поэтому напишите нам до него."
MORE = {"nl": "Andere plaatsen", "ar": "مدن أخرى", "zh": "其他城市", "it": "Altre città", "ru": "Другие города", "pt": "Outras cidades", "de": "Andere Städte", "es": "Otras ciudades", "fr": "Autres villes", "en": "Other cities"}

S = {
    "ru": dict(lang="ru", path="zagranpasport-rf", of="России", service_ru="Загранпаспорт РФ", service="Загранпаспорт РФ", portal=lambda x: f"{x}.kdmid.ru/queue", site=lambda x: f"https://{x}.kdmid.ru/queue/",
               h1=lambda c: f"Запись на загранпаспорт РФ {vru(c)}", place=lambda c: f"{'Генконсульство' if c in RU_GK else 'Секция интересов' if c == 'tbilisi' else 'Посольство'} России {vru(c)}",
               title="{h} — поможем поймать место", desc="{h}: следим за официальным сайтом и записываем вас на ваше имя. Оплата только после записи.", hub=("ru/zagranpasport-rf-za-granicey", "Запись на загранпаспорт РФ за границей"),
               scarcity="Запись в консульства РФ по всему миру не работала с 16.12.2026; в Европе и до сбоя ждали недели и месяцы",
               blockers="МИД РФ предупреждает о ботах и посредниках; запрета записывать другого не нашли. Данные записи должны совпадать с данными посетителя",
               src="https://meduza.io/news/2026/12/22/zapis-v-rossiyskie-konsulstva-po-vsemu-miru-ne-rabotaet-pochti-nedelyu-v-nekotoryh-stranah-ee-i-tak-prihoditsya-zhdat-mesyatsami (22.12.2026)", group="Граждане РФ, живущие за границей",
               release="Запись открывается только на ближайший календарный месяц. Если свободного времени нет, система ставит вас в лист ожидания, а предложенное место держится 24 часа. Во второй половине декабря 2026 года запись не работала во всех консульствах сразу, и желающих накопилось много. После вашей заявки мы проверяем сайт весь день."),
    "br": dict(lang="pt", path="passaporte-brasileiro", of="Бразилии", service_ru="Бразильский паспорт", service="Passaporte brasileiro", portal=lambda x: f"ec-{x}.itamaraty.gov.br", site=lambda x: f"https://ec-{x}.itamaraty.gov.br/",
               h1=lambda c: f"Agendamento de passaporte brasileiro {em(c)} {name('pt', c)}", place=lambda c: f"Consulado do Brasil {em(c)} {name('pt', c)}",
               title="{h} — ajuda com a vaga", desc="{h}: acompanhamos o site oficial e agendamos em seu nome. Pagamento só depois do agendamento.", hub=("pt/passaporte-brasileiro-no-exterior", "Agendamento de passaporte brasileiro no exterior"),
               scarcity="Жалоб по этому городу не нашли; свежая жалоба — на бразильские консульства в Португалии (07.12.2026)", blockers="Личный вход e-Consular: сначала проверка документов, потом даты",
               src="https://dnbrasil.dn.pt/diplomacia-br/brasileiros-enfrentam-falta-de-vagas-para-renovar-passaporte-em-portugal-itamaraty-nega (07.12.2026)", group="Бразильцы, живущие за границей",
               release="Primeiro os documentos são enviados pelo e-Consular; o consulado confere e só depois libera as datas para escolher. As vagas abrem em horários diferentes, por isso, depois do seu pedido, verificamos o site o dia todo."),
    "de": dict(lang="de", path="deutscher-reisepass", of="Германии", service_ru="Немецкий паспорт и удостоверение личности", service="Reisepass und Personalausweis", portal=lambda x: "service2.diplo.de",
               site=lambda x: f"https://service2.diplo.de/rktermin/extern/choose_realmList.do?locationCode={x}",
               h1=lambda c: f"Termin für den deutschen Reisepass in {name('de', c)}", place=lambda c: f"Deutsche Auslandsvertretung in {name('de', c)}",
               title="{h} — Hilfe bei der Buchung", desc="{h}: Wir beobachten die offizielle Seite und buchen auf Ihren Namen. Zahlung erst nach der Buchung.", hub=("de/deutscher-reisepass-im-ausland", "Termin für den deutschen Reisepass im Ausland"),
               scarcity="Общая фраза ведомства: из-за спроса места бывают заняты заранее", blockers="Запись на данные самого заявителя; запрета записывать другого не нашли", src="", group="Немцы, живущие за границей",
               release="Freie Termine erscheinen im Buchungskalender des Auswärtigen Amts. Sind alle vergeben, kommen neue und stornierte Termine zu unterschiedlichen Zeiten dazu, deshalb prüfen wir den Kalender nach Ihrer Anfrage den ganzen Tag."),
    "es": dict(lang="es", path="pasaporte-espanol", of="Испании", service_ru="Испанский паспорт", service="Pasaporte español", portal=lambda x: "www.exteriores.gob.es", site=lambda x: f"https://www.exteriores.gob.es/Consulados/{x}/es/Paginas/index.aspx",
               h1=lambda c: f"Cita para el pasaporte español en {name('es', c)}", place=lambda c: f"Consulado de España en {name('es', c)}",
               title="{h} — ayuda con la cita", desc="{h}: seguimos el sitio oficial y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-espanol-en-el-extranjero", "Cita para el pasaporte español en el extranjero"),
               scarcity="Часть консульств Испании сама пишет, что мест на паспорт не хватает (Брюссель, Оттава, Нью-Йорк, Мендоса)", blockers="Нужна запись в консульском реестре; консульства предупреждают о мошенниках, продающих записи", src="", group="Испанцы, живущие за границей",
               release="La cita se pide en línea y hay que estar inscrito en el Registro de Matrícula Consular. Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día."),
    "ar": dict(lang="es", path="pasaporte-argentino", of="Аргентины", service_ru="Аргентинский паспорт и DNI", service="Pasaporte y DNI argentino", portal=lambda x: f"{x}.cancilleria.gob.ar", site=lambda x: f"https://{x}.cancilleria.gob.ar/",
               h1=lambda c: f"Turno para pasaporte y DNI argentino en {name('es', c)}", place=lambda c: f"Consulado argentino en {name('es', c)}",
               title="{h} — ayuda con el turno", desc="{h}: seguimos el sitio oficial y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-argentino-en-el-exterior", "Turno para pasaporte y DNI argentino en el exterior"),
               scarcity="Свежей жалобы по этому городу не нашли; выездные приёмы разбирают целиком (Виго, 11.2026)", blockers="Запись именная, повторная на одного человека отменяется", src="", group="Аргентинцы, живущие за границей",
               release="Los turnos se otorgan en línea y son personales. Los nuevos y los cancelados aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día."),
    "mx": dict(lang="es", path="pasaporte-mexicano", of="Мексики", service_ru="Мексиканский паспорт", service="Pasaporte mexicano", portal=lambda x: "citas.sre.gob.mx", site=lambda x: f"https://consulmex.sre.gob.mx/{x}/",
               h1=lambda c: f"Cita para el pasaporte mexicano en {name('es', c)}", place=lambda c: f"Consulado de México en {name('es', c)}",
               title="{h} — ayuda con la cita", desc="{h}: seguimos el sitio oficial y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-mexicano-en-el-exterior", "Cita para el pasaporte mexicano en el exterior"),
               scarcity="Консульства открывают места раз в месяц или раз в неделю; жалобы по этому городу не нашли", blockers="Запись через кабинет MiConsulado; запись бесплатна", src="https://consulmex.sre.gob.mx/reinounido/es/contenido/270-calendario-de-apertura-de-citas-de-pasaportes", group="Мексиканцы, живущие за границей",
               release="Las citas se abren por tandas en MiConsulado: según el consulado, cada semana o una vez al mes para el mes siguiente. Después de su pedido revisamos el sitio todo el día, también por las citas canceladas."),
    "pe": dict(lang="es", path="pasaporte-peruano", of="Перу", service_ru="Перуанский паспорт", service="Pasaporte peruano", portal=lambda x: "www.consulado.pe", site=lambda x: f"https://www.consulado.pe/es/{x}/Paginas/Inicio.aspx",
               h1=lambda c: f"Cita para el pasaporte peruano en {name('es', c)}", place=lambda c: f"Consulado del Perú en {name('es', c)}",
               title="{h} — ayuda con la cita", desc="{h}: seguimos el sitio oficial y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-peruano-en-el-exterior", "Cita para el pasaporte peruano en el exterior"),
               scarcity="Консульство в Валенсии советует пробовать снова через 15 дней, когда мест нет; по прочим городам жалобы не нашли", blockers="Паспорт оформляют лично", src="https://www.consulado.pe/es/Valencia/tramite/Paginas/pasaporte.aspx", group="Перуанцы, живущие за границей",
               release="La cita se pide en la página del consulado. Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día."),
    "cl": dict(lang="es", path="pasaporte-chileno", of="Чили", service_ru="Чилийский паспорт и удостоверение", service="Pasaporte y cédula chilena", portal=lambda x: "tramites.minrel.gov.cl", site=lambda x: f"https://www.chile.gob.cl/{x}/",
               h1=lambda c: f"Hora para pasaporte y cédula chilena en {name('es', c)}", place=lambda c: f"Consulado de Chile en {name('es', c)}",
               title="{h} — ayuda con la hora", desc="{h}: seguimos la Agenda Virtual y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-chileno-en-el-exterior", "Hora para pasaporte y cédula chilena en el exterior"),
               scarcity="Жалобы по этому городу не нашли; в Сан-Паулу запись обязательна с 01.12.2026", blockers="На приём входит только сам заявитель", src="https://www.chile.gob.cl/sao-paulo/consulado-atendera-exclusivamente-con-hora-reservada-a-traves-de-la", group="Чилийцы, живущие за границей",
               release="La hora se reserva en la Agenda Virtual del Ministerio de Relaciones Exteriores de Chile. Las horas nuevas y las canceladas aparecen en distintos momentos, por eso, después de su pedido, revisamos el sitio todo el día."),
    "ec": dict(lang="es", path="pasaporte-ecuatoriano", of="Эквадора", service_ru="Эквадорский паспорт", service="Pasaporte ecuatoriano", portal=lambda x: "citas.cancilleria.gob.ec", site=lambda x: f"https://www.cancilleria.gob.ec/{x}/",
               h1=lambda c: f"Cita para el pasaporte ecuatoriano en {name('es', c)}", place=lambda c: f"Consulado del Ecuador en {name('es', c)}",
               title="{h} — ayuda con la cita", desc="{h}: seguimos el sitio oficial y reservamos a su nombre. Paga solo después de la reserva.", hub=("es/pasaporte-ecuatoriano-en-el-exterior", "Cita para el pasaporte ecuatoriano en el exterior"),
               scarcity="Жалобы по этому городу не нашли", blockers="Личный вход в систему записи", src="", group="Эквадорцы, живущие за границей",
               release="La cita se pide en el sistema de la Cancillería del Ecuador. Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día."),
    "fr": dict(lang="fr", path="passeport-francais", of="Франции", service_ru="Французский паспорт и удостоверение личности", service="Passeport et carte d'identité", portal=lambda x: f"{x}.consulfrance.org", site=lambda x: f"https://{x}.consulfrance.org/",
               h1=lambda c: f"Rendez-vous passeport français {afr(c)}", place=lambda c: f"Consulat de France {afr(c)}",
               title="{h} — aide à la réservation", desc="{h} : nous surveillons le site officiel et réservons à votre nom. Paiement après la réservation.", hub=("fr/passeport-francais-a-l-etranger", "Rendez-vous passeport français à l'étranger"),
               scarcity="Жалобы 2026 года на сайте Services Publics+: Нью-Йорк, Сан-Франциско, Лондон, Ливерпуль; по прочим городам не нашли", blockers="Паспорт подают лично; запрета записывать другого не нашли", src="https://www.plus.transformation.gouv.fr/experiences/7550406_difficile-dobtenir-un-rdv-et-une-des-agente-tres-desagreable (15.10.2026)", group="Французы, живущие за границей",
               release="Le passeport se demande au consulat uniquement sur rendez-vous. Les nouveaux créneaux et les annulations apparaissent à des heures variables : après votre demande, nous vérifions donc le site toute la journée."),
}

MAGHREB = {"dz": ("algérien", "Алжира", "Алжирский паспорт", "Алжирцы", "d'Algérie"), "ma": ("marocain", "Марокко", "Марокканский паспорт и удостоверение (CNIE)", "Марокканцы", "du Maroc"), "tn": ("tunisien", "Туниса", "Тунисский паспорт", "Тунисцы", "de Tunisie")}


def maghreb(key, portal, site, scarcity, blockers, src, release):
    adj, of, service_ru, people, de = MAGHREB[key]
    return dict(lang="fr", path=f"passeport-{slug(adj)}", of=of, service_ru=service_ru, service=f"Passeport {adj}", portal=portal, site=site, h1=lambda c: f"Rendez-vous passeport {adj} {afr(c)}", place=lambda c: f"Consulat {de} {afr(c)}",
                title="{h} — aide à la réservation", desc="{h} : nous surveillons le site officiel et réservons à votre nom. Paiement après la réservation.", hub=(f"fr/passeport-{slug(adj)}-a-l-etranger", f"Rendez-vous passeport {adj} à l'étranger"),
                scarcity=scarcity, blockers=blockers, src=src, group=f"{people}, живущие за границей", release=release)


S["dz"] = maghreb("dz", lambda x: f"{x}.mfa.gov.dz", lambda x: f"https://{x}.mfa.gov.dz/", "Марсель — первое место через четыре месяца, Монпелье — на октябрь нет ни одного (2026); по прочим городам свежих данных нет", "Подаёт сам заявитель; для каждого человека своё место; в Монреале нужен номер консульской карты",
                  "https://www.visa-algerie.com/passeport-algerien-nantes-lille-montpellier-voici-letat-des-rendez-vous-dans-les-consulats-dalgerie-en-france/ · https://algerienomades.com/consulat-algerie-lille-passeport-biometrique-document-rdv/",
                  "Le passeport se demande au consulat uniquement sur rendez-vous, et chaque personne a le sien, même un nourrisson. Les créneaux s'ouvrent par vagues et des places annulées réapparaissent à tout moment : après votre demande, nous vérifions donc le site toute la journée.")
S["ma"] = maghreb("ma", lambda x: "rdv.consulat.ma", lambda x: "https://rdv.consulat.ma/", "Во Франции ждут три-четыре недели, есть платные помощники с записью (2026)", "Официальная инструкция разрешает владельцу кабинета записать другого человека; на приём он приходит сам",
                  "https://www.prepa-rdv-consulat-maroc.fr/guide-complet-rdv-consulat-maroc-mre · https://marocains-du-monde.org/rendez-vous-consulat-maroc-par-pays/",
                  "Le rendez-vous est obligatoire pour la CNIE et le passeport. Il se prend sur le portail des consulats. Les nouveaux créneaux et les annulations apparaissent à des heures variables : après votre demande, nous vérifions donc le portail toute la journée.")
S["tn"] = maghreb("tn", lambda x: f"{x}.econsulat.tn", lambda x: f"https://{x}.econsulat.tn/fr", "Консульства просят подавать заранее: Милан (14.11.2026), Париж (04.12.2026); жалоб на нехватку мест не нашли", "Личный кабинет E-Consulat: сначала документы, потом место",
                  "https://fr.allafrica.com/stories/202611150028.html (14.11.2026)",
                  "Le rendez-vous se prend dans l'espace personnel E-Consulat, après le dépôt des pièces numérisées. Les nouveaux créneaux et les annulations apparaissent à des heures variables : après votre demande, nous vérifions donc le site toute la journée.")
S["ptc"] = dict(S["br"], path="passaporte-portugues", of="Португалии", service_ru="Португальский паспорт и Cartão de Cidadão", service="Passaporte e Cartão de Cidadão", portal=lambda x: "agendamentos.mne.gov.pt", site=lambda x: f"https://{x}.consuladoportugal.mne.gov.pt/pt/",
                h1=lambda c: f"Agendamento de passaporte português {em(c)} {name('pt', c)}", place=lambda c: f"Consulado de Portugal {em(c)} {name('pt', c)}", hub=("pt/passaporte-portugues-no-estrangeiro", "Agendamento de passaporte português no estrangeiro"), group="Португальцы, живущие за границей",
                scarcity="Консульства выкладывают места порциями — раз в неделю или раз в месяц; людей в консульствах не хватает (2026). Жалоб по этому городу не нашли", blockers="Личный вход на портал; Бенгела отменяет записи с нарушениями. В Бразилии запись — по распознаванию лица",
                src="https://theportugalpost.com/posts/host-country-hiring-mandates-threaten-to-thin-staff-at-portuguese-consulates · https://curitiba.consuladoportugal.mne.gov.pt/pt/assuntos-consulares/agendamento",
                release="Muitos consulados abrem as vagas por lotes, uma vez por semana ou por mês. Entre um lote e outro aparecem vagas canceladas, por isso, depois do seu pedido, verificamos o portal o dia todo.")
S["ve"] = dict(S["pe"], path="pasaporte-venezolano", of="Венесуэлы", service_ru="Венесуэльский паспорт", service="Pasaporte venezolano", portal=lambda x: "www.saime.gob.ve", site=lambda x: "https://www.saime.gob.ve/", h1=lambda c: f"Cita para el pasaporte venezolano en {name('es', c)}",
               place=lambda c: f"Embajada de Venezuela en {name('es', c)}", hub=("es/pasaporte-venezolano-en-el-exterior", "Cita para el pasaporte venezolano en el exterior"), group="Венесуэльцы, живущие за границей",
               scarcity="На декабрь открыли только три дня, новых дат 2026 года не объявили (03.12.2026)", blockers="Личный кабинет SAIME", src="https://gestion.pe/peru/venezolanos-abarrotan-embajada-en-lima-ante-las-ultimas-citas-de-pasaporte-del-2026-noticia/",
               release="Las citas se piden en la cuenta personal del SAIME y se dan para pocos días. En diciembre de 2026 solo hubo tres días de atención, y no se anunciaron más fechas para ese año. Después de su pedido revisamos el sitio todo el día.")
S["mae"] = dict(S["es"], path="pasaporte-marroqui", of="Марокко", service_ru="Марокканский паспорт и удостоверение (CNIE)", service="Pasaporte marroquí", portal=lambda x: "www.consulat.ma", site=lambda x: "https://www.consulat.ma/", h1=lambda c: f"Cita para el pasaporte marroquí en {name('es', c)}",
                place=lambda c: f"Consulado de Marruecos en {name('es', c)}", hub=("es/pasaporte-marroqui-en-espana", "Cita para el pasaporte marroquí en España"), group="Марокканцы Испании",
                scarcity="Февраль 2026: мест нет, их перепродают по 30–100 €; апрель: Мурсия занята до конца мая. Свежих данных за осень нет", blockers="Личный кабинет; запрета записывать другого не нашли", src="https://en.bladi.net/moroccan-consulates-in-spain-overwhelmed-regularization,119323.html",
                release="En 2026 los consulados de Marruecos en España pasaron semanas sin citas libres para pasaportes y poderes. Las citas nuevas y las canceladas aparecen a distintas horas, por eso, después de su pedido, revisamos el sitio todo el día.")


def english(nation, of, service_ru, portal, site, group, scarcity, blockers, src, release):
    low = nation.lower()
    return dict(lang="en", path=f"{low}-passport", of=of, service_ru=service_ru, service=f"{nation} passport", portal=portal, site=site, h1=lambda c: f"{nation} passport appointment in {CITY[c]['en']}",
                place=lambda c: f"{NATION_OF[nation]} consulate in {CITY[c]['en']}", title="{h} — booking help", desc="{h}: we watch the official site and book in your name. You pay only after the booking.",
                hub=(f"en/{low}-passport-abroad", f"{nation} passport appointments abroad"), scarcity=scarcity, blockers=blockers, src=src, group=group, release=release)


NATION_OF = {"Polish": "Polish", "Serbian": "Serbian", "Hungarian": "Hungarian", "Moldovan": "Moldovan", "Armenian": "Armenian"}
NEW = "New appointments and cancellations appear at different times, so once you order, we check the booking site all day."
S["pl"] = english("Polish", "Польши", "Польский паспорт", lambda x: "secure.e-konsulat.gov.pl", lambda x: "https://secure.e-konsulat.gov.pl/", "Поляки, живущие за границей", "Чикаго: очередь 4 000 человек бывает заполнена (13.10.2026); Лондон: лист ожидания; по прочим городам жалоб не нашли",
                  "МИД Польши отмежёвывается от платных посредников; запрета записывать другого не нашли", "https://www.gov.pl/web/usa/zapisy-na-wizyty-paszportowe-w-konsulacie-generalnym-rp-w-chicago (13.10.2026)", "Appointments are booked in e-Konsulat, and the application is made in person. " + NEW)
S["rs"] = english("Serbian", "Сербии", "Сербский паспорт", lambda x: "ezakazivanje.ekonzulat.gov.rs", lambda x: f"https://{x}.mfa.gov.rs/", "Сербы, живущие за границей", "Чикаго: сбой записи и список ожидающих (10.12.2026); по прочим городам жалоб не нашли",
                  "Одна запись на человека и действие; Франкфурт удаляет записи людей не из своего округа", "https://chicago.mfa.gov.rs/lat/gradjani/usluge/putne-isprave (10.12.2026)", "Appointments are booked in the eKonzulat system: one appointment per person and per service. " + NEW)
S["hu"] = english("Hungarian", "Венгрии", "Венгерский паспорт", lambda x: "konzinfobooking.mfa.gov.hu", lambda x: f"https://{x}.mfa.gov.hu/", "Венгры, живущие за границей", "Жалоб не нашли; Эдинбург советует смотреть места на следующий день", "Правила о записи другим человеком не нашли",
                  "https://edinburgh.mfa.gov.hu/en/consular-office-general-information", "Appointments are booked in the Konzinfo calendar. When it is empty, the consulates advise checking again the next day. " + NEW)
S["md"] = english("Moldovan", "Молдавии", "Молдавский паспорт", lambda x: "programari.gov.md", lambda x: "https://programari.gov.md/en/mae", "Граждане Молдавии, живущие за границей", "Жалоб не нашли", "Паспорт взрослый подаёт лично; правила о записи другим человеком не нашли",
                  "https://programari.gov.md/en/mae", "Appointments are booked on the government portal programari.gov.md: choose the mission, the service and a free time. " + NEW)
S["am"] = english("Armenian", "Армении", "Армянский паспорт", lambda x: "consular.e-gov.am", lambda x: f"https://{x}.mfa.am/en/", "Граждане Армении, живущие за границей", "Жалоб не нашли", "Одно место — один человек и одна услуга", "https://hungary.mfa.am/en/news/2026/07/17/regarding-the-consular-services-provided-at-the-embassy-of-armenia-in-hungary/16092 (17.07.2026)",
                  "Appointments are booked online: one person and one service per slot. " + NEW)

RU_GK = set("salzburg marseille barcelona milan palermo edinburgh geneva haifa gyumri antalya trabzon istanbul uralsk osh khujand guangzhou harbin shanghai hong-kong ho-chi-minh-city da-nang phuket houston montreal toronto mumbai karachi jeddah dubai alexandria cape-town osaka sydney".split())
SAME = lambda s: {c: c.replace("-", "") for c in s.split()}
# город → как его зовёт сайт консульства
POSTS = {
    "ru": {**SAME("salzburg paris marseille barcelona milan palermo madrid edinburgh dublin brussels luxembourg bern geneva stockholm oslo helsinki tallinn riga vilnius warsaw budapest sofia athens haifa tbilisi yerevan gyumri baku astana uralsk bishkek osh tashkent dushanbe khujand ashgabat minsk podgorica sarajevo ljubljana zagreb washington ottawa montreal toronto houston bogota caracas phuket bangkok jakarta singapore hanoi beijing shanghai guangzhou hong-kong harbin tokyo osaka seoul mumbai colombo dhaka islamabad karachi dubai doha manama muscat riyadh jeddah beirut amman cairo alexandria tunis cape-town nairobi pretoria sydney wellington istanbul ankara antalya trabzon rabat"),
           "vienna": "wien", "rome": "roma", "the-hague": "hague", "tel-aviv": "telaviv", "mexico-city": "mexico", "ho-chi-minh-city": "hochiminh", "da-nang": "danang"},
    "br": {**SAME("porto barcelona bogota buenos-aires caracas chicago cochabamba cordoba faro frankfurt georgetown hartford hong-kong houston lagos lima los-angeles luanda maputo mendoza montreal paris pretoria quito rivera santiago sydney toronto vancouver atlanta dublin miami orlando washington"),
           "amsterdam": "amsterda", "asuncion": "assuncao", "beirut": "beirute", "berlin": "berlim", "brussels": "bruxelas", "canberra": "camberra", "guangzhou": "cantao", "copenhagen": "copenhague", "edinburgh": "edimburgo",
           "stockholm": "estocolmo", "geneva": "genebra", "hamamatsu": "hamamatsu", "havana": "havana", "helsinki": "helsinque", "london": "londres", "madrid": "madri", "marseille": "marselha", "mexico-city": "mexico", "milan": "milao",
           "moscow": "moscou", "munich": "munique", "nagoya": "nagoia", "new-york": "novayork", "panama-city": "panama", "beijing": "pequim", "rome": "roma", "san-francisco": "saofrancisco", "tokyo": "toquio", "warsaw": "varsovia",
           "shanghai": "xangai", "zurich": "zurique", "istanbul": "istambul"},
    "de": dict(x.split(":") for x in "abuja:abuj almaty:alma amsterdam:amst asuncion:asun athens:athe atlanta:atla bangkok:bangk barcelona:barc belgrade:belg bern:bern boston:bost wroclaw:bres budapest:buda bucharest:buka canberra:canb caracas:cara chengdu:cheng chicago:chic colombo:colo dakar:daka gdansk:danz dhaka:dhak doha:doha dubai:duba edinburgh:edin guatemala-city:guat harare:hara helsinki:hels ho-chi-minh-city:hoch hong-kong:hong houston:hous jakarta:jaka cairo:kair kampala:kamp guangzhou:kant kinshasa:kins copenhagen:kope krakow:krak kuala-lumpur:kual kuwait-city:kuwa ljubljana:laib las-palmas:lasp lima:lima lisbon:liss london:lond los-angeles:losa lyon:lyon manila:mani marseille:mars mexico-city:mexi montevideo:monte nairobi:nair delhi:newd new-york:newy osaka:osak palma:palm panama-city:pana beijing:peki phnom-penh:phno prague:prag pretoria:pret quito:quit ramallah:rama rome:rom san-jose:sanj sao-paulo:saop seoul:seou shanghai:shan sofia:sofi stockholm:stoc strasbourg:stra sydney:sydn taipei:taip thessaloniki:thes tbilisi:tifl tokyo:toky toronto:toro vancouver:vanc vientiane:vien warsaw:wars washington:wash wellington:well vienna:wien windhoek:wind zagreb:zagr buenos-aires:buen tel-aviv:tela havana:hava paris:pari san-francisco:sanf ankara:anka izmir:izmi rabat:raba algiers:algi".split()),
    "es": {**SAME("andorra agadir bahia-blanca amsterdam bogota boston chicago caracas dusseldorf cordoba buenos-aires casablanca guadalajara larache lima houston guayaquil los-angeles lyon manila melbourne miami monterrey mendoza montevideo montreal nador rabat rio-de-janeiro porto-alegre rosario montpellier pau santo-domingo quito san-francisco stuttgart sao-paulo toulouse sydney toronto washington shanghai zurich oran"),
           "bern": "berna", "bayonne": "bayona", "algiers": "argel", "bordeaux": "burdeos", "brussels": "bruselas", "guangzhou": "canton", "cape-town": "ciudaddelcabo", "edinburgh": "edimburgo", "frankfurt": "francfort", "geneva": "ginebra",
           "strasbourg": "estrasburgo", "hong-kong": "hongkong", "hamburg": "hamburgo", "istanbul": "estambul", "havana": "lahabana", "london": "londres", "lisbon": "lisboa", "marseille": "marsella", "jerusalem": "jerusalen", "milan": "milan",
           "mexico-city": "mexico", "moscow": "moscu", "manchester": "manchester", "munich": "munich", "porto": "oporto", "new-york": "nuevayork", "paris": "paris", "san-juan": "sanjuandepuertorico", "naples": "napoles", "rome": "roma",
           "beijing": "pekin", "santa-cruz": "santacruzdelasierra", "st-petersburg": "sanpetersburgo", "santiago": "santiagodechile", "tangier": "tanger", "tetouan": "tetuan"},
    "ar": dict(x.split(":") for x in "barcelona:cbarc vigo:cvigo madrid:cmadr rome:croma milan:cmila london:clond bonn:cbonn frankfurt:cfran hamburg:chamb new-york:cnyor miami:cmiam chicago:cchic houston:chous atlanta:catla toronto:ctoro valparaiso:cvalp concepcion:cconc puerto-montt:cpmon colonia:ccolo paysandu:cpays montevideo:cmdeo rio-de-janeiro:crioj florianopolis:cflor curitiba:ccuri belo-horizonte:cbelo recife:creci encarnacion:cenca uruguaiana:curug asuncion:casun villazon:cvill tarija:ctari lima:clima guayaquil:cguay mexico-city:cmexi shanghai:cshan palma:cmall".split()),
    "mx": {**SAME("albuquerque atlanta austin barcelona boise boston brownsville calexico calgary chicago dallas del-rio denver detroit douglas eagle-pass el-paso frankfurt fresno houston indianapolis kansas-city laredo las-vegas leamington little-rock los-angeles mcallen miami milan milwaukee montreal nashville new-orleans nogales omaha orlando oxnard phoenix portland presidio raleigh sacramento san-antonio san-bernardino san-diego san-francisco santa-ana seattle toronto tucson vancouver washington yuma"),
           "philadelphia": "filadelfia", "madrid": "espana", "paris": "francia", "london": "reinounido", "new-york": "nuevayork", "st-paul": "saintpaul", "salt-lake-city": "saltlake", "san-jose-california": "sanjose", "guatemala-city": "guatemala"},
    "pe": dict(x.split(":") for x in "amsterdam:Amsterdam asuncion:Asuncion atlanta:Atlanta barcelona:Barcelona bilbao:Bilbao bogota:Bogota boston:Boston brussels:Bruselas buenos-aires:BuenosAires caracas:Caracas chicago:Chicago cochabamba:Cochabamba cordoba:Cordoba dallas:Dallas denver:Denver florence:Florencia genoa:Genova geneva:Ginebra guayaquil:Guayaquil hamburg:Hamburgo hartford:Hartford houston:Houston la-paz:LaPaz lisbon:Lisboa london:Londres los-angeles:LosAngeles madrid:Madrid mendoza:Mendoza mexico-city:Mexico miami:Miami milan:Milan montevideo:Montevideo montreal:Montreal munich:Munich nagoya:Nagoya new-york:NuevaYork panama-city:Panama paris:Paris paterson:Paterson quito:Quito rio-de-janeiro:RiodeJaneiro rome:Roma san-francisco:SanFrancisco sao-paulo:SanPablo santa-cruz:SantaCruz santiago:Santiago seville:Sevilla tokyo:Tokio toronto:Toronto turin:Turin valencia:Valencia vancouver:Vancouver".split()),
    "cl": {**{c: c for c in "amsterdam asuncion bahia-blanca barcelona berlin bogota buenos-aires caracas chicago cordoba frankfurt guayaquil houston la-paz lima los-angeles madrid melbourne mendoza miami milan montevideo montreal munich oslo paris porto-alegre quito rio-de-janeiro rosario san-francisco sao-paulo toronto vancouver washington".split()},
           "brussels": "bruselas", "stockholm": "estocolmo", "hamburg": "hamburgo", "london": "londres", "mexico-city": "mexico", "new-york": "nueva-york", "rome": "roma", "tokyo": "tokio"},
    "ec": dict(x.split(":") for x in "barcelona:barcelona brussels:bruselas caracas:caracas chicago:chicago genoa:genova geneva:ginebra hamburg:hamburgo houston:houston london:londres los-angeles:losangeles madrid:madrid milan:milan newark:newjersey phoenix:phoenix rome:roma toronto:toronto valencia:valencia washington:washington".split()),
    "fr": dict(x.split(":") for x in "amsterdam:amsterdam atlanta:atlanta barcelona:barcelone boston:boston brussels:bruxelles chicago:chicago dubai:dubai geneva:geneve hong-kong:hongkong houston:houston jerusalem:jerusalem los-angeles:losangeles luxembourg:luxembourg miami:miami montreal:montreal new-york:newyork new-orleans:nouvelleorleans recife:recife san-francisco:sanfrancisco sao-paulo:saopaulo toronto:toronto tunis:tunis vancouver:vancouver washington:washington zurich:zurich istanbul:istanbul algiers:alger oran:oran".split()),
    "pl": SAME("chicago london madrid barcelona rome milan hamburg munich berlin oslo new-york los-angeles manila"),
    "rs": {**SAME("athens berlin brussels budapest canberra chicago copenhagen frankfurt hamburg ljubljana london madrid mostar munich new-york oslo paris podgorica rijeka salzburg sarajevo stockholm strasbourg stuttgart sydney thessaloniki timisoara toronto trieste vienna vukovar zagreb zurich"), "abu-dhabi": "abudhabi", "banja-luka": "banjaluka", "herceg-novi": "hercegnovi"},
    "hu": SAME("barcelona bern chicago copenhagen dublin dusseldorf edinburgh los-angeles madrid manchester montreal new-york oslo paris stockholm stuttgart tel-aviv toronto washington"),
    "md": SAME("budapest beijing washington tel-aviv tokyo ottawa london barcelona the-hague baku madrid astana geneva minsk delhi athens ankara vilnius prague vienna riga dublin brussels tallinn nice doha chicago bucharest stockholm frankfurt warsaw lisbon istanbul abu-dhabi sofia"),
    "dz": dict(x.split(":") for x in "alicante:calicante besancon:cbesancon bobigny:cbobigny bordeaux:cbordeaux creteil:ccreteil dubai:cgdubai frankfurt:cgfrankfurt istanbul:cgistanbul lille:cglille london:cglondon lyon:cglyon marseille:cgmarseille milan:cgmilan montreal:cgmontreal naples:cgnaples new-york:cgnewyork paris:cgparis grenoble:cgrenoble strasbourg:cgstrasbourg tunis:cgtunis metz:cmetz montpellier:cmontpellier nanterre:cnanterre nantes:cnantes nice:cnice pontoise:cpontoise toulouse:ctoulouse abu-dhabi:embabudhabi berlin:embberlin doha:embdoha madrid:embmadrid ottawa:embottawa riyadh:embriyadh rome:embrome stockholm:embstockholm".split()),
    "ma": SAME("paris lyon marseille bordeaux strasbourg toulouse lille montpellier orly villemomble pontoise colombes mantes-la-jolie bastia dijon orleans rennes"),
    "mae": SAME("madrid barcelona bilbao valencia algeciras almeria tarragona murcia"),
    "tn": dict(x.split(":") for x in "berlin:ber genoa:gen grenoble:gre london:lon lyon:lyo madrid:mad marseille:mar milan:mil munich:mun naples:nap palermo:pal paris:par rome:rom strasbourg:str toulouse:tou vienna:vie".split()),
    "ptc": dict(x.split(":") for x in "london:londres manchester:manchester paris:paris lyon:lyon bordeaux:bordeus strasbourg:estrasburgo marseille:marselha toulouse:toulouse luxembourg:luxemburgo geneva:genebra zurich:zurique stuttgart:estugarda dusseldorf:dusseldorf hamburg:hamburgo newark:newark new-york:novaiorque boston:boston san-francisco:saofrancisco toronto:toronto montreal:montreal vancouver:vancouver luanda:luanda maputo:maputo barcelona:barcelona curitiba:curitiba belo-horizonte:belohorizonte porto-alegre:portoalegre sao-paulo:saopaulo rio-de-janeiro:riodejaneiro recife:recife".split()),
    "ve": SAME("lima"),
    "am": dict(x.split(":") for x in "washington:usa budapest:hungary rome:italy london:uk brussels:belgium sofia:bulgaria tbilisi:georgia athens:greece bucharest:romania warsaw:poland the-hague:netherlands tel-aviv:israel kuwait-city:kuwait abu-dhabi:uae".split()),
}
AGENT = "консульство не принимает или отменяет запись через посредника"
WAIT = "место раздаёт лист ожидания: ловить нечего"
# запрет ведомства страницу не отменяет (слово Владельца 26.12.2026: «только если уголовная ответственность»), но на странице сказан прямо
BANNED = {("br", c): AGENT for c in "atlanta dublin miami orlando washington porto".split()}
BANNED |= {("de", "havana"): "записи с почты посредников не принимают", ("es", "guadalajara"): "консульство пишет, что запись личная, и просит не пользоваться чужими услугами",
           ("es", "havana"): "консульство предупреждает о блокировке и отмене записей, сделанных посредником", ("pl", "manila"): "посольство пишет, что посредники запись обеспечить не могут"}
WARN = {"pt": "O consulado pede que o próprio interessado faça o agendamento e pode cancelar o que for feito por outra pessoa.", "es": "El Consulado pide que cada persona reserve su propia cita y puede anular la que haga otra persona.",
        "de": "Die Vertretung verlangt, dass Antragsteller ihren Termin selbst buchen, und kann von anderen gebuchte Termine streichen.", "en": "The embassy asks applicants to book for themselves and may cancel a booking made by someone else."}
NO = {("de", "buenos-aires"): WAIT, ("de", "tel-aviv"): WAIT, ("de", "paris"): WAIT, ("de", "san-francisco"): WAIT + " (не меньше трёх месяцев)", ("es", "boston"): "места дают по письму, а не на сайте"}
NO |= {("ptc", c): "запись — по распознаванию лица самого заявителя" for c in "curitiba belo-horizonte porto-alegre sao-paulo rio-de-janeiro recife".split()}
# что известно про выпуск мест именно в этом городе: первым предложением вместо общего
FACT = {
    ("de", "vienna"): "Neue Termine schaltet die Botschaft montags zwischen 10 und 11 Uhr und donnerstags zwischen 16 und 17 Uhr frei.",
    ("de", "athens"): "Neue Passtermine werden freitags am Vormittag freigeschaltet.",
    ("de", "sao-paulo"): "Neue Termine werden freitags am Vormittag freigeschaltet, an Feiertagen schon donnerstags. Das Generalkonsulat schreibt selbst, dass die Nachfrage hoch ist.",
    ("de", "lisbon"): "Neue Termine werden an jedem Werktag freigeschaltet.",
    ("de", "rome"): "Die Botschaft schreibt, dass Termine wegen der hohen Nachfrage oft ausgebucht sind, und schaltet täglich neue frei.",
    ("de", "los-angeles"): "Neue Termine werden täglich außer freitags und samstags freigeschaltet; der Kalender reicht nur zwei Wochen voraus.",
    ("de", "atlanta"): "Neue Termine werden täglich freigeschaltet.",
    ("de", "new-york"): "Das Generalkonsulat rechnet derzeit mit mehreren Wochen Wartezeit auf einen neuen Termin.",
    ("de", "amsterdam"): "Das Generalkonsulat schreibt, dass zeitweise alle Termine vergeben sind, und gibt neue nach und nach frei.",
    ("de", "budapest"): "Die Botschaft schreibt ausdrücklich, dass auch eine andere Person den Termin buchen darf.",
    ("de", "warsaw"): "Die Botschaft schreibt, dass freie Termine wegen der hohen Nachfrage schnell vergeben sind.",
    ("de", "tokyo"): "Der Kalender reicht acht Wochen voraus.",
    ("es", "brussels"): "En abril de 2026 el propio Consulado reconoció que había llegado a su capacidad máxima y que recibía quejas de quienes no conseguían cita.",
    ("es", "new-york"): "El Consulado abre citas nuevas todos los días, sin hora fija, y se ocupan rápido.",
    ("es", "mexico-city"): "El Consulado publica citas nuevas todos los días.",
    ("es", "lima"): "El Consulado publica citas nuevas todos los días.",
    ("es", "sao-paulo"): "El Consulado publica citas nuevas todos los días; solo se admite una por persona.",
    ("es", "santiago"): "El Consulado publica citas nuevas todos los días.",
    ("es", "zurich"): "El sistema abre citas nuevas todos los días.",
    ("es", "mendoza"): "Las citas de pasaporte se abren todos los días sin hora fija. En noviembre de 2026 el Consulado avisó de demoras por la cantidad de solicitudes.",
    ("es", "bahia-blanca"): "Desde el 1 de diciembre de 2026 el Consulado da las citas en una plataforma nueva.",
    ("ar", "madrid"): "La agenda abre los miércoles a las 13:00 para la semana siguiente.",
    ("ar", "new-york"): "Además de los turnos nuevos, aparecen los que otras personas cancelan.",
    ("ar", "vigo"): "En noviembre de 2026 se agotaron los turnos de la jornada itinerante del Consulado en Gijón.",
    ("mx", "atlanta"): "En abril de 2026 la prensa local contó que hay quien pasa semanas sin conseguir cita en este consulado.",
    ("mx", "dallas"): "El Consulado suele abrir citas nuevas los miércoles a las 10 de la mañana.",
    ("ec", "newark"): "Las citas suelen aparecer de lunes a viernes a partir de las 16:00.",
    ("mx", "washington"): "Las citas nuevas se abren los martes.",
    ("mx", "paris"): "Las citas se abren una vez al mes: las de diciembre de 2026 se abrieron el 13 de noviembre.",
    ("mx", "london"): "El Consulado publica con antelación los días en que abre las citas de cada mes.",
    ("pe", "valencia"): "Cuando no quedan citas, el Consulado aconseja volver a intentarlo a los 15 días.",
    ("cl", "sao-paulo"): "Desde el 1 de diciembre de 2026 el Consulado atiende solo con hora reservada.",
    ("fr", "montreal"): "Le consulat ouvre de nouveaux créneaux chaque soir à 18 h, et à 15 h 30 le vendredi.",
    ("fr", "new-york"): "Le consulat conseille de consulter régulièrement le calendrier, car des créneaux y sont ajoutés.",
    ("fr", "san-francisco"): "Quand il n'y a plus de créneau, le consulat propose une liste d'attente.",
    ("dz", "marseille"): "En 2026, il fallait compter trois à cinq mois pour obtenir un rendez-vous à Marseille.",
    ("dz", "lyon"): "En 2026, le délai pour un rendez-vous à Lyon allait de 3 à 12 semaines.",
    ("dz", "montpellier"): "À l'automne 2026, aucun rendez-vous n'était affiché pour tout le mois d'octobre.",
    ("dz", "montreal"): "La nouvelle plateforme, ouverte en septembre 2026, demande le numéro de la carte consulaire.",
    ("tn", "milan"): "Le 14 novembre 2026, le consulat a demandé de déposer le renouvellement sans attendre l'expiration.",
    ("mae", "murcia"): "En abril de 2026 las citas de Murcia estaban ocupadas hasta finales de mayo.",
    ("pl", "chicago"): "The consulate keeps a queue of up to 4,000 people, with a wait of up to four weeks; when the queue is full, nobody can join.",
    ("pl", "london"): "When there are more people than places, e-Konsulat puts you on a waiting list and assigns the time itself, usually within 1 to 14 days.",
    ("pl", "oslo"): "New appointments open on Mondays at 9:00.",
    ("rs", "chicago"): "In December 2026 the booking platform had technical problems, and the consulate asked people to write and join its list.",
    ("rs", "abu-dhabi"): "Appointments for the next month open on the morning of the last working day of the month.",
    ("rs", "frankfurt"): "The consulate deletes bookings made by people who live outside its consular district.",
}
HAND = {("ru", "belgrade"), ("ru", "berlin"), ("br", "lisbon"), ("de", "dublin")}  # свои страницы и строки базы уже есть
RU_KIND = {c: "Генконсульство" if c in RU_GK else "Посольство" for c in POSTS["ru"]}

# визовые центры: маршруты, которые продают платные трекеры записи (visacatcher.bot, schengenappointments.com, 26.12.2026)
ROUTES = {
    "london": "sweden ireland new-zealand singapore south-africa cyprus slovenia", "manchester": "denmark finland estonia switzerland malta lithuania netherlands iceland south-africa slovenia austria latvia cyprus ireland croatia bulgaria hungary greece norway sweden",
    "edinburgh": "portugal denmark finland estonia cyprus latvia sweden switzerland malta lithuania netherlands iceland south-africa slovenia norway austria ireland croatia bulgaria hungary greece", "cardiff": "lithuania austria estonia ireland iceland",
    "birmingham": "estonia netherlands ireland", "dublin": "iceland hungary denmark switzerland norway slovenia sweden slovakia", "dubai": "belgium portugal hungary finland greece lithuania sweden norway latvia estonia luxembourg switzerland austria japan south-africa ireland new-zealand czech-republic iceland france slovakia cyprus",
    "abu-dhabi": "lithuania germany netherlands malta denmark bulgaria estonia japan iceland ireland cyprus croatia", "new-york": "lithuania iceland austria croatia estonia latvia slovenia sweden", "los-angeles": "estonia france netherlands bulgaria finland latvia lithuania croatia denmark iceland",
    "atlanta": "france iceland", "boston": "france iceland denmark", "miami": "iceland slovenia france estonia austria bulgaria portugal finland latvia denmark", "chicago": "estonia slovenia france norway austria bulgaria sweden portugal finland latvia denmark iceland",
    "washington": "estonia slovenia new-zealand norway bulgaria finland latvia lithuania denmark", "san-francisco": "slovenia france croatia estonia norway austria bulgaria sweden finland latvia lithuania denmark iceland singapore", "toronto": "austria croatia denmark estonia lithuania slovenia iceland hungary sweden switzerland norway",
    "houston": "austria croatia denmark estonia finland iceland latvia lithuania netherlands norway portugal slovenia sweden", "vancouver": "austria croatia denmark estonia france iceland lithuania norway slovenia sweden", "montreal": "austria croatia denmark estonia iceland lithuania netherlands norway slovenia sweden",
    "ottawa": "croatia denmark estonia france iceland lithuania norway slovenia sweden switzerland", "edmonton": "austria croatia denmark estonia france iceland lithuania netherlands norway slovenia sweden switzerland",
}
# 26.12.2026 трекер показывал «мест нет»
EMPTY = {"birmingham": "estonia netherlands", "cardiff": "austria lithuania", "manchester": "austria bulgaria croatia estonia hungary latvia lithuania netherlands slovenia switzerland", "edinburgh": "austria bulgaria croatia estonia hungary netherlands switzerland",
         "dublin": "hungary", "dubai": "hungary lithuania luxembourg portugal"}
OTHER_DEST = {"ireland": ("Ireland", "Ирландии", "www.irishimmigration.ie"), "south-africa": ("South Africa", "ЮАР", "visa.vfsglobal.com"), "new-zealand": ("New Zealand", "Новой Зеландии", "www.immigration.govt.nz"),
              "singapore": ("Singapore", "Сингапура", "www.ica.gov.sg"), "japan": ("Japan", "Японии", "www.mofa.go.jp"), "cyprus": ("Cyprus", "Кипра", "www.mfa.gov.cy")}
OTHER_DEST |= {slug(v[0]): (v[0], v[2][1], v[1]) for v in DEST.values()}
VISA_PRIV = "Not affiliated with any embassy, consulate, visa centre or government. Booking is open to everyone: you can book yourself, and the official information is at [portal]. Our fee is for watching the booking site and booking for you."


def page(head, body):
    return "---\n" + "".join(f"{k}: {q(v)}\n" for k, v in head.items()) + "mass: true\ntool: passport\n---\n" + body


def links(lang, items):
    return f"<h2>{MORE[lang]}</h2>\n<ul class=\"directions\">\n" + "".join(f'<li><a href="/{p}/">{h}</a></li>\n' for p, h in items) + "</ul>\n" if items else ""


def row(country, consulate, service, group, scarcity, blockers, verified, status, src, profit=2):
    return dict(country=country, consulate=consulate, service=service, client_group=group, on_prenotami="нет", scarcity=scarcity, demand="не замерен", market_price=None, blockers=blockers, profit=profit,
                verified=verified, our_status=status, sources=src, updated=TODAY)


def main():
    mine = {p for p in W.rglob("index.html") if ".git" not in p.parts and "\ntool: passport\n" in p.read_text(encoding="utf-8")}
    made, rows, stat = {}, [], defaultdict(int)
    for key, s in S.items():
        lang, live, by_country = s["lang"], [], defaultdict(list)
        for c, code in POSTS[key].items():
            why = NO.get((key, c)) or (LAW if CITY[c]["country"] in LAW_COUNTRIES else "")
            if not why and (key, c) not in HAND:
                live.append(c)
            if (key, c) not in HAND:
                kind = RU_KIND[c] if key == "ru" and c != "tbilisi" else "Секция интересов" if key == "ru" else "Консульство"
                rows.append(row(CITY[c]["country"], "Генконсульство Бразилии в Порту" if (key, c) == ("br", "porto") else f"{kind} {s['of']} {vru(c)}", s["service_ru"], s["group"], ("Как открывают места именно здесь — на странице. " if (key, c) in FACT else "") + s["scarcity"], BANNED[key, c] + ". " + s["blockers"] if (key, c) in BANNED else s["blockers"],
                                ("адрес — по источнику, сам сайт не открывали" if key in ("pl", "ma", "mae", "ptc", "ve") else "сайт консульства открылся 26.12.2026, саму запись не пробовали") + "; нехватка в этом городе не проверена; выгода — оценка до замера спроса",
                                f"без страницы: {why}" if why else f"страница для органики slotcatch.app/{lang}/{city_slug(lang, c)}/{s['path']}/ с {TODAY}; рекламы и ловли нет", " · ".join(x for x in (s["site"](code), s["src"]) if x), 1 if why else 2))
        for h_key, c in HAND:
            if h_key == key and (W / lang / city_slug(lang, c) / s["path"] / "index.html").exists():
                live.append(c)
        url = {c: f"{lang}/{city_slug(lang, c)}/{s['path']}" for c in live}
        assert len(set(url.values())) == len(url), (key, [u for u in url.values() if list(url.values()).count(u) > 1])
        order = sorted(live, key=lambda c: (CITY[c]["country"], name(lang, c)))
        for c in live:
            by_country[CITY[c]["country"]].append(c)
        for c in live:
            if (key, c) in HAND:
                continue
            h, i = s["h1"](c), order.index(c)
            near = [x for x in by_country[CITY[c]["country"]] if x != c]
            near = (near + [x for x in order[i + 1:] + order[:i] if x not in near])[:10]
            release = f"{FACT[key, c]} {CLOSE[lang]}" if (key, c) in FACT else s["release"]
            if (key, c) in BANNED:
                release = f"{WARN[lang]} {release}"
            code = POSTS[key][c]
            head = dict(layout="direction", lang="pt-BR" if key == "br" else lang, title=s["title"].format(h=h), description=s["desc"].format(h=h), place=s["place"](c), service=s["service"], h1=h, goal="visa_page",
                        group=f"{key}_passport_{c}".replace("-", "_"), variant=f"other-{lang}", portal=s["portal"](code), portal_url=s["site"](code) if s["portal"](code).split("/")[0] in s["site"](code) else f"https://{s['portal'](code)}/", step1=STEP1[lang], release=release)
            hub_link = f'<p><a href="/{s["hub"][0]}/">{s["hub"][1]}</a></p>\n'
            made[W / url[c] / "index.html"] = page(head, links(lang, [(url[x], s["h1"](x)) for x in near]) + hub_link)
            stat[key] += 1
        body = f"<h1>{s['hub'][1]}</h1>\n<ul class=\"directions\">\n" + "".join(f'<li><a href="/{url[c]}/">{s["h1"](c)}</a></li>\n' for c in sorted(live, key=lambda c: name(lang, c))) + "</ul>\n"
        made[W / s["hub"][0] / "index.html"] = page(dict(layout="base", lang="pt-BR" if key == "br" else lang, group=f"{key}_passport_hub", title=f"{s['hub'][1]} — SlotCatch", description=f"{s['hub'][1]}: {', '.join(name(lang, c) for c in sorted(live, key=lambda c: name(lang, c))[:9])}…", h1=s["hub"][1]), body)
    for c, dests in ROUTES.items():
        done = [d for d in dests.split() if (W / "en" / c / f"{d}-visa" / "index.html") not in mine and (W / "en" / c / f"{d}-visa" / "index.html").exists()]
        todo = [d for d in dict.fromkeys(dests.split()) if d not in done]
        city = CITY[c]["en"]
        for d in todo:
            en, ru, portal = OTHER_DEST[d]
            the = "the " if d in ("netherlands", "czech-republic") else ""
            h = f"{en} visa appointment in {city}"
            empty = d in EMPTY.get(c, "").split()
            head = dict(layout="direction", lang="en", title=f"{h} — booking help", description=f"{h}: we watch the official site and book in your name. You pay only after the booking.", place=f"Visa applications for {the}{en} in {city}",
                        service="Visa appointment", h1=h, goal="visa_page", group=f"visa_{c}_{d}".replace("-", "_"), variant="other-en", portal=portal, private_text=VISA_PRIV, step1=STEP1["en"],
                        release=("We first check where this country takes applications in " + city + ": at a visa centre or at its own office. " if d in ("ireland", "south-africa", "new-zealand", "singapore", "japan", "cyprus") else f"Applications in {city} usually go through a visa application centre, not the consulate itself. ")
                                + ("On 26 December 2026 a public appointment tracker showed no free dates here. " if empty else "") + NEW)
            near = [(f"en/{c}/{x}-visa", f"{OTHER_DEST[x][0]} visa appointment in {city}") for x in dict.fromkeys(done + todo) if x != d and x in OTHER_DEST][:10]
            made[W / "en" / c / f"{d}-visa" / "index.html"] = page(head, links("en", near).replace(MORE["en"], f"Other visas in {city}"))
            rows.append(row(CITY[c]["country"], f"Визовый центр {ru} {vru(c)}", "Виза", f"Жители города {CITY[c]['ru']} и округа без права на безвизовый въезд", "26.12.2026 трекер показал: мест нет" if empty else "Маршрут продают платные трекеры записи; на 26.12.2026 дефицит не проверен",
                            "Правила именно этого центра не читали: проверить до заказа; VFS и BLS предупреждают о продавцах записи", "маршрут — из карт сайтов двух трекеров; своими замерами не проверен; выгода — оценка до замера спроса",
                            f"страница для органики slotcatch.app/en/{c}/{d}-visa/ с {TODAY}; рекламы и ловли нет", "https://visacatcher.bot/sitemap.xml · https://schengenappointments.com/ (26.12.2026)", 3 if empty else 2))
            stat["visa"] += 1
    lang_of = {(x[0], x[1]): x[14] if len(x) > 14 else "en" for x in EXTRA}
    for c, part, place, service, h, url, fact, cons, serv, group, scarcity, blockers, src, profit, *_ in EXTRA:
        exam, lang = any(w in part for w in ("exam", "-test", "sproochentest", "ekzamen")), lang_of[c, part]
        texts = {"it": IT_TEXT, "de": DE_TEXT, "ru": RU_TEXT, "es": ES_TEXT}[lang] if lang in ("it", "de", "ru", "es") else S["br"] if lang == "pt" else S["pl"]
        path = f"{lang}/{city_slug(lang, c)}/{part}"
        head = dict(layout="direction", lang="pt-BR" if lang == "pt" else lang, title=texts["title"].format(h=h), description=texts["desc"].format(h=h), place=place, service=service, h1=h, goal="visa_page", group=f"{part}_{c}".replace("-", "_"),
                    variant=f"other-{lang}", portal=re.sub(r"^https://([^/]+).*", r"\1", url), portal_url=url, step1=STEP1[lang].replace("это консульство", "этот центр").replace("diese Vertretung", "das Standesamt" if "trauung" in part else "dieses Amt").replace("este consulado", "esta oficina"), release=f"{fact} {EXAM_NEW_RU if exam and lang == 'ru' else EXAM_BACK if exam and 'come back' in fact else EXAM_OPEN if exam and re.search('(still|are) open', fact) else EXAM_NEW if exam else EXTRA_CLOSE[lang] if lang in EXTRA_CLOSE else EXAM_BACK if re.search('cancel|once a month|two weeks ahead', fact) else NEW}", **((EXAM_RU if lang == 'ru' else EXAM_WATCH if 'come back' in fact else EXAM) if exam else {}))
        twins = [(f"{lang}/{city_slug(lang, x[0])}/{x[1]}", x[4]) for x in EXTRA if x[1] == part and x[0] != c]
        made[W / path / "index.html"] = page(head, links(lang, twins))
        rows.append(row(CITY[c]["country"], cons, serv, group, scarcity, blockers, "источник прочитан 26.12.2026 или приведён в выдаче поиска; выгода — оценка до замера спроса", f"страница для органики slotcatch.app/{path}/ с {TODAY}; рекламы и ловли нет", src, profit))
        stat["extra"] += 1
    for country, cons, serv, scarcity, why, src in NO_PAGE:
        rows.append(row(country, cons, serv, "", scarcity, why, "источник прочитан 26.12.2026", f"страницы по городам — отдельными строками с {TODAY}; прежде без страницы: {why}" if any(x in f"{cons}|{serv}" for x in RETURNED) else f"без страницы: {why}", src, 1))
    for part, (office, service, title, ru, ru_service, cities, fact) in OFFICES.items():
        cities = cities.split()
        url = {c: f"de/{c}/{part}" for c in cities}
        head_of = {c: title.format(c=NAMES.get(c, c.title())) for c in cities}
        for i, c in enumerate(cities):
            h, city = head_of[c], NAMES.get(c, c.title())
            near = [(url[x], head_of[x]) for x in cities[i + 1:] + cities[:i]][:8]
            here = [(f"de/{c}/{k}", v[2].format(c=city)) for k, v in OFFICES.items() if k != part and c in v[5].split()]
            made[W / url[c] / "index.html"] = page(dict(layout="direction", lang="de", title=f"{h} — Hilfe bei der Buchung", description=f"{h}: Wir beobachten den Kalender der Stadt und buchen auf Ihren Namen. Zahlung erst nach der Buchung.", place=f"{office} {city}", service=service, h1=h,
                                                        goal="visa_page", group=f"office_{part}_{c}".replace("-", "_"), variant="other-de", private_text=OFFICE_PRIV, step1=STEP1["de"].replace("diese Vertretung", "dieses Amt"), release=f"{fact} {OFFICE_ASK if part in ('auslaenderbehoerde', 'einbuergerung') else OFFICE_NEW}"), links("de", here + near))
            rows.append(row("Германия", f"{ru}, {city}", ru_service, "Жители города", "За запись платят 15–25 € на terminli.de и 30–96 € на schnell-beim-amt.de; своими замерами не проверена", "Запрета записывать другого не нашли, кроме Берлина; у каждого города свой сайт записи",
                            "пара «ведомство — город» — из карты сайта terminli.de; выгода — оценка до замера спроса", f"страница для органики slotcatch.app/{url[c]}/ с {TODAY}; рекламы и ловли нет", "https://www.terminli.de/sitemap.xml · https://schnell-beim-amt.de/ (26.12.2026)", 3))
            stat["office"] += 1
    for part, (h0, center, portal, portal_url, cities, release, scarcity, blockers, src, profit) in RU_VISAS.items():
        for c in cities.split():
            h = f"{h0} — {RU_CITY[c][1]}"
            made[W / "ru" / c / part / "index.html"] = page(dict(layout="direction", lang="ru", title=f"{h}: поможем поймать место", description=f"{h}: следим за официальным сайтом и записываем вас на ваше имя. Оплата только после записи.", place=f"{center} в {RU_CITY[c][0]}", service="Виза", h1=h,
                                                                 goal="visa_page", group=f"{part}_{c}".replace("-", "_"), variant="other-ru", portal=portal, portal_url=portal_url, step1=STEP1["ru"].replace("это консульство", "этот визовый центр"), release=release),
                                                            links("ru", [(f"ru/{x}/{part}", f"{h0} — {RU_CITY[x][1]}") for x in cities.split() if x != c]))
            rows.append(row("Россия", f"{center.replace(' (', f' в {RU_CITY[c][0]} (')}", "Виза", "Граждане РФ и жители России", scarcity, blockers, "цены и города — с сайтов сервисов; своими замерами не проверено; выгода — оценка до замера спроса", f"страница для органики slotcatch.app/ru/{c}/{part}/ с {TODAY}; рекламы и ловли нет", src, profit))
            stat["ru_visa"] += 1
    taken = lambda p: W / p / "index.html" in made or ((W / p / "index.html").exists() and W / p / "index.html" not in mine)
    group_pages, group_rows = city_groups.build(taken, page, links, row, STEP1, TODAY)
    made |= {W / p / "index.html": text for p, text in group_pages}
    stat["groups"] = len(group_pages)
    rows += [row(*r) for r in ROWS]
    known = {(r["country"], r["consulate"], r["service"]) for r in rows}
    rows += [r for r in group_rows if (r["country"], r["consulate"], r["service"]) not in known]
    made = {p: t for p, t in made.items() if not p.exists() or "\ntool: lang\n" not in p.read_text(encoding="utf-8")}  # поправлены или переведены руками
    clash = [p for p in made if p.exists() and p not in mine]
    assert not clash, clash[:5]
    keys = [(r["country"], r["consulate"], r["service"]) for r in rows]
    assert len(set(keys)) == len(keys), [k for k in keys if keys.count(k) > 1][:5]
    for p in mine - set(made):
        p.unlink()
    for p, text in made.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    Path(sys.argv[1]).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print("страниц", len(made), dict(stat), "| строк базы", len(rows), "| без страницы", sum(r["our_status"].startswith("без") for r in rows))


if __name__ == "__main__":
    main()
