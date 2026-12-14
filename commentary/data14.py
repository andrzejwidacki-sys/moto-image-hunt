"""Film #16 — „Muhammad Ali: od 18 do 70 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (wolne licencje).
Fakty: HISTORY.com (history.com/articles/muhammad-ali), PBS NewsHour (nekrolog), otwarte 13.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8–data13."""
import re

PERSON = "Muhammad Ali"
BORN = (1942, 1, 17)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> (pl, en); wiek liczony od 17.01.1942 (daty z metadanych plików na Commons)
CHIP = {
    "s00": ("wrzesień 1960 · 18 lat", "Sept 1960 · age 18"),
    "s01": ("luty 1962 · 20 lat", "Feb 1962 · age 20"),
    "s02": ("listopad 1962 · 20 lat", "Nov 1962 · age 20"),
    "s03": ("2 marca 1964 · 22 lata", "2 Mar 1964 · age 22"),
    "s04": ("25 maja 1965 · 23 lata", "25 May 1965 · age 23"),
    "s05": ("1967 · 24–25 lat", "1967 · age 24–25"),
    "s06": ("19 czerwca 1967 · 25 lat", "19 June 1967 · age 25"),
    "s07": ("8 marca 1971 · 29 lat", "8 Mar 1971 · age 29"),
    "s08": ("30 października 1974 · 32 lata", "30 Oct 1974 · age 32"),
    "s09": ("ok. 1975 · 32–33 lata", "c. 1975 · age 32–33"),
    "s10": ("8 marca 1976 · 34 lata", "8 Mar 1976 · age 34"),
    "s11": ("29 sierpnia 1979 · 37 lat", "29 Aug 1979 · age 37"),
    "s12": ("24 stycznia 1983 · 41 lat", "24 Jan 1983 · age 41"),
    "s13": ("31 marca 1985 · 43 lata", "31 Mar 1985 · age 43"),
    "s14": ("28 października 2000 · 58 lat", "28 Oct 2000 · age 58"),
    "s15": ("9 listopada 2005 · 63 lata", "9 Nov 2005 · age 63"),
    "s16": ("13 września 2012 · 70 lat", "13 Sept 2012 · age 70"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten mężczyzna ma trzydzieści dwa lata i bije w Kinszasie [[George'a Foremana||Dżordża Formana]].", "This man is thirty-two and is hitting George Foreman in Kinshasa."),
    ("Ten roześmiany chłopak ma osiemnaście lat i olimpijskie złoto z Rzymu.", "This laughing boy is eighteen and has an Olympic gold medal from Rome."),
    ("Ten starszy pan z medalem na szyi ma siedemdziesiąt lat.", "This older gentleman with a medal around his neck is seventy."),
    ("To trzy twarze jednego człowieka.", "Those are three faces of one man."),
    ("Oto jego życie na siedemnastu wolnych zdjęciach.", "Here is his life in seventeen free photos."),
]
HOOK_SHOTS = [("s08", [0], "in"), ("s00", [1], "tin"), ("s16", [2], "tin"), ("s09", [3], "in"), ("s04", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("18–20 lat", "Ages 18–20"), pairs=[
    ("Urodził się jako [[Cassius Clay||Kaszus Klej]] [[17 stycznia 1942||siedemnastego stycznia tysiąc dziewięćset czterdziestego drugiego roku]] w [[Louisville||Luiswil]], w stanie [[Kentucky||Kentaki]].", "He was born Cassius Clay on [[17 January 1942||the seventeenth of January, nineteen forty-two]] in Louisville, Kentucky."),
    ("Boks zaczął w wieku dwunastu lat, po kradzieży roweru.", "He took up boxing at twelve, after someone stole his bicycle."),
    ("W [[1960||tysiąc dziewięćset sześćdziesiątym]] roku wygrał w Rzymie olimpijskie złoto w kategorii półciężkiej.", "In [[1960||nineteen sixty]] he won Olympic gold in Rome, in the light heavyweight division."),
    ("Z lat przed [[1960||tysiąc dziewięćset sześćdziesiątym]] nie znaleziono wolnych zdjęć.", "No free photos from the years before [[1960||nineteen sixty]] were found."),
    ("Na treningu w sali [[City Parks Gym||Sity Parks Dżim]] w Nowym Jorku, w lutym [[1962||tysiąc dziewięćset sześćdziesiątego drugiego]] roku, ma dwadzieścia lat.", "At a training session in New York's City Parks Gym, in February [[1962||nineteen sixty-two]], he is twenty."),
    ("Jesienią tego roku zwołał konferencję prasową po pokonaniu [[Archiego Moore'a||Arczi Mura]].", "That autumn he held a press conference after beating Archie Moore."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "out"), ("s01", [4], "in"), ("s02", [5], "in")]),
 dict(id="c2", n=2, name=("22–25 lat", "Ages 22–25"), pairs=[
    ("Dwudziestego piątego lutego [[1964||tysiąc dziewięćset sześćdziesiątego czwartego]] roku w [[Miami Beach||Majami Bicz]] pokonał [[Sonny'ego Listona||Soniego Listona]].", "On the twenty-fifth of February [[1964||nineteen sixty-four]] in Miami Beach he beat Sonny Liston."),
    ("Liston nie wyszedł do siódmej rundy, a Clay był wyraźnym outsiderem.", "Liston did not come out for the seventh round, and Clay was a clear underdog."),
    ("Na zdjęciu z [[2 marca 1964||drugiego marca tysiąc dziewięćset sześćdziesiątego czwartego roku]] stoi obok [[Malcolma X||Malkolma Eks]].", "In this photo from [[2 March 1964||the second of March, nineteen sixty-four]] he stands beside Malcolm X."),
    ("W marcu tego roku przyjął imię [[Muhammad Ali||Muhamed Ali]].", "In March of that year he took the name Muhammad Ali."),
    ("W rewanżu, [[25 maja 1965||dwudziestego piątego maja tysiąc dziewięćset sześćdziesiątego piątego roku]], znokautował Listona w pierwszej rundzie.", "In the rematch, on [[25 May 1965||the twenty-fifth of May, nineteen sixty-five]], he knocked Liston out in the first round."),
    ("Ten cios nazwano „fantomowym”.", "That punch was called the phantom punch."),
    ("W kwietniu [[1967||tysiąc dziewięćset sześćdziesiątego siódmego]] roku odmówił wcielenia do wojska.", "In April [[1967||nineteen sixty-seven]] he refused to be drafted into the army."),
    ("Odebrano mu tytuł i licencję bokserską.", "He was stripped of his title and his boxing licence."),
    ("Został skazany na pięć lat więzienia, ale na czas odwołania pozostał na wolności.", "He was sentenced to five years in prison, but stayed free while he appealed."),
    ("Przez około trzy i pół roku nie mógł boksować.", "For about three and a half years he could not box."),
    ("To zdjęcie pokazuje go wychodzącego z gmachu sądu [[19 czerwca 1967||dziewiętnastego czerwca tysiąc dziewięćset sześćdziesiątego siódmego roku]].", "This photo shows him leaving court on [[19 June 1967||the nineteenth of June, nineteen sixty-seven]]."),
 ], shots=[("s03", [0, 1], "in"), ("s03#2", [2, 3], "in"), ("s04", [4, 5], "in"), ("s05", [6, 7], "in"), ("s06", [8, 9], "in"), ("s06#2", [10], "out")]),
 dict(id="c3", n=3, name=("29–34 lata", "Ages 29–34"), pairs=[
    ("W marcu [[1971||tysiąc dziewięćset siedemdziesiątego pierwszego]] roku, w „Walce stulecia”, uległ [[Joe Frazierowi||Dżo Frejzerowi]].", "In March [[1971||nineteen seventy-one]], in the Fight of the Century, he lost to Joe Frazier."),
    ("To była jego pierwsza zawodowa porażka.", "It was his first professional defeat."),
    ("W tym samym roku Sąd Najwyższy jednogłośnie uchylił jego wyrok.", "In the same year the Supreme Court unanimously overturned his conviction."),
    ("Trzydziestego października [[1974||tysiąc dziewięćset siedemdziesiątego czwartego]] roku w Kinszasie znokautował [[George'a Foremana||Dżordża Formana]] w ósmej rundzie.", "On the thirtieth of October [[1974||nineteen seventy-four]] in Kinshasa he knocked out George Foreman in the eighth round."),
    ("Walkę nazwano „[[Rumble in the Jungle||Rambel in de Dżangel]]”.", "The fight was called the Rumble in the Jungle."),
    ("W [[1975||tysiąc dziewięćset siedemdziesiątym piątym]] roku na Filipinach [[Frazier||Frejzer]] nie wyszedł do ostatniej rundy trzeciej walki z Alim.", "In [[1975||nineteen seventy-five]] in Manila, Frazier did not come out for the last round of their third fight."),
    ("To portret z około [[1975||tysiąc dziewięćset siedemdziesiątego piątego]] roku.", "This portrait is from around [[1975||nineteen seventy-five]]."),
    ("W marcu [[1976||tysiąc dziewięćset siedemdziesiątego szóstego]] roku odwiedził holenderską miejscowość Volendam.", "In March [[1976||nineteen seventy-six]] he visited the Dutch town of Volendam."),
    ("W lutym [[1978||tysiąc dziewięćset siedemdziesiątego ósmego]] roku stracił tytuł na rzecz [[Spinksa||Spinksa]], ale po siedmiu miesiącach go odzyskał.", "In February [[1978||nineteen seventy-eight]] he lost the title to Leon Spinks, but won it back seven months later."),
 ], shots=[("s07", [0], "in"), ("s07#2", [1, 2], "out"), ("s08", [3, 4], "in"), ("s09", [5, 6], "in"), ("s10", [7], "in"), ("s10#2", [8], "out")]),
 dict(id="c4", n=4, name=("37–43 lata", "Ages 37–43"), pairs=[
    ("W [[1979||tysiąc dziewięćset siedemdziesiątym dziewiątym]] roku ogłosił koniec kariery.", "In [[1979||nineteen seventy-nine]] he announced his retirement."),
    ("Dwudziestego dziewiątego sierpnia burmistrz Los Angeles [[Tom Bradley||Tom Bredli]] ogłosił szóstego września Dniem Muhammada Alego.", "On the twenty-ninth of August the mayor of [[Los Angeles||Loss Angeles]], Tom Bradley, proclaimed the sixth of September Muhammad Ali Day."),
    ("Wrócił jeszcze na ring, ale ostatnia walka, w grudniu [[1981||tysiąc dziewięćset osiemdziesiątego pierwszego]] roku, zakończyła się jego porażką.", "He did return to the ring, but he lost his last fight, in December [[1981||nineteen eighty-one]]."),
    ("Zakończył karierę z bilansem pięćdziesięciu sześciu zwycięstw i pięciu porażek.", "He finished his career with fifty-six wins and five losses."),
    ("W styczniu [[1983||tysiąc dziewięćset osiemdziesiątego trzeciego]] roku w Gabinecie Owalnym [[Ronald Reagan||Ronald Rejgan]] udaje, że go uderza.", "In January [[1983||nineteen eighty-three]] in the Oval Office, Ronald Reagan pretends to punch him."),
    ("Obaj się przy tym uśmiechają.", "Both of them are smiling."),
    ("W [[1984||tysiąc dziewięćset osiemdziesiątym czwartym]] roku zdiagnozowano u niego zespół Parkinsona.", "In [[1984||nineteen eighty-four]] he was diagnosed with Parkinson's syndrome."),
    ("Rok później pojawił się na gali wrestlingu [[WrestleMania||Resl Mania]].", "A year later he appeared at the wrestling show WrestleMania."),
 ], shots=[("s11", [0, 1], "in"), ("s11#2", [2, 3], "out"), ("s12", [4, 5], "in"), ("s13", [6, 7], "in")]),
 dict(id="c5", n=5, name=("58–70 lat", "Ages 58–70"), pairs=[
    ("Z lat osiemdziesiątych i dziewięćdziesiątych nie znaleziono wolnych zdjęć dobrej jakości.", "No good-quality free photos were found from the eighties and nineties."),
    ("W [[1996||tysiąc dziewięćset dziewięćdziesiątym szóstym]] roku zapalił znicz olimpijski w Atlancie.", "In [[1996||nineteen ninety-six]] he lit the Olympic flame in Atlanta."),
    ("Dwudziestego ósmego października [[2000||dwutysięcznego]] roku stoi obok prezydenta [[Billa Clintona||Bila Klintona]] na kolacji w Waszyngtonie.", "On the twenty-eighth of October [[2000||two thousand]] he stands beside President Bill Clinton at a dinner in Washington."),
    ("Dziewiątego listopada [[2005||dwa tysiące piątego]] roku prezydent [[George W. Bush||Dżordż Dablju Busz]] przyznał mu Prezydencki Medal Wolności.", "On the ninth of November [[2005||two thousand five]] President [[George W. Bush||George W Bush]] presents him with the Presidential Medal of Freedom."),
    ("Prezydent mocno go obejmuje.", "The president embraces him warmly."),
    ("Trzynastego września [[2012||dwa tysiące dwunastego]] roku w [[Filadelfii||Filadelfji]] odebrał [[Liberty Medal||Liberti Medal]].", "On the thirteenth of September [[2012||two thousand twelve]] in Philadelphia he received the Liberty Medal."),
    ("[[Muhammad Ali||Muhamed Ali]] zmarł w Arizonie, trzeciego czerwca [[2016||dwa tysiące szesnastego]] roku, mając siedemdziesiąt cztery lata.", "He died on the third of June [[2016||two thousand sixteen]] in Arizona, at the age of seventy-four."),
 ], shots=[("s14", [0, 1], "in"), ("s14#2", [2], "out"), ("s15", [3, 4], "in"), ("s16", [5, 6], "in")]),
]
OUTRO = [
    ("Siedemnaście wolnych zdjęć wystarczyło na pięć momentów z jego siedemdziesięciu czterech lat.", "Seventeen free photos were enough for five moments of his seventy-four years."),
    ("Który z nich zrobił na tobie największe wrażenie?", "Which of them impressed you most?"),
]
OUTRO_SHOTS = [("s00", [0], "out"), ("s09", [1], "in")]
LANGS = ("pl", "en")

SOURCES = ["HISTORY.com: Muhammad Ali (history.com/articles/muhammad-ali)",
           "PBS NewsHour: Muhammad Ali obituary (pbs.org/newshour/nation/edited-boxing-legend-muhammad-ali-dies-at-74)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "HISTORY.com, PBS NewsHour"
TITLE = ("Muhammad Ali: od 18 do 70 lat", "Muhammad Ali from 18 to 70")
H1 = ("Muhammad Ali: od 18 do 70 lat", "Muhammad Ali from 18 to 70")
HEAD = ("Muhammad Ali w wieku 18–20, 22–25, 29–34, 37–43 i 58–70 lat: pięć etapów na siedemnastu zdjęciach z Wikimedia Commons (domena publiczna i CC BY). Każde zdjęcie ma datę i wiek. Nie znaleziono wolnych zdjęć z dzieciństwa ani z lat 1986–1999, o czym film mówi wprost.",
        "Muhammad Ali at 18–20, 22–25, 29–34, 37–43 and 58–70: five stages told with seventeen photos from Wikimedia Commons (public domain and CC BY). Each photo shows its date and his age. No free photos were found from his childhood or from 1986–1999, and the film says so.")
CHECKED = "13.12.2026"
OUTNAME = "muhammad_ali"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
