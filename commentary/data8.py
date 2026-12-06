"""Film #10 — „Shirley Temple: pięć twarzy jednego życia” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (CC0 / domena publiczna / CC BY).
Fakty: Britannica (britannica.com/biography/Shirley-temple) i New World Encyclopedia (newworldencyclopedia.org/entry/Shirley_Temple), otwarte 6.12.2026;
daty i tytuły zdjęć — ze stron plików na Commons. Składnia [[napis||mowa]] jak w data7. Zdania w PL i EN w tej samej liczbie, bez wewnętrznych . ! ?"""
import re

PERSON = "Shirley Temple"
BORN = (1928, 4, 23)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)

# wiek na zdjęciu: pid -> (rok/data napis, wiek pl, wiek en) — dokładny tylko tam, gdzie data zdjęcia jest znana co do dnia/miesiąca
AGE = {
    "t01": ("1938", "ok. 10 lat", "about 10"), "t03": ("28.12.1934", "6 lat", "age 6"), "t04": ("1935", "ok. 7 lat", "about 7"),
    "t07": ("1939", "ok. 11 lat", "about 11"), "t08": ("1935", "ok. 7 lat", "about 7"), "t09": ("1937", "ok. 9 lat", "about 9"),
    "t12": ("1942", "ok. 14 lat", "about 14"), "t11": ("1945", "ok. 17 lat", "about 17"), "t10": ("11.09.1945", "17 lat", "age 17"),
    "t15": ("V 1948", "20 lat", "age 20"), "t17": ("21.10.1948", "20 lat", "age 20"), "t20": ("25.03.1965", "36 lat", "age 36"),
    "t19": ("18.09.1967", "39 lat", "age 39"), "t23": ("I 1977", "48 lat", "age 48"), "t24": ("20.07.1976", "48 lat", "age 48"),
    "t25": ("8.10.1985", "57 lat", "age 57"), "t28": ("25.10.1990", "62 lata", "age 62"), "t30": ("25.10.1990", "62 lata", "age 62"),
    "t29": ("25.10.1990", "62 lata", "age 62"),
}

