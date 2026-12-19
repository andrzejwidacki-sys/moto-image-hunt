"""Film #21 — „Elizabeth Taylor: od dziecka do 55 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (wolne licencje).
Fakty (otwarte 18.12.2026): Biography.com (urodzenie, kariera, małżeństwa, zgon), HISTORY.com (zgon, Oscary, Burton),
amfAR (założenie 1985, fundacja 1991), TCM (kontrakt MGM 1943, filmy), Kennedy Center (Oscary, Kleopatra, Private Lives 1983,
AIDS), VOA Learning English (osiem małżeństw, 1932/2011). Daty zdjęć i opisy — z metadanych plików na Commons.
Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Elizabeth Taylor"
BORN = (1932, 2, 27)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku (wiek od 27.02.1932; przy samym roku podajemy dwa możliwe wieki)
CHIP = {
    "s00": ("1942 · 9–10 lat", "1942 · age 9–10"),
    "s01": ("8 listopada 1943 · 11 lat", "8 Nov 1943 · age 11"),
    "s02": ("1948 · 15–16 lat", "1948 · age 15–16"),
    "s03": ("1949 · 16–17 lat", "1949 · age 16–17"),
    "s04": ("1950 · 17–18 lat", "1950 · age 17–18"),
    "s05": ("1952 · 19–20 lat", "1952 · age 19–20"),
    "s06": ("październik 1954 · 22 lata", "Oct 1954 · age 22"),
    "s07": ("3 lipca 1955 · 23 lata", "3 July 1955 · age 23"),
    "s08": ("marzec 1961 · 29 lat", "Mar 1961 · age 29"),
    "s09": ("1964 · 31–32 lata", "1964 · age 31–32"),
    "s10": ("26 kwietnia 1965 · 33 lata", "26 Apr 1965 · age 33"),
    "s11": ("1971 · 38–39 lat", "1971 · age 38–39"),
    "s12": ("1973 · 40–41 lat", "1973 · age 40–41"),
    "s13": ("1976 · 43–44 lata", "1976 · age 43–44"),
    "s14": ("1982 · 49–50 lat", "1982 · age 49–50"),
    "s15": ("wrzesień 1985 · 53 lata", "Sep 1985 · age 53"),
    "s16": ("6 października 1987 · 55 lat", "6 Oct 1987 · age 55"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ta dziewczynka na zdjęciu ma jedenaście lat.", "This girl in the photo is eleven."),
    ("Ta kobieta ma dwadzieścia dziewięć lat.", "This woman is twenty-nine."),
    ("Ta kobieta na konferencji prasowej w Holandii ma trzydzieści trzy lata.", "This woman at a press conference in the Netherlands is thirty-three."),
    ("A ta, w Białym Domu, ma pięćdziesiąt pięć lat.", "And this one, at the White House, is fifty-five."),
    ("Oto [[Elizabeth Taylor||Elizabet Tejlor]] na siedemnastu wolnych zdjęciach.", "Here is Elizabeth Taylor in seventeen free photos."),
]
HOOK_SHOTS = [("s01", [0], "in"), ("s08", [1], "in"), ("s10", [2], "in"), ("s16", [3], "tin"), ("s05", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("9–11 lat", "Ages 9–11"), pairs=[
    ("Urodziła się [[27 lutego 1932||dwudziestego siódmego lutego tysiąc dziewięćset trzydziestego drugiego]] roku w Londynie, w amerykańskiej rodzinie.", "She was born on [[27 February 1932||the twenty-seventh of February, nineteen thirty-two]], in London, to American parents."),
    ("Rodzina przeniosła się do Los Angeles z powodu wojny.", "The family moved to [[Los Angeles||Los Anjeles]] because of the war."),
    ("W [[1942||tysiąc dziewięćset czterdziestym drugim]] roku, mając dziesięć lat, zadebiutowała w filmie wytwórni [[Universal||Junywersal]].", "In [[1942||nineteen forty-two]], at the age of ten, she made her film debut for Universal."),
    ("To zdjęcie promocyjne pochodzi z jej dziecięcych lat.", "This publicity photo is from her childhood."),
    ("W [[1943||tysiąc dziewięćset czterdziestym trzecim]] roku podpisała siedmioletni kontrakt z wytwórnią [[MGM||Em Dżi Em]].", "In [[1943||nineteen forty-three]] she signed a seven-year contract with MGM."),
    ("Na zdjęciu z listopada [[1943||tysiąc dziewięćset czterdziestego trzeciego]] roku ma jedenaście lat i przymierza kostium do filmu „[[National Velvet||Nesznal Welwet]]”.", "In the photo from November [[1943||nineteen forty-three]] she is eleven and trying on a costume for the film National Velvet."),
    ("Ten film z [[1944||tysiąc dziewięćset czterdziestego czwartego]] roku, gdy miała dwanaście lat, uczynił ją gwiazdą.", "That film, from [[1944||nineteen forty-four]], when she was twelve, made her a star."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2, 3], "out"), ("s01", [4, 5, 6], "in")]),
 dict(id="c2", n=2, name=("15–18 lat", "Ages 15–18"), pairs=[
    ("To zdjęcie z [[1948||tysiąc dziewięćset czterdziestego ósmego]] roku opublikowało wydawnictwo [[Dell||Del]].", "This photo from [[1948||nineteen forty-eight]] was published by Dell."),
    ("Miała wtedy piętnaście lub szesnaście lat.", "She was fifteen or sixteen."),
    ("Na zdjęciu z [[1949||tysiąc dziewięćset czterdziestego dziewiątego]] roku poprawia krawat aktorowi [[Montgomery'emu Cliftowi||Montgomeri Kliftowi]].", "In the photo from [[1949||nineteen forty-nine]] she straightens the tie of the actor Montgomery Clift."),
    ("W [[1951||tysiąc dziewięćset pięćdziesiątym pierwszym]] roku wystąpiła z nim w filmie „Miejsce pod słońcem”.", "In [[1951||nineteen fifty-one]] she appeared with him in the film A Place in the Sun."),
    ("Na zdjęciu z [[1950||tysiąc dziewięćset pięćdziesiątego]] roku wchodzi do restauracji z [[Vikiem Damone||Wikiem Damonem]].", "In the photo from [[1950||nineteen fifty]] she arrives at a restaurant with [[Vic Damone||Vic Damoan]]."),
    ("W tym samym roku, mając osiemnaście lat, wystąpiła w filmie „Ojciec panny młodej”.", "In the same year, at eighteen, she appeared in the film Father of the Bride."),
    ("W maju wyszła za mąż za [[Conrada Hiltona||Konrada Hiltona]].", "In May she married Conrad Hilton."),
    ("To małżeństwo zakończyło się w [[1951||tysiąc dziewięćset pięćdziesiątym pierwszym]] roku.", "That marriage ended in [[1951||nineteen fifty-one]]."),
 ], shots=[("s02", [0, 1], "in"), ("s03", [2, 3], "in"), ("s04", [4, 5], "in"), ("s04#2", [6, 7], "out")]),
 dict(id="c3", n=3, name=("19–29 lat", "Ages 19–29"), pairs=[
    ("Ten portret z [[1952||tysiąc dziewięćset pięćdziesiątego drugiego]] roku wykonał [[Philippe Halsman||Filip Halsman]].", "[[Philippe Halsman||Fillip Halzmin]] took this portrait in [[1952||nineteen fifty-two]]."),
    ("W tym roku jej mężem został [[Michael Wilding||Majkl Wilding]].", "That year she married Michael Wilding."),
    ("To zdjęcie ukazało się w październiku [[1954||tysiąc dziewięćset pięćdziesiątego czwartego]] roku w magazynie „[[Modern Screen||Modern Skrin]]”.", "This photo appeared in the October [[1954||nineteen fifty-four]] issue of Modern Screen magazine."),
    ("Ten wycinek z gazety z trzeciego lipca [[1955||tysiąc dziewięćset pięćdziesiątego piątego]] roku pokazuje ją na planie filmu „[[Giant||Dżajant]]” w [[Marfie||Marfie]] w Teksasie.", "This newspaper clipping from the third of July [[1955||nineteen fifty-five]] shows her on the set of Giant in Marfa, Texas."),
    ("W [[1956||tysiąc dziewięćset pięćdziesiątym szóstym]] roku film „[[Giant||Dżajant]]” uczynił z niej wielką gwiazdę.", "In [[1956||nineteen fifty-six]] the film Giant made her a megastar."),
    ("W [[1957||tysiąc dziewięćset pięćdziesiątym siódmym]] roku wyszła za [[Mike'a Todda||Majka Todda]], który zginął w katastrofie lotniczej w [[1958||tysiąc dziewięćset pięćdziesiątym ósmym]] roku.", "In [[1957||nineteen fifty-seven]] she married Mike Todd, who was killed in a plane crash in [[1958||nineteen fifty-eight]]."),
    ("Na zdjęciu z marca [[1961||tysiąc dziewięćset sześćdziesiątego pierwszego]] roku ma dwadzieścia dziewięć lat.", "In the photo from March [[1961||nineteen sixty-one]] she is twenty-nine."),
    ("W tym roku dostała pierwszego [[Oscara||Oskara]], za film „[[Butterfield 8||Baterfild Ejt]]”.", "That year she won her first Oscar, for the film [[Butterfield 8||Butterfield Eight]]."),
    ("Od [[1957||tysiąc dziewięćset pięćdziesiątego siódmego]] roku była trzy razy z rzędu nominowana do tej nagrody.", "From [[1957||nineteen fifty-seven]] she had been nominated for it three years in a row."),
 ], shots=[("s05", [0, 1], "in"), ("s06", [2], "in"), ("s07", [3, 4], "in"), ("s07#2", [5], "out"), ("s08", [6, 7, 8], "in")]),
 dict(id="c4", n=4, name=("31–39 lat", "Ages 31–39"), pairs=[
    ("Za rolę w filmie „Kleopatra” z [[1963||tysiąc dziewięćset sześćdziesiątego trzeciego]] roku dostała milion dolarów.", "For her role in Cleopatra, in [[1963||nineteen sixty-three]], she was paid one million dollars."),
    ("Na planie poznała [[Richarda Burtona||Rycharda Bertona]].", "On the set she met Richard Burton."),
    ("To zdjęcie reklamowe pochodzi z [[ich filmu „The Sandpiper”||ich wspólnego filmu]].", "This press photo is from their film The Sandpiper."),
    ("W [[1964||tysiąc dziewięćset sześćdziesiątym czwartym]] roku została żoną [[Burtona||Bertona]], kilka dni po rozwodzie z [[Eddiem Fisherem||Edim Fiszerem]].", "In [[1964||nineteen sixty-four]] she became Burton's wife, days after her divorce from Eddie Fisher."),
    ("Na zdjęciu z dwudziestego szóstego kwietnia [[1965||tysiąc dziewięćset sześćdziesiątego piątego]] roku jest z [[Burtonem||Bertonem]] na konferencji prasowej na lotnisku [[Schiphol||Szipol]].", "In the photo from the twenty-sixth of April [[1965||nineteen sixty-five]] she is with Burton at a press conference at [[Schiphol||Skeephol]] airport."),
    ("Za film z [[1966||tysiąc dziewięćset sześćdziesiątego szóstego]] roku dostała drugiego [[Oscara||Oskara]].", "For a film from [[1966||nineteen sixty-six]] she won her second Oscar."),
    ("Był to „Kto się boi [[Virginii Woolf||Wirdżinii Wulf]]?”, w którym wystąpiła u boku [[Burtona||Bertona]].", "It was Who's Afraid of Virginia Woolf?, in which she appeared opposite Burton."),
    ("Na zdjęciu z [[1971||tysiąc dziewięćset siedemdziesiątego pierwszego]] roku są razem w Nowym Jorku.", "In the photo from [[1971||nineteen seventy-one]] they are together in New York."),
    ("[[Rozwiedli||Rozwjedli]] się w [[1974||tysiąc dziewięćset siedemdziesiątym czwartym]] roku, w [[1975||tysiąc dziewięćset siedemdziesiątym piątym]] znów byli małżeństwem, a w [[1976||tysiąc dziewięćset siedemdziesiątym szóstym]] [[rozwiedli||rozwjedli]] się po raz drugi.", "They divorced in [[1974||nineteen seventy-four]], remarried in [[1975||nineteen seventy-five]], and divorced again in [[1976||nineteen seventy-six]]."),
 ], shots=[("s09", [0, 1], "in"), ("s09#2", [2, 3], "out"), ("s10", [4, 5, 6], "in"), ("s11", [7, 8], "in")]),
 dict(id="c5", n=5, name=("40–55 lat", "Ages 40–55"), pairs=[
    ("To zdjęcie z [[1973||tysiąc dziewięćset siedemdziesiątego trzeciego]] roku pochodzi z holenderskiego archiwum [[Anefo||Anefo]].", "This photo from [[1973||nineteen seventy-three]] comes from the Dutch [[Anefo||Annefo]] archive."),
    ("Miała wtedy czterdzieści lub czterdzieści jeden lat.", "She was forty or forty-one."),
    ("W [[1976||tysiąc dziewięćset siedemdziesiątym szóstym]] roku odwiedziła Izrael.", "In [[1976||nineteen seventy-six]] she visited Israel."),
    ("Wspierała żydowskie i izraelskie sprawy.", "She supported Jewish and Israeli causes."),
    ("W tym samym roku jej mężem został [[John Warner||Dżon Warner]], a to małżeństwo trwało do [[1982||tysiąc dziewięćset osiemdziesiątego drugiego]] roku.", "That same year she married John Warner, and the marriage lasted until [[1982||nineteen eighty-two]]."),
    ("Na zdjęciu z [[1982||tysiąc dziewięćset osiemdziesiątego drugiego]] roku spotyka się z [[Ofirą Navon||Ofirą Nawoon]], żoną prezydenta Izraela.", "In the photo from [[1982||nineteen eighty-two]] she meets [[Ofira Navon||Ofeera Navon]], the wife of the President of Israel."),
    ("W [[1983||tysiąc dziewięćset osiemdziesiątym trzecim]] roku wystąpiła z [[Burtonem||Bertonem]] na [[Broadwayu||Brodłeju]] w sztuce [[„Private Lives”||Noela Kauarda]].", "In [[1983||nineteen eighty-three]] she appeared with Burton on Broadway in the play Private Lives."),
    ("Na zdjęciu z września [[1985||tysiąc dziewięćset osiemdziesiątego piątego]] roku jest na festiwalu filmowym w miejscowości [[Deauville||Dowil]].", "In the photo from September [[1985||nineteen eighty-five]] she is at the film festival in [[Deauville||Dohveel]]."),
    ("Po śmierci aktora [[Rocka Hudsona||Roka Hadsona]] na AIDS, w tym samym roku, zaczęła zbierać pieniądze na walkę z tą chorobą.", "After the actor Rock Hudson died of AIDS, in that same year, she began raising money to fight the disease."),
    ("Razem z doktor [[Mathilde Krim||Matylda Krim]] współzałożyła fundację badań nad AIDS, [[amfAR||Amfaar]].", "With [[Dr.||Doctor]] [[Mathilde Krim||Matilda Krim]] she co-founded the AIDS research foundation amfAR."),
    ("Na zdjęciu z szóstego października [[1987||tysiąc dziewięćset osiemdziesiątego siódmego]] roku jest w Białym Domu, na prywatnej kolacji dla księcia koronnego Japonii.", "In the photo from the sixth of October [[1987||nineteen eighty-seven]] she is at the White House, at a private dinner for the Crown Prince of Japan."),
    ("Miała pięćdziesiąt pięć lat.", "She was fifty-five."),
 ], shots=[("s12", [0, 1], "in"), ("s13", [2, 3, 4], "in"), ("s14", [5, 6], "in"), ("s15", [7, 8, 9], "in"), ("s16", [10, 11], "in")]),
]
OUTRO = [
    ("Stwierdzono jej zgon w Los Angeles [[23 marca 2011||dwudziestego trzeciego marca dwa tysiące jedenastego]] roku, miała siedemdziesiąt dziewięć lat.", "She died in [[Los Angeles||Los Anjeles]] on the twenty-third of March, [[2011||twenty eleven]], at the age of seventy-nine."),
    ("Z ostatnich ponad dwudziestu lat jej życia nie znaleziono wolnych zdjęć nadających się do tego filmu.", "No free photos suitable for this film were found from the last twenty-odd years of her life."),
    ("Które zdjęcie pokazuje według ciebie prawdziwą [[Elizabeth Taylor||Elizabet Tejlor]]?", "Which photo shows the real Elizabeth Taylor, in your view?"),
]
OUTRO_SHOTS = [("s00", [0, 1], "out"), ("s05", [2], "in")]
LANGS = ("pl", "en")

SOURCES = ["Biography.com: Elizabeth Taylor (biography.com/actor/elizabeth-taylor)",
           "HISTORY.com: Hollywood icon Elizabeth Taylor dies at 79 (history.com/this-day-in-history/march-23/hollywood-icon-elizabeth-taylor-dies-at-79)",
           "amfAR: Dame Elizabeth Taylor (amfar.org/about/dame-elizabeth-taylor/)",
           "Turner Classic Movies: Star of the Month — Elizabeth Taylor (tcm.com/articles/featured-actors/1385495/star-of-the-month-elizabeth-taylor)",
           "Kennedy Center: Elizabeth Taylor (kennedy-center.org/artists/t/ta-tn/elizabeth-taylor/)",
           "VOA Learning English: Elizabeth Taylor, 1932–2011 (learningenglish.voanews.com/a/elizabeth-taylor-118871254/114381.html)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Biography.com, HISTORY.com, amfAR, TCM, Kennedy Center, VOA"
TITLE = ("Elizabeth Taylor: od dziecka do 55 lat", "Elizabeth Taylor: from child star to 55")
H1 = ("Elizabeth Taylor: od dziecka do 55 lat", "Elizabeth Taylor: from child star to 55")
HEAD = ("Elizabeth Taylor w wieku 9–55 lat: pięć etapów na siedemnastu zdjęciach z Wikimedia Commons (domena publiczna, CC0 i CC BY). Każde zdjęcie ma datę i wiek. Nie znaleziono wolnych zdjęć z lat po 1987 roku nadających się do filmu, o czym film mówi wprost.",
        "Elizabeth Taylor from age 9 to 55: five stages told with seventeen photos from Wikimedia Commons (public domain, CC0 and CC BY). Each photo shows its date and her age. No free photos suitable for the film were found from the years after 1987, and the film says so.")
CHECKED = "18.12.2026"
OUTNAME = "elizabeth_taylor"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
