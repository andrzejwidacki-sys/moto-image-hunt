"""Film #12 — „Albert Einstein: pięć twarzy jednego życia” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (CC0 / domena publiczna).
Fakty: Britannica (britannica.com/EBchecked/topic/181349), New World Encyclopedia (newworldencyclopedia.org/entry/Albert_Einstein),
MacTutor, University of St Andrews (mathshistory.st-andrews.ac.uk/Biographies/Einstein/), otwarte 8.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8/data9."""
import re

PERSON = "Albert Einstein"
BORN = (1879, 3, 14)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> (pl, en); wiek liczony od 14.3.1879
CHIP = {
    "e00": ("1882 · ok. 3 lat", "1882 · about 3"),
    "e01": ("ok. 1884 · ok. 5 lat", "c. 1884 · about 5"),
    "e02": ("1885 · ok. 6 lat", "1885 · about 6"),
    "e03": ("ok. 1893–94 · 14–15 lat", "c. 1893–94 · age 14–15"),
    "e04": ("1895 · 15–16 lat", "1895 · age 15–16"),
    "e05": ("ok. 1898 · ok. 19 lat", "c. 1898 · about 19"),
    "e07": ("ok. 1903 · 24 lata", "c. 1903 · age 24"),
    "e08": ("1904–05 · 25–26 lat", "1904–05 · age 25–26"),
    "e09": ("1912 · 33 lata", "1912 · age 33"),
    "e10": ("1912 · 33 lata", "1912 · age 33"),
    "e11": ("1921 · 41–42 lata", "1921 · age 41–42"),
    "e12": ("1921 · 42 lata", "1921 · age 42"),
    "e14": ("1925 · 46 lat", "1925 · age 46"),
    "e15": ("1927 · 47–48 lat", "1927 · age 47–48"),
    "e17": ("18 października 1933 · 54 lata", "18 Oct 1933 · age 54"),
    "e19": ("1946 · 67 lat", "1946 · age 67"),
    "e20": ("1947 · 68 lat", "1947 · age 68"),
    "e21": ("1949 · 69–70 lat", "1949 · age 69–70"),
    "e22": ("13 lutego 1950 · 70 lat", "13 Feb 1950 · age 70"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten chłopiec zmienił fizykę.", "This boy changed physics."),
    ("Ten urzędnik patentowy napisał w jednym roku cztery przełomowe prace.", "This patent clerk wrote four groundbreaking papers in a single year."),
    ("Ten starszy pan napisał do prezydenta list o broni jądrowej.", "This old man wrote to a president about nuclear weapons."),
    ("To wciąż ten sam człowiek.", "All three are the same man."),
    ("Oto pięć twarzy Alberta [[Einsteina||Ajnsztajna]].", "Here are the five faces of Albert Einstein."),
]
HOOK_SHOTS = [("e00", [0], "in"), ("e08", [1], "in"), ("e19", [2], "in"), ("e00#2", [3], "tin"), ("e20", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("Dziecko", "The child"), pairs=[
    ("Urodził się [[14 marca 1879||czternastego marca tysiąc osiemset siedemdziesiątego dziewiątego roku]] w niemieckim Ulmie.", "He was born on [[14 March 1879||the fourteenth of March, eighteen seventy-nine]] in Ulm, Germany."),
    ("Tak wyglądał jako trzylatek.", "Here he is at three."),
    ("Gdy miał pięć lat, ojciec pokazał mu kompas.", "When he was five, his father showed him a pocket compass."),
    ("Chłopiec nie mógł zrozumieć, co porusza igłę.", "The boy could not understand what moved the needle."),
    ("Później pisał, że zrobiło to na nim głębokie i trwałe wrażenie.", "Later he wrote that it made a deep and lasting impression on him."),
    ("Obok niego stoi jego młodsza siostra Maja.", "Next to him stands his younger sister, Maja."),
    ("W wieku dwunastu lat uczył się geometrii z małego podręcznika.", "At twelve he learned Euclid's geometry from a small book."),
    ("Później nazwał go swoim świętym podręcznikiem geometrii.", "Later he called it his sacred little book of geometry."),
 ], shots=[("e00", [0], "in"), ("e00#2", [1], "tin"), ("e01", [2], "in"), ("e01#2", [3, 4], "tin"), ("e02", [5], "in"), ("e02#2", [6], "tin"), ("e02#3", [7], "out")]),
 dict(id="c2", n=2, name=("Młodość", "Youth"), pairs=[
    ("W [[1894||tysiąc osiemset dziewięćdziesiątym czwartym]] roku jego rodzice przenieśli się z Monachium do Włoch.", "In [[1894||eighteen ninety-four]] his parents moved from Munich to Italy."),
    ("On został w Monachium sam, w pensjonacie.", "He was left behind in a Munich boardinghouse."),
    ("Po około sześciu miesiącach uciekł.", "About six months later, he ran away."),
    ("Skończył szkołę w szwajcarskim [[Aarau||Arau]].", "He finished school in Aarau, Switzerland."),
    ("To zdjęcie z [[Aarau||Arau]] pochodzi z [[1895||tysiąc osiemset dziewięćdziesiątego piątego]] roku.", "This photo from Aarau dates from [[1895||eighteen ninety-five]]."),
    ("W [[1896||tysiąc osiemset dziewięćdziesiątym szóstym]] roku zrzekł się niemieckiego obywatelstwa.", "In [[1896||eighteen ninety-six]] he gave up his German citizenship."),
    ("Chciał uniknąć służby wojskowej.", "He wanted to avoid military service."),
    ("Obywatelem Szwajcarii został dopiero w [[1901||tysiąc dziewięćset pierwszym]] roku.", "He received Swiss citizenship only in [[1901||nineteen oh one]]."),
 ], shots=[("e03", [0, 1], "in"), ("e03#2", [2], "tin"), ("e04", [3, 4], "in"), ("e05", [5, 6], "in"), ("e05#2", [7], "tin")]),
 dict(id="c3", n=3, name=("Młody uczony", "The young scientist"), pairs=[
    ("Po studiach prawie dwa lata szukał pracy.", "After university he searched for a job for almost two years."),
    ("W [[1902||tysiąc dziewięćset drugim]] roku dostał posadę w urzędzie patentowym w Bernie.", "In [[1902||nineteen oh two]] he got a job at the patent office in Bern."),
    ("Był tam technicznym ekspertem trzeciej klasy.", "He was a technical expert, third class."),
    ("[[Mileva Marić||Mileva Marić]] była jego koleżanką ze studiów.", "[[Mileva Marić||Meelayva Maritch]] was his fellow student."),
    ("[[6 stycznia 1903||Szóstego stycznia tysiąc dziewięćset trzeciego roku]] wzięli ślub.", "They married on [[6 January 1903||the sixth of January, nineteen oh three]]."),
    ("W Bernie założył z przyjaciółmi klub dyskusyjny.", "In Bern he founded a discussion club with friends."),
    ("Żartobliwie nazwali go Akademią Olimpijską.", "They jokingly called it the Olympia Academy."),
    ("W [[1905||tysiąc dziewięćset piątym]] roku opublikował cztery prace.", "In [[1905||nineteen oh five]] he published four papers."),
    ("Historycy nazywają ten rok cudownym.", "Historians call it his miracle year."),
    ("W [[1909||tysiąc dziewięćset dziewiątym]] roku został profesorem w Zurychu.", "In [[1909||nineteen oh nine]] he became a professor in Zurich."),
    ("W [[1915||tysiąc dziewięćset piętnastym]] roku ukończył ogólną teorię względności.", "In [[1915||nineteen fifteen]] he completed the general theory of relativity."),
 ], shots=[("e08", [0, 1], "in"), ("e08#2", [2], "tin"), ("e10", [3, 4], "in"), ("e07", [5, 6], "in"), ("e07#2", [7, 8], "tin"), ("e09", [9], "in"), ("e09#2", [10], "tin")]),
 dict(id="c4", n=4, name=("Sława", "Fame"), pairs=[
    ("W listopadzie [[1919||tysiąc dziewięćset dziewiętnastego]] roku londyński [[„Times”||Tajms]] ogłosił rewolucję w nauce.", "In November [[1919||nineteen nineteen]] the London Times announced a revolution in science."),
    ("Brytyjskie obserwacje zaćmienia uznano za potwierdzenie jego teorii.", "British eclipse observations were taken as confirming his theory."),
    ("Nagrodę Nobla dostał w [[1921||tysiąc dziewięćset dwudziestym pierwszym]] roku za wyjaśnienie efektu fotoelektrycznego.", "He won the Nobel Prize in [[1921||nineteen twenty-one]] for explaining the photoelectric effect."),
    ("Nie za teorię względności.", "Not for relativity."),
    ("W grudniu [[1922||tysiąc dziewięćset dwudziestego drugiego]] roku nie odebrał jej osobiście, bo płynął do Japonii.", "In December [[1922||nineteen twenty-two]] he was not there to receive it, because he was sailing to Japan."),
    ("W [[1925||tysiąc dziewięćset dwudziestym piątym]] roku odwiedził Amerykę Południową.", "In [[1925||nineteen twenty-five]] he visited South America."),
    ("Matka kazała mu w dzieciństwie uczyć się gry na skrzypcach.", "As a child, at his mother's insistence, he took violin lessons."),
    ("Tak grał w [[1927||tysiąc dziewięćset dwudziestym siódmym]] roku.", "Here he plays in [[1927||nineteen twenty-seven]]."),
    ("W grudniu [[1932||tysiąc dziewięćset trzydziestego drugiego]] roku wyjechał do Stanów Zjednoczonych.", "In December [[1932||nineteen thirty-two]] he left for the United States."),
    ("Miesiąc później do władzy w Niemczech doszli naziści.", "A month later the Nazis came to power in Germany."),
    ("Nigdy już do Niemiec nie wrócił.", "He never returned."),
 ], shots=[("e11", [0, 1], "in"), ("e12", [2, 3], "tin"), ("e12#2", [4], "tin"), ("e14", [5], "tin"), ("e15", [6, 7], "in"), ("e17", [8, 9], "in"), ("e17#2", [10], "tin")]),
 dict(id="c5", n=5, name=("Starość", "Old age"), pairs=[
    ("W [[1939||tysiąc dziewięćset trzydziestym dziewiątym]] roku napisał list do prezydenta [[Roosevelta||Ruzwelta]].", "In [[1939||nineteen thirty-nine]] he wrote a letter to President Roosevelt."),
    ("Ostrzegał w nim, że Trzecia Rzesza może budować broń jądrową.", "In it he warned that the Third Reich might be developing nuclear weapons."),
    ("W [[1940||tysiąc dziewięćset czterdziestym]] roku został obywatelem Stanów Zjednoczonych.", "In [[1940||nineteen forty]] he became a citizen of the United States."),
    ("Zachował też obywatelstwo szwajcarskie.", "He also kept his Swiss citizenship."),
    ("Tak wyglądał w [[1947||tysiąc dziewięćset czterdziestym siódmym]] roku.", "This is how he looked in [[1947||nineteen forty-seven]]."),
    ("W [[1949||tysiąc dziewięćset czterdziestym dziewiątym]] roku dostał w [[Princeton||Prinston]] honorowy doktorat jerozolimskiego uniwersytetu.", "In [[1949||nineteen forty-nine]] he received an honorary doctorate of the Hebrew University in Princeton."),
    ("W lutym [[1950||tysiąc dziewięćset pięćdziesiątego]] roku wystąpił publicznie przeciw bombie atomowej.", "In February [[1950||nineteen fifty]] he spoke publicly against the atomic bomb."),
    ("Po śmierci [[Chaima Weizmanna||Hajma Wajzmana]] w [[1952||tysiąc dziewięćset pięćdziesiątym drugim]] roku zaproponowano mu prezydenturę Izraela.", "After the death of [[Chaim Weizmann||Haim Vytsman]] in [[1952||nineteen fifty-two]] he was asked to become president of Israel."),
    ("Odmówił.", "He declined."),
    ("[[18 kwietnia 1955||Osiemnastego kwietnia tysiąc dziewięćset pięćdziesiątego piątego roku]] zmarł w [[Princeton||Prinston]].", "On [[18 April 1955||the eighteenth of April, nineteen fifty-five]] he died in Princeton."),
    ("Miał [[76 lat||siedemdziesiąt sześć lat]].", "He was [[76||seventy-six]]."),
 ], shots=[("e19", [0, 1], "in"), ("e20", [2, 3], "in"), ("e20#2", [4], "tin"), ("e21", [5], "in"), ("e22", [6], "in"), ("e19#2", [7, 8], "tin"), ("e21#2", [9, 10], "tin")]),
]
OUTRO = [
    ("Od chłopca z kompasem do fizyka uważanego za najbardziej wpływowego w dwudziestym wieku.", "From a boy with a compass to the physicist considered the most influential of the twentieth century."),
    ("Która z tych twarzy jest dla ciebie prawdziwym [[Einsteinem||Ajnsztajnem]]?", "Which of these faces is the real Einstein to you?"),
]
OUTRO_SHOTS = [("e01", [0], "tout"), ("e20#3", [1], "tin")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Albert Einstein (britannica.com/EBchecked/topic/181349)", "New World Encyclopedia: Albert Einstein (newworldencyclopedia.org/entry/Albert_Einstein)",
           "MacTutor, University of St Andrews: Albert Einstein (mathshistory.st-andrews.ac.uk/Biographies/Einstein/)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Britannica (britannica.com/EBchecked/topic/181349), New World Encyclopedia (newworldencyclopedia.org/entry/Albert_Einstein), MacTutor (mathshistory.st-andrews.ac.uk/Biographies/Einstein/)"
TITLE = ("Albert Einstein: pięć twarzy jednego życia", "Albert Einstein: five faces of one life")
H1 = ("Pięć twarzy Alberta Einsteina", "Five faces of Albert Einstein")
HEAD = ("Albert Einstein jako dziecko oraz w wieku ok. 16, 25, 42 i 68 lat: pięć etapów jednego życia na zdjęciach z Wikimedia Commons (CC0, domena publiczna). Każde zdjęcie ma datę i wiek.",
        "Albert Einstein as a child and at about 16, 25, 42 and 68: five stages of one life, told with photos from Wikimedia Commons (CC0, public domain). Each photo shows its date and his age.")
import os as _os
_V = {"1": (("Albert Einstein: od kompasu do Princeton", "From Compass to Princeton: Einstein's Life in Photos"),
            ("Od kompasu do Princeton", "From Compass to Princeton")),
      "2": (("Jak wyglądał Einstein, zanim został Einsteinem", "What Einstein Looked Like Before He Became Einstein"),
            ("Jak wyglądał Einstein, zanim został Einsteinem", "What Einstein Looked Like Before He Became Einstein"))}
if _os.environ.get("TITLEVAR") in _V:
    TITLE, H1 = _V[_os.environ["TITLEVAR"]]
CHECKED = "8.12.2026"
OUTNAME = "albert_einstein"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
