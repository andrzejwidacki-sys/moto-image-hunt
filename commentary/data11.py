"""Film #13 — „Taylor Swift: od 17 do 34 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (CC BY 2.0 / 3.0).
Fakty: Britannica (britannica.com/biography/Taylor-Swift), CBS News (VMA 2023, Grammy 2024), MusicRow (The Giver), otwarte 9.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8–data10."""
import re

PERSON = "Taylor Swift"
BORN = (1989, 12, 13)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> (pl, en); wiek liczony od 13.12.1989 (daty z metadanych plików na Commons)
CHIP = {
    "s00": ("16 maja 2007 · 17 lat", "16 May 2007 · age 17"),
    "s01": ("16 maja 2007 · 17 lat", "16 May 2007 · age 17"),
    "s02": ("16 maja 2007 · 17 lat", "16 May 2007 · age 17"),
    "s03": ("18 kwietnia 2010 · 20 lat", "18 Apr 2010 · age 20"),
    "s04": ("18 kwietnia 2010 · 20 lat", "18 Apr 2010 · age 20"),
    "s05": ("3 maja 2010 · 20 lat", "3 May 2010 · age 20"),
    "s06": ("24 października 2012 · 22 lata", "24 Oct 2012 · age 22"),
    "s07": ("22 października 2012 · 22 lata", "22 Oct 2012 · age 22"),
    "s08": ("3 listopada 2013 · 23 lata", "3 Nov 2013 · age 23"),
    "s09": ("3 listopada 2013 · 23 lata", "3 Nov 2013 · age 23"),
    "s10": ("11 sierpnia 2014 · 24 lata", "11 Aug 2014 · age 24"),
    "s11": ("22 października 2016 · 26 lat", "22 Oct 2016 · age 26"),
    "s12": ("wrzesień 2023 · 33 lata", "Sept 2023 · age 33"),
    "s13": ("wrzesień 2023 · 33 lata", "Sept 2023 · age 33"),
    "s14": ("wrzesień 2023 · 33 lata", "Sept 2023 · age 33"),
    "s15": ("styczeń 2024 · 34 lata", "Jan 2024 · age 34"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ta dziewczyna z gitarą ma siedemnaście lat.", "This girl with a guitar is seventeen."),
    ("Ta dwudziestolatka ma już Grammy za album roku.", "This twenty-year-old already has a Grammy for album of the year."),
    ("Ta kobieta ma trzydzieści cztery lata i jako pierwsza w historii wygrała tę kategorię po raz czwarty.", "This thirty-four-year-old became the first ever to win that category four times."),
    ("To wciąż ta sama [[Taylor Swift||Tejlor Swift]].", "It is still the same Taylor Swift."),
    ("Oto jej droga od siedemnastu do trzydziestu czterech lat.", "Here is her path from seventeen to thirty-four."),
]
HOOK_SHOTS = [("s00", [0], "in"), ("s05", [1], "in"), ("s15", [2], "in"), ("s00#2", [3], "tin"), ("s12", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("17 lat", "Age 17"), pairs=[
    ("Tak wyglądała w maju [[2007||dwa tysiące siódmego]] roku.", "This is how she looked in May [[2007||two thousand seven]]."),
    ("Miała siedemnaście lat i śpiewała w siedzibie [[Yahoo||Jahu]] w Kalifornii.", "She was seventeen and sang at the Yahoo headquarters in California."),
    ("Urodziła się [[13 grudnia 1989||trzynastego grudnia tysiąc dziewięćset osiemdziesiątego dziewiątego roku]] w [[West Reading||Łest Rydyng]] w Pensylwanii.", "She was born on [[13 December 1989||the thirteenth of December, nineteen eighty-nine]] in West Reading, Pennsylvania."),
    ("Gdy miała trzynaście lat, rodzice sprzedali farmę i przenieśli się do stanu Tennessee.", "When she was thirteen, her parents sold their farm and moved to Tennessee."),
    ("W [[2004||dwa tysiące czwartym]] roku, mając czternaście lat, podpisała umowę z wydawcą [[Sony/ATV||Soni Ej Ti Wi]] jako autorka piosenek.", "In [[2004||two thousand four]], at fourteen, she signed with the publisher [[Sony/ATV||Sony A T V]] as a songwriter."),
    ("Debiutancki album wydała w [[2006||dwa tysiące szóstym]] roku, mając szesnaście lat.", "She released her debut album in [[2006||two thousand six]], at sixteen."),
    ("Na tym zdjęciu trzyma oprawioną pamiątkę z własnym nazwiskiem.", "In this photo she holds a framed keepsake with her own name on it."),
    ("Towarzyszą jej ówczesny prezes [[Yahoo||Jahu]] i jeden z założycieli firmy.", "She is joined by Yahoo's then-CEO and one of the company's founders."),
    ("Wszystkie te zdjęcia zrobiono [[16 maja||szesnastego maja]], jednego dnia.", "All of these photos were taken on [[16 May||the sixteenth of May]], on one day."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "tin"), ("s01", [4], "in"), ("s01#2", [5, 6], "tin"), ("s02", [7, 8], "in")]),
 dict(id="c2", n=2, name=("20 lat", "Age 20"), pairs=[
    ("Trzy lata później miała dwadzieścia lat.", "Three years later she was twenty."),
    ("Jej kolejny album, [[Fearless||Firles]], ukazał się w [[2008||dwa tysiące ósmym]] roku.", "Her next album, Fearless, came out in [[2008||two thousand eight]]."),
    ("Zadebiutował na pierwszym miejscu listy [[Billboard 200||Bilbord dwieście]].", "It opened at number one on the [[Billboard 200||Billboard two hundred]] chart."),
    ("W [[2010||dwa tysiące dziesiątym]] roku dostał nagrodę Grammy dla albumu roku.", "In [[2010||twenty ten]] it won the Grammy for album of the year."),
    ("Autorka miała wtedy dwadzieścia lat.", "Its author was twenty at the time."),
    ("Te zdjęcia pochodzą z kwietnia, z gali nagród muzyki [[country||kantri]].", "These photos are from April, from a country music awards gala."),
    ("Udziela tu wywiadu na czerwonym dywanie.", "Here she gives an interview on the red carpet."),
    ("Dwa tygodnie później była na gali magazynu „[[Time||Tajm]]”.", "Two weeks later she was at a gala of Time magazine."),
    ("Autorem tego portretu jest David [[Shankbone||Szenkbołn]].", "The author of this portrait is David Shankbone."),
 ], shots=[("s03", [0, 1, 2], "in"), ("s03#2", [3, 4], "tin"), ("s04", [5, 6], "in"), ("s05#2", [7, 8], "tin")]),
 dict(id="c3", n=3, name=("22–23 lata", "Ages 22–23"), pairs=[
    ("W październiku [[2012||dwa tysiące dwunastego]] roku miała dwadzieścia dwa lata.", "In October [[2012||twenty twelve]] she was twenty-two."),
    ("Wtedy wyszedł jej album [[Red||Red]].", "That was when she released the album Red."),
    ("W pierwszym tygodniu sprzedano go w Stanach w milionie dwustu tysiącach egzemplarzy.", "In its first week in the United States it sold one point two million copies."),
    ("Promowała go w programie „[[Good Morning America||Gud Mornin Ameryka]]”.", "She promoted it on Good Morning America."),
    ("Podpisuje tu autografy fanom.", "Here she signs autographs for fans."),
    ("Dwa dni później stanęła przed studiem programu Davida [[Lettermana||Letermana]].", "Two days later she stood outside David Letterman's studio."),
    ("Obok niej stoi policjant, a za nią czeka czarny samochód.", "A police officer stands beside her, and a black car waits behind her."),
    ("Rok później, w listopadzie, miała dwadzieścia trzy lata.", "A year later, in November, she was twenty-three."),
    ("Na tym zdjęciu stoi na scenie z prezenterką [[Fearne Cotton||Fjern Kotn]].", "In this photo she stands on stage with the presenter [[Fearne Cotton||Fern Cotton]]."),
    ("Obok nich stoją srebrne roboty.", "Silver robots stand beside them."),
 ], shots=[("s07", [0, 1, 2], "in"), ("s07#2", [3, 4], "tin"), ("s06", [5, 6], "in"), ("s09", [7, 8, 9], "in")]),
 dict(id="c4", n=4, name=("24–26 lat", "Ages 24–26"), pairs=[
    ("W [[2014||dwa tysiące czternastym]] roku miała dwadzieścia cztery lata.", "In [[2014||twenty fourteen]] she was twenty-four."),
    ("Wtedy wyszedł jej album [[1989||tysiąc dziewięćset osiemdziesiąty dziewiąty]], nazwany od roku jej urodzenia.", "That was when she released the album [[1989||nineteen eighty-nine]], named after the year of her birth."),
    ("W sierpniu stanęła na scenie na nowojorskiej premierze filmu „[[The Giver||Dawca]]”.", "In August she stood on stage at the New York premiere of the film The Giver."),
    ("Zagrała w nim Rosemary, córkę tytułowego Dawcy.", "She played Rosemary, the daughter of the Giver."),
    ("Na zdjęciu stoi wśród obsady.", "In the photo she stands among the cast."),
    ("W [[2016||dwa tysiące szesnastym]] roku miała dwadzieścia sześć lat.", "In [[2016||twenty sixteen]] she was twenty-six."),
    ("To zdjęcie pochodzi z koncertu w Austin w Teksasie.", "This photo is from a concert in Austin, Texas."),
    ("Widać na nim głównie ekran z jej twarzą.", "Mostly it shows the screen with her face."),
    ("Z kolejnych lat prawie nie ma wolnych zdjęć dobrej jakości.", "From the following years there are almost no free photos of good quality."),
    ("A właśnie wtedy powstały albumy [[Reputation||Reputejszyn]], [[Lover||Lawer]], [[Folklore||Folklor]] i [[Midnights||Midnajts]].", "Yet that was when Reputation, Lover, Folklore and Midnights were made."),
 ], shots=[("s10", [0, 1, 2], "in"), ("s10#2", [3, 4], "tin"), ("s11", [5, 6, 7], "in"), ("s11#2", [8, 9], "tin")]),
 dict(id="c5", n=5, name=("33–34 lata", "Ages 33–34"), pairs=[
    ("W [[2023||dwa tysiące dwudziestym trzecim]] roku ruszyła w trasę [[Eras Tour||Ejras Tur]].", "In [[2023||twenty twenty-three]] she set off on the Eras Tour."),
    ("Trasa zarobiła ponad dwa miliardy dolarów.", "The tour earned more than two billion dollars."),
    ("We wrześniu miała trzydzieści trzy lata.", "In September she was thirty-three."),
    ("To zdjęcie pochodzi z rozdania nagród [[MTV||Em Ti Wi]] Video Music Awards.", "This photo is from the MTV Video Music Awards."),
    ("Zdobyła tam dziewięć nagród z jedenastu, do których była nominowana.", "She won nine of the eleven awards she was up for."),
    ("Główną nagrodę dostała za teledysk „[[Anti-Hero||Anty Hirou]]”.", "She took the top prize for the video of Anti-Hero."),
    ("W grudniu magazyn „[[Time||Tajm]]” uznał ją za Osobę Roku.", "In December Time magazine named her Person of the Year."),
    ("W styczniu [[2024||dwa tysiące dwudziestego czwartego]] roku miała trzydzieści cztery lata.", "In January [[2024||twenty twenty-four]] she was thirty-four."),
    ("To zdjęcie pochodzi z czerwonego dywanu Złotych Globów.", "This photo is from the Golden Globes red carpet."),
    ("Miesiąc później, [[4 lutego||czwartego lutego]], odebrała Grammy za album [[Midnights||Midnajts]].", "A month later, on [[4 February||the fourth of February]], she collected the Grammy for the album Midnights."),
    ("Jako pierwsza w historii wygrała kategorię albumu roku po raz czwarty.", "She became the first ever to win album of the year four times."),
 ], shots=[("s12", [0, 1, 2], "in"), ("s14", [3, 4], "in"), ("s12#2", [5, 6], "tin"), ("s15", [7, 8], "in"), ("s15#2", [9, 10], "tin")]),
]
OUTRO = [
    ("Od dziewczyny z gitarą w kalifornijskim biurze do artystki z czterema albumami roku.", "From a girl with a guitar in a California office to an artist with four albums of the year."),
    ("Którą z tych [[Taylor Swift||Tejlor Swift]] pamiętasz najlepiej?", "Which of these Taylor Swifts do you remember best?"),
]
OUTRO_SHOTS = [("s00", [0], "tout"), ("s15#3", [1], "tin")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Taylor Swift (britannica.com/biography/Taylor-Swift)",
           "CBS News: Taylor Swift at the 2023 MTV Video Music Awards (cbsnews.com/news/taylor-swift-2023-mtv-video-music-awards-domination/)",
           "CBS News: Taylor Swift, fourth Album of the Year, 2024 Grammy Awards (cbsnews.com/amp/news/taylor-swift-2024-grammy-awards-fourth-album-of-the-year-win)",
           "MusicRow: Swift Hits Silver Screen in The Giver (musicrow.com/2014/07/swift-hits-silver-screen-in-the-giver/)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Britannica (britannica.com/biography/Taylor-Swift), CBS News (VMA 2023, Grammy 2024), MusicRow (The Giver)"
TITLE = ("Taylor Swift: od 17 do 34 lat", "Taylor Swift from 17 to 34")
H1 = ("Taylor Swift: od 17 do 34 lat", "Taylor Swift from 17 to 34")
HEAD = ("Taylor Swift w wieku 17, 20, 22–23, 24–26 i 33–34 lat: pięć etapów na zdjęciach z Wikimedia Commons (CC BY). Każde zdjęcie ma datę i wiek. Z dzieciństwa i z lat 2017–2022 nie ma wolnych zdjęć dobrej jakości.",
        "Taylor Swift at 17, 20, 22–23, 24–26 and 33–34: five stages told with photos from Wikimedia Commons (CC BY). Each photo shows its date and her age. There are no good free photos of her childhood or of 2017–2022.")
CHECKED = "9.12.2026"
OUTNAME = "taylor_swift"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
