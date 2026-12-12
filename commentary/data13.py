"""Film #15 — „Bruce Lee: od niemowlęcia do 32 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (domena publiczna).
Fakty: Britannica (britannica.com/biography/Bruce-Lee), Wikipedia: Golden Gate Girl (en.wikipedia.org/wiki/Golden_Gate_Girl), otwarte 11.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8–data12."""
import re

PERSON = "Bruce Lee"
BORN = (1940, 11, 27)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> (pl, en); wiek liczony od 27.11.1940 (daty z metadanych plików na Commons)
CHIP = {
    "s00": ("1941 · 3 miesiące", "1941 · age 3 months"),
    "s03": ("wrzesień 1966 · 25 lat", "Sept 1966 · age 25"),
    "s02": ("1967 · 26 lat", "1967 · age 26"),
    "s04": ("ok. 1966 · 25–26 lat", "c. 1966 · age 25–26"),
    "s05": ("1971 · 30–31 lat", "1971 · age 30–31"),
    "s06": ("ok. 1971–72 · 30–31 lat", "c. 1971–72 · age 30–31"),
    "s07": ("ok. 1971 · 30–31 lat", "c. 1971 · age 30–31"),
    "s08": ("lipiec 1973 · 32 lata", "July 1973 · age 32"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("To niemowlę ma trzy miesiące i gra już w filmie.", "This baby is three months old and already acting in a film."),
    ("Ten młody mężczyzna w czapce szofera ma dwadzieścia pięć lat.", "This young man in a chauffeur's cap is twenty-five."),
    ("Ten mężczyzna o skupionym spojrzeniu ma około trzydziestu lat.", "This man with the focused stare is about thirty."),
    ("[[Bruce Lee||Brus Li]] to wciąż ten sam człowiek.", "Bruce Lee is still the same man."),
    ("Oto jego życie na ośmiu wolnych zdjęciach.", "Here is his life in eight free photos."),
]
HOOK_SHOTS = [("s00", [0], "tin"), ("s03", [1], "in"), ("s05", [2], "in"), ("s08", [3], "tin"), ("s06", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("0 lat", "Age 0"), pairs=[
    ("Urodził się [[27 listopada 1940||dwudziestego siódmego listopada tysiąc dziewięćset czterdziestego roku]] w [[San Francisco||San Fransisko]].", "He was born on [[27 November 1940||the twenty-seventh of November, nineteen forty]] in San Francisco."),
    ("Kilka miesięcy później rodzice wrócili z nim do Hongkongu.", "A few months later his parents took him back to Hong Kong."),
    ("W [[1941||tysiąc dziewięćset czterdziestym pierwszym]] roku, mając trzy miesiące, wystąpił w filmie [[Golden Gate Girl||Goldyn Gejt Gerl]].", "In [[1941||nineteen forty-one]], at three months old, he appeared in the film Golden Gate Girl."),
    ("Wcielił się tam w małą córeczkę bohaterów.", "He played the heroes' infant daughter."),
    ("Był to jego pierwszy występ na ekranie.", "It was his first screen appearance."),
    ("Do [[1960||tysiąc dziewięćset sześćdziesiątego]] roku wystąpił w ponad dwudziestu filmach, ale z tych lat nie znaleziono wolnych zdjęć.", "By [[1960||nineteen sixty]] he had acted in more than twenty films, but no free photos were found from those years."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "tin"), ("s00#3", [4, 5], "out")]),
 dict(id="c2", n=2, name=("25–26 lat", "Ages 25–26"), pairs=[
    ("Od [[1966||tysiąc dziewięćset sześćdziesiątego szóstego]] do [[1967||tysiąc dziewięćset sześćdziesiątego siódmego]] roku grał Kato w serialu „Zielony Szerszeń”.", "From [[1966||nineteen sixty-six]] to [[1967||nineteen sixty-seven]] he played [[Kato||Kayto]] in the series The Green Hornet."),
    ("Serial wyemitowano tylko w jednym sezonie.", "The series ran for only one season."),
    ("Wcześniej, krótko po osiemnastych urodzinach, wysłano go do Stanów Zjednoczonych.", "Earlier, shortly after he turned eighteen, he was sent to the United States."),
    ("W [[Seattle||Siatl]] pracował w restauracji w Chinatown i studiował na uniwersytecie.", "In Seattle he worked in a Chinatown restaurant and studied at the university."),
    ("W [[1964||tysiąc dziewięćset sześćdziesiątym czwartym]] roku rzucił studia i przeniósł się do [[Oakland||Oklend]].", "In [[1964||nineteen sixty-four]] he dropped out and moved to Oakland."),
    ("Na zdjęciu z synem Brandonem, zrobionym mniej więcej w tych latach, szeroko się uśmiecha.", "In the photo with his son Brandon, taken around those years, he is smiling broadly."),
    ("Miał wtedy dwadzieścia pięć lub dwadzieścia sześć lat.", "He was then twenty-five or twenty-six."),
 ], shots=[("s03", [0, 1], "in"), ("s02", [2, 3], "in"), ("s02#2", [4], "tin"), ("s04", [5, 6], "in")]),
 dict(id="c3", n=3, name=("30–31 lat", "Ages 30–31"), pairs=[
    ("W [[1971||tysiąc dziewięćset siedemdziesiątym pierwszym]] roku wrócił do Hongkongu.", "In [[1971||nineteen seventy-one]] he moved back to Hong Kong."),
    ("Nakręcił tam film [[The Big Boss||Dze Big Bos]].", "There he made the film The Big Boss."),
    ("Miał wtedy około trzydziestu lat.", "He was about thirty."),
    ("W [[1972||tysiąc dziewięćset siedemdziesiątym drugim]] roku wyszły kolejne dwa filmy: [[Fist of Fury||Fist of Fjuri]] i [[The Way of the Dragon||Dze Łej of dze Dragon]].", "In [[1972||nineteen seventy-two]] two more films came out: Fist of Fury and The Way of the Dragon."),
    ("To kadr promocyjny z [[Fist of Fury||Fist of Fjuri]], w którym gra postać [[Chen Zhena||Czen Dżena]].", "This is a publicity still from Fist of Fury, in which he plays the character Chen Zhen."),
    ("A tu uśmiecha się na zdjęciu promującym [[The Big Boss||Dze Big Bos]].", "And here he smiles in a photo promoting The Big Boss."),
 ], shots=[("s05", [0, 1], "in"), ("s05#2", [2, 3], "tin"), ("s06", [4], "in"), ("s07", [5], "in")]),
 dict(id="c4", n=4, name=("32 lata", "Age 32"), pairs=[
    ("W [[1973||tysiąc dziewięćset siedemdziesiątym trzecim]] roku miał wejść na ekrany [[Enter the Dragon||Enter dze Dragon]], pierwszy wspólny film wytwórni z Hongkongu i Ameryki.", "In [[1973||nineteen seventy-three]] Enter the Dragon was due out, the first joint film of Hong Kong and American studios."),
    ("[[20 lipca 1973||Dwudziestego lipca tysiąc dziewięćset siedemdziesiątego trzeciego roku]] Bruce Lee zmarł w Hongkongu.", "On [[20 July 1973||the twentieth of July, nineteen seventy-three]], Bruce Lee died in Hong Kong."),
    ("Miał trzydzieści dwa lata.", "He was thirty-two."),
    ("Do hongkońskiej premiery filmu brakowało sześciu dni.", "Six days remained before the film opened in Hong Kong."),
    ("Oficjalną przyczyną był obrzęk mózgu po reakcji alergicznej na lekarstwo na ból głowy.", "The official cause was brain swelling from an allergic reaction to a headache medication."),
    ("To zdjęcie rozesłała po jego śmierci agencja Associated Press, ale nie wiadomo, kiedy je zrobiono.", "The Associated Press sent out this photo after his death, but it is not known when it was taken."),
 ], shots=[("s08", [0], "in"), ("s08#2", [1, 2], "tin"), ("s08#3", [3, 4], "tin"), ("s08#4", [5], "out")]),
]
OUTRO = [
    ("Osiem wolnych zdjęć wystarczyło na cztery chwile z jego trzydziestu dwóch lat.", "Eight free photos were enough for four moments of his thirty-two years."),
    ("Który z tych momentów zrobił na tobie największe wrażenie?", "Which of those moments impressed you most?"),
]
OUTRO_SHOTS = [("s00", [0], "tout"), ("s05#3", [1], "tin")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Bruce Lee (britannica.com/biography/Bruce-Lee)",
           "Wikipedia: Golden Gate Girl (en.wikipedia.org/wiki/Golden_Gate_Girl)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Britannica, Wikipedia (Golden Gate Girl)"
TITLE = ("Bruce Lee: od niemowlęcia do 32 lat", "Bruce Lee from infancy to 32")
H1 = ("Bruce Lee: od niemowlęcia do 32 lat", "Bruce Lee from infancy to 32")
HEAD = ("Bruce Lee w wieku 0, 25–26, 30–31 i 32 lat: cztery etapy na ośmiu zdjęciach z Wikimedia Commons (domena publiczna). Każde zdjęcie ma datę i wiek. Z lat 1942–1965 nie znaleziono wolnych zdjęć, o czym film mówi wprost.",
        "Bruce Lee at 0, 25–26, 30–31 and 32: four stages told with eight photos from Wikimedia Commons (public domain). Each photo shows its date and his age. No free photos were found from 1942–1965, and the film says so.")
CHECKED = "11.12.2026"
OUTNAME = "bruce_lee"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
