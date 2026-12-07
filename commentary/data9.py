"""Film #11 — „Elżbieta II: pięć twarzy jednego życia” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (CC0 / domena publiczna / CC BY).
Fakty: Britannica (britannica.com/biography/Elizabeth-II), New World Encyclopedia (newworldencyclopedia.org/entry/Elizabeth_II_of_the_United_Kingdom), otwarte 7.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8."""
import re

PERSON = "Elizabeth II"
BORN = (1926, 4, 21)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> ((pl), (en)); wiek liczony od 21.4.1926
CHIP = {
    "q00": ("maj 1926 · ok. 1 miesiąc", "May 1926 · about 1 month old"),
    "q02": ("1926–27 · niemowlę", "1926–27 · infant"),
    "q03": ("ok. 1929 · ok. 3 lata", "c. 1929 · about 3"),
    "q05": ("4 maja 1933 · 7 lat", "4 May 1933 · age 7"),
    "q06": ("1937 · ok. 10–11 lat", "1937 · about 10–11"),
    "q08": ("19 maja 1944 · 18 lat", "19 May 1944 · age 18"),
    "q09": ("kwiecień 1945 · 18–19 lat", "April 1945 · age 18–19"),
    "q11": ("20 listopada 1947 · 21 lat", "20 Nov 1947 · age 21"),
    "q13": ("19 listopada 1948 · 22 lata", "19 Nov 1948 · age 22"),
    "q14": ("31 października 1951 · 25 lat", "31 Oct 1951 · age 25"),
    "q15": ("28 grudnia 1953 · 27 lat", "28 Dec 1953 · age 27"),
    "q17": ("7 stycznia 1954 · 27 lat", "7 Jan 1954 · age 27"),
    "q18": ("1963 · 36–37 lat", "1963 · age 36–37"),
    "q19": ("7 lipca 1976 · 50 lat", "7 Jul 1976 · age 50"),
    "q37": ("8 czerwca 1982 · 56 lat", "8 Jun 1982 · age 56"),
    "q34": ("3 marca 1983 · 56 lat", "3 Mar 1983 · age 56"),
    "q32": ("14 maja 1991 · 65 lat", "14 May 1991 · age 65"),
    "q24": ("8 maja 2007 · 81 lat", "8 May 2007 · age 81"),
    "q26": ("12 listopada 2015 · 89 lat", "12 Nov 2015 · age 89"),
    "q28": ("13 czerwca 2021 · 95 lat", "13 Jun 2021 · age 95"),
    "q29": ("2 października 2021 · 95 lat", "2 Oct 2021 · age 95"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("To niemowlę zostało królową.", "This baby became a queen."),
    ("Ta kobieta w mundurze to ta sama osoba.", "This woman in uniform is the same person."),
    ("Ta starsza pani w zielonym kapeluszu też.", "So is this elderly woman in the green hat."),
    ("Dzieli je ponad osiemdziesiąt lat.", "More than eighty years separate them."),
    ("Oto pięć twarzy [[Elżbiety||Elżbiety]] Drugiej.", "Here are the five faces of Elizabeth [[II||the Second]]."),
]
HOOK_SHOTS = [("q02", [0], "in"), ("q09", [1], "in"), ("q24", [2], "in"), ("q02#2", [3], "tin"), ("q28", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("Dziecko", "The child"), pairs=[
    ("Urodziła się [[21 kwietnia 1926||dwudziestego pierwszego kwietnia tysiąc dziewięćset dwudziestego szóstego roku]] w Londynie.", "She was born on [[21 April 1926||the twenty-first of April, nineteen twenty-six]] in London."),
    ("Jej ojciec nie był wtedy jeszcze królem.", "Her father was not yet king."),
    ("Tak wyglądała w maju [[1926||tysiąc dziewięćset dwudziestego szóstego]] roku, w łóżeczku, z matką.", "This is how she looked in May [[1926||nineteen twenty-six]], in her cot, with her mother."),
    ("A tak jako maluch.", "And here she is as a toddler."),
    ("W grudniu [[1936||tysiąc dziewięćset trzydziestego szóstego]] roku jej wuj [[Edward Ósmy||Edward Ósmy]] abdykował.", "In December [[1936||nineteen thirty-six]] her uncle Edward VIII abdicated."),
    ("Jej ojciec został królem.", "Her father became king."),
    ("Ona została następczynią tronu.", "She became heir presumptive."),
    ("Miała wtedy [[10 lat||dziesięć lat]].", "She was [[10||ten]] then."),
 ], shots=[("q02", [0], "in"), ("q02#2", [1], "tin"), ("q00", [2], "in"), ("q03", [3], "out"), ("q05", [4], "in"), ("q05#2", [5], "tin"), ("q06", [6, 7], "out")]),
 dict(id="c2", n=2, name=("Młodość", "Youth"), pairs=[
    ("W maju [[1944||tysiąc dziewięćset czterdziestego czwartego]] roku oglądała pokaz skoków spadochronowych.", "In May [[1944||nineteen forty-four]] she watched paratroopers jump during a visit to airborne forces."),
    ("Miała [[18 lat||osiemnaście lat]].", "She was [[18||eighteen]]."),
    ("W lutym [[1945||tysiąc dziewięćset czterdziestego piątego]] roku została honorowym oficerem armii.", "In February [[1945||nineteen forty-five]] she became an honorary army officer."),
    ("Szkoliła się na kierowcę i mechanika.", "She trained as a driver and mechanic."),
    ("[[20 listopada 1947||Dwudziestego listopada tysiąc dziewięćset czterdziestego siódmego roku]] poślubiła księcia Filipa.", "On [[20 November 1947||the twentieth of November, nineteen forty-seven]] she married Prince Philip."),
    ("Miała [[21 lat||dwadzieścia jeden lat]].", "She was [[21||twenty-one]]."),
    ("[[14 listopada 1948||Czternastego listopada tysiąc dziewięćset czterdziestego ósmego roku]] urodził się jej syn Karol.", "On [[14 November 1948||the fourteenth of November, nineteen forty-eight]] her son Charles was born."),
    ("To zdjęcie powstało pięć dni później.", "This photo was taken five days later."),
 ], shots=[("q08", [0, 1], "in"), ("q09", [2], "in"), ("q09#2", [3], "tin"), ("q11", [4, 5], "out"), ("q13", [6, 7], "in")]),
 dict(id="c3", n=3, name=("Młoda królowa", "The young queen"), pairs=[
    ("W październiku [[1951||tysiąc dziewięćset pięćdziesiątego pierwszego]] roku jechała limuzyną z prezydentem Trumanem.", "In October [[1951||nineteen fifty-one]] she rode in a limousine with President Truman."),
    ("W lutym [[1952||tysiąc dziewięćset pięćdziesiątego drugiego]] roku była w Kenii.", "In February [[1952||nineteen fifty-two]] she was in Kenya."),
    ("Tam dowiedziała się, że jej ojciec nie żyje.", "There she learned that her father had died."),
    ("[[6 lutego 1952||Szóstego lutego tysiąc dziewięćset pięćdziesiątego drugiego roku]] została królową.", "On [[6 February 1952||the sixth of February, nineteen fifty-two]] she became queen."),
    ("Miała [[25 lat||dwadzieścia pięć lat]].", "She was [[25||twenty-five]]."),
    ("[[2 czerwca 1953||Drugiego czerwca tysiąc dziewięćset pięćdziesiątego trzeciego roku]] odbyła się jej koronacja.", "Her coronation took place on [[2 June 1953||the second of June, nineteen fifty-three]]."),
    ("To była pierwsza koronacja pokazana w telewizji.", "It was the first televised coronation."),
    ("Pod koniec [[1953||tysiąc dziewięćset pięćdziesiątego trzeciego]] roku ruszyła w podróż dookoła świata.", "At the end of [[1953||nineteen fifty-three]] she set off on a tour around the world."),
    ("Jako pierwszy panujący brytyjski monarcha odwiedziła Australię i Nową Zelandię.", "She was the first reigning British monarch to visit Australia and New Zealand."),
    ("W [[1963||tysiąc dziewięćset sześćdziesiątym trzecim]] roku znów była w Nowej Zelandii.", "In [[1963||nineteen sixty-three]] she was in New Zealand again."),
 ], shots=[("q14", [0, 1], "in"), ("q13#2", [2, 3], "tin"), ("q14#2", [4], "tin"), ("q15", [5, 6], "in"), ("q17", [7, 8], "out"), ("q18", [9], "in")]),
 dict(id="c4", n=4, name=("Dojrzałość", "Maturity"), pairs=[
    ("W lipcu [[1976||tysiąc dziewięćset siedemdziesiątego szóstego]] roku prezydent Ford śmiał się z jej przemówienia.", "In July [[1976||nineteen seventy-six]] President Ford laughed at her speech."),
    ("Miała [[50 lat||pięćdziesiąt lat]].", "She was [[50||fifty]]."),
    ("W [[1977||tysiąc dziewięćset siedemdziesiątym siódmym]] roku obchodziła srebrny jubileusz.", "In [[1977||nineteen seventy-seven]] she celebrated her Silver Jubilee."),
    ("W czerwcu [[1982||tysiąc dziewięćset osiemdziesiątego drugiego]] roku jeździła konno z prezydentem Reaganem w [[Windsorze||Windzorze]].", "In June [[1982||nineteen eighty-two]] she rode horses with President Reagan at Windsor."),
    ("W marcu [[1983||tysiąc dziewięćset osiemdziesiątego trzeciego]] roku Reagan słuchał jej przemówienia na przyjęciu na jej cześć.", "In March [[1983||nineteen eighty-three]] Reagan listened to her speech at a dinner in her honor."),
    ("W maju [[1991||tysiąc dziewięćset dziewięćdziesiątego pierwszego]] roku jako pierwszy brytyjski monarcha przemawiała przed Kongresem Stanów Zjednoczonych.", "In May [[1991||nineteen ninety-one]] she became the first British monarch to address the United States Congress."),
    ("Miała [[65 lat||sześćdziesiąt pięć lat]].", "She was [[65||sixty-five]]."),
 ], shots=[("q19", [0, 1], "in"), ("q19#2", [2], "tin"), ("q37", [3], "out"), ("q34", [4], "in"), ("q32", [5, 6], "out")]),
 dict(id="c5", n=5, name=("Starość", "Old age"), pairs=[
    ("W maju [[2007||dwa tysiące siódmego]] roku odwiedziła ośrodek [[NASA||NASA]] w [[Greenbelt||Grinbelt]].", "In May [[2007||two thousand seven]] she visited a NASA center in Greenbelt, Maryland."),
    ("Miała [[81 lat||osiemdziesiąt jeden lat]].", "She was [[81||eighty-one]]."),
    ("W [[2015||dwa tysiące piętnastym]] roku pobiła rekord długości panowania królowej Wiktorii.", "In [[2015||twenty fifteen]] she broke Queen Victoria's record for the longest reign."),
    ("Miała [[89 lat||osiemdziesiąt dziewięć lat]].", "She was [[89||eighty-nine]]."),
    ("W kwietniu [[2021||dwa tysiące dwudziestego pierwszego]] roku zmarł jej mąż, książę Filip.", "In April [[2021||twenty twenty-one]] her husband, Prince Philip, died."),
    ("W czerwcu tego roku przyjęła prezydenta Bidena w zamku [[Windsor||Windzor]].", "In June that year she received President Biden at Windsor Castle."),
    ("W październiku otworzyła nową kadencję szkockiego parlamentu.", "In October she attended the opening of a new session of the Scottish Parliament."),
    ("Miała [[95 lat||dziewięćdziesiąt pięć lat]].", "She was [[95||ninety-five]]."),
    ("[[8 września 2022||Ósmego września dwa tysiące dwudziestego drugiego roku]] zmarła w zamku Balmoral.", "On [[8 September 2022||the eighth of September, twenty twenty-two]] she died at Balmoral Castle."),
    ("Miała [[96 lat||dziewięćdziesiąt sześć lat]].", "She was [[96||ninety-six]]."),
    ("Panowała [[70 lat i 214 dni||siedemdziesiąt lat i dwieście czternaście dni]].", "She reigned for [[70 years and 214 days||seventy years and two hundred fourteen days]]."),
 ], shots=[("q24", [0], "in"), ("q24#2", [1], "tin"), ("q26", [2, 3], "in"), ("q28", [4, 5], "out"), ("q29", [6, 7], "in"), ("q29#2", [8, 9, 10], "tin")]),
]
OUTRO = [
    ("Od niemowlęcia w łóżeczku do królowej, która panowała siedemdziesiąt lat.", "From a baby in a cot to a queen who reigned for seventy years."),
    ("Która z tych twarzy jest dla ciebie prawdziwą Elżbietą?", "Which of these faces is the real Elizabeth to you?"),
]
OUTRO_SHOTS = [("q02", [0], "tout"), ("q26#2", [1], "tin")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Elizabeth II (britannica.com/biography/Elizabeth-II)", "New World Encyclopedia: Elizabeth II of the United Kingdom (newworldencyclopedia.org/entry/Elizabeth_II_of_the_United_Kingdom)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
