"""Film #10 — „Shirley Temple: pięć twarzy jednego życia” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (CC0 / domena publiczna / CC BY).
Fakty: Britannica (britannica.com/biography/Shirley-temple) i New World Encyclopedia (newworldencyclopedia.org/entry/Shirley_Temple), otwarte 6.12.2026;
daty i tytuły zdjęć — ze stron plików na Commons. Składnia [[napis||mowa]] jak w data7. Zdania w PL i EN w tej samej liczbie, bez wewnętrznych . ! ?"""
import re

PERSON = "Shirley Temple"
BORN = (1928, 4, 23)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)

# data i wiek na zdjęciu: pid -> (rok, miesiąc|None, dzień|None, przybliżone?, wiek, wiek przybliżony?)  — dokładnie tylko tam, gdzie Commons podaje datę
AGE = {
    "t01": (1938, None, None, True, 10, True), "t03": (1934, 12, 28, False, 6, False), "t04": (1935, None, None, True, 7, True),
    "t07": (1939, None, None, True, 11, True), "t09": (1937, 1, 30, False, 8, False), "t12": (1942, None, None, True, 14, True),
    "t11": (1945, None, None, True, 17, True), "t10": (1945, 9, 11, False, 17, False), "t15": (1948, 5, None, False, 20, False),
    "t17": (1948, 10, 21, False, 20, False), "t20": (1965, 3, 25, False, 36, False), "t19": (1967, 9, 18, False, 39, False),
    "t23": (1977, 1, None, False, 48, False), "t24": (1976, 7, 20, False, 48, False), "t25": (1985, 10, 8, False, 57, False),
    "t28": (1990, 10, 25, False, 62, False), "t30": (1990, 10, 25, False, 62, False), "t29": (1990, 10, 25, False, 62, False),
    "t08": (1935, None, None, True, 7, True), "t05": (1938, None, None, True, 10, True),
}
MON = {"pl": ["", "stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"],
       "en": ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]}
