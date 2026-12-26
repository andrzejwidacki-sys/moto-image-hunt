"""Film #23 — „Franklin D. Roosevelt: od dziecka do 63 lat” (PL + EN). Własny montaż ze zdjęć z Wikimedia Commons (wolne licencje).
Fakty (otwarte 25–26.12.2026): FDR Library (biografia, edukacja, ślub 1905, dzieci), NPS (urodzenie, Groton, Harvard, Columbia, polio, wózek),
History.com (jedyne dziecko, „Hyde Park centrum świata”, pierwsza pogadanka 12.03.1933, 30 pogadanek, wybory 1944, 82 dni kadencji),
Miller Center (Groton, śmierć w Warm Springs podczas pozowania do portretu), FDR Library blog (1920, 1924, Casablanca), archives.gov (wybory 1920),
history.state.gov (Teheran 28.11–1.12.1943), worldhistory.org (pierwsze spotkanie Wielkiej Trójki). Daty zdjęć i opisy — z metadanych plików na Commons.
Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Franklin D. Roosevelt"
BORN = (1882, 1, 30)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

PORTRAITS = set()   # wszystkie obrazy to fotografie
CHIP = {
    "s00": ("1886 · 3–4 lata", "1886 · age 3–4"),
    "s01": ("1887 · 4–5 lat", "1887 · age 4–5"),
    "s02": ("1889 · 6–7 lat", "1889 · age 6–7"),
    "s03": ("kwiecień 1895 · 12–13 lat", "April 1895 · age 12–13"),
    "s04": ("1897 · 14–15 lat", "1897 · age 14–15"),
    "s05": ("1907 · 24–25 lat", "1907 · age 24–25"),
    "s06": ("1913 · 30–31 lat", "1913 · age 30–31"),
    "s07": ("1917 · 34–35 lat", "1917 · age 34–35"),
    "s08": ("1920 · 37–38 lat", "1920 · age 37–38"),
    "s09": ("1924 · 42 lata", "1924 · age 42"),
    "s10": ("1930 · 47–48 lat", "1930 · age 47–48"),
    "s11": ("12 marca 1933 · 51 lat", "12 Mar 1933 · age 51"),
    "s12": ("1933 · 51 lat", "1933 · age 51"),
    "s13": ("styczeń 1943 · 60 lat", "Jan 1943 · age 60"),
    "s14": ("Teheran 1943 · 61 lat", "Tehran 1943 · age 61"),
    "s15": ("22 sierpnia 1944 · 62 lata", "22 Aug 1944 · age 62"),
    "s16": ("kwiecień 1945 · 63 lata", "April 1945 · age 63"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten chłopiec w [[Hyde Parku||Hajd Parku]] ma trzy lub cztery lata.", "This boy in Hyde Park is three or four."),
    ("Ten mężczyzna przy mikrofonie ma pięćdziesiąt jeden.", "This man at the microphone is fifty-one."),
    ("A ten, który siedzi obok Stalina, ma sześćdziesiąt jeden.", "And this one, sitting next to Stalin, is sixty-one."),
    ("Tu, w Warm Springs, ma sześćdziesiąt trzy lata i kilka dni życia przed sobą.", "Here, in Warm Springs, he is sixty-three, with a few days left to live."),
    ("Oto [[Franklin Roosevelt||Franklin Ruzwelt]] na siedemnastu fotografiach.", "Here is [[Franklin Roosevelt||Franklin Roh-zuh-velt]] in seventeen photographs."),
]
HOOK_SHOTS = [("s00", [0], "in"), ("s11", [1], "in"), ("s14", [2], "in"), ("s16", [3], "in"), ("s12", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("3–15 lat", "Ages 3–15"), pairs=[
    ("[[Franklin Roosevelt||Franklin Ruzwelt]] urodził się [[30 stycznia 1882||trzydziestego stycznia tysiąc osiemset osiemdziesiątego drugiego]] roku w [[Hyde Parku||Hajd Parku]], w stanie Nowy Jork.", "[[Franklin Roosevelt||Franklin Roh-zuh-velt]] was born on the thirtieth of January, [[1882||eighteen eighty-two]], in Hyde Park, New York."),
    ("Był jedynym dzieckiem [[Jamesa||Dżejmsa]] i Sary [[Roosevelt||Ruzwelt]].", "He was the only child of James and Sara [[Roosevelt||Roh-zuh-velt]]."),
    ("Na tym zdjęciu z [[1886||tysiąc osiemset osiemdziesiątego szóstego]] roku ma trzy lub cztery lata.", "In this photo from [[1886||eighteen eighty-six]] he is three or four."),
    ("Na zdjęciu z [[1887||tysiąc osiemset osiemdziesiątego siódmego]] roku siedzi obok matki, Sary.", "In the photo from [[1887||eighteen eighty-seven]] he sits next to his mother, Sara."),
    ("Prawie całą edukację odebrał w domu, od rodziców i prywatnych nauczycieli.", "He got almost all of his education at home, from his parents and private tutors."),
    ("Zdjęcie z [[1889||tysiąc osiemset osiemdziesiątego dziewiątego]] roku pokazuje go z psem w [[Hyde Parku||Hajd Parku]].", "The photo from [[1889||eighteen eighty-nine]] shows him with a dog in Hyde Park."),
    ("Później wspominał, że [[Hyde Park||Hajd Park]] był dla niego środkiem świata.", "Later he recalled that Hyde Park was the centre of the world to him."),
    ("W kwietniu [[1895||tysiąc osiemset dziewięćdziesiątego piątego]] roku pozuje z ojcem, [[Jamesem||Dżejmsem]].", "In April [[1895||eighteen ninety-five]] he poses with his father, James."),
    ("Ma dwanaście lub trzynaście lat.", "He is twelve or thirteen."),
    ("W [[1896||tysiąc osiemset dziewięćdziesiątym szóstym]] roku wyjechał do szkoły [[Groton||Grotn]] w stanie [[Massachusetts||Masaczusets]].", "In [[1896||eighteen ninety-six]] he left for the [[Groton||Graw-ton]] School in Massachusetts."),
    ("To formalny portret z [[1897||tysiąc osiemset dziewięćdziesiątego siódmego]] roku.", "This is a formal portrait from [[1897||eighteen ninety-seven]]."),
    ("[[Roosevelt||Ruzwelt]] ma czternaście lub piętnaście lat.", "[[Roosevelt||Roh-zuh-velt]] is fourteen or fifteen."),
 ], shots=[("s00", [0, 1], "in"), ("s00#2", [2], "out"), ("s01", [3, 4], "in"), ("s02", [5, 6], "in"), ("s03", [7, 8], "in"), ("s04", [9, 10, 11], "out")]),
 dict(id="c2", n=2, name=("24–42 lata", "Ages 24–42"), pairs=[
    ("W [[1905||tysiąc dziewięćset piątym]] roku ożenił się z Eleonorą.", "In [[1905||nineteen oh-five]] he married [[Eleanor||El-uh-nor]]."),
    ("To zdjęcie z [[1907||tysiąc dziewięćset siódmego]] roku pokazuje go z żoną, córką Anną i psem w [[Campobello||Kampobelo]].", "This photo from [[1907||nineteen oh-seven]] shows him with his wife, their daughter Anna and a dog in [[Campobello||Kam-poh-bell-oh]]."),
    ("Ma dwadzieścia cztery lub dwadzieścia pięć lat.", "He is twenty-four or twenty-five."),
    ("Od [[1913||tysiąc dziewięćset trzynastego]] roku był zastępcą sekretarza marynarki.", "From [[1913||nineteen thirteen]] he was Assistant Secretary of the Navy."),
    ("Ten portret pochodzi z [[1913||tysiąc dziewięćset trzynastego]] roku.", "This portrait comes from [[1913||nineteen thirteen]]."),
    ("To zdjęcie z [[1917||tysiąc dziewięćset siedemnastego]] roku zrobiono w [[Winthrop||Łintrop]] w stanie [[Maryland||Merylend]].", "This photo from [[1917||nineteen seventeen]] was taken in Winthrop, Maryland."),
    ("Miał trzydzieści cztery lub trzydzieści pięć lat.", "He was thirty-four or thirty-five."),
    ("W [[1920||tysiąc dziewięćset dwudziestym]] roku demokraci wybrali go na kandydata na wiceprezydenta.", "In [[1920||nineteen twenty]] the Democrats chose him as their candidate for vice president."),
    ("Na tym zdjęciu z kampanii gra w golfa, a obok jest [[Louis Howe||Lui Hał]], doradca, który wierzył, że [[Roosevelt||Ruzwelt]] zostanie kiedyś prezydentem.", "In this campaign photo he is golfing, and next to him is [[Louis Howe||Lewis How]], an adviser who believed Roosevelt would one day be president."),
    ("Wybory wygrali [[Warren Harding||Łoren Harding]] i [[Calvin Coolidge||Kalwin Kulidż]].", "The election was won by [[Warren Harding||Warren Harding]] and Calvin Coolidge."),
    ("Latem [[1921||tysiąc dziewięćset dwudziestego pierwszego]] roku zachorował na polio.", "In the summer of [[1921||nineteen twenty-one]] he fell ill with polio."),
    ("Miał trzydzieści dziewięć lat i nigdy nie odzyskał władzy w nogach.", "He was thirty-nine and never regained the use of his legs."),
    ("Na konwencji demokratów w Nowym Jorku w [[1924||tysiąc dziewięćset dwudziestym czwartym]] roku stanął na kulach i zgłosił kandydaturę [[Ala Smitha||Ala Smita]].", "At the Democratic convention in New York in [[1924||nineteen twenty-four]] he stood on crutches and put forward Al Smith."),
    ("To było jego pierwsze duże wystąpienie publiczne po chorobie.", "It was his first major public appearance since the illness."),
 ], shots=[("s05", [0, 1, 2], "in"), ("s06", [3, 4], "in"), ("s07", [5, 6], "out"), ("s08", [7, 8, 9], "in"), ("s09", [10, 11], "in"), ("s09#2", [12, 13], "tin")]),
 dict(id="c3", n=3, name=("47–51 lat", "Ages 47–51"), pairs=[
    ("W [[1928||tysiąc dziewięćset dwudziestym ósmym]] roku został gubernatorem stanu Nowy Jork.", "In [[1928||nineteen twenty-eight]] he became governor of New York."),
    ("To zdjęcie z [[1930||tysiąc dziewięćset trzydziestego]] roku pokazuje go przy biurku w [[Albany||Olbani]].", "This photo from [[1930||nineteen thirty]] shows him at his desk in Albany."),
    ("Zachowało się bardzo niewiele zdjęć, na których siedzi na wózku.", "Very few photos survive that show him in a wheelchair."),
    ("W listopadzie [[1932||tysiąc dziewięćset trzydziestego drugiego]] roku został wybrany na prezydenta.", "In November [[1932||nineteen thirty-two]] he was elected president."),
    ("Objął urząd [[4 marca 1933||czwartego marca tysiąc dziewięćset trzydziestego trzeciego]] roku.", "He took office on the fourth of March, [[1933||nineteen thirty-three]]."),
    ("Osiem dni później, dwunastego marca, przemawia do Amerykanów w radiu.", "Eight days later, on the twelfth of March, he speaks to Americans on the radio."),
    ("To jego pierwsza pogadanka przy kominku, o kryzysie bankowym.", "It is his first fireside chat, about the banking crisis."),
    ("Do [[1944||tysiąc dziewięćset czterdziestego czwartego]] roku wygłosił ich trzydzieści.", "By [[1944||nineteen forty-four]] he had given thirty of them."),
    ("Ten portret pochodzi z [[1933||tysiąc dziewięćset trzydziestego trzeciego]] roku.", "This portrait comes from [[1933||nineteen thirty-three]]."),
    ("[[Roosevelt||Ruzwelt]] ma pięćdziesiąt jeden lat.", "[[Roosevelt||Roh-zuh-velt]] is fifty-one."),
 ], shots=[("s10", [0, 1, 2], "in"), ("s11", [3, 4], "in"), ("s11#2", [5, 6], "out"), ("s12", [7, 8, 9], "out")]),
 dict(id="c4", n=4, name=("60–63 lata", "Ages 60–63"), pairs=[
    ("W styczniu [[1943||tysiąc dziewięćset czterdziestego trzeciego]] roku poleciał do [[Casablanki||Kazablanki]] na konferencję z [[Churchillem||Czerczilem]].", "In January [[1943||nineteen forty-three]] he flew to Casablanca for a conference with Churchill."),
    ("Był pierwszym prezydentem, który w trakcie kadencji poleciał samolotem.", "He was the first president to fly in an aeroplane while in office."),
    ("Na tym zdjęciu przegląda z [[jeepa||dżipa]] amerykańskie wojska.", "In this photo he reviews American troops from a jeep."),
    ("Pod koniec listopada [[1943||tysiąc dziewięćset czterdziestego trzeciego]] roku spotkał w Teheranie Stalina i [[Churchilla||Czerczila]].", "In late November [[1943||nineteen forty-three]] he met Stalin and Churchill in [[Tehran||Teh-ran]]."),
    ("Po raz pierwszy cała trójka była razem w jednym miejscu.", "It was the first time all three were in one place."),
    ("Na zdjęciu siedzi obok Stalina.", "In the photo he sits next to Stalin."),
    ("Ten kolorowy portret do kampanii wykonał fotograf [[Leon Perskie||Leon Pierski]], dwudziestego drugiego sierpnia [[1944||tysiąc dziewięćset czterdziestego czwartego]] roku.", "[[Leon Perskie||Leon Per-skee]] made this colour campaign portrait on the twenty-second of August, [[1944||nineteen forty-four]]."),
    ("W listopadzie został wybrany po raz czwarty, jako jedyny w historii Stanów Zjednoczonych.", "In November he was elected for the fourth time, the only president in American history to be."),
    ("Wiosną [[1945||tysiąc dziewięćset czterdziestego piątego]] roku pojechał odpocząć do Warm Springs w stanie [[Georgia||Dżordżia]].", "In the spring of [[1945||nineteen forty-five]] he went to rest in Warm Springs, Georgia."),
    ("To zdjęcie zrobiła mu przyjaciółka, [[Margaret Suckley||Margaret Sakli]], kilka dni przed jego zgonem.", "His friend [[Margaret Suckley||Margaret Suck-lee]] took this photo a few days before his death."),
    ("Dwunastego kwietnia, podczas pozowania do portretu, stracił przytomność.", "On the twelfth of April, while sitting for a portrait, he lost consciousness."),
 ], shots=[("s13", [0, 1, 2], "in"), ("s14", [3, 4, 5], "in"), ("s15", [6, 7], "out"), ("s16", [8, 9, 10], "tin")]),
]
OUTRO = [
    ("Stwierdzono krwotok mózgowy i zgon w wieku sześćdziesięciu trzech lat.", "A cerebral haemorrhage was diagnosed, and he died at the age of sixty-three."),
    ("Dopiero osiemdziesiąt dwa dni wcześniej rozpoczął czwartą kadencję.", "Only eighty-two days earlier he had begun his fourth term."),
    ("W tym filmie nie ma zdjęć z lat od [[1934||tysiąc dziewięćset trzydziestego czwartego]] do [[1942||tysiąc dziewięćset czterdziestego drugiego]].", "This film has no photos from the years [[1934||nineteen thirty-four]] to [[1942||nineteen forty-two]]."),
    ("Które zdjęcie pokazuje według ciebie prawdziwego [[Roosevelta||Ruzwelta]]?", "Which photo shows the real [[Roosevelt||Roh-zuh-velt]], in your view?"),
]
OUTRO_SHOTS = [("s16", [0, 1], "out"), ("s00", [2, 3], "in")]
LANGS = ("pl", "en")

SOURCES = ["FDR Presidential Library: FDR Biography, The Early Years (fdrlibrary.org/fdr-biography)",
           "National Park Service: Franklin D. Roosevelt (nps.gov/hofr/learn/historyculture/franklindroosevelt.htm)",
           "History.com: FDR's childhood and early life (history.com/news/fdr-childhood-early-life)",
           "Miller Center: Life Before the Presidency (millercenter.org/node/312); Death of the President (millercenter.org/president/fdroosevelt/death-of-the-president)",
           "NPS: A Fresh Look at FDR's Wheelchairs (nps.gov/hofr/blogs/a-fresh-look-at-fdrs-wheelchairs-on-international-wheelchair-day.htm)",
           "FDR Library blog: The Good Luck Charm, the 1920 Democratic National Convention (fdr.blogs.archives.gov/2020/06/30/the-good-luck-charm-franklin-d-roosevelt-and-the-1920-democratic-national-convention/)",
           "National Archives: 1920 Electoral College results (archives.gov/electoral-college/1920)",
           "U.S. Department of State, Office of the Historian: Tehran Conference (history.state.gov/milestones/1937-1945/tehran-conf)",
           "World History Encyclopedia: Tehran Conference (worldhistory.org/Tehran_Conference/)",
           "History.com: FDR wins unprecedented fourth term (history.com/this-day-in-history/november-7/fdr-wins-unprecedented-fourth-term); FDR's health in his final term (history.com/articles/franklin-d-roosevelt-health-final-term)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "FDR Library, NPS, History.com, Miller Center, FDR Library blog, archives.gov, State Dept. Historian"
TITLE = ("Franklin D. Roosevelt: od dziecka do 63 lat", "Franklin D. Roosevelt: from childhood to age 63")
H1 = TITLE
HEAD = ("Franklin D. Roosevelt w wieku od 3–4 do 63 lat: cztery etapy na siedemnastu fotografiach z Wikimedia Commons (domena publiczna, CC BY). Każde zdjęcie ma datę i wiek; przy większości znany jest tylko rok, więc podano dwa możliwe wieki. W filmie nie ma zdjęć z lat 1934–1942, o czym lektor mówi wprost.",
        "Franklin D. Roosevelt from age 3–4 to 63: four stages told with seventeen photographs from Wikimedia Commons (public domain, CC BY). Each photo shows its date and his age; for most only the year is known, so two possible ages are given. The film has no photos from 1934–1942, and the narrator says so openly.")
CHECKED = "26.12.2026"
OUTNAME = "franklin_roosevelt"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
