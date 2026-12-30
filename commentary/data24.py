"""Film #26 — „Donald Trump: od 38 do 80 lat” (PL + EN). Własny montaż ze zdjęć z Wikimedia Commons (wolne licencje).
Fakty (otwarte 31.12.2026): encyclopedia.com (data urodzenia), Wikipedia/ProQuest/E&E News (Television City, Riverside South), ABC/GMA i NPR 16.06.2015 (ogłoszenie kandydatury),
Miller Center i Ballotpedia (wybory 2016 i 2024, zaprzysiężenia, rekord wieku), UPI/CBC/NBC 15.11.2022 (trzecia kampania), Fox News/Hello 14.06.2026 (80. urodziny), AP/WSB/The Star 17.11.2026 (Manila).
Daty zdjęć i opisy — z metadanych plików na Commons. Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Donald Trump"
BORN = (1946, 6, 14)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

PORTRAITS = set()
CHIP = {
    "t03": ("11 lutego 1985 · 38 lat", "11 Feb 1985 · age 38"),
    "t00": ("19 listopada 1985 · 39 lat", "19 Nov 1985 · age 39"),
    "t04": ("24 września 2008 · 62 lata", "24 Sep 2008 · age 62"),
    "t06": ("21 maja 2009 · 62 lata", "21 May 2009 · age 62"),
    "t09": ("22 kwietnia 2015 · 68 lat", "22 Apr 2015 · age 68"),
    "t07": ("28 grudnia 2015 · 69 lat", "28 Dec 2015 · age 69"),
    "t10": ("8 lutego 2016 · 69 lat", "8 Feb 2016 · age 69"),
    "t12": ("20 lipca 2016 · 70 lat", "20 Jul 2016 · age 70"),
    "t15": ("20 stycznia 2017 · 70 lat", "20 Jan 2017 · age 70"),
    "t17": ("6 lipca 2017 · 71 lat", "6 Jul 2017 · age 71"),
    "t19": ("10 maja 2018 · 71 lat", "10 May 2018 · age 71"),
    "t22": ("6 czerwca 2019 · 72 lata", "6 Jun 2019 · age 72"),
    "t28": ("25 lutego 2020 · 73 lata", "25 Feb 2020 · age 73"),
    "t29": ("1 maja 2022 · 75 lat", "1 May 2022 · age 75"),
    "t32": ("28 lutego 2025 · 78 lat", "28 Feb 2025 · age 78"),
    "u06": ("19 stycznia 2026 · 79 lat", "19 Jan 2026 · age 79"),
    "t39": ("9 marca 2026 · 79 lat", "9 Mar 2026 · age 79"),
    "u04": ("22 lipca 2026 · 80 lat", "22 Jul 2026 · age 80"),
    "u00": ("18 listopada 2026 · 80 lat", "18 Nov 2026 · age 80"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten mężczyzna z makietą wieżowców ma trzydzieści dziewięć lat.", "This man with a model of skyscrapers is thirty-nine."),
    ("Ten z uniesionymi palcami ma sześćdziesiąt dziewięć.", "This one with his fingers raised is sixty-nine."),
    ("Ten, który śmieje się obok [[Baracka Obamy||Baraka Obamy]], ma siedemdziesiąt.", "This one laughing next to Barack Obama is seventy."),
    ("Ten w Białym Domu ma siedemdziesiąt osiem.", "This one in the White House is seventy-eight."),
    ("Oto [[Donald Trump||Donald Tramp]] na dziewiętnastu fotografiach.", "Here is Donald Trump in nineteen photographs."),
]
HOOK_SHOTS = [("t00", [0], "in"), ("t07", [1], "in"), ("t15", [2], "in"), ("t32", [3], "in"), ("u04", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("38–62 lata", "Ages 38–62"), pairs=[
    ("Urodził się [[czternastego czerwca||czternastego czerwca]] tysiąc dziewięćset czterdziestego szóstego roku w dzielnicy [[Queens||Kłins]] w Nowym Jorku.", "He was born on the fourteenth of June, nineteen forty-six, in the Queens borough of New York."),
    ("Najstarsze wolne zdjęcie pochodzi z lutego tysiąc dziewięćset osiemdziesiątego piątego roku.", "The oldest free photo comes from February nineteen eighty-five."),
    ("Jedenastego lutego stoi w kolejce powitalnej na kolacji państwowej w Białym Domu, razem z żoną [[Ivaną||Iwaną]].", "On the eleventh of February he stands in the receiving line at a state dinner at the White House, with his wife [[Ivana||Ee-vah-na]]."),
    ("Ma trzydzieści osiem lat.", "He is thirty-eight."),
    ("W listopadzie tego roku pozuje z makietą projektu o nazwie [[Television City||Telewiżyn Siti]].", "In November that year he poses with a model of a project called Television City."),
    ("To plan wielkiego kompleksu nad rzeką [[Hudson||Hadson]], na dawnych terenach kolejowych.", "It is a plan for a huge complex on the Hudson River, on former rail yards."),
    ("Plan nie uzyskał zgody miasta.", "The plan failed to win the city's approval."),
    ("Dziś w tym miejscu stoi osiedle [[Riverside South||Riwersajd Sałt]].", "Today the Riverside South complex stands there."),
    ("Ma trzydzieści dziewięć lat.", "He is thirty-nine."),
    ("Potem aż do września [[2008||dwa tysiące ósmego]] roku nie znalazłem żadnego wolnego zdjęcia.", "After that I found no free photo until September [[2008||two thousand eight]]."),
    ("We wrześniu tego roku przemawia na świeżym powietrzu.", "In September that year he speaks outdoors."),
    ("Ma sześćdziesiąt dwa lata.", "He is sixty-two."),
    ("Dwudziestego pierwszego maja [[2009||dwa tysiące dziewiątego]] roku zwiedza pokład lotniczy okrętu [[USS Iwo Jima||Ju Es Es Ijwo Dżima]].", "On the twenty-first of May, [[2009||two thousand nine]], he tours the flight deck of the ship [[USS Iwo Jima||U S S Ee-wo Jee-muh]]."),
    ("To część Tygodnia Floty w Nowym Jorku.", "It is part of Fleet Week in New York."),
    ("Podpis nazywa go prezesem i dyrektorem generalnym [[Trump Organization||Tramp Organizejszyn]].", "The caption calls him chairman and CEO of the Trump Organization."),
    ("Wciąż ma sześćdziesiąt dwa lata.", "He is still sixty-two."),
 ], shots=[("t03", [0, 1], "in"), ("t03#2", [2, 3], "tin"), ("t00", [4, 5], "in"), ("t00#2", [6, 7, 8], "tin"), ("t04", [9, 10, 11], "in"), ("t06", [12, 13, 14, 15], "in")]),
 dict(id="c2", n=2, name=("68–70 lat", "Ages 68–70"), pairs=[
    ("Z lat od [[2010||dwa tysiące dziesiątego]] do [[2014||dwa tysiące czternastego]] nie znalazłem wolnych zdjęć.", "From [[2010||twenty ten]] to [[2014||twenty fourteen]] I found no free photos."),
    ("Dwudziestego drugiego kwietnia [[2015||dwa tysiące piętnastego]] roku odbiera nagrodę na gali w Nowym Jorku.", "On the twenty-second of April, [[2015||twenty fifteen]], he receives an award at a gala in New York."),
    ("Wręczają mu ją przedstawiciele piechoty morskiej i fundacji.", "It is presented by representatives of the Marine Corps and a foundation."),
    ("Ma sześćdziesiąt osiem lat.", "He is sixty-eight."),
    ("Szesnastego czerwca ogłasza start w wyborach prezydenckich, w holu [[Trump Tower||Tramp Tałer]].", "On the sixteenth of June he announces a run for president, in the lobby of Trump Tower."),
    ("Dwa dni wcześniej skończył sześćdziesiąt dziewięć lat.", "Two days earlier he had turned sixty-nine."),
    ("Dwudziestego ósmego grudnia jest w środku kampanii.", "On the twenty-eighth of December he is in the middle of the campaign."),
    ("Wciąż ma sześćdziesiąt dziewięć lat.", "He is still sixty-nine."),
    ("Ósmego lutego [[2016||dwa tysiące szesnastego]] roku przemawia na wiecu.", "On the eighth of February, [[2016||twenty sixteen]], he speaks at a rally."),
    ("W tym miesiącu ruszają prawybory.", "The primaries begin that month."),
    ("W lipcu republikanie wybierają go na swojego kandydata.", "In July the Republicans choose him as their nominee."),
    ("Dwudziestego lipca daje kciuk w górę [[Mike'owi Pence'owi||Majkowi Pensowi]], kandydatowi na wiceprezydenta.", "On the twentieth of July he gives a thumbs-up to [[Mike Pence||Mike Pence]], his running mate."),
    ("Ma siedemdziesiąt lat.", "He is seventy."),
 ], shots=[("t09", [0, 1, 2, 3], "in"), ("t07", [4, 5, 6, 7], "in"), ("t10", [8, 9], "in"), ("t12", [10, 11, 12], "in")]),
 dict(id="c3", n=3, name=("70–73 lata", "Ages 70–73"), pairs=[
    ("Ósmego listopada [[2016||dwa tysiące szesnastego]] roku wygrywa wybory prezydenckie.", "On the eighth of November, [[2016||twenty sixteen]], he wins the presidential election."),
    ("Dwudziestego stycznia [[2017||dwa tysiące siedemnastego]] roku, po zaprzysiężeniu, stoi na schodach Kapitolu obok [[Baracka Obamy||Baraka Obamy]].", "On the twentieth of January, [[2017||twenty seventeen]], after the swearing-in, he stands on the Capitol steps next to Barack Obama."),
    ("Ma siedemdziesiąt lat.", "He is seventy."),
    ("Do tej pory nikt starszy nie objął tego urzędu.", "Until then no older person had taken that office."),
    ("Szóstego lipca [[2017||dwa tysiące siedemnastego]] roku przemawia w Warszawie, przy Pomniku Powstania Warszawskiego.", "On the sixth of July, [[2017||twenty seventeen]], he speaks in Warsaw, at the Warsaw Uprising Monument."),
    ("Ma siedemdziesiąt jeden lat.", "He is seventy-one."),
    ("Dziesiątego maja [[2018||dwa tysiące osiemnastego]] roku wita w bazie lotniczej [[Andrews||Andrus]] trzech Amerykanów, uwolnionych z północnokoreańskiego więzienia.", "On the tenth of May, [[2018||twenty eighteen]], he greets, at Andrews air base, three Americans released from a North Korean prison."),
    ("Wciąż ma siedemdziesiąt jeden lat.", "He is still seventy-one."),
    ("Szóstego czerwca [[2019||dwa tysiące dziewiętnastego]] roku wita w Normandii weteranów drugiej wojny światowej.", "On the sixth of June, [[2019||twenty nineteen]], he greets Second World War veterans in Normandy."),
    ("To siedemdziesiąta piąta rocznica lądowania.", "It is the seventy-fifth anniversary of the landings."),
    ("Ma siedemdziesiąt dwa lata.", "He is seventy-two."),
    ("Dwudziestego piątego lutego [[2020||dwa tysiące dwudziestego]] roku rozmawia w Nowym Delhi z premierem Indii, [[Narendrą Modim||Narendrą Modim]].", "On the twenty-fifth of February, [[2020||twenty twenty]], he talks in New Delhi with the prime minister of India, [[Narendra Modi||Nuh-ren-druh Moh-dee]]."),
    ("Ma siedemdziesiąt trzy lata.", "He is seventy-three."),
    ("W listopadzie tego roku przegrywa wybory z [[Joe Bidenem||Dżo Bajdenem]].", "In November that year he loses the election to Joe Biden."),
    ("W styczniu [[2021||dwa tysiące dwudziestego pierwszego]] roku kończy pierwszą kadencję.", "In January [[2021||twenty twenty-one]] his first term ends."),
 ], shots=[("t15", [0, 1, 2, 3], "in"), ("t17", [4, 5], "in"), ("t19", [6, 7], "in"), ("t22", [8, 9, 10], "in"), ("t28", [11, 12, 13, 14], "in")]),
 dict(id="c4", n=4, name=("75–80 lat", "Ages 75–80"), pairs=[
    ("Pierwszego maja [[2022||dwa tysiące dwudziestego drugiego]] roku przemawia na wiecu w [[Greenwood||Grinłud]] w stanie Nebraska.", "On the first of May, [[2022||twenty twenty-two]], he speaks at a rally in Greenwood, Nebraska."),
    ("Piętnastego listopada ogłasza trzecią kampanię prezydencką.", "On the fifteenth of November he announces a third presidential campaign."),
    ("Na zdjęciu ma siedemdziesiąt pięć lat.", "In the photo he is seventy-five."),
    ("Z lat [[2023||dwa tysiące dwudziestego trzeciego]] i [[2024||dwa tysiące dwudziestego czwartego]] nie mam dobrych wolnych zdjęć.", "From [[2023||twenty twenty-three]] and [[2024||twenty twenty-four]] I have no good free photos."),
    ("W listopadzie [[2024||dwa tysiące dwudziestego czwartego]] roku wygrywa wybory.", "In November [[2024||twenty twenty-four]] he wins the election."),
    ("Dwudziestego stycznia [[2025||dwa tysiące dwudziestego piątego]] roku obejmuje urząd po raz drugi.", "On the twentieth of January, [[2025||twenty twenty-five]], he takes office for the second time."),
    ("Ma siedemdziesiąt osiem lat i siedem miesięcy: nikt starszy nie został zaprzysiężony.", "He is seventy-eight years and seven months old: no one older has been sworn in."),
    ("Dwudziestego ósmego lutego wita w Białym Domu prezydenta Ukrainy, [[Wołodymyra Zełenskiego||Wołodymyra Zelenskiego]].", "On the twenty-eighth of February he greets the president of Ukraine, [[Volodymyr Zelenskyy||Vo-lo-dee-meer Zeh-len-skee]], at the White House."),
    ("Ma siedemdziesiąt osiem lat.", "He is seventy-eight."),
    ("Dziewiętnastego stycznia [[2026||dwa tysiące dwudziestego szóstego]] roku jest na finale uniwersyteckich rozgrywek futbolu amerykańskiego pod [[Miami||Mijami]].", "On the nineteenth of January, [[2026||twenty twenty-six]], he is at the college football national championship game near Miami."),
    ("Ma siedemdziesiąt dziewięć lat.", "He is seventy-nine."),
    ("Dziewiątego marca mówi na konferencji prasowej.", "On the ninth of March he speaks at a press conference."),
    ("Wciąż ma siedemdziesiąt dziewięć lat.", "He is still seventy-nine."),
    ("Czternastego czerwca kończy osiemdziesiąt lat.", "On the fourteenth of June he turns eighty."),
    ("Jest drugim prezydentem w historii, który skończył osiemdziesiątkę w trakcie urzędowania.", "He is the second president in history to turn eighty while in office."),
    ("Dwudziestego drugiego lipca przemawia w liceum w [[Marietcie||Mariejcie]], w stanie [[Georgia||Dżordżia]].", "On the twenty-second of July he speaks at a high school in [[Marietta||Mary-etta]], Georgia."),
    ("Osiemnastego listopada [[2026||dwa tysiące dwudziestego szóstego]] roku jest z państwową wizytą w Manili.", "On the eighteenth of November, [[2026||twenty twenty-six]], he is on a state visit in Manila."),
    ("Prezydent Filipin, [[Ferdinand Marcos||Ferdynand Markos]] junior, wita go w pałacu [[Malacañang||Malakanjang]].", "The president of the Philippines, [[Ferdinand Marcos||Fur-dih-nand Mar-kos]] Junior, welcomes him at [[Malacañang||Mah-lah-kah-nyahng]] Palace."),
    ("To pierwszy przystanek jego podróży na Filipiny i do Chin.", "It is the first stop of his trip to the Philippines and China."),
    ("Ma osiemdziesiąt lat.", "He is eighty."),
 ], shots=[("t29", [0, 1, 2, 3], "in"), ("t32", [4, 5, 6, 7, 8], "in"), ("u06", [9, 10], "in"), ("t39", [11, 12], "in"), ("u04", [13, 14, 15], "in"), ("u00", [16, 17, 18, 19], "in")]),
]
OUTRO = [
    ("Dziś ma osiemdziesiąt lat.", "Today he is eighty."),
    ("Brakuje tu zdjęć z dzieciństwa, z młodości i z lat dziewięćdziesiątych.", "There are no photos here from his childhood, his youth or the nineties."),
    ("Nie znalazłem ich na wolnych licencjach.", "I could not find them under free licences."),
    ("Które zdjęcie pokazuje według ciebie, jak czas go zmienił?", "Which photo shows, in your view, how time has changed him?"),
]
OUTRO_SHOTS = [("u04", [0, 1], "out"), ("t00", [2, 3], "in")]
LANGS = ("pl", "en")

SOURCES = ["Encyclopedia.com: Trump, Donald 1946– (encyclopedia.com/topic/Donald_Trump.aspx) — data i miejsce urodzenia",
           "Wikipedia: Riverside South, Manhattan; E&E News: Tortured project shows Trump knows what buttons to push (eenews.net); ProQuest/The New Yorker-era coverage — Television City 1985, plan bez zgody miasta, dzisiejszy Riverside South",
           "ABC News/Good Morning America 16.06.2015 i NPR 16.06.2015 (npr.org/sections/itsallpolitics/2015/06/16/414914628) — ogłoszenie kandydatury w holu Trump Tower",
           "Miller Center: Donald Trump, Life in brief (millercenter.org/president/trump/life-in-brief); Ballotpedia: Donald Trump — wybory 8.11.2016, zaprzysiężenia 20.01.2017 i 20.01.2025, rekord wieku",
           "UPI, CBC/AP, NBC News 15.11.2022 — ogłoszenie trzeciej kampanii w Mar-a-Lago",
           "Fox News, Hello! Magazine, The National 14–15.06.2026 — 80. urodziny, drugi prezydent po Bidenie, który skończył 80 lat w urzędzie",
           "AP (WSB-TV, The Star) 17.11.2026 — przylot do Manili, podróż na Filipiny i do Chin",
           "Wikimedia Commons: opisy i daty plików (strony wymienione w CREDITS)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Encyclopedia.com, Wikipedia, NPR, Miller Center, Ballotpedia, CBC, Fox News, AP"
TITLE = ("Donald Trump: od 38 do 80 lat", "Donald Trump: from 38 to 80")
H1 = TITLE
HEAD = ("Donald Trump w wieku od 38 do 80 lat: cztery etapy na dziewiętnastu fotografiach z Wikimedia Commons (domena publiczna, CC BY). Każde zdjęcie ma dokładną datę i wiek. Wolnych zdjęć z dzieciństwa, młodości, lat 1986–2007 i 2010–2014 nie znalazłem, więc w filmie ich nie ma, o czym lektor mówi wprost. Film opisuje fakty i daty, bez ocen.",
        "Donald Trump from age 38 to 80: four stages told with nineteen photographs from Wikimedia Commons (public domain, CC BY). Each photo shows its exact date and his age. I found no free photos from his childhood, youth, 1986–2007 or 2010–2014, so the film has none, and the narrator says so openly. The film sticks to facts and dates, without judgements.")
CHECKED = "31.12.2026"
OUTNAME = "donald_trump"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
