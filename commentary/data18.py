"""Film #20 — „Michael Jackson: od 11 do 31 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (wolne licencje).
Fakty (otwarte 18.12.2026): HISTORY.com (urodzenie; śmierć), Grammy.com (gala 1984), Good Morning America (moonwalk 1983),
Encyclopedia.com (Motown, Epic, albumy), EBSCO Research Starters (1964, 1984, trasa Bad, proces 2005, This Is It, zgon),
HISTORY.com (wyrok Murraya). Daty zdjęć i opisy — z metadanych plików na Commons. Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Michael Jackson"
BORN = (1958, 8, 29)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku (wiek od 29.08.1958; daty z metadanych plików na Commons)
CHIP = {
    "s00": ("16 grudnia 1969 · 11 lat", "16 Dec 1969 · age 11"),
    "s01": ("28 sierpnia 1970 · 11 lat", "28 Aug 1970 · age 11"),
    "s02": ("1971 · 12–13 lat", "1971 · age 12–13"),
    "s03": ("1972 · 13–14 lat", "1972 · age 13–14"),
    "s04": ("1974 · 15–16 lat", "1974 · age 15–16"),
    "s05": ("1976 · 17–18 lat", "1976 · age 17–18"),
    "s06": ("1983–84 · 24–26 lat", "1983–84 · age 24–26"),
    "s07": ("1984 · 25–26 lat", "1984 · age 25–26"),
    "s08": ("lipiec 1984 · 25 lat", "July 1984 · age 25"),
    "s09": ("8 lipca 1984 · 25 lat", "8 July 1984 · age 25"),
    "s10": ("21 stycznia 1987 · 28 lat", "21 Jan 1987 · age 28"),
    "s11": ("5 kwietnia 1990 · 31 lat", "5 Apr 1990 · age 31"),
    "s12": ("2009 · kwiaty pod jego gwiazdą w Hollywood", "2009 · flowers at his Hollywood star"),
    "s13": ("2009 · pamiątki pod bramą domu w Las Vegas", "2009 · tributes at the gate of a house in Las Vegas"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten chłopiec w telewizji ma jedenaście lat.", "This boy on television is eleven."),
    ("Ten mężczyzna na koncercie w [[Kansas City||Kenzas Siti]] ma dwadzieścia pięć lat.", "This man at a concert in Kansas City is twenty-five."),
    ("Ten mężczyzna w Gabinecie Owalnym ma trzydzieści jeden lat.", "This man in the Oval Office is thirty-one."),
    ("Wszystko to zmieściło się w dwudziestu latach.", "All of this fit into twenty years."),
    ("Oto [[Michael Jackson||Majkl Dżeksn]] na czternastu wolnych zdjęciach.", "Here is Michael Jackson in fourteen free photos."),
]
HOOK_SHOTS = [("s01", [0], "in"), ("s09", [1], "in"), ("s11", [2], "in"), ("s07", [3], "tin"), ("s06", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("11–14 lat", "Ages 11–14"), pairs=[
    ("Urodził się [[29 sierpnia 1958||dwudziestego dziewiątego sierpnia tysiąc dziewięćset pięćdziesiątego ósmego]] roku w [[Gary||Gery]], w stanie [[Indiana||Indiana]].", "He was born on [[29 August 1958||the twenty-ninth of August, nineteen fifty-eight]], in Gary, Indiana."),
    ("Z jego wczesnego dzieciństwa nie znaleziono wolnych zdjęć.", "No free photos of his early childhood were found."),
    ("Zespół braci założył w [[1964||tysiąc dziewięćset sześćdziesiątym czwartym]] roku ich ojciec, [[Joseph||Dżozef]].", "Their father, Joseph, formed the brothers' group in [[1964||nineteen sixty-four]]."),
    ("W [[1968||tysiąc dziewięćset sześćdziesiątym ósmym]] roku podpisali umowę z wytwórnią [[Motown||Motałn]].", "In [[1968||nineteen sixty-eight]] they signed with Motown."),
    ("Piosenka „[[I Want You Back||Aj Łont Ju Bek]]” z [[1969||tysiąc dziewięćset sześćdziesiątego dziewiątego]] roku zaczęła serię ich przebojów.", "The song I Want You Back, from [[1969||nineteen sixty-nine]], began their run of hits."),
    ("W [[1970||tysiąc dziewięćset siedemdziesiątym]] roku numerami jeden były „[[ABC||Ej Bi Si]]” i „[[I'll Be There||Ajl Bi Der]]”.", "In [[1970||nineteen seventy]] ABC and I'll Be There both reached number one."),
    ("Na zdjęciu z [[1970||tysiąc dziewięćset siedemdziesiątego]] roku występują w telewizji, w programie [[Jima Nabors||Dżima Nejberza]].", "In this photo from [[1970||nineteen seventy]] they perform on the [[Jim Nabors||Jim Nayberz]] television show."),
    ("Zdjęcie z [[1971||tysiąc dziewięćset siedemdziesiątego pierwszego]] roku pochodzi z telewizji [[ABC||Ej Bi Si]].", "The photo from [[1971||nineteen seventy-one]] comes from ABC television."),
    ("Pierwszy solowy album, „[[Got to Be There||Got tu Bi Der]]”, ukazał się w [[1972||tysiąc dziewięćset siedemdziesiątym drugim]] roku.", "His first solo album, Got to Be There, came out in [[1972||nineteen seventy-two]]."),
 ], shots=[("s00", [0, 1, 2], "in"), ("s00#2", [3, 4], "out"), ("s01", [5, 6], "in"), ("s02", [7], "in"), ("s03", [8], "in")]),
 dict(id="c2", n=2, name=("15–18 lat", "Ages 15–18"), pairs=[
    ("Na zdjęciu z [[1974||tysiąc dziewięćset siedemdziesiątego czwartego]] roku nadal są zespołem [[Jackson 5||Dżeksn Fajw]].", "In this photo from [[1974||nineteen seventy-four]] they are still the [[Jackson 5||Jackson Five]]."),
    ("W [[1976||tysiąc dziewięćset siedemdziesiątym szóstym]] roku opuścili wytwórnię [[Motown||Motałn]] po konflikcie o kontrolę artystyczną.", "In [[1976||nineteen seventy-six]] they left Motown after a dispute over artistic control."),
    ("Podpisali umowę z wytwórnią [[Epic||Epik]].", "They signed with Epic Records."),
    ("Bez [[Jermaine'a||Dżermejna]] zespół nazywał się odtąd [[The Jacksons||Ze Dżeksonz]].", "Without [[Jermaine||Jermayn]], the group was now called The Jacksons."),
    ("Na zdjęciu z [[1976||tysiąc dziewięćset siedemdziesiątego szóstego]] roku stoją obok [[Joeya Bishopa||Dżoja Biszopa]].", "In the photo from [[1976||nineteen seventy-six]] they stand beside Joey Bishop."),
    ("W [[1978||tysiąc dziewięćset siedemdziesiątym ósmym]] roku wystąpił w filmie „[[The Wiz||Ze Wiz]]” w roli Stracha na Wróble.", "In [[1978||nineteen seventy-eight]] he appeared as the Scarecrow in the film The Wiz."),
 ], shots=[("s04", [0, 1, 2], "in"), ("s05", [3, 4, 5], "in")]),
 dict(id="c3", n=3, name=("24–26 lat", "Ages 24–26"), pairs=[
    ("W [[1979||tysiąc dziewięćset siedemdziesiątym dziewiątym]] roku album „[[Off the Wall||Of de Łol]]” przyniósł mu przełom.", "In [[1979||nineteen seventy-nine]] the album Off the Wall brought his breakthrough."),
    ("Jako pierwszy artysta solowy miał z jednej płyty cztery piosenki w pierwszej dziesiątce.", "He was the first solo artist with four top ten hits from one album."),
    ("To zdjęcie promocyjne pochodzi z lat [[1983–84||tysiąc dziewięćset osiemdziesiątego trzeciego i osiemdziesiątego czwartego]].", "This publicity photo is from [[1983–84||nineteen eighty-three or eighty-four]]."),
    ("Dwudziestego piątego marca [[1983||tysiąc dziewięćset osiemdziesiątego trzeciego]] roku, w programie rocznicowym [[Motown||Motałn]], pokazał po raz pierwszy [[moonwalk||mun łok]].", "On the twenty-fifth of March [[1983||nineteen eighty-three]], on the Motown anniversary special, he first showed the moonwalk."),
    ("Dwudziestego ósmego lutego [[1984||tysiąc dziewięćset osiemdziesiątego czwartego]] roku dostał osiem nagród [[Grammy||Gremi]] podczas jednej gali.", "On the twenty-eighth of February [[1984||nineteen eighty-four]] he won eight Grammy Awards in one night."),
    ("W tym samym roku ruszył z braćmi w trasę „[[Victory||Wiktory]]”.", "That same year he went on the Victory tour with his brothers."),
    ("To zdjęcie z koncertu w [[Kansas City||Kenzas Siti]] pochodzi z lipca [[1984||tysiąc dziewięćset osiemdziesiątego czwartego]] roku.", "This concert photo from Kansas City is from July [[1984||nineteen eighty-four]]."),
    ("Podczas kręcenia reklamy [[Pepsi||Pepsi]] w tym roku doznał oparzeń drugiego stopnia skóry głowy.", "While filming a Pepsi commercial that year he suffered second-degree burns to his scalp."),
 ], shots=[("s06", [0, 1, 2], "in"), ("s07", [3, 4], "in"), ("s08", [5], "in"), ("s09", [6, 7], "out")]),
 dict(id="c4", n=4, name=("28–31 lat", "Ages 28–31"), pairs=[
    ("W [[1987||tysiąc dziewięćset osiemdziesiątym siódmym]] roku wydał [[album „Bad”||kolejny album]].", "In [[1987||nineteen eighty-seven]] he released the album Bad."),
    ("To zdjęcie promocyjne pochodzi z tego samego roku.", "This publicity photo is from the same year."),
    ("[[Trasa „Bad”||Trasa promująca ten album]] obejmowała sto dwadzieścia trzy koncerty dla ponad czterech milionów widzów.", "The Bad tour was one hundred and twenty-three concerts for more than four million people."),
    ("W kwietniu [[1990||tysiąc dziewięćset dziewięćdziesiątego]] roku spotkał się w Gabinecie Owalnym z prezydentem [[George'em Bushem||Dżordżem Buszem]].", "In April [[1990||nineteen ninety]] he met President [[George H. W. Bush||George Herbert Walker Bush]] in the Oval Office."),
    ("Miał wtedy trzydzieści jeden lat.", "He was thirty-one."),
    ("W [[1991||tysiąc dziewięćset dziewięćdziesiątym pierwszym]] roku wydał album „[[Dangerous||Dejndżeres]]”, a w [[1995||tysiąc dziewięćset dziewięćdziesiątym piątym]] roku „[[HIStory||Histori]]”.", "In [[1991||nineteen ninety-one]] he released Dangerous, and in [[1995||nineteen ninety-five]] [[HIStory||History]]."),
 ], shots=[("s10", [0, 1, 2], "in"), ("s11", [3, 4, 5], "in")]),
 dict(id="c5", n=5, name=("Po 1990 roku", "After 1990"), pairs=[
    ("Ostatnie wolne zdjęcie z jego udziałem, które można tu pokazać, pochodzi z kwietnia [[1990||tysiąc dziewięćset dziewięćdziesiątego]] roku.", "The last free photo of him that can be shown here is from April [[1990||nineteen ninety]]."),
    ("W [[1993||tysiąc dziewięćset dziewięćdziesiątym trzecim]] i w [[2003||dwa tysiące trzecim]] roku pojawiły się wobec niego oskarżenia, a w [[2005||dwa tysiące piątym]] roku sąd go uniewinnił.", "Accusations were made against him in [[1993||nineteen ninety-three]] and [[2003||two thousand three]], and in [[2005||two thousand five]] he was acquitted."),
    ("W marcu [[2009||dwa tysiące dziewiątego]] roku zapowiedział serię koncertów w londyńskiej hali [[O2||O Tu]].", "In March [[2009||two thousand nine]] he announced a series of concerts at the [[O2||O Two]] Arena in London."),
    ("Zaplanowano pięćdziesiąt koncertów.", "Fifty concerts were planned."),
    ("Dwudziestego piątego czerwca [[2009||dwa tysiące dziewiątego]] roku stwierdzono jego zgon w Los Angeles, miał pięćdziesiąt lat.", "On the twenty-fifth of June [[2009||two thousand nine]] he died in [[Los Angeles||Los Anjeles]] at the age of fifty."),
    ("Koroner uznał, że było to zabójstwo, po wykryciu śmiertelnego poziomu [[propofolu||propofolu]] i innych leków.", "The coroner ruled it a homicide after finding lethal levels of propofol and other drugs."),
    ("Jego lekarz, [[Conrad Murray||Konrad Mari]], został w [[2011||dwa tysiące jedenastym]] roku skazany za nieumyślne spowodowanie śmierci.", "His doctor, Conrad Murray, was convicted of involuntary manslaughter in [[2011||twenty eleven]]."),
    ("Uroczystość pożegnalna w hali [[Staples Center||Stejpls Senter]] zgromadziła ponad dwadzieścia tysięcy osób.", "The memorial service at the Staples Center drew more than twenty thousand people."),
 ], shots=[("s11#2", [0, 1, 2, 3], "out"), ("s12", [4, 5, 6], "in"), ("s13", [7], "in")]),
]
OUTRO = [
    ("Z dzieciństwa i z ostatnich osiemnastu lat jego życia nie znaleziono wolnych zdjęć nadających się do tego filmu.", "No free photos suitable for this film were found from his childhood or from the last eighteen years of his life."),
    ("Które zdjęcie pokazuje według ciebie prawdziwego [[Michaela Jacksona||Majkla Dżeksona]]?", "Which photo shows the real Michael Jackson, in your view?"),
]
OUTRO_SHOTS = [("s00", [0], "out"), ("s06", [1], "in")]
LANGS = ("pl", "en")

SOURCES = ["HISTORY.com: Michael Jackson is born (history.com/this-day-in-history/michael-jackson-is-born)",
           "HISTORY.com: King of Pop Michael Jackson dies at age 50 (history.com/this-day-in-history/june-25/king-of-pop-michael-jackson-dies-at-age-50)",
           "HISTORY.com: Dr. Conrad Murray receives four-year sentence (history.com/this-day-in-history/November-29/dr-conrad-murray-receives-four-year-sentence-in-michael-jacksons-death)",
           "GRAMMY.com: 30 years later, Michael Jackson's thrilling GRAMMY night (grammy.com/news/30-years-later-michael-jacksons-thrilling-grammy-night)",
           "ABC News / Good Morning America: Michael Jackson ruled the world in summer 1984 (goodmorningamerica.com/news/story/michael-jackson-ruled-world-summer-1984-10991135)",
           "Encyclopedia.com: Jackson, Michael (encyclopedia.com/education/news-wires-white-papers-and-books/jackson-michael-1)",
           "EBSCO Research Starters: Michael Jackson (ebsco.com/research-starters/biography/michael-jackson)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "HISTORY.com, GRAMMY.com, ABC News, Encyclopedia.com, EBSCO"
TITLE = ("Michael Jackson: od 11 do 31 lat", "Michael Jackson from 11 to 31")
H1 = ("Michael Jackson: od 11 do 31 lat", "Michael Jackson from 11 to 31")
HEAD = ("Michael Jackson w wieku 11–14, 15–18, 24–26, 28–31 lat i w 2009 roku: pięć etapów na czternastu zdjęciach z Wikimedia Commons (domena publiczna i CC BY). Każde zdjęcie ma datę i wiek. Nie znaleziono wolnych zdjęć z dzieciństwa ani z lat po 1990 roku nadających się do filmu, o czym film mówi wprost.",
        "Michael Jackson at 11–14, 15–18, 24–26 and 28–31, and in 2009: five stages told with fourteen photos from Wikimedia Commons (public domain and CC BY). Each photo shows its date and his age. No free photos suitable for the film were found from his early childhood or from the years after 1990, and the film says so.")
CHECKED = "18.12.2026"
OUTNAME = "michael_jackson"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