MON_NOM_PL = ["", "styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]

def pl_years(n):
    return "lat" if (n % 10 in (0, 1) or n % 10 >= 5 or 11 <= n % 100 <= 14) else "lata"

def base(pid): return pid.split("#")[0]

def chip_text(pid, lang):
    pid = base(pid)
    y, m, dd, apx, age, aapx = AGE[pid]
    if lang == "pl":
        date = ("ok. " if apx else "") + (f"{dd} {MON['pl'][m]} {y}" if dd else (f"{MON_NOM_PL[m]} {y}" if m else f"{y}"))
        ag = ("ok. " if aapx else "") + f"{age} {pl_years(age)}"
    else:
        date = ("c. " if apx else "") + (f"{dd} {MON['en'][m]} {y}" if dd else (f"{MON['en'][m]} {y}" if m else f"{y}"))
        ag = f"age {'about ' if aapx else ''}{age}"
    return f"{date} · {ag}"

# zdania: (pl, en); shots: (pid, [indeksy zdań], ruch)
HOOK = [
    ("Ta dziewczynka była największą atrakcją kasową Hollywood.", "This little girl was Hollywood's biggest box-office star."),
    ("Ta kobieta była ambasadorem Stanów Zjednoczonych.", "This woman was a United States ambassador."),
    ("To jedna i ta sama osoba.", "They are the same person."),
    ("Dzieli je ponad pięćdziesiąt lat.", "More than fifty years separate them."),
    ("Oto pięć twarzy Shirley Temple.", "Here are the five faces of Shirley Temple."),
]
HOOK_SHOTS = [("t01", [0], "in"), ("t30", [1], "in"), ("t03", [2], "out"), ("t28", [3], "in"), ("t17", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("Dziecko", "The child"), pairs=[
    ("Urodziła się [[23 kwietnia 1928||dwudziestego trzeciego kwietnia tysiąc dziewięćset dwudziestego ósmego roku]] w Santa Monica.", "She was born on [[23 April 1928||the twenty-third of April, nineteen twenty-eight]] in Santa Monica."),
    ("Do filmu trafiła mając [[3 lata||trzy lata]].", "She started in film at [[age 3||the age of three]]."),
    ("Zaczynała w krótkich komediach [[Baby Burlesks||Bejbi Burleski]].", "She began in short comedies called Baby Burlesks."),
    ("Przełomem był film [[Bright Eyes||Brajt Ajz]] z końca [[1934||tysiąc dziewięćset trzydziestego czwartego]] roku.", "The breakthrough was Bright Eyes, released at the end of [[1934||nineteen thirty-four]]."),
    ("Piosenka z tego filmu sprzedała się w [[500 tysiącach||pięciuset tysiącach]] egzemplarzy nut.", "A song from that film sold [[500,000||five hundred thousand]] copies of sheet music."),
    ("W lutym [[1935||tysiąc dziewięćset trzydziestego piątego]] dostała specjalnego Oscara dla młodych aktorów.", "In February [[1935||nineteen thirty-five]] she received a special Juvenile Academy Award."),
    ("Miała [[6 lat||sześć lat]].", "She was [[6||six]]."),
    ("Od [[1935||tysiąc dziewięćset trzydziestego piątego]] do [[1938||tysiąc dziewięćset trzydziestego ósmego]] roku była największą atrakcją kasową Hollywood.", "From [[1935||nineteen thirty-five]] to [[1938||nineteen thirty-eight]] she was Hollywood's top box-office attraction."),
    ("Prezydent [[Roosevelt||Rooswelt]] mówił, że za [[15 centów||piętnaście centów]] Amerykanin może pójść do kina.", "President Roosevelt said that for just [[15 cents||fifteen cents]] an American can go to a movie."),
    ("Ostatnim wielkim przebojem była [[Mała księżniczka||Mała Księżniczka]] z [[1939||tysiąc dziewięćset trzydziestego dziewiątego]] roku.", "Her last big hit was The Little Princess, from [[1939||nineteen thirty-nine]]."),
    ("W tym samym roku spadła na piąte miejsce listy kasowej.", "That same year she dropped to number five on the box-office list."),
 ], shots=[("t01", [0], "tin"), ("t08", [1, 2], "in"), ("t03", [3], "in"), ("t03#2", [4], "tin"), ("t04", [5, 6], "out"), ("t05", [7], "in"), ("t09", [8], "tin"), ("t07", [9], "in"), ("t07#2", [10], "tout")]),
 dict(id="c2", n=2, name=("Nastolatka", "The teenager"), pairs=[
    ("W [[1942||tysiąc dziewięćset czterdziestym drugim]] roku powstał z jej udziałem film [[Miss Annie Rooney||Mis Eni Runi]].", "In [[1942||nineteen forty-two]] she starred in Miss Annie Rooney."),
    ("W [[1945||tysiąc dziewięćset czterdziestym piątym]] powstał z jej udziałem film [[Kiss and Tell||Kis end Tel]].", "In [[1945||nineteen forty-five]] she appeared in Kiss and Tell."),
    ("[[19 września 1945||Dziewiętnastego września tysiąc dziewięćset czterdziestego piątego]] jej mężem został [[John Agar||Dżon Agar]].", "On [[19 September 1945||the nineteenth of September, nineteen forty-five]] she married John Agar."),
    ("Miała [[17 lat||siedemnaście lat]].", "She was [[17||seventeen]]."),
    ("To zdjęcie z matką zrobiono osiem dni przed ślubem.", "This photo with her mother was taken eight days before the wedding."),
 ], shots=[("t12", [0], "in"), ("t11", [1], "out"), ("t10", [2], "in"), ("t10#2", [3, 4], "tin")]),
 dict(id="c3", n=3, name=("Młoda dorosła", "The young adult"), pairs=[
    ("W maju [[1948||tysiąc dziewięćset czterdziestego ósmego]] pozowała z córką [[Lindą Susan||Lindą Suzan]].", "In May [[1948||nineteen forty-eight]] she posed with her daughter Linda Susan."),
    ("Ostatni film fabularny nakręciła w [[1949||tysiąc dziewięćset czterdziestym dziewiątym]] roku.", "She made her last feature film in [[1949||nineteen forty-nine]]."),
    ("[[16 grudnia 1950||Szesnastego grudnia tysiąc dziewięćset pięćdziesiątego roku]] ogłosiła odejście z kina.", "On [[16 December 1950||the sixteenth of December, nineteen fifty]] she announced her retirement from films."),
    ("Miała [[22 lata||dwadzieścia dwa lata]].", "She was [[22||twenty-two]]."),
    ("Tego samego dnia jej mężem został [[Charles Black||Czarls Blek]].", "The same day she married Charles Black."),
    ("W [[1965||tysiąc dziewięćset sześćdziesiątym piątym]] roku wylądowała na lotnisku [[Schiphol||Skipol]] w Holandii.", "In [[1965||nineteen sixty-five]] she landed at Amsterdam airport in the Netherlands."),
    ("W [[1967||tysiąc dziewięćset sześćdziesiątym siódmym]] roku kandydowała do amerykańskiego Kongresu.", "In [[1967||nineteen sixty-seven]] she ran for Congress."),
    ("Nie dostała mandatu.", "She lost the race to Pete McCloskey."),
 ], shots=[("t15", [0], "in"), ("t17", [1], "out"), ("t17#2", [2, 3], "tin"), ("t17#3", [4], "tout"), ("t20", [5], "in"), ("t19", [6, 7], "out")]),
 dict(id="c4", n=4, name=("Urzędniczka", "The public servant"), pairs=[
    ("W [[1972||tysiąc dziewięćset siedemdziesiątym drugim]] roku wykryto u niej nowotwór piersi.", "In [[1972||nineteen seventy-two]] she was diagnosed with breast cancer."),
    ("Jako jedna z pierwszych gwiazd opowiedziała o tym publicznie.", "She was one of the first celebrities to go public about it."),
    ("W grudniu [[1974||tysiąc dziewięćset siedemdziesiątego czwartego]] prezydent [[Ford||Ford]] mianował ją ambasadorem w [[Ghanie||Ganie]].", "In December [[1974||nineteen seventy-four]] President Ford appointed her ambassador to Ghana."),
    ("Od lipca [[1976||tysiąc dziewięćset siedemdziesiątego szóstego]] była szefem protokołu Stanów Zjednoczonych.", "From July [[1976||nineteen seventy-six]] she was the United States Chief of Protocol."),
    ("Jako pierwsza kobieta na tym stanowisku.", "The first woman ever in that post."),
    ("W [[1985||tysiąc dziewięćset osiemdziesiątym piątym]] roku witała się z prezydentem Reaganem.", "In [[1985||nineteen eighty-five]] she shook hands with President Reagan."),
 ], shots=[("t23", [0, 1], "in"), ("t23#2", [2], "tin"), ("t24", [3, 4], "in"), ("t25", [5], "tin")]),
 dict(id="c5", n=5, name=("Ambasador", "The ambassador"), pairs=[
    ("W sierpniu [[1989||tysiąc dziewięćset osiemdziesiątego dziewiątego]] została ambasadorem w Czechosłowacji.", "In August [[1989||nineteen eighty-nine]] she became ambassador to Czechoslovakia."),
    ("Mianował ją prezydent [[George Bush||Dżordż Busz]].", "President [[George H. W. Bush||George Herbert Walker Bush]] appointed her."),
    ("Urząd pełniła do lipca [[1992||tysiąc dziewięćset dziewięćdziesiątego drugiego]] roku.", "She held the post until July [[1992||nineteen ninety-two]]."),
    ("Tak wyglądała w październiku [[1990||tysiąc dziewięćset dziewięćdziesiątego]] roku.", "This is how she looked in October [[1990||nineteen ninety]]."),
    ("Miała wtedy [[62 lata||sześćdziesiąt dwa lata]].", "She was [[62||sixty-two]] then."),
    ("Zmarła [[10 lutego 2014||dziesiątego lutego dwa tysiące czternastego roku]] w Kalifornii.", "She died on [[10 February 2014||the tenth of February, twenty fourteen]] in Woodside, California."),
    ("Miała [[85 lat||osiemdziesiąt pięć lat]].", "She was [[85||eighty-five]]."),
 ], shots=[("t28", [0, 1], "in"), ("t29", [2], "out"), ("t30", [3, 4], "in"), ("t28#2", [5, 6], "tout")]),
]
OUTRO = [
    ("Od dziewczynki z lokami do ambasadora.", "From a little girl with ringlets to an ambassador."),
    ("Która z tych twarzy jest dla ciebie prawdziwą [[Shirley Temple||Szerli Temple]]?", "Which of these faces is the real Shirley Temple to you?"),
]
OUTRO_SHOTS = [("t01", [0], "tout"), ("t28", [1], "in")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Shirley Temple (britannica.com/biography/Shirley-temple)", "New World Encyclopedia: Shirley Temple (newworldencyclopedia.org/entry/Shirley_Temple)",
           "Commons — tytuły i daty plików zdjęć (strony w CREDITS) / file titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
