"""Имена стран и городов для страниц консульств: формы слов по языкам."""

# страна назначения: en, портал, ru (slug, родительный, «в …»), fr (slug, имя, «de …»), es (slug, имя), pt (slug, «da …», «para …»), ar, zh
DEST = {
    "Austria": ("Austria", "www.bmeia.gv.at", ("avstriya", "Австрии", "в Австрию"), ("autriche", "Autriche", "d'Autriche"), ("austria", "Austria"), ("austria", "da Áustria", "a Áustria"), "النمسا", "奥地利"),
    "Belgium": ("Belgium", "visaonweb.diplomatie.be", ("belgiya", "Бельгии", "в Бельгию"), ("belgique", "Belgique", "de Belgique"), ("belgica", "Bélgica"), ("belgica", "da Bélgica", "a Bélgica"), "بلجيكا", "比利时"),
    "Bulgaria": ("Bulgaria", "www.mfa.bg", ("bolgariya", "Болгарии", "в Болгарию"), ("bulgarie", "Bulgarie", "de Bulgarie"), ("bulgaria", "Bulgaria"), ("bulgaria", "da Bulgária", "a Bulgária"), "بلغاريا", "保加利亚"),
    "Croatia": ("Croatia", "mvep.gov.hr", ("horvatiya", "Хорватии", "в Хорватию"), ("croatie", "Croatie", "de Croatie"), ("croacia", "Croacia"), ("croacia", "da Croácia", "a Croácia"), "كرواتيا", "克罗地亚"),
    "Czech Republic": ("Czech Republic", "mzv.gov.cz", ("chehiya", "Чехии", "в Чехию"), ("republique-tcheque", "République tchèque", "de la République tchèque"), ("republica-checa", "República Checa", "la República Checa"), ("republica-checa", "da República Checa", "a República Checa"), "التشيك", "捷克"),
    "Denmark": ("Denmark", "um.dk", ("daniya", "Дании", "в Данию"), ("danemark", "Danemark", "du Danemark"), ("dinamarca", "Dinamarca"), ("dinamarca", "da Dinamarca", "a Dinamarca"), "الدنمارك", "丹麦"),
    "Estonia": ("Estonia", "www.vm.ee", ("estoniya", "Эстонии", "в Эстонию"), ("estonie", "Estonie", "d'Estonie"), ("estonia", "Estonia"), ("estonia", "da Estónia", "a Estónia"), "إستونيا", "爱沙尼亚"),
    "Finland": ("Finland", "finlandabroad.fi", ("finlyandiya", "Финляндии", "в Финляндию"), ("finlande", "Finlande", "de Finlande"), ("finlandia", "Finlandia"), ("finlandia", "da Finlândia", "a Finlândia"), "فنلندا", "芬兰"),
    "France": ("France", "france-visas.gouv.fr", ("franciya", "Франции", "во Францию"), ("france", "France", "de France"), ("francia", "Francia"), ("franca", "da França", "a França"), "فرنسا", "法国"),
    "Germany": ("Germany", "www.auswaertiges-amt.de", ("germaniya", "Германии", "в Германию"), ("allemagne", "Allemagne", "d'Allemagne"), ("alemania", "Alemania"), ("alemanha", "da Alemanha", "a Alemanha"), "ألمانيا", "德国"),
    "Greece": ("Greece", "www.mfa.gr", ("greciya", "Греции", "в Грецию"), ("grece", "Grèce", "de Grèce"), ("grecia", "Grecia"), ("grecia", "da Grécia", "a Grécia"), "اليونان", "希腊"),
    "Hungary": ("Hungary", "konzinfo.mfa.gov.hu", ("vengriya", "Венгрии", "в Венгрию"), ("hongrie", "Hongrie", "de Hongrie"), ("hungria", "Hungría"), ("hungria", "da Hungria", "a Hungria"), "المجر", "匈牙利"),
    "Iceland": ("Iceland", "island.is", ("islandiya", "Исландии", "в Исландию"), ("islande", "Islande", "d'Islande"), ("islandia", "Islandia"), ("islandia", "da Islândia", "a Islândia"), "آيسلندا", "冰岛"),
    "Italy": ("Italy", "vistoperitalia.esteri.it", ("italiya", "Италии", "в Италию"), ("italie", "Italie", "d'Italie"), ("italia", "Italia"), ("italia", "da Itália", "a Itália"), "إيطاليا", "意大利"),
    "Latvia": ("Latvia", "www.mfa.gov.lv", ("latviya", "Латвии", "в Латвию"), ("lettonie", "Lettonie", "de Lettonie"), ("letonia", "Letonia"), ("letonia", "da Letónia", "a Letónia"), "لاتفيا", "拉脱维亚"),
    "Lithuania": ("Lithuania", "www.urm.lt", ("litva", "Литвы", "в Литву"), ("lituanie", "Lituanie", "de Lituanie"), ("lituania", "Lituania"), ("lituania", "da Lituânia", "a Lituânia"), "ليتوانيا", "立陶宛"),
    "Luxembourg": ("Luxembourg", "maee.gouvernement.lu", ("lyuksemburg", "Люксембурга", "в Люксембург"), ("luxembourg", "Luxembourg", "du Luxembourg"), ("luxemburgo", "Luxemburgo"), ("luxemburgo", "de Luxemburgo", "Luxemburgo"), "لوكسمبورغ", "卢森堡"),
    "Malta": ("Malta", "identita.gov.mt", ("malta", "Мальты", "на Мальту"), ("malte", "Malte", "de Malte"), ("malta", "Malta"), ("malta", "de Malta", "Malta"), "مالطا", "马耳他"),
    "Netherlands": ("Netherlands", "www.netherlandsworldwide.nl", ("niderlandy", "Нидерландов", "в Нидерланды"), ("pays-bas", "Pays-Bas", "des Pays-Bas"), ("paises-bajos", "Países Bajos", "los Países Bajos"), ("paises-baixos", "dos Países Baixos", "os Países Baixos"), "هولندا", "荷兰"),
    "Norway": ("Norway", "www.udi.no", ("norvegiya", "Норвегии", "в Норвегию"), ("norvege", "Norvège", "de Norvège"), ("noruega", "Noruega"), ("noruega", "da Noruega", "a Noruega"), "النرويج", "挪威"),
    "Poland": ("Poland", "secure.e-konsulat.gov.pl", ("polsha", "Польши", "в Польшу"), ("pologne", "Pologne", "de Pologne"), ("polonia", "Polonia"), ("polonia", "da Polónia", "a Polónia"), "بولندا", "波兰"),
    "Portugal": ("Portugal", "vistos.mne.gov.pt", ("portugaliya", "Португалии", "в Португалию"), ("portugal", "Portugal", "du Portugal"), ("portugal", "Portugal"), ("portugal", "de Portugal", "Portugal"), "البرتغال", "葡萄牙"),
    "Romania": ("Romania", "evisa.mae.ro", ("rumyniya", "Румынии", "в Румынию"), ("roumanie", "Roumanie", "de Roumanie"), ("rumania", "Rumanía"), ("romenia", "da Roménia", "a Roménia"), "رومانيا", "罗马尼亚"),
    "Slovakia": ("Slovakia", "www.mzv.sk", ("slovakiya", "Словакии", "в Словакию"), ("slovaquie", "Slovaquie", "de Slovaquie"), ("eslovaquia", "Eslovaquia"), ("eslovaquia", "da Eslováquia", "a Eslováquia"), "سلوفاكيا", "斯洛伐克"),
    "Slovenia": ("Slovenia", "www.gov.si", ("sloveniya", "Словении", "в Словению"), ("slovenie", "Slovénie", "de Slovénie"), ("eslovenia", "Eslovenia"), ("eslovenia", "da Eslovénia", "a Eslovénia"), "سلوفينيا", "斯洛文尼亚"),
    "Spain": ("Spain", "www.exteriores.gob.es", ("ispaniya", "Испании", "в Испанию"), ("espagne", "Espagne", "d'Espagne"), ("espana", "España"), ("espanha", "da Espanha", "a Espanha"), "إسبانيا", "西班牙"),
    "Sweden": ("Sweden", "www.swedenabroad.se", ("shveciya", "Швеции", "в Швецию"), ("suede", "Suède", "de Suède"), ("suecia", "Suecia"), ("suecia", "da Suécia", "a Suécia"), "السويد", "瑞典"),
    "Switzerland": ("Switzerland", "www.swiss-visa.ch", ("shveycariya", "Швейцарии", "в Швейцарию"), ("suisse", "Suisse", "de Suisse"), ("suiza", "Suiza"), ("suica", "da Suíça", "a Suíça"), "سويسرا", "瑞士"),
}