# zdania: (pl, en); shots: (pid, [indeksy zdań], ruch)
HOOK = [
    ("Ta dziewczynka była największą gwiazdą kasową Hollywood.", "This little girl was Hollywood's biggest box-office star."),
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
 ], shots=[("t01", [0, 1, 2], "in"), ("t03", [3, 4], "out"), ("t04", [5, 6], "in"), ("t09", [7, 8], "out"), ("t07", [9, 10], "in")]),
 dict(id="c2", n=2, name=("Nastolatka", "The teenager"), pairs=[
    ("W [[1942||tysiąc dziewięćset czterdziestym drugim]] roku zagrała w filmie [[Miss Annie Rooney||Mis Eni Runi]].", "In [[1942||nineteen forty-two]] she starred in Miss Annie Rooney."),
    ("W [[1945||tysiąc dziewięćset czterdziestym piątym]] zagrała w filmie [[Kiss and Tell||Kis end Tel]].", "In [[1945||nineteen forty-five]] she appeared in Kiss and Tell."),
    ("[[19 września 1945||Dziewiętnastego września tysiąc dziewięćset czterdziestego piątego]] wyszła za mąż za [[Johna Agara||Dżona Agara]].", "On [[19 September 1945||the nineteenth of September, nineteen forty-five]] she married John Agar."),
    ("Miała [[17 lat||siedemnaście lat]].", "She was [[17||seventeen]]."),
    ("To zdjęcie z matką zrobiono osiem dni przed ślubem.", "This photo with her mother was taken eight days before the wedding."),
 ], shots=[("t12", [0], "in"), ("t11", [1], "out"), ("t10", [2, 3, 4], "in")]),
 dict(id="c3", n=3, name=("Młoda dorosła", "The young adult"), pairs=[
    ("W maju [[1948||tysiąc dziewięćset czterdziestego ósmego]] pozowała z córką [[Lindą Susan||Lindą Susan]].", "In May [[1948||nineteen forty-eight]] she posed with her daughter Linda Susan."),
    ("Ostatni film fabularny nakręciła w [[1949||tysiąc dziewięćset czterdziestym dziewiątym]] roku.", "She made her last feature film in [[1949||nineteen forty-nine]]."),
    ("[[16 grudnia 1950||Szesnastego grudnia tysiąc dziewięćset pięćdziesiątego roku]] ogłosiła odejście z kina.", "On [[16 December 1950||the sixteenth of December, nineteen fifty]] she announced her retirement from films."),
    ("Miała [[22 lata||dwadzieścia dwa lata]].", "She was [[22||twenty-two]]."),
    ("Tego samego dnia wyszła za [[Charlesa Blacka||Czarlsa Bleka]].", "The same day she married Charles Black."),
    ("W [[1965||tysiąc dziewięćset sześćdziesiątym piątym]] roku wylądowała na lotnisku Schiphol w Holandii.", "In [[1965||nineteen sixty-five]] she landed at Schiphol airport in the Netherlands."),
    ("W [[1967||tysiąc dziewięćset sześćdziesiątym siódmym]] roku kandydowała do Kongresu.", "In [[1967||nineteen sixty-seven]] she ran for Congress."),
    ("Przegrała z [[Pete McCloskeyem||Pitem Makloskim]].", "She lost to Pete McCloskey."),
 ], shots=[("t15", [0], "in"), ("t17", [1, 2, 3, 4], "out"), ("t20", [5], "in"), ("t19", [6, 7], "out")]),
 dict(id="c4", n=4, name=("Urzędniczka", "The public servant"), pairs=[
    ("W [[1972||tysiąc dziewięćset siedemdziesiątym drugim]] roku wykryto u niej raka piersi.", "In [[1972||nineteen seventy-two]] she was diagnosed with breast cancer."),
    ("Jako jedna z pierwszych gwiazd opowiedziała o tym publicznie.", "She was one of the first celebrities to go public about it."),
    ("W grudniu [[1974||tysiąc dziewięćset siedemdziesiątego czwartego]] prezydent [[Ford||Ford]] mianował ją ambasadorem w [[Ghanie||Ganie]].", "In December [[1974||nineteen seventy-four]] President Ford appointed her ambassador to Ghana."),
    ("Od lipca [[1976||tysiąc dziewięćset siedemdziesiątego szóstego]] była szefem protokołu Stanów Zjednoczonych.", "From July [[1976||nineteen seventy-six]] she was the United States Chief of Protocol."),
    ("Jako pierwsza kobieta na tym stanowisku.", "The first woman ever in that post."),
    ("W [[1985||tysiąc dziewięćset osiemdziesiątym piątym]] roku witała się z prezydentem [[Reaganem||Rejganem]].", "In [[1985||nineteen eighty-five]] she shook hands with President Reagan."),
 ], shots=[("t23", [0, 1], "in"), ("t24", [2, 3, 4], "out"), ("t25", [5], "in")]),
 dict(id="c5", n=5, name=("Ambasador", "The ambassador"), pairs=[
    ("W sierpniu [[1989||tysiąc dziewięćset osiemdziesiątego dziewiątego]] została ambasadorem w Czechosłowacji.", "In August [[1989||nineteen eighty-nine]] she became ambassador to Czechoslovakia."),
    ("Mianował ją prezydent [[George Bush||Dżordż Busz]].", "President [[George H. W. Bush||George Herbert Walker Bush]] appointed her."),
    ("Urząd pełniła do lipca [[1992||tysiąc dziewięćset dziewięćdziesiątego drugiego]] roku.", "She held the post until July [[1992||nineteen ninety-two]]."),
    ("Tak wyglądała w październiku [[1990||tysiąc dziewięćset dziewięćdziesiątego]] roku.", "This is how she looked in October [[1990||nineteen ninety]]."),
    ("Miała wtedy [[62 lata||sześćdziesiąt dwa lata]].", "She was [[62||sixty-two]] then."),
    ("Zmarła [[10 lutego 2014||dziesiątego lutego dwa tysiące czternastego roku]] w [[Woodside||Łudsajd]] w Kalifornii.", "She died on [[10 February 2014||the tenth of February, twenty fourteen]] in Woodside, California."),
    ("Miała [[85 lat||osiemdziesiąt pięć lat]].", "She was [[85||eighty-five]]."),
 ], shots=[("t28", [0, 1, 2], "in"), ("t30", [3, 4], "out"), ("t29", [5, 6], "in")]),
]
OUTRO = [
    ("Od dziewczynki z lokami do ambasadora.", "From a little girl with ringlets to an ambassador."),
    ("Która z tych twarzy jest dla ciebie prawdziwą Shirley Temple?", "Which of these faces is the real Shirley Temple to you?"),
]
OUTRO_SHOTS = [("t01", [0], "in"), ("t28", [1], "in")]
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
