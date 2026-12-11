"""Film #14 — „Winston Churchill: od 7 do 78 lat” (PL + EN). Własny montaż ze zdjęć Wikimedia Commons (domena publiczna / CC0).
Fakty: Britannica (britannica.com/biography/Winston-Churchill), Churchill Archive Centre (archives.chu.cam.ac.uk/?p=2963),
International Churchill Society (winstonchurchill.org), National Army Museum, Nobel Prize (nobelprize.org), otwarte 10.12.2026;
opisy zdarzeń na zdjęciach — z opisów plików na Commons. Składnia [[napis||mowa]] jak w data8–data11."""
import re

PERSON = "Winston Churchill"
BORN = (1874, 11, 30)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku na zdjęciu: pid -> (pl, en); wiek liczony od 30.11.1874 (daty z metadanych plików na Commons)
CHIP = {
    "s00": ("1881 · 6–7 lat", "1881 · age 6–7"),
    "s01": ("1889 · 14–15 lat", "1889 · age 14–15"),
    "s02": ("luty 1895 · 20 lat", "Feb 1895 · age 20"),
    "s03": ("listopad 1899 · 24 lata", "Nov 1899 · age 24"),
    "s04": ("grudzień 1899 · 25 lat", "Dec 1899 · age 25"),
    "s05": ("1900 · 25–26 lat", "1900 · age 25–26"),
    "s06": ("1904 · 29–30 lat", "1904 · age 29–30"),
    "s08": ("16 września 1914 · 39 lat", "16 Sept 1914 · age 39"),
    "s09": ("25 czerwca 1913 · 38 lat", "25 June 1913 · age 38"),
    "s10": ("1940 · 65–66 lat", "1940 · age 65–66"),
    "s11": ("4 grudnia 1942 · 68 lat", "4 Dec 1942 · age 68"),
    "s12": ("26 sierpnia 1944 · 69 lat", "26 Aug 1944 · age 69"),
    "s13": ("8 maja 1945 · 70 lat", "8 May 1945 · age 70"),
    "s14": ("10 maja 1946 · 71 lat", "10 May 1946 · age 71"),
    "s15": ("8 maja 1948 · 73 lata", "8 May 1948 · age 73"),
    "s16": ("2 czerwca 1953 · 78 lat", "2 June 1953 · age 78"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten chłopiec w białym ubranku ma około siedmiu lat.", "This boy in a sailor suit is about seven."),
    ("Ten oficer ma dwadzieścia lat.", "This officer is twenty."),
    ("Ten siedemdziesięcioletni mężczyzna macha tłumowi w dniu zakończenia wojny w Europie.", "This seventy-year-old waves to the crowd on the day the war in Europe ended."),
    ("To wciąż ten sam [[Winston Churchill||Łinston Czerczyl]].", "It is still the same Winston Churchill."),
    ("Oto jego droga od siedmiu do siedemdziesięciu ośmiu lat.", "Here is his path from seven to seventy-eight."),
]
HOOK_SHOTS = [("s00", [0], "in"), ("s02", [1], "in"), ("s13", [2], "in"), ("s00#2", [3], "tin"), ("s10", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("6–15 lat", "Ages 6–15"), pairs=[
    ("Urodził się [[30 listopada 1874||trzydziestego listopada tysiąc osiemset siedemdziesiątego czwartego roku]] w pałacu [[Blenheim||Blenim]].", "He was born on [[30 November 1874||the thirtieth of November, eighteen seventy-four]] at Blenheim Palace."),
    ("Przyszedł na świat przedwcześnie.", "He was born prematurely."),
    ("Jego ojciec był lordem, a matka Amerykanką z Brooklynu.", "His father was a lord and his mother an American from Brooklyn."),
    ("Tak wyglądał w [[1881||tysiąc osiemset osiemdziesiątym pierwszym]] roku, w wieku sześciu lub siedmiu lat.", "This is how he looked in [[1881||eighteen eighty-one]], at six or seven."),
    ("Dzieciństwo miał nieszczęśliwe i zaniedbane.", "His childhood was unhappy and neglected."),
    ("Najwięcej uczucia dawała mu niania, pani Everest.", "His nurse, Mrs Everest, gave him the most affection."),
    ("W szkole w [[Harrow||Harou]] szło mu słabo, więc ojciec wybrał dla niego karierę wojskową.", "At Harrow School he did poorly, so his father chose an army career for him."),
    ("To zdjęcie z [[1889||tysiąc osiemset osiemdziesiątego dziewiątego]] roku pokazuje go z matką i bratem Johnem.", "This photo from [[1889||eighteen eighty-nine]] shows him with his mother and his brother John."),
    ("Miał wtedy czternaście lub piętnaście lat.", "He was then fourteen or fifteen."),
 ], shots=[("s00", [0, 1, 2], "in"), ("s00#2", [3, 4], "tin"), ("s01", [5, 6], "in"), ("s01#2", [7, 8], "tin")]),
 dict(id="c2", n=2, name=("20–25 lat", "Ages 20–25"), pairs=[
    ("Tu ma dwadzieścia lat i mundur oficera czwartego pułku huzarów.", "Here he is twenty, in the uniform of an officer of the Fourth Hussars."),
    ("Do akademii [[Sandhurst||Sandherst]] dostał się za trzecim podejściem.", "He got into the Sandhurst academy on his third attempt."),
    ("Ukończył ją jako dwudziesty w klasie stu trzydziestu kadetów.", "He graduated twentieth in a class of one hundred and thirty."),
    ("Oficerski stopień dostał w lutym [[1895||tysiąc osiemset dziewięćdziesiątego piątego]] roku, niespełna miesiąc po śmierci ojca.", "He was commissioned in February [[1895||eighteen ninety-five]], less than a month after his father's death."),
    ("W [[1899||tysiąc osiemset dziewięćdziesiątym dziewiątym]] roku pojechał do Afryki Południowej jako korespondent wojenny.", "In [[1899||eighteen ninety-nine]] he went to South Africa as a war correspondent."),
    ("[[15 listopada||Piętnastego listopada]] Burowie zaatakowali pociąg pancerny i wzięli go do niewoli.", "On [[15 November||the fifteenth of November]] the Boers ambushed an armoured train and took him prisoner."),
    ("Po miesiącu uciekł, a za jego głowę wyznaczono nagrodę dwudziestu pięciu funtów.", "After a month he escaped, and a reward of twenty-five pounds was put on his head."),
    ("Tu wysiada ze statku w Durbanie po ucieczce.", "Here he steps off a steamer in Durban after his escape."),
    ("Ucieczka uczyniła go znanym na całym świecie.", "The escape made him famous around the world."),
    ("W [[1900||tysiąc dziewięćsetnym]] roku wygrał wybory do parlamentu w [[Oldham||Oldam]].", "In [[1900||nineteen hundred]] he won a seat in Parliament for Oldham."),
    ("Miał wtedy dwadzieścia pięć lat.", "He was twenty-five."),
 ], shots=[("s02", [0, 1], "in"), ("s02#2", [2, 3], "tin"), ("s03", [4, 5], "in"), ("s04", [6, 7, 8], "in"), ("s05", [9, 10], "in")]),
 dict(id="c3", n=3, name=("29–39 lat", "Ages 29–39"), pairs=[
    ("W [[1904||tysiąc dziewięćset czwartym]] roku zmienił partię.", "In [[1904||nineteen oh four]] he changed parties."),
    ("Z konserwatysty został liberałem, bo sprzeciwiał się polityce celnej swojej partii.", "He went from Conservative to Liberal because he opposed his party's tariff policy."),
    ("W [[1908||tysiąc dziewięćset ósmym]] roku ożenił się z [[Clementine Hozier||Klementyn Hozjer]].", "In [[1908||nineteen oh eight]] he married Clementine Hozier."),
    ("Dwa lata później został ministrem spraw wewnętrznych.", "Two years later he became Home Secretary."),
    ("W [[1911||tysiąc dziewięćset jedenastym]] roku objął Admiralicję.", "In [[1911||nineteen eleven]] he took over the Admiralty."),
    ("Tu jest w czerwcu [[1913||tysiąc dziewięćset trzynastego]] roku, w galowym mundurze.", "Here he is in June [[1913||nineteen thirteen]], in full dress uniform."),
    ("A tu we wrześniu [[1914||tysiąc dziewięćset czternastego]] roku, w stroju pierwszego lorda Admiralicji, zaraz po wybuchu wojny.", "And here in September [[1914||nineteen fourteen]], in the dress of the First Lord of the Admiralty, just after the war began."),
    ("W maju [[1915||tysiąc dziewięćset piętnastego]] roku ustąpił po nieudanej kampanii pod Gallipoli.", "In May [[1915||nineteen fifteen]] he resigned after the failed Gallipoli campaign."),
    ("Z lat dwudziestych i trzydziestych nie znaleziono wolnych zdjęć dobrej jakości.", "From the nineteen twenties and thirties no good free photos were found."),
 ], shots=[("s06", [0, 1, 2], "in"), ("s09", [3, 4, 5], "in"), ("s08", [6], "in"), ("s08#2", [7, 8], "tin")]),
 dict(id="c4", n=4, name=("65–70 lat", "Ages 65–70"), pairs=[
    ("W maju [[1940||tysiąc dziewięćset czterdziestego]] roku został premierem Wielkiej Brytanii.", "In May [[1940||nineteen forty]] he became prime minister of Britain."),
    ("Miał wtedy sześćdziesiąt pięć lat.", "He was sixty-five."),
    ("Tak siedział przy swoim miejscu w sali gabinetowej na [[Downing Street||Dałning Strit]].", "This is how he sat at his seat in the Cabinet Room at Downing Street."),
    ("W grudniu [[1942||tysiąc dziewięćset czterdziestego drugiego]] roku w [[Bradford||Bredford]] pokazał kamerom znak zwycięstwa z cygarem w ustach.", "In December [[1942||nineteen forty-two]], in Bradford, he gave the cameras the victory sign with a cigar in his mouth."),
    ("Ten gest stał się słynny.", "That gesture became famous."),
    ("W sierpniu [[1944||tysiąc dziewięćset czterdziestego czwartego]] roku odwiedził front we Włoszech.", "In August [[1944||nineteen forty-four]] he visited the front in Italy."),
    ("Miał wtedy sześćdziesiąt dziewięć lat.", "He was sixty-nine."),
    ("[[8 maja 1945||Ósmego maja tysiąc dziewięćset czterdziestego piątego roku]] machał z balkonu tłumowi na [[Whitehall||Łajthol]].", "On [[8 May 1945||the eighth of May, nineteen forty-five]], he waved from a balcony to the crowd in Whitehall."),
    ("W lipcu tego samego roku przestał być premierem.", "In July of the same year he stopped being prime minister."),
 ], shots=[("s10", [0, 1, 2], "in"), ("s11", [3, 4], "in"), ("s12", [5, 6], "in"), ("s13", [7, 8], "in")]),
 dict(id="c5", n=5, name=("71–78 lat", "Ages 71–78"), pairs=[
    ("[[5 marca 1946||Piątego marca tysiąc dziewięćset czterdziestego szóstego roku]] wygłosił w Fulton przemówienie o „żelaznej kurtynie”.", "On [[5 March 1946||the fifth of March, nineteen forty-six]], he gave his “Iron Curtain” speech in Fulton."),
    ("Dwa miesiące później odwiedził Holandię.", "Two months later he visited the Netherlands."),
    ("To zdjęcie z [[10 maja||dziesiątego maja]] pokazuje go w klubie Minerva.", "This photo from [[10 May||the tenth of May]] shows him at the Minerva club."),
    ("Tego dnia Amsterdam nadał mu honorowe obywatelstwo.", "That day Amsterdam made him an honorary citizen."),
    ("W maju [[1948||tysiąc dziewięćset czterdziestego ósmego]] roku wrócił tam na zjazd w Hadze.", "In May [[1948||nineteen forty-eight]] he returned for a congress in The Hague."),
    ("W Amsterdamie pokazał tłumowi znak zwycięstwa.", "In Amsterdam he showed the crowd the victory sign."),
    ("W [[1951||tysiąc dziewięćset pięćdziesiątym pierwszym]] roku znów został premierem.", "In [[1951||nineteen fifty-one]] he became prime minister again."),
    ("Tu, na koronacji [[2 czerwca 1953||drugiego czerwca tysiąc dziewięćset pięćdziesiątego trzeciego roku]], siedzi w szatach, a za nim stoją syn i wnuk.", "Here, at the coronation on [[2 June 1953||the second of June, nineteen fifty-three]], he sits in his robes with his son and grandson standing behind him."),
    ("W tym samym roku dostał literacką Nagrodę Nobla.", "That same year he received the Nobel Prize in Literature."),
    ("W [[1955||tysiąc dziewięćset pięćdziesiątym piątym]] roku ustąpił z powodu stanu zdrowia.", "In [[1955||nineteen fifty-five]] he resigned because of ill health."),
    ("Zmarł w styczniu [[1965||tysiąc dziewięćset sześćdziesiątego piątego]] roku, mając dziewięćdziesiąt lat.", "He died in January [[1965||nineteen sixty-five]], at ninety."),
 ], shots=[("s14", [0, 1], "in"), ("s14#2", [2, 3], "tin"), ("s15", [4, 5, 6], "in"), ("s16", [7, 8], "in"), ("s16#2", [9, 10], "tin")]),
]
OUTRO = [
    ("Od chłopca w białym ubranku do premiera w szatach koronacyjnych.", "From a boy in a sailor suit to a prime minister in coronation robes."),
    ("Który z tych etapów zaskoczył cię najbardziej?", "Which of these stages surprised you most?"),
]
OUTRO_SHOTS = [("s00", [0], "tout"), ("s16#3", [1], "tin")]
LANGS = ("pl", "en")

SOURCES = ["Britannica: Winston Churchill (britannica.com/biography/Winston-Churchill)",
           "Churchill Archive Centre: Sir Winston Churchill, a chronology (archives.chu.cam.ac.uk/?p=2963)",
           "International Churchill Society: Who was Churchill? (winstonchurchill.org/life-of-churchill/who-was-churchill/); Autumn 1899, age 24 (winstonchurchill.org/the-life-of-churchill/young-soldier/1896-1900/autumn-1899-age-24/)",
           "National Army Museum: The Boer War, Winston Churchill's great escape (nam.ac.uk/whats-on/boer-war-winston-churchills-great-escape)",
           "Nobel Prize in Literature 1953 (nobelprize.org/prizes/literature/1953/summary/)",
           "Commons — opisy, tytuły i daty plików (strony w CREDITS) / descriptions, titles and dates on the Commons file pages"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Britannica, Churchill Archive Centre, International Churchill Society, National Army Museum, Nobel Prize"
TITLE = ("Winston Churchill: od 7 do 78 lat", "Winston Churchill from 7 to 78")
H1 = ("Winston Churchill: od 7 do 78 lat", "Winston Churchill from 7 to 78")
HEAD = ("Winston Churchill w wieku 6–15, 20–25, 29–39, 65–70 i 71–78 lat: pięć etapów na zdjęciach z Wikimedia Commons (domena publiczna i CC0). Każde zdjęcie ma datę i wiek. Z lat dwudziestych i trzydziestych nie znaleziono wolnych zdjęć dobrej jakości.",
        "Winston Churchill at 6–15, 20–25, 29–39, 65–70 and 71–78: five stages told with photos from Wikimedia Commons (public domain and CC0). Each photo shows its date and his age. No good free photos were found from the 1920s and 1930s.")
CHECKED = "10.12.2026"
OUTNAME = "winston_churchill"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