# город в файле → (slug, English); прочие — обычным написанием
CITY = {
    "GUANGZHOU (CANTON)": ("guangzhou", "Guangzhou"), "ST. PETERSBURG": ("st-petersburg", "St Petersburg"), "NEW DELHI": ("delhi", "New Delhi"),
    "BANGALORE": ("bangalore", "Bengaluru"), "ADDIS ABEBA": ("addis-ababa", "Addis Ababa"), "ULAN BATOR": ("ulaanbaatar", "Ulaanbaatar"),
    "TBILISSI": ("tbilisi", "Tbilisi"), "YAONDE": ("yaounde", "Yaoundé"), "CIDADE DA PRAIA": ("praia", "Praia"), "SANTIAGO DE CHILE": ("santiago", "Santiago"),
    "HO CHI MINH": ("ho-chi-minh-city", "Ho Chi Minh City"), "KUWAIT": ("kuwait-city", "Kuwait City"), "VITSYEBSK": ("vitebsk", "Vitebsk"),
    "POINTE NOIRE": ("pointe-noire", "Pointe-Noire"), "PORT AU PRINCE": ("port-au-prince", "Port-au-Prince"), "WASHINGTON, DC": ("washington", "Washington, DC"),
    "SANTA CRUZ DE LA SIERRA": ("santa-cruz", "Santa Cruz de la Sierra"), "DAR ES SALAAM": ("dar-es-salaam", "Dar es Salaam"), "N'DJAMENA": ("ndjamena", "N'Djamena"),
    "LOME": ("lome", "Lomé"), "SAO TOME": ("sao-tome", "São Tomé"), "DJIBOUTI": ("djibouti", "Djibouti"), "NIS": ("nis", "Niš"),
}

