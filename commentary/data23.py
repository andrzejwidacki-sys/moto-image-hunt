"""Film #25 — „Elon Musk: od 33 do 54 lat” (PL + EN). Własny montaż ze zdjęć z Wikimedia Commons (wolne licencje).
Fakty (otwarte 29.12.2026): Biography.com (data i miejsce urodzenia), Space.com/Spaceflight Now/Saturday Evening Post (Falcon 1, orbita 28.09.2008),
NBC (IPO Tesli 29.06.2010, 17 USD), Fortune/Autoblog (Model X, 29.09.2015), MIT Technology Review/Wikipedia (Demo-2, 30.05.2020), Fortune/STAT (Neuralink 28.08.2020),
CBC/TED/Wikipedia (TED 14.04.2022, przejęcie Twittera), Wikipedia/Yahoo (AI Safety Summit, rozmowa z Sunakiem 2.11.2023), Axios/DoD/UPI (Pentagon 21.03.2025),
AOL/ABC7 (odejście z rządu 30.05.2025), Gizmodo/Jalopnik/goodcarbadcar (koniec Modelu S i X, maj 2026).
Daty zdjęć i opisy — z metadanych plików na Commons. Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Elon Musk"
BORN = (1971, 6, 28)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

PORTRAITS = set()
CHIP = {
    "s00": ("20 kwietnia 2005 · 33 lata", "20 Apr 2005 · age 33"),
    "s01": ("sierpień 2006 · 35 lat", "Aug 2006 · age 35"),
    "s02": ("lipiec 2008 · 37 lat", "Jul 2008 · age 37"),
    "s03": ("7 listopada 2008 · 37 lat", "7 Nov 2008 · age 37"),
    "s04": ("15 kwietnia 2010 · 38 lat", "15 Apr 2010 · age 38"),
    "s05": ("2011 · 39–40 lat", "2011 · age 39–40"),
    "s06": ("1 października 2013 · 42 lata", "1 Oct 2013 · age 42"),
    "s07": ("3 czerwca 2014 · 42 lata", "3 Jun 2014 · age 42"),
    "s08": ("29 września 2015 · 44 lata", "29 Sep 2015 · age 44"),
    "s09": ("28 kwietnia 2017 · 45 lat", "28 Apr 2017 · age 45"),
    "s10": ("18 grudnia 2018 · 47 lat", "18 Dec 2018 · age 47"),
    "s11": ("30 maja 2020 · 48 lat", "30 May 2020 · age 48"),
    "s12": ("28 sierpnia 2020 · 49 lat", "28 Aug 2020 · age 49"),
    "s13": ("14 kwietnia 2022 · 50 lat", "14 Apr 2022 · age 50"),
    "s14": ("1 listopada 2023 · 52 lata", "1 Nov 2023 · age 52"),
    "s15": ("lipiec 2024 · 53 lata", "Jul 2024 · age 53"),
    "s16": ("21 marca 2025 · 53 lata", "21 Mar 2025 · age 53"),
    "s17": ("20 maja 2026 · 54 lata", "20 May 2026 · age 54"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten mężczyzna w kamizelce ma trzydzieści siedem lat.", "This man in a waistcoat is thirty-seven."),
    ("Ten, który śmieje się na scenie [[TED||Ted]], ma pięćdziesiąt.", "This one, laughing on the TED stage, is fifty."),
    ("Ten w Pentagonie ma pięćdziesiąt trzy.", "This one at the Pentagon is fifty-three."),
    ("A ten, który rozmawia z szefem [[NASA||Nasa]], ma trzydzieści trzy.", "And this one, talking with the head of NASA, is thirty-three."),
    ("Oto [[Elon Musk||Ilon Mask]] na osiemnastu fotografiach.", "Here is [[Elon||Ee-lon]] Musk in eighteen photographs."),
]
HOOK_SHOTS = [("s02", [0], "in"), ("s13", [1], "in"), ("s16", [2], "in"), ("s00", [3], "in"), ("s17", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("33–38 lat", "Ages 33–38"), pairs=[
    ("Urodził się w Pretorii, [[28 czerwca 1971||dwudziestego ósmego czerwca tysiąc dziewięćset siedemdziesiątego pierwszego]] roku.", "He was born in Pretoria on the twenty-eighth of June, [[1971||nineteen seventy-one]]."),
    ("Pierwsze wolne zdjęcie pochodzi dopiero z kwietnia [[2005||dwa tysiące piątego]] roku.", "The first free photo comes only from April [[2005||two thousand five]]."),
    ("Jako szef [[SpaceX||Spejs Eks]] rozmawia w siedzibie [[NASA||Nasa]] z administratorem agencji, [[Michaelem Griffinem||Majklem Gryfinem]].", "As head of [[SpaceX||Space X]] he talks at NASA headquarters with the agency's administrator, [[Michael Griffin||Michael Griffin]]."),
    ("Ma trzydzieści trzy lata.", "He is thirty-three."),
    ("W sierpniu [[2006||dwa tysiące szóstego]] roku opowiada na zjeździe [[Mars Society||Marz Sosajeti]] o rakiecie [[Falcon 9||Folkon dziewięć]] i kapsule [[Dragon||Dragon]].", "In August [[2006||two thousand six]] he tells a [[Mars Society||Mars Society]] convention about the Falcon Nine rocket and the Dragon capsule."),
    ("Jego pierwsza rakieta, [[Falcon 1||Folkon jeden]], stanęła w płomieniach tuż po starcie w marcu tego roku.", "His first rocket, Falcon One, burned just after launch in March that year."),
    ("Ma trzydzieści pięć lat.", "He is thirty-five."),
    ("W lipcu [[2008||dwa tysiące ósmego]] roku jest prezesem rady [[Tesli||Tesli]] na otwarciu salonu w [[Menlo Park||Menlo Park]].", "In July [[2008||two thousand eight]] he is the chairman of Tesla at the opening of a showroom in [[Menlo Park||Menlo Park]]."),
    ("Ma trzydzieści siedem lat.", "He is thirty-seven."),
    ("Pod koniec września tego roku czwarta rakieta [[Falcon 1||Folkon jeden]] jako pierwsza prywatna rakieta na paliwo ciekłe weszła na orbitę.", "At the end of September that year the fourth Falcon One became the first privately developed liquid-fuel rocket to reach orbit."),
    ("Trzy wcześniejsze starty się nie udały.", "The three earlier launches had failed."),
    ("Po latach powiedział, że gdyby czwarty się nie udał, byłby to koniec [[SpaceX||Spejs Eks]].", "Years later he said that if the fourth had failed, that would have been the end of SpaceX."),
    ("W listopadzie podpis pod zdjęciem nazywa go współzałożycielem [[PayPala||Pejpala]] i założycielem [[SpaceX||Spejs Eks]].", "In November the caption of the photo calls him a co-founder of PayPal and the founder of SpaceX."),
    ("Wciąż ma trzydzieści siedem lat.", "He is still thirty-seven."),
    ("W kwietniu [[2010||dwa tysiące dziesiątego]] roku prezydent [[Obama||Obama]] zwiedza zakład [[SpaceX||Spejs Eks]] na przylądku [[Canaveral||Kanaweral]].", "In April [[2010||twenty ten]] President Obama tours the SpaceX facility at Cape [[Canaveral||Kuh-nav-er-ul]]."),
    ("Po lewej stoi prezydent, w środku pułkownik Sił Powietrznych, [[Lee Rosen||Li Rouzen]], po prawej [[Musk||Mask]].", "On the left stands the president, in the middle Air Force Colonel Lee [[Rosen||Roh-zen]], on the right Musk."),
    ("W czerwcu tego roku [[Tesla||Tesla]] wchodzi na giełdę [[Nasdaq||Nasdak]], po siedemnaście dolarów za akcję.", "In June that year Tesla goes public on the Nasdaq, at seventeen dollars a share."),
    ("Na zdjęciu ma trzydzieści osiem lat.", "In the photo he is thirty-eight."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "tin"), ("s01", [4, 5, 6], "in"), ("s02", [7, 8], "out"), ("s03", [9, 10, 11], "in"), ("s03#2", [12, 13], "tin"), ("s04", [14, 15], "in"), ("s04#2", [16, 17], "tin")]),
 dict(id="c2", n=2, name=("40–44 lata", "Ages 40–44"), pairs=[
    ("Na zdjęciu z [[2011||dwa tysiące jedenastego]] roku stoi przy białym sedanie [[Tesli||Tesli]], w fabryce we [[Fremont||Frimont]].", "In this photo from [[2011||twenty eleven]] he stands next to a white Tesla sedan at the factory in Fremont."),
    ("[[Tesla||Tesla]] jest wtedy spółką giełdową od ponad roku.", "Tesla has then been a listed company for over a year."),
    ("Ma trzydzieści dziewięć lub czterdzieści lat.", "He is thirty-nine or forty."),
    ("Pierwszego października [[2013||dwa tysiące trzynastego]] roku siedzi na scenie na [[Stanfordzie||Stenfordzie]], podczas gali nagrody dla przedsiębiorstwa roku.", "On the first of October, [[2013||twenty thirteen]], he sits on a stage at [[Stanford||Stan-ford]], at an awards gala for the entrepreneurial company of the year."),
    ("Opowiada, że jako nastolatek zostawił rodzinę w Południowej Afryce, bo chciał dostać się do Ameryki.", "He says that as a teenager he left his family in South Africa, determined to get to America."),
    ("Ma czterdzieści dwa lata.", "He is forty-two."),
    ("Trzeciego czerwca [[2014||dwa tysiące czternastego]] roku odpowiada na pytania z sali na zebraniu akcjonariuszy [[Tesli||Tesli]].", "On the third of June, [[2014||twenty fourteen]], he answers questions from the floor at the Tesla shareholder meeting."),
    ("Na ekranie za nim jedzie czerwona [[Tesla||Tesla]].", "Behind him on the screen a red Tesla is driving."),
    ("Wciąż ma czterdzieści dwa lata.", "He is still forty-two."),
    ("Dwudziestego dziewiątego września [[2015||dwa tysiące piętnastego]] roku przedstawia model [[X||Eks]], pierwszego [[SUV-a||es-ju-wa]] [[Tesli||Tesli]].", "On the twenty-ninth of September, [[2015||twenty fifteen]], he presents the Model X, Tesla's first SUV."),
    ("Pierwsze egzemplarze trafiają do klientów w fabryce we [[Fremont||Frimont]].", "The first cars are handed to customers at the factory in Fremont."),
    ("Premiera była przekładana kilka razy: początkowo planowano ją na [[2013||dwa tysiące trzynasty]] rok.", "Its debut had been delayed several times: it was originally planned for [[2013||twenty thirteen]]."),
    ("Ma czterdzieści cztery lata.", "He is forty-four."),
 ], shots=[("s05", [0, 1, 2], "in"), ("s06", [3, 4, 5], "in"), ("s07", [6, 7, 8], "out"), ("s08", [9, 10, 11, 12], "in")]),
 dict(id="c3", n=3, name=("45–49 lat", "Ages 45–49"), pairs=[
    ("W kwietniu [[2017||dwa tysiące siedemnastego]] roku zamyka konferencję [[TED||Ted]] rozmową z [[Chrisem Andersonem||Krisem Andersonem]].", "In April [[2017||twenty seventeen]] he closes the TED conference with a conversation with Chris Anderson."),
    ("Opowiada o nowej firmie, [[Boring Company||Boring Kompani]].", "He talks about a new company, the [[Boring||Boring]] Company."),
    ("Chce wydrążyć sieć tuneli pod Los Angeles, żeby rozładować korki.", "He wants to dig tunnels under [[Los Angeles||Loss An-juh-liss]] to ease traffic congestion."),
    ("Ma czterdzieści pięć lat.", "He is forty-five."),
    ("Osiemnastego grudnia [[2018||dwa tysiące osiemnastego]] roku znów mówi o tunelach.", "On the eighteenth of December, [[2018||twenty eighteen]], he talks about tunnels again."),
    ("Wokół niego, jak pisze fotograf, są setki aparatów i kamer.", "Around him, the photographer writes, are hundreds of cameras."),
    ("Na slajdzie za jego plecami widać hasło: zwiększyć prędkość.", "On the slide behind him is the phrase: increase speed."),
    ("Ma czterdzieści siedem lat.", "He is forty-seven."),
    ("Trzydziestego maja [[2020||dwa tysiące dwudziestego]] roku rakieta [[Falcon 9||Folkon dziewięć]] wynosi kapsułę [[Dragon||Dragon]] z dwoma astronautami [[NASA||Nasa]].", "On the thirtieth of May, [[2020||twenty twenty]], a Falcon Nine rocket lifts a Dragon capsule with two NASA astronauts."),
    ("To pierwszy załogowy lot na orbitę, który wykonała prywatna firma.", "It is the first crewed flight to orbit carried out by a private company."),
    ("Na zdjęciu stoi w hali montażowej na Florydzie, a wiceprezydent [[Mike Pence||Majk Pens]] dziękuje jego zespołowi.", "In the photo he stands in the assembly building in Florida, while Vice President [[Mike Pence||Mike Pence]] thanks his team."),
    ("Ma czterdzieści osiem lat.", "He is forty-eight."),
    ("Dwudziestego ósmego sierpnia tego samego roku jego firma [[Neuralink||Nejralink]] pokazuje na żywo wszczep mózgowy.", "On the twenty-eighth of August that year his company Neuralink shows a brain implant live."),
    ("Prezentacja obejmuje świnię o imieniu [[Gertrude||Gertruda]], która od dwóch miesięcy ma implant w głowie.", "The presentation includes a pig named [[Gertrude||Gur-trood]] that has had an implant in her head for two months."),
    ("Wszczep wielkości monety porównuje do opaski fitness w czaszce.", "He compares the coin-sized implant to a fitness tracker in the skull."),
    ("Ma czterdzieści dziewięć lat.", "He is forty-nine."),
 ], shots=[("s09", [0, 1, 2, 3], "in"), ("s10", [4, 5, 6, 7], "in"), ("s11", [8, 9, 10, 11], "in"), ("s12", [12, 13, 14, 15], "in")]),
 dict(id="c4", n=4, name=("50–54 lata", "Ages 50–54"), pairs=[
    ("Czternastego kwietnia [[2022||dwa tysiące dwudziestego drugiego]] roku zamyka konferencję [[TED||Ted]] w [[Vancouver||Wenkuwer]].", "On the fourteenth of April, [[2022||twenty twenty-two]], he closes the TED conference in [[Vancouver||Van-koo-ver]]."),
    ("Kilka godzin wcześniej złożył ofertę kupna [[Twittera||Tłitera]], po pięćdziesiąt cztery dolary dwadzieścia centów za akcję.", "A few hours earlier he had made an offer to buy Twitter, at fifty-four dollars and twenty cents a share."),
    ("Transakcję wartą czterdzieści cztery miliardy dolarów sfinalizował w październiku.", "He completed the forty-four-billion-dollar deal in October."),
    ("Ma pięćdziesiąt lat.", "He is fifty."),
    ("Pierwszego listopada [[2023||dwa tysiące dwudziestego trzeciego]] roku jest w [[Bletchley Park||Bleczli Park]] na szczycie o bezpieczeństwie sztucznej inteligencji.", "On the first of November, [[2023||twenty twenty-three]], he is at [[Bletchley||Blech-lee]] Park for the summit on artificial intelligence safety."),
    ("Fotograf podpisuje go już jako właściciela platformy X, dawnego [[Twittera||Tłitera]].", "The photographer now captions him as the owner of X, formerly Twitter."),
    ("Dzień później rozmawia na żywo z premierem [[Rishi Sunakiem||Riszim Sunakiem]], a rozmowę transmituje jego platforma.", "The next day he talks live with Prime Minister [[Rishi Sunak||Ree-shee Soo-nak]], and the conversation is streamed on his platform."),
    ("Ma pięćdziesiąt dwa lata.", "He is fifty-two."),
    ("W lipcu [[2024||dwa tysiące dwudziestego czwartego]] roku jest na Kapitolu.", "In July [[2024||twenty twenty-four]] he visits Capitol Hill."),
    ("Przewodniczący Izby Reprezentantów, [[Mike Johnson||Majk Dżonson]], pisze o nim: jeden z najwybitniejszych umysłów naszych czasów.", "The Speaker of the House, [[Mike Johnson||Mike Johnson]], writes about him: one of the most brilliant minds of our time."),
    ("Ma pięćdziesiąt trzy lata.", "He is fifty-three."),
    ("Dwudziestego pierwszego marca [[2025||dwa tysiące dwudziestego piątego]] roku wita go w Pentagonie minister obrony, [[Pete Hegseth||Pit Hegzet]].", "On the twenty-first of March, [[2025||twenty twenty-five]], Defense Secretary [[Pete Hegseth||Pete Heg-seth]] welcomes him to the Pentagon."),
    ("Wtedy kieruje rządowym programem cięcia wydatków, znanym jako [[DOGE||Dodż]].", "He is then leading the government's spending-cuts programme, known as [[DOGE||Dohj]]."),
    ("Prezydent i minister zaprzeczają doniesieniom, że miał dostać tajny plan wojny z Chinami.", "The president and the secretary deny reports that he was to receive a secret plan for a war with China."),
    ("Trzydziestego maja opuszcza ten program.", "On the thirtieth of May he leaves that programme."),
    ("Ma pięćdziesiąt trzy lata.", "He is fifty-three."),
    ("Dwudziestego maja [[2026||dwa tysiące dwudziestego szóstego]] roku stoi na scenie w fabryce we [[Fremont||Frimont]].", "On the twentieth of May, [[2026||twenty twenty-six]], he stands on a stage at the factory in Fremont."),
    ("To wydarzenie z okazji ostatnich dostaw modeli S i X.", "It is an event for the last deliveries of the Model S and Model X."),
    ("Model S produkowano czternaście lat, model X jedenaście.", "The Model S was built for fourteen years, the Model X for eleven."),
    ("Fabryka ma przejść na produkcję robota [[Optimus||Optimus]].", "The factory is to switch to building the [[Optimus||Optimus]] robot."),
    ("Ma pięćdziesiąt cztery lata.", "He is fifty-four."),
 ], shots=[("s13", [0, 1, 2, 3], "in"), ("s14", [4, 5], "in"), ("s14#2", [6, 7], "tin"), ("s15", [8, 9, 10], "in"), ("s16", [11, 12], "in"), ("s16#2", [13, 14, 15], "tin"), ("s17", [16, 17, 18, 19, 20], "in")]),
]
OUTRO = [
    ("Dwudziestego ósmego czerwca [[2026||dwa tysiące dwudziestego szóstego]] roku skończył pięćdziesiąt pięć lat.", "On the twenty-eighth of June, [[2026||twenty twenty-six]], he turned fifty-five."),
    ("Brakuje tu zdjęć z dzieciństwa, z młodości i z lat dziewięćdziesiątych.", "There are no photos here from his childhood, his youth or the nineties."),
    ("Nie znalazłem ich na wolnych licencjach.", "I could not find them under free licences."),
    ("Które zdjęcie pokazuje według ciebie, jak czas go zmienił?", "Which photo shows, in your view, how time has changed him?"),
]
OUTRO_SHOTS = [("s17", [0, 1], "out"), ("s00", [2, 3], "in")]
LANGS = ("pl", "en")

SOURCES = ["Biography.com: Elon Musk (biography.com/business-leaders/elon-musk) — data i miejsce urodzenia",
           "Space.com: SpaceX Successfully Launches Falcon 1 Rocket Into Orbit (space.com/5905-spacex-successfully-launches-falcon-1-rocket-orbit.html); Spaceflight Now: Falcon 1 flight 4 (spaceflightnow.com/falcon/004/); Saturday Evening Post, 2018 (saturdayeveningpost.com/2018/09/10-years-ago-elon-musks-conquest-of-space-begins/) — Falcon 1, orbita 28.09.2008, cytat z 2017",
           "NBC San Diego / CNBC: Tesla's IPO was 15 years ago (nbcsandiego.com) — debiut 29.06.2010, 17 USD; CityIndex: A History of Tesla Year by Year",
           "Autoblog (autoblog.com/2015/09/03/elon-musk-confirms-september-29-delivery-first-model-x/); Fortune 29.09.2015 (fortune.com/2015/09/29/live-tesla-model-x-event/) — Model X",
           "MIT Technology Review 30.05.2020 (technologyreview.com); Wikipedia: Crew Dragon Demo-2 — pierwszy załogowy lot na orbitę prywatnej firmy",
           "Fortune 28.08.2020 (fortune.com/2020/08/28/elon-musk-neuralink-brain-implant-livestream/); RNZ/Reuters 29.08.2020 — Neuralink, świnia Gertrude, „Fitbit w czaszce”",
           "CBC News 14.04.2022 (cbc.ca/lite/story/1.6420119); TED (ted.com/talks/90833); Wikipedia: Acquisition of Twitter by Elon Musk; Fortune 27.10.2022",
           "Wikipedia: AI Safety Summit (1–2.11.2023); Yahoo News live blog (rozmowa Musk–Sunak); AP/Quartz — rozmowa transmitowana na X",
           "Axios, UPI, NBC News, Defense.gov 21.03.2025 (wizyta w Pentagonie, zaprzeczenia doniesieniom o planie wojny z Chinami)",
           "ABC7/AP i AOL/USA Today, 30.05.2025 (zakończenie pracy w rządzie)",
           "Gizmodo, Jalopnik, goodcarbadcar.net, electrive.com, maj 2026 (koniec produkcji Modelu S i X, przekształcenie fabryki we Fremont pod Optimus)",
           "Wikimedia Commons: opisy i daty plików (strony wymienione w CREDITS)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Biography.com, Space.com, Fortune, MIT Technology Review, CBC, Wikipedia, Axios, Defense.gov"
TITLE = ("Elon Musk: od 33 do 54 lat", "Elon Musk: from 33 to 54")
H1 = TITLE
HEAD = ("Elon Musk w wieku od 33 do 54 lat: cztery etapy na osiemnastu fotografiach z Wikimedia Commons (domena publiczna, CC BY). Każde zdjęcie ma datę i wiek; przy jednym znany jest tylko rok, więc podano dwa możliwe wieki. Wolnych zdjęć sprzed 2005 roku nie znalazłem, więc w filmie nie ma dzieciństwa, młodości ani lat dziewięćdziesiątych, o czym lektor mówi wprost.",
        "Elon Musk from age 33 to 54: four stages told with eighteen photographs from Wikimedia Commons (public domain, CC BY). Each photo shows its date and his age; for one only the year is known, so two possible ages are given. I found no free photos from before 2005, so the film has no childhood, youth or nineties, and the narrator says so openly.")
CHECKED = "29.12.2026"
OUTNAME = "elon_musk"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
