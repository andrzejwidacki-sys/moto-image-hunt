"""Film #24 — „Charlie Chaplin: od 20 do 82 lat” (PL + EN). Własny montaż ze zdjęć z Wikimedia Commons (wolne licencje).
Fakty (otwarte 26–27.12.2026): Wikipedia/Biography.com/PBS (życiorys, studia, Włóczęga), EBSCO + Mental Floss + Papers Past (sprawa Joan Barry),
erasmusprijs.org (Nagroda Erazma 1965), Wikipedia „44th Academy Awards” + Time + todayinclh (Oscar 1972, 12 min owacji), Far Out Magazine (cofnięcie pozwolenia 1952).
Daty zdjęć i opisy — z metadanych plików na Commons. Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Charlie Chaplin"
BORN = (1889, 4, 16)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

PORTRAITS = set()
CHIP = {
    "s00": ("ok. 1910 · 20–21 lat", "c. 1910 · age 20–21"),
    "s01": ("1912 · 22–23 lata", "1912 · age 22–23"),
    "s02": ("1915 · 25–26 lat", "1915 · age 25–26"),
    "s03": ("1915 · 25–26 lat", "1915 · age 25–26"),
    "s04": ("ok. 1916 · 26–27 lat", "c. 1916 · age 26–27"),
    "s05": ("1919 · 29–30 lat", "1919 · age 29–30"),
    "s06": ("1921 · 31–32 lata", "1921 · age 31–32"),
    "s07": ("1922 · 32–33 lata", "1922 · age 32–33"),
    "s08": ("1924–25 · 34–36 lat", "1924–25 · age 34–36"),
    "s09": ("1929 · 39–40 lat", "1929 · age 39–40"),
    "s10": ("1931 · 41–42 lata", "1931 · age 41–42"),
    "s11": ("22 września 1931 · 42 lata", "22 Sep 1931 · age 42"),
    "s12": ("wrzesień 1935 · 46 lat", "Sep 1935 · age 46"),
    "s13": ("20 września 1941 · 52 lata", "20 Sep 1941 · age 52"),
    "s14": ("6 stycznia 1945 · 55 lat", "6 Jan 1945 · age 55"),
    "s15": ("23 czerwca 1965 · 76 lat", "23 Jun 1965 · age 76"),
    "s16": ("8 kwietnia 1972 · 82 lata", "8 Apr 1972 · age 82"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten uśmiechnięty mężczyzna w meloniku ma dwadzieścia pięć lub dwadzieścia sześć lat.", "This smiling man in a bowler hat is twenty-five or twenty-six."),
    ("Ten obok [[Einsteina||Ajnsztajna]] ma czterdzieści jeden lub czterdzieści dwa.", "This one next to Einstein is forty-one or forty-two."),
    ("Ten na sali sądowej w Los Angeles ma pięćdziesiąt pięć.", "This one in a [[Los Angeles||Loss An-juh-liss]] courtroom is fifty-five."),
    ("A ten, który pozdrawia tłum, ma osiemdziesiąt dwa.", "And this one, waving to the crowd, is eighty-two."),
    ("Oto [[Charlie Chaplin||Czarli Czaplin]] na siedemnastu fotografiach.", "Here is Charlie Chaplin in seventeen photographs."),
]
HOOK_SHOTS = [("s02", [0], "in"), ("s10", [1], "in"), ("s14", [2], "in"), ("s16", [3], "in"), ("s00", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("20–27 lat", "Ages 20–27"), pairs=[
    ("[[Charles Chaplin||Czarls Czaplin]] urodził się w Londynie, [[16 kwietnia 1889||szesnastego kwietnia tysiąc osiemset osiemdziesiątego dziewiątego]] roku.", "Charles Chaplin was born in London on the sixteenth of April, [[1889||eighteen eighty-nine]]."),
    ("Jego rodzice występowali w [[music hallach||mjuzik holach]].", "His parents performed in music halls."),
    ("Jako dziecko trafił do domu pracy i do szkoły dla ubogich dzieci.", "As a child he ended up in a workhouse and in a school for poor children."),
    ("Ten portret ze studia w Manchesterze pochodzi z około [[1910||tysiąc dziewięćset dziesiątego]] roku.", "This portrait from a Manchester studio dates from around [[1910||nineteen ten]]."),
    ("[[Chaplin||Czaplin]] ma dwadzieścia lub dwadzieścia jeden lat.", "Chaplin is twenty or twenty-one."),
    ("Występuje wtedy w trupie [[Freda Karno||Freda Karno]].", "He is then performing in Fred [[Karno's||Kar-noh's]] troupe."),
    ("W [[1912||tysiąc dziewięćset dwunastym]] roku jedzie z nią po raz drugi do Ameryki.", "In [[1912||nineteen twelve]] he goes with it to America for the second time."),
    ("Ten portret w kolorze sepii zrobiono w Nowym Jorku.", "This sepia portrait was made in New York."),
    ("Ma dwadzieścia dwa lub dwadzieścia trzy lata.", "He is twenty-two or twenty-three."),
    ("W [[1914||tysiąc dziewięćset czternastym]] roku zadebiutował przed kamerą w studiu [[Keystone||Kiston]].", "In [[1914||nineteen fourteen]] he made his screen debut at the Keystone studio."),
    ("Wtedy też pojawił się po raz pierwszy jako Włóczęga.", "That was also when he first appeared as the Tramp."),
    ("Ten Włóczęga z [[1915||tysiąc dziewięćset piętnastego]] roku ma dwadzieścia pięć lub dwadzieścia sześć lat.", "This Tramp from [[1915||nineteen fifteen]] is twenty-five or twenty-six."),
    ("W [[1915||tysiąc dziewięćset piętnastym]] roku kręcił już dla studia [[Essanay||Esanaj]], za tysiąc dwieście pięćdziesiąt dolarów tygodniowo.", "In [[1915||nineteen fifteen]] he was already shooting for the [[Essanay||Ess-uh-nay]] studio, for one thousand two hundred and fifty dollars a week."),
    ("Na zdjęciu agencji [[Bain||Bejn]] siedzi przy biurku.", "In the Bain agency photo he sits at a desk."),
    ("W [[1916||tysiąc dziewięćset szesnastym]] roku zarabiał w studiu [[Mutual||Mjutuał]] sześćset siedemdziesiąt tysięcy dolarów rocznie.", "In [[1916||nineteen sixteen]] he earned six hundred and seventy thousand dollars a year at the Mutual studio."),
    ("Należał do najlepiej opłacanych ludzi na świecie.", "He was among the best-paid people in the world."),
    ("Na portrecie z około [[1916||tysiąc dziewięćset szesnastego]] roku ma dwadzieścia sześć lub dwadzieścia siedem lat.", "In this portrait from around [[1916||nineteen sixteen]] he is twenty-six or twenty-seven."),
 ], shots=[("s00", [0, 1, 2], "in"), ("s00#2", [3, 4], "out"), ("s01", [5, 6, 7, 8], "in"), ("s02", [9, 10, 11], "in"), ("s03", [12, 13], "in"), ("s04", [14, 15, 16], "out")]),
 dict(id="c2", n=2, name=("29–36 lat", "Ages 29–36"), pairs=[
    ("W [[1919||tysiąc dziewięćset dziewiętnastym]] roku założył z trojgiem innych twórców wytwórnię [[United Artists||Junajted Artists]].", "In [[1919||nineteen nineteen]] he founded the United Artists studio with three other filmmakers."),
    ("Siedzi przy stole, a za nim stoją między innymi [[Griffith||Griffit]], [[Pickford||Pikford]] i [[Fairbanks||Ferbenks]].", "He sits at the table, and behind him stand, among others, Griffith, Pickford and Fairbanks."),
    ("Ma dwadzieścia dziewięć lub trzydzieści lat.", "He is twenty-nine or thirty."),
    ("Jego film [[„Brzdąc”||Bżdonc]] wchodzi na ekrany w [[1921||tysiąc dziewięćset dwudziestym pierwszym]] roku.", "His film [[“The Kid”||The Kid]] comes out in [[1921||nineteen twenty-one]]."),
    ("Na zdjęciu z planu [[Fairbanksa||Ferbenksa]] patrzy, jak [[Fairbanks||Ferbenks]] gra w szachy z dziecięcym mistrzem, [[Samuelem Reshevskym||Samuelem Reszewskim]].", "In this photo from Fairbanks's film set he watches Fairbanks play chess with the child prodigy [[Samuel Reshevsky||Samuel Reh-shef-skee]]."),
    ("[[Chaplin||Czaplin]], w środku, ma trzydzieści jeden lub trzydzieści dwa lata.", "Chaplin, in the middle, is thirty-one or thirty-two."),
    ("Ten portret z [[1922||tysiąc dziewięćset dwudziestego drugiego]] roku wydrukowano z podpisem: jego najnowsze zdjęcie.", "This portrait from [[1922||nineteen twenty-two]] was printed with the caption: his latest photograph."),
    ("Ma trzydzieści dwa lub trzydzieści trzy lata.", "He is thirty-two or thirty-three."),
    ("W [[1925||tysiąc dziewięćset dwudziestym piątym]] roku wchodzi do kin [[„Gorączka złota”||Gorączka złota]].", "In [[1925||nineteen twenty-five]] [[“The Gold Rush”||The Gold Rush]] reaches cinemas."),
    ("Na tym zdjęciu z planu obsługuje kamerę.", "In this photo from the set he operates a camera."),
    ("Powstało między [[1924||tysiąc dziewięćset dwudziestym czwartym]] a [[1925||tysiąc dziewięćset dwudziestym piątym]] rokiem, więc ma trzydzieści cztery, trzydzieści pięć lub trzydzieści sześć lat.", "It was taken between [[1924||nineteen twenty-four]] and [[1925||nineteen twenty-five]], so he is thirty-four, thirty-five or thirty-six."),
 ], shots=[("s05", [0, 1, 2], "in"), ("s06", [3, 4, 5], "in"), ("s07", [6, 7], "out"), ("s08", [8, 9, 10], "in")]),
 dict(id="c3", n=3, name=("39–46 lat", "Ages 39–46"), pairs=[
    ("W [[1929||tysiąc dziewięćset dwudziestym dziewiątym]] roku odwiedza go w Hollywood [[Winston Churchill||Łinston Czerczil]].", "In [[1929||nineteen twenty-nine]] Winston Churchill visits him in Hollywood."),
    ("[[Chaplin||Czaplin]] stoi w białym stroju, z założonymi rękami.", "Chaplin stands in a white sweater, arms folded."),
    ("Ma trzydzieści dziewięć lub czterdzieści lat.", "He is thirty-nine or forty."),
    ("W [[1931||tysiąc dziewięćset trzydziestym pierwszym]] roku wchodzą na ekrany jego [[„Światła wielkiego miasta”||Światła wielkiego miasta]].", "In [[1931||nineteen thirty-one]] his [[“City Lights”||City Lights]] reaches cinemas."),
    ("Na premierze w Los Angeles towarzyszy mu [[Albert Einstein||Albert Ajnsztajn]].", "At the [[Los Angeles||Loss An-juh-liss]] premiere he is accompanied by Albert Einstein."),
    ("[[Einstein||Ajnsztajn]] podobno powiedział, że w Hollywood chce poznać tylko [[Chaplina||Czaplina]].", "Einstein reportedly said that Chaplin was the only person in Hollywood he wanted to meet."),
    ("[[Chaplin||Czaplin]] ma czterdzieści jeden lub czterdzieści dwa lata.", "Chaplin is forty-one or forty-two."),
    ("We wrześniu [[1931||tysiąc dziewięćset trzydziestego pierwszego]] roku spotyka w Londynie, w dzielnicy [[Canning Town||Kaning Tałn]], [[Mahatmę Gandhiego||Mahatmę Gandiego]].", "In September [[1931||nineteen thirty-one]] he meets Mahatma Gandhi in London's Canning Town."),
    ("Po prawej stoi poetka i działaczka [[Sarojini Naidu||Sarodżini Najdu]].", "On the right stands the poet and activist [[Sarojini Naidu||Sa-ro-jee-nee Nye-doo]]."),
    ("[[Chaplin||Czaplin]] ma czterdzieści dwa lata.", "Chaplin is forty-two."),
    ("We wrześniu [[1935||tysiąc dziewięćset trzydziestego piątego]] roku do Ameryki przyjeżdża producent [[Alexander Korda||Aleksander Korda]].", "In September [[1935||nineteen thirty-five]] the producer Alexander Korda comes to America."),
    ("Rozmawia z udziałowcami [[United Artists||Junajted Artists]]: [[Goldwynem||Goldwinem]], [[Mary Pickford||Meri Pikford]] i [[Chaplinem||Czaplinem]].", "He meets the United Artists partners: Goldwyn, Mary Pickford and Chaplin."),
    ("[[Chaplin||Czaplin]] jest czwarty od lewej i ma czterdzieści sześć lat.", "Chaplin is fourth from the left, and he is forty-six."),
 ], shots=[("s09", [0, 1, 2], "in"), ("s10", [3, 4, 5, 6], "in"), ("s11", [7, 8, 9], "in"), ("s12", [10, 11, 12], "out")]),
 dict(id="c4", n=4, name=("52–82 lata", "Ages 52–82"), pairs=[
    ("W [[1940||tysiąc dziewięćset czterdziestym]] roku wchodzi na ekrany [[„Dyktator”||Dyktator]], jego pierwszy w pełni dźwiękowy film.", "In [[1940||nineteen forty]] [[“The Great Dictator”||The Great Dictator]] reaches cinemas, his first full sound film."),
    ("Na zdjęciu z dwudziestego września [[1941||tysiąc dziewięćset czterdziestego pierwszego]] roku jest z [[Orsonem Wellesem||Orsonem Łelsem]] i [[Dolores del Río||Dolores del Rio]].", "In the photo from the twentieth of September, [[1941||nineteen forty-one]], he is with Orson Welles and [[Dolores||Doh-lor-ess]] del Río."),
    ("[[Chaplin||Czaplin]] ma pięćdziesiąt dwa lata.", "Chaplin is fifty-two."),
    ("Szóstego stycznia [[1945||tysiąc dziewięćset czterdziestego piątego]] roku siedzi na sali sądowej w Los Angeles.", "On the sixth of January, [[1945||nineteen forty-five]], he sits in a [[Los Angeles||Loss An-juh-liss]] courtroom."),
    ("Aktorka [[Joan Barry||Dżoun Bari]] twierdzi, że jest ojcem jej córki.", "The actress Joan Barry claims that he is the father of her daughter."),
    ("Badania krwi wykluczały jego ojcostwo, ale sąd ich nie dopuścił.", "Tests of his blood ruled out his fatherhood, but the court would not admit them."),
    ("W kwietniu ława przysięgłych uznała go za ojca.", "In April a jury declared him the father."),
    ("Musiał płacić na dziecko do jego dwudziestych pierwszych urodzin.", "He had to pay child support until she turned twenty-one."),
    ("[[Chaplin||Czaplin]] ma pięćdziesiąt pięć lat.", "Chaplin is fifty-five."),
    ("We wrześniu [[1952||tysiąc dziewięćset pięćdziesiątego drugiego]] roku płynął do Londynu na premierę [[„Świateł rampy”||Świateł rampy]].", "In September [[1952||nineteen fifty-two]] he sailed to London for the premiere of [[“Limelight”||Limelight]]."),
    ("Gdy był na morzu, unieważniono mu pozwolenie na powrót do Stanów Zjednoczonych.", "While he was at sea, his permit to return to the United States was revoked."),
    ("Osiadł w Szwajcarii, w miejscowości [[Corsier-sur-Vevey||Korsje sir Wewe]].", "He settled in Switzerland, in the town of [[Corsier-sur-Vevey||Kor-syay sur Vuh-vay]]."),
    ("W czerwcu [[1965||tysiąc dziewięćset sześćdziesiątego piątego]] roku przyleciał do Holandii po [[Nagrodę Erazma||Nagrodę Erazma]], którą dzielił z [[Bergmanem||Bergmanem]].", "In June [[1965||nineteen sixty-five]] he flew to the Netherlands for the Erasmus Prize, which he shared with Bergman."),
    ("Na zdjęciu macha, a obok uśmiecha się jego żona, [[Oona||Una]].", "In the photo he waves, and next to him his wife, [[Oona||Oo-nuh]], smiles."),
    ("Ma siedemdziesiąt sześć lat.", "He is seventy-six."),
    ("Do Stanów Zjednoczonych wrócił po dwudziestu latach, w kwietniu [[1972||tysiąc dziewięćset siedemdziesiątego drugiego]] roku.", "He returned to the United States after twenty years, in April [[1972||nineteen seventy-two]]."),
    ("Na zdjęciu z przylotu do Los Angeles pozdrawia tłum, razem z żoną.", "In the photo from his arrival in [[Los Angeles||Loss An-juh-liss]] he waves to the crowd, together with [[Oona||Oo-nuh]]."),
    ("Dwa dni później dostał honorowego Oscara.", "Two days later he received an honorary Oscar."),
    ("Publiczność biła mu brawo na stojąco przez dwanaście minut.", "The audience gave him a standing ovation lasting twelve minutes."),
    ("Ma osiemdziesiąt dwa lata.", "He is eighty-two."),
 ], shots=[("s13", [0, 1, 2], "in"), ("s14", [3, 4, 5], "in"), ("s14#2", [6, 7, 8], "tin"), ("s15", [9, 10, 11], "in"), ("s15#2", [12, 13, 14], "tin"), ("s16", [15, 16, 17], "in"), ("s16#2", [18, 19], "tin")]),
]
OUTRO = [
    ("Stwierdzono jego zgon w Boże Narodzenie [[1977||tysiąc dziewięćset siedemdziesiątego siódmego]] roku, w Szwajcarii.", "He died on Christmas Day, [[1977||nineteen seventy-seven]], in Switzerland."),
    ("Miał osiemdziesiąt osiem lat.", "He was eighty-eight."),
    ("Brakuje tu zdjęć z lat od [[1934||tysiąc dziewięćset trzydziestego czwartego]] do [[1940||tysiąc dziewięćset czterdziestego]], od [[1946||tysiąc dziewięćset czterdziestego szóstego]] do [[1964||tysiąc dziewięćset sześćdziesiątego czwartego]] i od [[1966||tysiąc dziewięćset sześćdziesiątego szóstego]] do [[1971||tysiąc dziewięćset siedemdziesiątego pierwszego]].", "There are no photos here from [[1934||nineteen thirty-four]] to [[1940||nineteen forty]], from [[1946||nineteen forty-six]] to [[1964||nineteen sixty-four]], and from [[1966||nineteen sixty-six]] to [[1971||nineteen seventy-one]]."),
    ("Które zdjęcie pokazuje według ciebie prawdziwego [[Chaplina||Czaplina]]: człowieka czy [[Włóczęgę||Włuczęgę]]?", "Which photo shows the real Chaplin, in your view: the man or the Tramp?"),
]
OUTRO_SHOTS = [("s16", [0, 1], "out"), ("s00", [2, 3], "in")]
LANGS = ("pl", "en")

SOURCES = ["Wikipedia: Charlie Chaplin (en.wikipedia.org/wiki/Charlie_Chaplin); Biography.com and PBS: biografie Chaplina (data urodzenia, dzieciństwo, Karno, Keystone, Essanay, Mutual, United Artists)",
           "EBSCO Research Starters: Actor Charles Chaplin Is Sued for Paternity (ebsco.com/research-starters/law/actor-charles-chaplin-sued-paternity)",
           "Mental Floss: How Charlie Chaplin Changed Paternity Laws in America (mentalfloss.com/article/63158/how-charlie-chaplin-changed-paternity-laws-america)",
           "Papers Past: Waikato Times 5.01.1945, Gisborne Herald 6.01.1945 (brak werdyktu w pierwszym procesie) (paperspast.natlib.govt.nz)",
           "Wikipedia: Joan Barry (American actress) (en.wikipedia.org/wiki/Joan_Barry_(American_actress))",
           "Praemium Erasmianum: Sir Charles S. Chaplin, Laureate Erasmus Prize 1965 (erasmusprijs.org/en/laureates/sir-charles-s-chaplin/)",
           "Wikipedia: 44th Academy Awards (en.wikipedia.org/wiki/44th_Academy_Awards); TIME (content.time.com); Today in CLH: 1972 April 10 (todayinclh.com/?p=1766)",
           "Far Out Magazine: Who had the longest standing ovation at the Oscars? (faroutmagazine.co.uk) — cofnięcie pozwolenia na powrót, wrzesień 1952",
           "Wikimedia Commons: opisy i daty plików (strony wymienione w CREDITS)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Wikipedia, Biography.com, PBS, EBSCO, Mental Floss, Papers Past, Praemium Erasmianum, Wikipedia (Academy Awards), TIME"
TITLE = ("Charlie Chaplin: od 20 do 82 lat", "Charlie Chaplin: from 20 to 82")
H1 = TITLE
HEAD = ("Charlie Chaplin w wieku od 20 do 82 lat: cztery etapy na siedemnastu fotografiach z Wikimedia Commons (domena publiczna, CC0, CC BY). Każde zdjęcie ma datę i wiek; przy większości znany jest tylko rok, więc podano dwa możliwe wieki. W filmie nie ma zdjęć z lat 1934–1940, 1946–1964 i 1966–1971, o czym lektor mówi wprost.",
        "Charlie Chaplin from age 20 to 82: four stages told with seventeen photographs from Wikimedia Commons (public domain, CC0, CC BY). Each photo shows its date and his age; for most only the year is known, so two possible ages are given. The film has no photos from 1934–1940, 1946–1964 and 1966–1971, and the narrator says so openly.")
CHECKED = "27.12.2026"
OUTNAME = "charlie_chaplin"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