LANG = {}
for lang, names in {
    "ru": ("RUSSIAN FEDERATION", "BELARUS", "KAZAKHSTAN", "KYRGYZSTAN", "UZBEKISTAN", "ARMENIA", "AZERBAIJAN", "TAJIKISTAN", "TURKMENISTAN", "GEORGIA"),
    "fr": ("TUNISIA", "SENEGAL", "COTE D'IVOIRE", "CAMEROON", "CONGO (BRAZZAVILLE)", "CONGO (DEMOCRATIC REPUBLIC)", "BENIN", "BURKINA FASO", "BURUNDI",
           "CENTRAL AFRICAN REPUBLIC", "CHAD", "COMOROS", "DJIBOUTI", "GABON", "GUINEA", "HAITI", "MADAGASCAR", "MALI", "MAURITANIA", "NIGER", "TOGO"),
    "es": ("ECUADOR", "BOLIVIA", "CUBA", "DOMINICAN REPUBLIC", "EQUATORIAL GUINEA", "CHILE", "PANAMA", "MEXICO", "VENEZUELA"),
    "pt": ("ANGOLA", "CAPE VERDE", "MOZAMBIQUE", "GUINEA-BISSAU", "SAO TOME AND PRINCIPE"),
    "ar": ("SAUDI ARABIA", "KUWAIT", "EGYPT", "LEBANON", "QATAR", "JORDAN", "IRAQ", "OMAN", "LIBYA", "BAHRAIN", "UNITED ARAB EMIRATES", "PALESTINIAN AUTHORITY", "SYRIA"),
    "zh": ("CHINA", "HONG KONG S.A.R."),
}.items():
    for c in names:
        LANG[c] = lang

