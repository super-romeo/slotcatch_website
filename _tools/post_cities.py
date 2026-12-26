"""Города, где есть консульства и визовые центры: имена по языкам. Читает passport_pages.py.

Строка: ключ|страна по-русски|English|город|в городе (предложный)|Deutsch|español|português. Пусто — как по-английски.
"""

CITIES = """
abidjan|Кот-д'Ивуар|Abidjan|Абиджан|Абиджане|||
abu-dhabi|ОАЭ|Abu Dhabi|Абу-Даби|Абу-Даби|||
abuja|Нигерия|Abuja|Абуджа|Абудже|||
accra|Гана|Accra|Аккра|Аккре||Acra|Acra
agadir|Марокко|Agadir|Агадир|Агадире|||
albuquerque|США|Albuquerque|Альбукерке|Альбукерке|||
alexandria|Египет|Alexandria|Александрия|Александрии||Alejandría|Alexandria
algiers|Алжир|Algiers|Алжир|Алжире|Algier|Argel|Argel
almaty|Казахстан|Almaty|Алматы|Алматы|||
amman|Иордания|Amman|Амман|Аммане||Amán|Amã
amsterdam|Нидерланды|Amsterdam|Амстердам|Амстердаме||Ámsterdam|Amsterdã
andorra|Андорра|Andorra la Vella|Андорра|Андорре||Andorra|
ankara|Турция|Ankara|Анкара|Анкаре|||
antalya|Турция|Antalya|Анталья|Анталье|||
ashgabat|Туркмения|Ashgabat|Ашхабад|Ашхабаде|||
astana|Казахстан|Astana|Астана|Астане|||
asuncion|Парагвай|Asunción|Асунсьон|Асунсьоне|Asunción|Asunción|Assunção
athens|Греция|Athens|Афины|Афинах|Athen|Atenas|Atenas
atlanta|США|Atlanta|Атланта|Атланте|||
austin|США|Austin|Остин|Остине|||
bahia-blanca|Аргентина|Bahía Blanca|Баия-Бланка|Баия-Бланке||Bahía Blanca|
baku|Азербайджан|Baku|Баку|Баку|||
bangkok|Таиланд|Bangkok|Бангкок|Бангкоке|||
banja-luka|Босния и Герцеговина|Banja Luka|Баня-Лука|Баня-Луке|||
barcelona|Испания|Barcelona|Барселона|Барселоне|||
bari|Италия|Bari|Бари|Бари|||
bayonne|Франция|Bayonne|Байонна|Байонне||Bayona|
beijing|Китай|Beijing|Пекин|Пекине|Peking|Pekín|Pequim
beirut|Ливан|Beirut|Бейрут|Бейруте|||Beirute
belem|Бразилия|Belém|Белен|Белене|||
belgrade|Сербия|Belgrade|Белград|Белграде|Belgrad|Belgrado|Belgrado
belo-horizonte|Бразилия|Belo Horizonte|Белу-Оризонти|Белу-Оризонти|||
berlin|Германия|Berlin|Берлин|Берлине||Berlín|Berlim
bern|Швейцария|Bern|Берн|Берне||Berna|Berna
bilbao|Испания|Bilbao|Бильбао|Бильбао|||
birmingham|Великобритания|Birmingham|Бирмингем|Бирмингеме|||
bishkek|Киргизия|Bishkek|Бишкек|Бишкеке|Bischkek||
bogota|Колумбия|Bogotá|Богота|Боготе|||
boise|США|Boise|Бойсе|Бойсе|||
bologna|Италия|Bologna|Болонья|Болонье|||
bonn|Германия|Bonn|Бонн|Бонне|||
bordeaux|Франция|Bordeaux|Бордо|Бордо||Burdeos|Bordéus
boston|США|Boston|Бостон|Бостоне|||
brisbane|Австралия|Brisbane|Брисбен|Брисбене|||
brownsville|США|Brownsville|Браунсвилл|Браунсвилле|||
brussels|Бельгия|Brussels|Брюссель|Брюсселе|Brüssel|Bruselas|Bruxelas
bucharest|Румыния|Bucharest|Бухарест|Бухаресте|Bukarest|Bucarest|Bucareste
budapest|Венгрия|Budapest|Будапешт|Будапеште|||Budapeste
buenos-aires|Аргентина|Buenos Aires|Буэнос-Айрес|Буэнос-Айресе|||
cairo|Египет|Cairo|Каир|Каире|Kairo|El Cairo|Cairo
calexico|США|Calexico|Калексико|Калексико|||
calgary|Канада|Calgary|Калгари|Калгари|||
canberra|Австралия|Canberra|Канберра|Канберре|||Camberra
cape-town|ЮАР|Cape Town|Кейптаун|Кейптауне|Kapstadt|Ciudad del Cabo|Cidade do Cabo
caracas|Венесуэла|Caracas|Каракас|Каракасе|||
cardiff|Великобритания|Cardiff|Кардифф|Кардиффе|||
casablanca|Марокко|Casablanca|Касабланка|Касабланке|||
castellon|Испания|Castellón|Кастельон|Кастельоне||Castellón|
catania|Италия|Catania|Катания|Катании|||
chengdu|Китай|Chengdu|Чэнду|Чэнду|||
chicago|США|Chicago|Чикаго|Чикаго|||
chisinau|Молдавия|Chișinău|Кишинёв|Кишинёве|||
cochabamba|Боливия|Cochabamba|Кочабамба|Кочабамбе|||
colombo|Шри-Ланка|Colombo|Коломбо|Коломбо|||
colonia|Уругвай|Colonia del Sacramento|Колония-дель-Сакраменто|Колонии-дель-Сакраменто||Colonia|
concepcion|Чили|Concepción|Консепсьон|Консепсьоне||Concepción|
copenhagen|Дания|Copenhagen|Копенгаген|Копенгагене|Kopenhagen|Copenhague|Copenhague
cordoba|Аргентина|Córdoba|Кордова|Кордове||Córdoba|Córdoba
curitiba|Бразилия|Curitiba|Куритиба|Куритибе|||
da-nang|Вьетнам|Da Nang|Дананг|Дананге|||
dakar|Сенегал|Dakar|Дакар|Дакаре|||
dallas|США|Dallas|Даллас|Далласе|||
del-rio|США|Del Rio|Дель-Рио|Дель-Рио|||
delhi|Индия|New Delhi|Нью-Дели|Нью-Дели|Neu-Delhi|Nueva Delhi|Nova Delhi
denver|США|Denver|Денвер|Денвере|||
detroit|США|Detroit|Детройт|Детройте|||
dhaka|Бангладеш|Dhaka|Дакка|Дакке||Daca|
doha|Катар|Doha|Доха|Дохе|||
douglas|США|Douglas|Дуглас|Дугласе|||
dubai|ОАЭ|Dubai|Дубай|Дубае||Dubái|
dublin|Ирландия|Dublin|Дублин|Дублине||Dublín|
dushanbe|Таджикистан|Dushanbe|Душанбе|Душанбе|||
dusseldorf|Германия|Düsseldorf|Дюссельдорф|Дюссельдорфе|Düsseldorf|Düsseldorf|
eagle-pass|США|Eagle Pass|Игл-Пасс|Игл-Пассе|||
edinburgh|Великобритания|Edinburgh|Эдинбург|Эдинбурге||Edimburgo|Edimburgo
edmonton|Канада|Edmonton|Эдмонтон|Эдмонтоне|||
el-paso|США|El Paso|Эль-Пасо|Эль-Пасо|||
encarnacion|Парагвай|Encarnación|Энкарнасьон|Энкарнасьоне||Encarnación|
faro|Португалия|Faro|Фару|Фару|||
cagliari|Италия|Cagliari|Кальяри|Кальяри|||
florence|Италия|Florence|Флоренция|Флоренции|Florenz|Florencia|Florença
florianopolis|Бразилия|Florianópolis|Флорианополис|Флорианополисе|||
frankfurt|Германия|Frankfurt|Франкфурт|Франкфурте||Fráncfort|
fresno|США|Fresno|Фресно|Фресно|||
gdansk|Польша|Gdańsk|Гданьск|Гданьске|Danzig||
geneva|Швейцария|Geneva|Женева|Женеве|Genf|Ginebra|Genebra
genoa|Италия|Genoa|Генуя|Генуе|Genua|Génova|Gênova
georgetown|Гайана|Georgetown|Джорджтаун|Джорджтауне|||
guadalajara|Мексика|Guadalajara|Гвадалахара|Гвадалахаре|||
guangzhou|Китай|Guangzhou|Гуанчжоу|Гуанчжоу|Guangzhou|Cantón|Cantão
guatemala-city|Гватемала|Guatemala City|Гватемала|Гватемале|Guatemala-Stadt|Ciudad de Guatemala|
guayaquil|Эквадор|Guayaquil|Гуаякиль|Гуаякиле|||
gyumri|Армения|Gyumri|Гюмри|Гюмри|||
haifa|Израиль|Haifa|Хайфа|Хайфе|||
hamamatsu|Япония|Hamamatsu|Хамамацу|Хамамацу|||
hamburg|Германия|Hamburg|Гамбург|Гамбурге||Hamburgo|Hamburgo
hanoi|Вьетнам|Hanoi|Ханой|Ханое||Hanói|
harare|Зимбабве|Harare|Хараре|Хараре|||
harbin|Китай|Harbin|Харбин|Харбине|||
hartford|США|Hartford|Хартфорд|Хартфорде|||
havana|Куба|Havana|Гавана|Гаване|Havanna|La Habana|Havana
helsinki|Финляндия|Helsinki|Хельсинки|Хельсинки|||Helsinque
herceg-novi|Черногория|Herceg Novi|Херцег-Нови|Херцег-Нови|||
ho-chi-minh-city|Вьетнам|Ho Chi Minh City|Хошимин|Хошимине|Ho-Chi-Minh-Stadt|Ciudad Ho Chi Minh|
hong-kong|Гонконг|Hong Kong|Гонконг|Гонконге|Hongkong||
houston|США|Houston|Хьюстон|Хьюстоне|||
indianapolis|США|Indianapolis|Индианаполис|Индианаполисе||Indianápolis|
islamabad|Пакистан|Islamabad|Исламабад|Исламабаде|||
istanbul|Турция|Istanbul|Стамбул|Стамбуле||Estambul|Istambul
izmir|Турция|Izmir|Измир|Измире|||
jakarta|Индонезия|Jakarta|Джакарта|Джакарте||Yakarta|
jeddah|Саудовская Аравия|Jeddah|Джидда|Джидде||Yeda|
jerusalem|Израиль|Jerusalem|Иерусалим|Иерусалиме||Jerusalén|
kampala|Уганда|Kampala|Кампала|Кампале|||
kansas-city|США|Kansas City|Канзас-Сити|Канзас-Сити|||
karachi|Пакистан|Karachi|Карачи|Карачи|||
kathmandu|Непал|Kathmandu|Катманду|Катманду|||
khujand|Таджикистан|Khujand|Худжанд|Худжанде|||
kinshasa|ДР Конго|Kinshasa|Киншаса|Киншасе|||
krakow|Польша|Kraków|Краков|Кракове|Krakau||
kuala-lumpur|Малайзия|Kuala Lumpur|Куала-Лумпур|Куала-Лумпуре|||
kuwait-city|Кувейт|Kuwait City|Эль-Кувейт|Эль-Кувейте|Kuwait||
kyiv|Украина|Kyiv|Киев|Киеве|||
lagos|Нигерия|Lagos|Лагос|Лагосе|||
la-paz|Боливия|La Paz|Ла-Пас|Ла-Пасе|||
larache|Марокко|Larache|Лараш|Лараше|||
laredo|США|Laredo|Ларедо|Ларедо|||
las-palmas|Испания|Las Palmas|Лас-Пальмас|Лас-Пальмасе|Las Palmas||
las-vegas|США|Las Vegas|Лас-Вегас|Лас-Вегасе|||
leamington|Канада|Leamington|Лимингтон|Лимингтоне|||
lima|Перу|Lima|Лима|Лиме|||
lisbon|Португалия|Lisbon|Лиссабон|Лиссабоне|Lissabon|Lisboa|Lisboa
little-rock|США|Little Rock|Литл-Рок|Литл-Роке|||
ljubljana|Словения|Ljubljana|Любляна|Любляне||Liubliana|
london|Великобритания|London|Лондон|Лондоне||Londres|Londres
los-angeles|США|Los Angeles|Лос-Анджелес|Лос-Анджелесе||Los Ángeles|
luanda|Ангола|Luanda|Луанда|Луанде|||
luxembourg|Люксембург|Luxembourg|Люксембург|Люксембурге|Luxemburg|Luxemburgo|Luxemburgo
lyon|Франция|Lyon|Лион|Лионе|||
madrid|Испания|Madrid|Мадрид|Мадриде|||Madri
malaga|Испания|Málaga|Малага|Малаге|Málaga|Málaga|
manama|Бахрейн|Manama|Манама|Манаме|||
manchester|Великобритания|Manchester|Манчестер|Манчестере||Mánchester|
manila|Филиппины|Manila|Манила|Маниле|||
maputo|Мозамбик|Maputo|Мапуту|Мапуту|||
marseille|Франция|Marseille|Марсель|Марселе||Marsella|Marselha
mcallen|США|McAllen|Макаллен|Макаллене|||
melbourne|Австралия|Melbourne|Мельбурн|Мельбурне|||
mendoza|Аргентина|Mendoza|Мендоса|Мендосе|||
mexico-city|Мексика|Mexico City|Мехико|Мехико|Mexiko-Stadt|Ciudad de México|Cidade do México
miami|США|Miami|Майами|Майами|||
milan|Италия|Milan|Милан|Милане|Mailand|Milán|Milão
milwaukee|США|Milwaukee|Милуоки|Милуоки|||
minsk|Белоруссия|Minsk|Минск|Минске|||
monterrey|Мексика|Monterrey|Монтеррей|Монтеррее|||
montevideo|Уругвай|Montevideo|Монтевидео|Монтевидео|||
montpellier|Франция|Montpellier|Монпелье|Монпелье|||
montreal|Канада|Montreal|Монреаль|Монреале|||
moscow|Россия|Moscow|Москва|Москве|Moskau|Moscú|Moscou
mostar|Босния и Герцеговина|Mostar|Мостар|Мостаре|||
mumbai|Индия|Mumbai|Мумбаи|Мумбаи|||
munich|Германия|Munich|Мюнхен|Мюнхене|München|Múnich|Munique
muscat|Оман|Muscat|Маскат|Маскате|||
nador|Марокко|Nador|Надор|Надоре|||
nagoya|Япония|Nagoya|Нагоя|Нагое|||Nagoia
nairobi|Кения|Nairobi|Найроби|Найроби|||
naples|Италия|Naples|Неаполь|Неаполе|Neapel|Nápoles|Nápoles
nashville|США|Nashville|Нашвилл|Нашвилле|||
new-orleans|США|New Orleans|Новый Орлеан|Новом Орлеане||Nueva Orleans|
new-york|США|New York|Нью-Йорк|Нью-Йорке||Nueva York|Nova York
newark|США|Newark|Ньюарк|Ньюарке|||
nice|Франция|Nice|Ницца|Ницце|||
nicosia|Кипр|Nicosia|Никосия|Никосии|Nikosia||
nogales|США|Nogales|Ногалес|Ногалесе|||
omaha|США|Omaha|Омаха|Омахе|||
oran|Алжир|Oran|Оран|Оране||Orán|
orlando|США|Orlando|Орландо|Орландо|||
osaka|Япония|Osaka|Осака|Осаке|||
osh|Киргизия|Osh|Ош|Оше|||
oslo|Норвегия|Oslo|Осло|Осло|||
ottawa|Канада|Ottawa|Оттава|Оттаве|||
oxnard|США|Oxnard|Окснард|Окснарде|||
palermo|Италия|Palermo|Палермо|Палермо|||
palma|Испания|Palma de Mallorca|Пальма|Пальме|Palma de Mallorca|Palma de Mallorca|
panama-city|Панама|Panama City|Панама|Панаме|Panama-Stadt|Ciudad de Panamá|Cidade do Panamá
paris|Франция|Paris|Париж|Париже||París|
paterson|США|Paterson|Патерсон|Патерсоне|||
pau|Франция|Pau|По|По|||
paysandu|Уругвай|Paysandú|Пайсанду|Пайсанду||Paysandú|
philadelphia|США|Philadelphia|Филадельфия|Филадельфии||Filadelfia|
phnom-penh|Камбоджа|Phnom Penh|Пномпень|Пномпене|||
phoenix|США|Phoenix|Финикс|Финиксе|||
pittsburgh|США|Pittsburgh|Питтсбург|Питтсбурге|||
phuket|Таиланд|Phuket|Пхукет|Пхукете|||
podgorica|Черногория|Podgorica|Подгорица|Подгорице|||
port-of-spain|Тринидад и Тобаго|Port of Spain|Порт-оф-Спейн|Порт-оф-Спейне|||
portland|США|Portland|Портленд|Портленде|||
porto-velho|Бразилия|Porto Velho|Порту-Велью|Порту-Велью|||
porto|Португалия|Porto|Порту|Порту||Oporto|
porto-alegre|Бразилия|Porto Alegre|Порту-Алегри|Порту-Алегри|||
prague|Чехия|Prague|Прага|Праге|Prag|Praga|Praga
presidio|США|Presidio|Пресидио|Пресидио|||
pretoria|ЮАР|Pretoria|Претория|Претории|||
puerto-montt|Чили|Puerto Montt|Пуэрто-Монт|Пуэрто-Монте|||
quito|Эквадор|Quito|Кито|Кито|||
rabat|Марокко|Rabat|Рабат|Рабате|||
raleigh|США|Raleigh|Роли|Роли|||
ramallah|Палестина|Ramallah|Рамалла|Рамалле|||
recife|Бразилия|Recife|Ресифи|Ресифи|||
reykjavik|Исландия|Reykjavik|Рейкьявик|Рейкьявике|||
riga|Латвия|Riga|Рига|Риге|||
rijeka|Хорватия|Rijeka|Риека|Риеке|||
rio-de-janeiro|Бразилия|Rio de Janeiro|Рио-де-Жанейро|Рио-де-Жанейро||Río de Janeiro|
rivera|Уругвай|Rivera|Ривера|Ривере|||
riyadh|Саудовская Аравия|Riyadh|Эр-Рияд|Эр-Рияде|Riad|Riad|Riade
rome|Италия|Rome|Рим|Риме|Rom|Roma|Roma
rosario|Аргентина|Rosario|Росарио|Росарио|||
sacramento|США|Sacramento|Сакраменто|Сакраменто|||
salt-lake-city|США|Salt Lake City|Солт-Лейк-Сити|Солт-Лейк-Сити|||
salzburg|Австрия|Salzburg|Зальцбург|Зальцбурге||Salzburgo|
san-antonio|США|San Antonio|Сан-Антонио|Сан-Антонио|||
san-bernardino|США|San Bernardino|Сан-Бернардино|Сан-Бернардино|||
san-diego|США|San Diego|Сан-Диего|Сан-Диего|||
san-francisco|США|San Francisco|Сан-Франциско|Сан-Франциско|||São Francisco
san-jose|Коста-Рика|San José|Сан-Хосе|Сан-Хосе|San José||
san-jose-california|США|San Jose, California|Сан-Хосе (Калифорния)|Сан-Хосе (Калифорния)||San José (California)|
san-juan|Пуэрто-Рико|San Juan|Сан-Хуан|Сан-Хуане|||
santa-ana|США|Santa Ana|Санта-Ана|Санта-Ане|||
santa-cruz|Боливия|Santa Cruz de la Sierra|Санта-Крус|Санта-Крусе|||
santiago|Чили|Santiago|Сантьяго|Сантьяго||Santiago de Chile|Santiago
santo-domingo|Доминиканская Республика|Santo Domingo|Санто-Доминго|Санто-Доминго|||
sao-paulo|Бразилия|São Paulo|Сан-Паулу|Сан-Паулу|São Paulo|São Paulo|
sarajevo|Босния и Герцеговина|Sarajevo|Сараево|Сараеве|||
seattle|США|Seattle|Сиэтл|Сиэтле|||
seoul|Южная Корея|Seoul|Сеул|Сеуле||Seúl|
seville|Испания|Seville|Севилья|Севилье|Sevilla|Sevilla|
shanghai|Китай|Shanghai|Шанхай|Шанхае||Shanghái|Xangai
singapore|Сингапур|Singapore|Сингапур|Сингапуре|Singapur|Singapur|
skopje|Северная Македония|Skopje|Скопье|Скопье|||
sofia|Болгария|Sofia|София|Софии||Sofía|
st-paul|США|Saint Paul|Сент-Пол|Сент-Поле|||
st-petersburg|Россия|St Petersburg|Санкт-Петербург|Санкт-Петербурге|Sankt Petersburg|San Petersburgo|
stockholm|Швеция|Stockholm|Стокгольм|Стокгольме||Estocolmo|Estocolmo
strasbourg|Франция|Strasbourg|Страсбург|Страсбурге|Straßburg|Estrasburgo|Estrasburgo
stuttgart|Германия|Stuttgart|Штутгарт|Штутгарте|||
sydney|Австралия|Sydney|Сидней|Сиднее||Sídney|
taipei|Тайвань|Taipei|Тайбэй|Тайбэе|Taipeh||
tallinn|Эстония|Tallinn|Таллин|Таллине|||
tangier|Марокко|Tangier|Танжер|Танжере||Tánger|
tarija|Боливия|Tarija|Тариха|Тарихе|||
tashkent|Узбекистан|Tashkent|Ташкент|Ташкенте|||
tbilisi|Грузия|Tbilisi|Тбилиси|Тбилиси|Tiflis||
tel-aviv|Израиль|Tel Aviv|Тель-Авив|Тель-Авиве||Tel Aviv|
tetouan|Марокко|Tetouan|Тетуан|Тетуане||Tetuán|
the-hague|Нидерланды|The Hague|Гаага|Гааге|Den Haag|La Haya|Haia
thessaloniki|Греция|Thessaloniki|Салоники|Салониках|||
timisoara|Румыния|Timișoara|Тимишоара|Тимишоаре|||
tokyo|Япония|Tokyo|Токио|Токио|Tokio|Tokio|Tóquio
toronto|Канада|Toronto|Торонто|Торонто|||
toulouse|Франция|Toulouse|Тулуза|Тулузе|||
trabzon|Турция|Trabzon|Трабзон|Трабзоне|||
trieste|Италия|Trieste|Триест|Триесте|||
tucson|США|Tucson|Тусон|Тусоне|||
tunis|Тунис|Tunis|Тунис|Тунисе||Túnez|
turin|Италия|Turin|Турин|Турине||Turín|
uralsk|Казахстан|Uralsk|Уральск|Уральске|||
uruguaiana|Бразилия|Uruguaiana|Уругваяна|Уругваяне||Uruguayana|
valencia|Испания|Valencia|Валенсия|Валенсии|||
valparaiso|Чили|Valparaíso|Вальпараисо|Вальпараисо||Valparaíso|
vancouver|Канада|Vancouver|Ванкувер|Ванкувере|||
victoria-bc|Канада|Victoria|Виктория|Виктории|||
lodz|Польша|Łódź|Лодзь|Лодзи|||
bydgoszcz|Польша|Bydgoszcz|Быдгощ|Быдгоще|||
zielona-gora|Польша|Zielona Góra|Зелёна-Гура|Зелёна-Гуре|||
chiba|Япония|Chiba|Тиба|Тибе|||
kobe|Япония|Kobe|Кобе|Кобе|||
yokohama|Япония|Yokohama|Иокогама|Иокогаме|||
saitama|Япония|Saitama|Сайтама|Сайтаме|||
brampton|Канада|Brampton|Брамптон|Брамптоне|||
mississauga|Канада|Mississauga|Миссиссага|Миссиссаге|||
mainz|Германия|Mainz|Майнц|Майнце|||
brescia|Италия|Brescia|Брешиа|Брешии|||
longueuil|Канада|Longueuil|Лонгёй|Лонгёе|||
manaus|Бразилия|Manaus|Манаус|Манаусе|||
vitoria-es|Бразилия|Vitória|Витория|Витории|||
ancona|Италия|Ancona|Анкона|Анконе|||
lublin|Польша|Lublin|Люблин|Люблине|||
granada|Испания|Granada|Гранада|Гранаде|||
ibiza|Испания|Ibiza|Ибица|Ибице|||
a-coruna|Испания|A Coruña|Ла-Корунья|Ла-Корунье|||
lorca|Испания|Lorca|Лорка|Лорке|||
parla|Испания|Parla|Парла|Парле|||
inca|Испания|Inca|Инка|Инке|||
goslar|Германия|Goslar|Гослар|Госларе|||
bad-ems|Германия|Bad Ems|Бад-Эмс|Бад-Эмсе|||
cologne|Германия|Cologne|Кёльн|Кёльне|Köln||
campinas|Бразилия|Campinas|Кампинас|Кампинасе|||
cascavel|Бразилия|Cascavel|Каскавел|Каскавеле|||
bauru|Бразилия|Bauru|Бауру|Бауру|||
londrina|Бразилия|Londrina|Лондрина|Лондрине|||
sorocaba|Бразилия|Sorocaba|Сорокаба|Сорокабе|||
santo-angelo|Бразилия|Santo Ângelo|Санту-Анжелу|Санту-Анжелу|||
foz-do-iguacu|Бразилия|Foz do Iguaçu|Фос-ду-Игуасу|Фос-ду-Игуасу|||
caxias-do-sul|Бразилия|Caxias do Sul|Кашиас-ду-Сул|Кашиас-ду-Сул|||
santos|Бразилия|Santos|Сантус|Сантусе|||
uberlandia|Бразилия|Uberlândia|Уберландия|Уберландии|||
sao-jose-dos-campos|Бразилия|São José dos Campos|Сан-Жозе-дус-Кампус|Сан-Жозе-дус-Кампус|||
toledo|Испания|Toledo|Толедо|Толедо|||
vienna|Австрия|Vienna|Вена|Вене|Wien|Viena|
vientiane|Лаос|Vientiane|Вьентьян|Вьентьяне|||
vigo|Испания|Vigo|Виго|Виго|||
villazon|Боливия|Villazón|Вильясон|Вильясоне||Villazón|
vilnius|Литва|Vilnius|Вильнюс|Вильнюсе|||
vukovar|Хорватия|Vukovar|Вуковар|Вуковаре|||
warsaw|Польша|Warsaw|Варшава|Варшаве|Warschau|Varsovia|Varsóvia
washington|США|Washington, DC|Вашингтон|Вашингтоне|Washington|Washington|Washington
wellington|Новая Зеландия|Wellington|Веллингтон|Веллингтоне|||
windhoek|Намибия|Windhoek|Виндхук|Виндхуке|Windhuk||
wroclaw|Польша|Wrocław|Вроцлав|Вроцлаве|Breslau||
yerevan|Армения|Yerevan|Ереван|Ереване|||
yuma|США|Yuma|Юма|Юме|||
zagreb|Хорватия|Zagreb|Загреб|Загребе|||
zaragoza|Испания|Zaragoza|Сарагоса|Сарагосе|||
nanterre|Франция|Nanterre|Нантер|Нантере|||
bobigny|Франция|Bobigny|Бобиньи|Бобиньи|||
creteil|Франция|Créteil|Кретей|Кретее|||
pontoise|Франция|Pontoise|Понтуаз|Понтуазе|||
metz|Франция|Metz|Мец|Меце|||
grenoble|Франция|Grenoble|Гренобль|Гренобле|||
nantes|Франция|Nantes|Нант|Нанте|||
lille|Франция|Lille|Лилль|Лилле|||
besancon|Франция|Besançon|Безансон|Безансоне|||
orly|Франция|Orly|Орли|Орли|||
villemomble|Франция|Villemomble|Вильмомбль|Вильмомбле|||
colombes|Франция|Colombes|Коломб|Коломбе|||
mantes-la-jolie|Франция|Mantes-la-Jolie|Мант-ла-Жоли|Мант-ла-Жоли|||
bastia|Франция|Bastia|Бастия|Бастии|||
dijon|Франция|Dijon|Дижон|Дижоне|||
orleans|Франция|Orléans|Орлеан|Орлеане|||
rennes|Франция|Rennes|Ренн|Ренне|||
alicante|Испания|Alicante|Аликанте|Аликанте|||
algeciras|Испания|Algeciras|Альхесирас|Альхесирасе|||
almeria|Испания|Almería|Альмерия|Альмерии||Almería|
tarragona|Испания|Tarragona|Таррагона|Таррагоне|||
murcia|Испания|Murcia|Мурсия|Мурсии|||
zurich|Швейцария|Zurich|Цюрих|Цюрихе|Zürich|Zúrich|Zurique
"""

CITY = {}
for _l in CITIES.strip().splitlines():
    _k, _country, _en, _ru, _prep, _de, _es, _pt = _l.split("|")
    assert _k not in CITY, _k
    CITY[_k] = dict(country=_country, en=_en, ru=_ru, prep=_prep, de=_de or _en, es=_es or _en, pt=_pt or _en)

# адрес русской страницы, где он уже занят или простая транслитерация не годится
RU_SLUG = {"belgrade": "belgrad", "yerevan": "erevan", "nicosia": "nikosiya", "ashgabat": "ashhabad", "moscow": "moskva", "st-petersburg": "sankt-peterburg"}
