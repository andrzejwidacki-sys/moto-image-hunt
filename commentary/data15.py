"""Film #17 — „Elvis Presley: od 19 do 42 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (wolne licencje).
Fakty: CNN Fast Facts (daty), Biography.com (kariera, wojsko, filmy), HISTORY.com (śmierć), otwarte 15.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8–data14."""
import re

PERSON = "Elvis Presley"
BORN = (1935, 1, 8)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku (wiek od 8.01.1935; daty z metadanych plików na Commons)
CHIP = {
    "s00": ("1954–55 · 19–20 lat", "1954–55 · age 19–20"),
    "s01": ("3 sierpnia 1956 · 21 lat", "3 Aug 1956 · age 21"),
    "s02": ("3 sierpnia 1956 · 21 lat", "3 Aug 1956 · age 21"),
    "s03": ("1957 · 22 lata", "1957 · age 22"),
    "s04": ("ok. 1958 · 23 lata", "c. 1958 · age 23"),
    "s05": ("1958 · 23 lata", "1958 · age 23"),
    "s06": ("11 maja 1960 · 25 lat", "11 May 1960 · age 25"),
    "s07": ("1964 · 29 lat", "1964 · age 29"),
    "s08": ("1 maja 1967 · 32 lata", "1 May 1967 · age 32"),
    "s09": ("1968 · 33 lata", "1968 · age 33"),
    "s10": ("21 grudnia 1970 · 35 lat", "21 Dec 1970 · age 35"),
    "s11": ("9 października 1973 · 38 lat", "9 Oct 1973 · age 38"),
    "s12": ("1977 · 42 lata", "1977 · age 42"),
    "s13": ("17 sierpnia 1977 · 42 lata", "17 Aug 1977 · age 42"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten mężczyzna ma dwadzieścia jeden lat i wyciąga się ku krzyczącym fankom.", "This man is twenty-one and leans toward screaming fans."),
    ("Ten żołnierz obok czołgu ma dwadzieścia trzy lata.", "This soldier beside a tank is twenty-three."),
    ("Ten mężczyzna w Gabinecie Owalnym ma trzydzieści pięć lat.", "This man in the Oval Office is thirty-five."),
    ("Wszystko to zmieściło się w ostatnich dwudziestu trzech latach jego życia.", "All of this fit into the last twenty-three years of his life."),
    ("Oto [[Elvis Presley||Elwis Presli]] na czternastu wolnych zdjęciach.", "Here is Elvis Presley in fourteen free photos."),
]
HOOK_SHOTS = [("s01", [0], "in"), ("s04", [1], "in"), ("s10", [2], "in"), ("s12", [3], "tin"), ("s05", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("19–22 lata", "Ages 19–22"), pairs=[
    ("Urodził się w [[Tupelo||Tupelo]], na południu Stanów Zjednoczonych, [[8 stycznia 1935||ósmego stycznia tysiąc dziewięćset trzydziestego piątego roku]].", "He was born in Tupelo, Mississippi, on [[8 January 1935||the eighth of January, nineteen thirty-five]]."),
    ("Z jego dzieciństwa nie znaleziono wolnych zdjęć.", "No free photos of his childhood were found."),
    ("W [[1954||tysiąc dziewięćset pięćdziesiątym czwartym]] roku wytwórnia Sun wydała jego pierwszy singiel „[[That's All Right||Dec Ol Rajt]]”.", "In [[1954||nineteen fifty-four]] he recorded the single That's All Right for Sun Records."),
    ("Podpis z epoki nazywa go dziewiętnastoletnim piosenkarzem, który podpisał umowę z [[Bobem Nealem||Bobem Nilem]].", "The caption of the day calls him a nineteen-year-old singer who has just signed with Bob Neal."),
    ("W [[1955||tysiąc dziewięćset pięćdziesiątym piątym]] roku kontrakt z nim podpisała wytwórnia [[RCA||Er Si Ej]].", "In [[1955||nineteen fifty-five]] RCA Records signed him."),
    ("Trzeciego sierpnia [[1956||tysiąc dziewięćset pięćdziesiątego szóstego]] roku, na koncercie w Miami, fanki wyciągają do niego ręce.", "On the third of August [[1956||nineteen fifty-six]], at a concert in Miami, fans reach out to him."),
    ("W tym roku „[[Heartbreak Hotel||Hartbrejk Hotel]]” był jego pierwszym numerem jeden.", "That year Heartbreak Hotel became his first number one."),
    ("Dziewiątego września zobaczyło go w programie [[Eda Sullivana||Eda Saliwena]] około sześćdziesięciu milionów widzów.", "On the ninth of September about sixty million viewers saw him on the Ed Sullivan Show."),
    ("To zdjęcie promuje jego film „[[Jailhouse Rock||Dżejlhałs Rok]]” z [[1957||tysiąc dziewięćset pięćdziesiątego siódmego]] roku.", "This photo promotes his film Jailhouse Rock from [[1957||nineteen fifty-seven]]."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "out"), ("s01", [4, 5], "in"), ("s02", [6, 7], "in"), ("s03", [8], "in")]),
 dict(id="c2", n=2, name=("23–25 lat", "Ages 23–25"), pairs=[
    ("W [[1957||tysiąc dziewięćset pięćdziesiątym siódmym]] roku dostał powołanie do wojska, a w marcu następnego roku został żołnierzem.", "He received his draft notice in [[1957||nineteen fifty-seven]] and became a soldier in March of the next year."),
    ("Służył w Niemczech przez około półtora roku.", "He served in Germany for about a year and a half."),
    ("Ten portret pochodzi z tego samego roku.", "This portrait is from the same year."),
    ("W [[1960||tysiąc dziewięćset sześćdziesiątym]] roku zakończył służbę i wrócił do muzyki i filmów.", "In [[1960||nineteen sixty]] he left the army and returned to music and films."),
    ("W maju tego roku gościł na planie filmowym króla [[Nepalu||Nepalu]] [[Mahendrę||Mahendrę]] i królową [[Ratnę||Ratnę]].", "That May he entertained the King and Queen of Nepal on a film set."),
 ], shots=[("s04", [0, 1], "in"), ("s05", [2, 3], "in"), ("s06", [4], "in")]),
 dict(id="c3", n=3, name=("29–33 lata", "Ages 29–33"), pairs=[
    ("W [[1964||tysiąc dziewięćset sześćdziesiątym czwartym]] roku wystąpił w filmie „[[Viva Las Vegas||Wiwa Las Wegas]]” u boku [[Ann-Margret||An Margrit]].", "In [[1964||nineteen sixty-four]] he starred in Viva Las Vegas alongside Ann Margret."),
    ("Pierwszego maja [[1967||tysiąc dziewięćset sześćdziesiątego siódmego]] roku poślubił w [[Las Vegas||Las Wegas]] [[Priscillę||Pryscyllę]].", "On the first of May [[1967||nineteen sixty-seven]] he married Priscilla in Las Vegas."),
    ("Pierwszego lutego [[1968||tysiąc dziewięćset sześćdziesiątego ósmego]] roku urodziła się ich córka [[Lisa Marie||Liza Mari]].", "On the first of February [[1968||nineteen sixty-eight]] their daughter Lisa Marie was born."),
    ("W grudniu tego roku telewizja pokazała jego program, później nazwany „[[Comeback Special||Kambek Spesz]]”.", "In December of that year television aired his special, later called the Comeback Special."),
    ("Był to najchętniej oglądany program telewizyjny tamtego roku.", "It was the most-watched television event of the year."),
 ], shots=[("s07", [0], "in"), ("s08", [1], "in"), ("s09", [2], "in"), ("s09#2", [3, 4], "out")]),
 dict(id="c4", n=4, name=("35–38 lat", "Ages 35–38"), pairs=[
    ("Dwudziestego pierwszego grudnia [[1970||tysiąc dziewięćset siedemdziesiątego]] roku, na własną prośbę, spotkał się w Gabinecie Owalnym z prezydentem [[Nixonem||Niksonem]].", "On the twenty-first of December [[1970||nineteen seventy]], at his own request, he met President Nixon in the Oval Office."),
    ("W styczniu [[1973||tysiąc dziewięćset siedemdziesiątego trzeciego]] roku telewizja transmitowała jego koncert „[[Aloha from Hawaii||Aloha from Hawaji]]” przez satelitę.", "In January [[1973||nineteen seventy-three]] his concert Aloha from Hawaii was broadcast by satellite."),
    ("Dziewiątego października tego roku, w sądzie w [[Santa Monica||Santa Monika]], jego rozwód z [[Priscillą||Pryscyllą]] formalnie się zakończył.", "On the ninth of October that year, in a courtroom in Santa Monica, his divorce from Priscilla was finalized."),
    ("Na zdjęciu oboje wychodzą z sali sądowej.", "In the photo the two of them are leaving the courtroom."),
 ], shots=[("s10", [0], "in"), ("s10#2", [1], "out"), ("s11", [2, 3], "in")]),
 dict(id="c5", n=5, name=("42 lata", "Age 42"), pairs=[
    ("Reklama płyty „[[Elvis in Concert||Elwis in Koncert]]” mówi o koncertach z trasy z czerwca [[1977||tysiąc dziewięćset siedemdziesiątego siódmego]] roku.", "This advert for the album Elvis in Concert mentions shows recorded on tour in June [[1977||nineteen seventy-seven]]."),
    ("Szesnastego sierpnia znaleziono go nieprzytomnego w jego domu, [[Graceland||Grejslend]], w [[Memphis||Memfis]].", "On the sixteenth of August he was found unconscious at his home, Graceland, in Memphis."),
    ("Tego samego dnia stwierdzono jego zgon, miał czterdzieści dwa lata.", "He died the same day, at the age of forty-two."),
    ("Pod Graceland zebrały się setki ludzi, żeby zobaczyć jego ciało.", "Hundreds gathered outside Graceland to see his body."),
 ], shots=[("s12", [0], "in"), ("s13", [1], "in"), ("s13#2", [2, 3], "out")]),
]
OUTRO = [
    ("Z dzieciństwa i z większości lat siedemdziesiątych nie znaleziono wolnych zdjęć.", "No free photos were found from his childhood or from most of the seventies."),
    ("Które zdjęcie pokazuje według ciebie prawdziwego Elvisa?", "Which photo shows the real Elvis, in your view?"),
]
OUTRO_SHOTS = [("s03", [0], "out"), ("s05", [1], "in")]
LANGS = ("pl", "en")

SOURCES = ["CNN: Elvis Presley Fast Facts (amp.cnn.com/cnn/2013/08/30/us/elvis-presley-fast-facts/index.html)",
           "Biography.com: Elvis Presley (biography.com/musicians/elvis-presley)",
           "HISTORY.com: Elvis Presley dies (history.com/this-day-in-history/august-16/elvis-presley-dies)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "CNN, Biography.com, HISTORY.com"
TITLE = ("Elvis Presley: od 19 do 42 lat", "Elvis Presley from 19 to 42")
H1 = ("Elvis Presley: od 19 do 42 lat", "Elvis Presley from 19 to 42")
HEAD = ("Elvis Presley w wieku 19–22, 23–25, 29–33, 35–38 i 42 lat: pięć etapów na czternastu zdjęciach z Wikimedia Commons (domena publiczna i CC BY). Każde zdjęcie ma datę i wiek. Nie znaleziono wolnych zdjęć z dzieciństwa ani z większości lat siedemdziesiątych, o czym film mówi wprost.",
        "Elvis Presley at 19–22, 23–25, 29–33, 35–38 and 42: five stages told with fourteen photos from Wikimedia Commons (public domain and CC BY). Each photo shows its date and his age. No free photos were found from his childhood or most of the seventies, and the film says so.")
CHECKED = "15.12.2026"
OUTNAME = "elvis_presley"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
