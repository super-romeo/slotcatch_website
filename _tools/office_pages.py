"""Городские ведомства Германии и визы из России вне Шенгена: данные для passport_pages.py.

Пары «ведомство — город» — из карты сайта terminli.de (26.12.2026): за эти записи люди уже платят 15–25 € там и 30–96 € у schnell-beim-amt.de. Берлина здесь нет:
город не признаёт записи, полученные через посредника.
"""

NAMES = {"luebeck": "Lübeck", "lueneburg": "Lüneburg", "muenster": "Münster", "muelheim": "Mülheim an der Ruhr", "nuernberg": "Nürnberg", "koeln": "Köln", "duesseldorf": "Düsseldorf",
         "moenchengladbach": "Mönchengladbach", "huerth": "Hürth", "giessen": "Gießen", "goettingen": "Göttingen", "frankfurt": "Frankfurt am Main"}

OFFICES = {
    # ключ: часть адреса, ведомство, услуга, заголовок, по-русски, города
    "buergeramt": ("Bürgeramt", "Ausweis, Pass und Ummeldung", "Termin beim Bürgeramt in {c}", "Бюргерамт", "Удостоверение, паспорт, прописка",
                   "goettingen viersen wolfsburg erkrath stuttgart koblenz luebeck leverkusen darmstadt bonn lueneburg muenster hagen muelheim bochum mainz kiel nuernberg hannover koeln leipzig dortmund frankfurt dormagen grevenbroich meerbusch bremen gladbeck duesseldorf moenchengladbach oberhausen bottrop delmenhorst mettmann hanau solingen magdeburg duisburg ratingen haan remscheid rostock marburg krefeld",
                   "Ablaufende Ausweise und viele Umzüge sorgen in manchen Städten für volle Kalender."),
    "fuehrerscheinstelle": ("Führerscheinstelle", "Führerschein: Antrag und Umtausch", "Termin bei der Führerscheinstelle in {c}", "Ведомство водительских прав", "Обмен и выдача прав",
                            "wolfsburg langenfeld hilden moenchengladbach neuss bochum hannover haan huerth duisburg oberhausen bonn koeln frankfurt hanau krefeld dortmund luebeck magdeburg leipzig solingen remscheid kiel cottbus stuttgart mainz rostock jena bottrop gummersbach mettmann duesseldorf darmstadt koblenz hagen ratingen",
                            "Wegen des Pflichtumtauschs alter Führerscheine sind die Kalender in vielen Städten voll."),
    "kfz-zulassung": ("Kfz-Zulassungsstelle", "Auto anmelden, ummelden, abmelden", "Termin bei der Kfz-Zulassungsstelle in {c}", "Регистрация машин", "Постановка машины на учёт",
                      "goettingen viersen wolfsburg erkrath langenfeld hilden hannover haan giessen huerth koeln frankfurt moenchengladbach leipzig solingen remscheid marburg cottbus stuttgart mainz rostock jena bottrop wiehl krefeld delmenhorst ratingen hanau bonn nuernberg duesseldorf bochum darmstadt koblenz dortmund muenster luebeck hagen dormagen",
                      "Kurzfristige Termine entstehen vor allem, wenn andere absagen."),
    "auslaenderbehoerde": ("Ausländerbehörde", "Aufenthaltstitel und eAT", "Termin bei der Ausländerbehörde in {c}", "Ведомство по делам иностранцев", "Вид на жительство",
                           "duesseldorf frankfurt remscheid cottbus stuttgart mainz koeln marburg oberhausen hagen bonn kiel rostock magdeburg leverkusen muelheim neuss duisburg moenchengladbach gladbeck",
                           "Manche Ausländerbehörden vergeben Termine nur auf schriftliche Anfrage."),
    "einbuergerung": ("Einbürgerungsbehörde", "Beratung und Antrag auf Einbürgerung", "Termin zur Einbürgerung in {c}", "Ведомство по гражданству", "Получение гражданства",
                      "neuss solingen remscheid oberhausen moenchengladbach muenster hagen",
                      "Manche Behörden nehmen den Antrag inzwischen online an, dann ist kein Termin nötig."),
}
OFFICE_PRIV = "Wir sind ein privater Dienst und gehören zu keiner Behörde. Termine vergibt die Stadt kostenlos, und Sie können auf der Internetseite Ihrer Stadt selbst buchen. Sie bezahlen uns dafür, dass wir den Kalender beobachten und für Sie buchen."
OFFICE_NEW = "Neue und stornierte Termine erscheinen zu unterschiedlichen Zeiten, deshalb prüfen wir den Kalender nach Ihrer Anfrage den ganzen Tag."

OFFICE_ASK = "Wie es in Ihrer Stadt läuft, prüfen wir zuerst. Gibt es einen Kalender, sehen wir nach Ihrer Anfrage den ganzen Tag nach neuen und stornierten Terminen."

RU_CITY = {"moskva": ("Москве", "Москва"), "sankt-peterburg": ("Санкт-Петербурге", "Санкт-Петербург"), "ekaterinburg": ("Екатеринбурге", "Екатеринбург"), "novosibirsk": ("Новосибирске", "Новосибирск"), "rostov-na-donu": ("Ростове-на-Дону", "Ростов-на-Дону"),
           "nizhniy-novgorod": ("Нижнем Новгороде", "Нижний Новгород"), "samara": ("Самаре", "Самара"), "kazan": ("Казани", "Казань")}
RU_VISAS = {
    "viza-velikobritaniya": ("Запись на визу в Великобританию", "Визовый центр Великобритании (VFS)", "visa.vfsglobal.com", "https://visa.vfsglobal.com/rus/ru/gbr", "moskva sankt-peterburg ekaterinburg novosibirsk rostov-na-donu",
                             "Место выбирают после того, как заявление заполнено и оплачено на GOV.UK. Даты открываются нерегулярно, в больших городах их разбирают за минуты, поэтому после вашей заявки мы проверяем сайт весь день.",
                             "Места открывают нерегулярно; платные боты берут 4 000–28 000 ₽", "Нужны номер заявления и кабинет VFS клиента", "https://key2uk.ru/ · https://gofortravel.ru/uk/visa/bot/", 4),
    "viza-kipr": ("Запись на визу на Кипр", "Визовый центр Кипра (BLS)", "www.mfa.gov.cy", "https://www.mfa.gov.cy/", "moskva sankt-peterburg nizhniy-novgorod novosibirsk samara kazan",
                  "Новые места и отмены появляются в разное время, поэтому после вашей заявки мы проверяем сайт визового центра весь день.", "Маршрут продаёт платный трекер (от 2 000 ₽ в Москве); нехватка не проверена", "Визовый центр просит записываться самому", "https://visarea.travel/en/", 2),
}