# город на языке страны: файл → (slug, имя)
LOCAL = {
    "ru": {"MOSCOW": ("moskva", "Москва"), "ST. PETERSBURG": ("sankt-peterburg", "Санкт-Петербург"), "NOVOROSSIYSK": ("novorossiysk", "Новороссийск"), "KAZAN": ("kazan", "Казань"),
           "YEKATERINBURG": ("ekaterinburg", "Екатеринбург"), "KALININGRAD": ("kaliningrad", "Калининград"), "MINSK": ("minsk", "Минск"), "VITSYEBSK": ("vitebsk", "Витебск"),
           "BREST": ("brest", "Брест"), "GRODNO": ("grodno", "Гродно"), "ASTANA": ("astana", "Астана"), "ALMATY": ("almaty", "Алматы"), "BISHKEK": ("bishkek", "Бишкек"),
           "TASHKENT": ("tashkent", "Ташкент"), "YEREVAN": ("erevan", "Ереван"), "BAKU": ("baku", "Баку"), "DUSHANBE": ("dushanbe", "Душанбе"), "ASHGABAT": ("ashhabad", "Ашхабад"),
           "TBILISSI": ("tbilisi", "Тбилиси")},
    "fr": {"YAONDE": ("yaounde", "Yaoundé"), "LOME": ("lome", "Lomé"), "MONTREAL": ("montreal", "Montréal")},
    "es": {"HAVANA": ("la-habana", "La Habana"), "MEXICO CITY": ("ciudad-de-mexico", "Ciudad de México"), "PANAMA CITY": ("ciudad-de-panama", "Ciudad de Panamá")},
    "pt": {"CIDADE DA PRAIA": ("praia", "Praia"), "SAO TOME": ("sao-tome", "São Tomé")},
    "ar": {"RIYADH": ("riyadh", "الرياض"), "JEDDAH": ("jeddah", "جدة"), "KUWAIT": ("kuwait-city", "الكويت"), "CAIRO": ("cairo", "القاهرة"), "ALEXANDRIA": ("alexandria", "الإسكندرية"),
           "BEIRUT": ("beirut", "بيروت"), "DOHA": ("doha", "الدوحة"), "AMMAN": ("amman", "عمّان"), "BAGHDAD": ("baghdad", "بغداد"), "ERBIL": ("erbil", "أربيل"), "MUSCAT": ("muscat", "مسقط"),
           "TRIPOLI": ("tripoli", "طرابلس"), "BENGHAZI": ("benghazi", "بنغازي"), "MANAMA": ("manama", "المنامة"), "ABU DHABI": ("abu-dhabi", "أبوظبي"), "DUBAI": ("dubai", "دبي"),
           "RAMALLAH": ("ramallah", "رام الله"), "DAMASCUS": ("damascus", "دمشق")},
    "zh": {"BEIJING": ("beijing", "北京"), "SHANGHAI": ("shanghai", "上海"), "GUANGZHOU (CANTON)": ("guangzhou", "广州"), "CHENGDU": ("chengdu", "成都"), "SHENYANG": ("shenyang", "沈阳"),
           "CHONGQING": ("chongqing", "重庆"), "WUHAN": ("wuhan", "武汉"), "HONG KONG": ("hong-kong", "香港")},
}
COUNTRY_EN = {"RUSSIAN FEDERATION": "Russia", "UNITED ARAB EMIRATES": "United Arab Emirates", "USA": "USA", "COTE D'IVOIRE": "Côte d'Ivoire", "CONGO (BRAZZAVILLE)": "Congo",
              "CONGO (DEMOCRATIC REPUBLIC)": "DR Congo", "HONG KONG S.A.R.": "Hong Kong", "BOSNIA AND HERZEGOVINA": "Bosnia and Herzegovina", "SAO TOME AND PRINCIPE": "São Tomé and Príncipe",
              "GUINEA-BISSAU": "Guinea-Bissau", "PALESTINIAN AUTHORITY": "Palestine"}
