"""Film #22 — „Pablo Picasso: od 15 do 72 lat” (PL + EN). Własny montaż ze zdjęć i dwóch portretów z Wikimedia Commons (wolne licencje).
Fakty (otwarte 21.12.2026): Biography.com (urodzenie, ojciec, Barcelona 1895, 1907, Guernica, małżeństwa, zgon), Muzeum Narodowe Katalonii MNAC
(portret Casasa ok. 1900, Paryż, Wystawa Światowa, wiek 19 lat), Frist Art Museum (chronologia: Bateau-Lavoir 1904, 1907, Parada 1917, 1918, 1921,
1937, 1944, 1961, 1973), picasso.fr (gołąb 1949, Sheffield i Warszawa 1950), Hits Radio (Sheffield, listopad 1950), thehistoryofart.org (1944, 1950),
DHM LeMO (1904, 1973). Daty zdjęć i opisy — z metadanych plików na Commons.
Składnia [[napis||mowa]] jak w data15."""
import re

PERSON = "Pablo Picasso"
BORN = (1881, 10, 25)

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

# napis daty i wieku (wiek od 25.10.1881; przy samym roku podajemy dwa możliwe wieki)
PORTRAITS = {"s01", "s05"}     # portrety namalowane/narysowane przez znajomych, nie zdjęcia
CHIP = {
    "s00": ("1896 · 14–15 lat", "1896 · age 14–15"),
    "s01": ("ok. 1900 · 19 lat · portret", "c. 1900 · age 19 · portrait"),
    "s02": ("1904 · 22–23 lata", "1904 · age 22–23"),
    "s03": ("1908 · 26–27 lat", "1908 · age 26–27"),
    "s04": ("lato 1912 · 30 lat", "summer 1912 · age 30"),
    "s05": ("ok. 1915 · 33–34 lata · portret", "c. 1915 · age 33–34 · portrait"),
    "s06": ("sierpień 1916 · 34 lata", "Aug 1916 · age 34"),
    "s07": ("marzec 1917 · 35 lat", "Mar 1917 · age 35"),
    "s08": ("ok. 1923 · 41–42 lata", "c. 1923 · age 41–42"),
    "s09": ("10 grudnia 1946 · 65 lat", "10 Dec 1946 · age 65"),
    "s10": ("11 listopada 1950 · 69 lat", "11 Nov 1950 · age 69"),
    "s11": ("1954 · 72–73 lata", "1954 · age 72–73"),
}
AGE = CHIP

def chip_text(pid, lang):
    return CHIP[base(pid)][0 if lang == "pl" else 1]

HOOK = [
    ("Ten chłopiec w Barcelonie ma czternaście lub piętnaście lat.", "This boy in Barcelona is fourteen or fifteen."),
    ("Ten mężczyzna przed własnym obrazem ma trzydzieści.", "This man in front of his own painting is thirty."),
    ("A ten, który przyjeżdża do Londynu, ma sześćdziesiąt dziewięć.", "And this one, arriving in London, is sixty-nine."),
    ("Tu w pracowni w [[Vallauris||Walloris]] ma już siedemdziesiąt dwa lub trzy lata.", "Here, in his studio in [[Vallauris||Valloris]], he is already seventy-two or seventy-three."),
    ("Oto [[Pablo Picasso||Pablo Pikasso]] na dziesięciu fotografiach i dwóch portretach.", "Here is [[Pablo Picasso||Pablo Pee-kah-so]] in ten photographs and two portraits."),
]
HOOK_SHOTS = [("s00", [0], "in"), ("s04", [1], "in"), ("s10", [2], "in"), ("s11", [3], "tin"), ("s03", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("14–19 lat", "Ages 14–19"), pairs=[
    ("[[Pablo Picasso||Pablo Pikasso]] urodził się [[25 października 1881||dwudziestego piątego października tysiąc osiemset osiemdziesiątego pierwszego]] roku w [[Maladze||Maladze]], w Hiszpanii.", "[[Pablo Picasso||Pablo Pee-kah-so]] was born on the twenty-fifth of October, [[1881||eighteen eighty-one]], in [[Málaga||Malaga]], Spain."),
    ("Jego ojciec był malarzem i nauczycielem sztuki.", "His father was a painter and an art teacher."),
    ("W [[1895||tysiąc osiemset dziewięćdziesiątym piątym]] roku, gdy miał czternaście lat, rodzina przeniosła się do Barcelony.", "In [[1895||eighteen ninety-five]], when he was fourteen, the family moved to Barcelona."),
    ("To zdjęcie z Barcelony z [[1896||tysiąc osiemset dziewięćdziesiątego szóstego]] roku zrobił nieznany fotograf.", "An unknown photographer took this photo in Barcelona in [[1896||eighteen ninety-six]]."),
    ("Chłopiec miał wtedy czternaście lub piętnaście lat.", "The boy was fourteen or fifteen."),
    ("Z dzieciństwa [[Picassa||Pikassa]] nie znaleziono żadnej wolnej fotografii.", "No free photograph of Picasso's childhood was found."),
    ("Ten portret z około [[1900||tysiąc dziewięćsetnego]] roku wykonał [[Ramon Casas||Ramon Kasas]].", "[[Ramon Casas||Ramon Casas]] made this portrait around [[1900||nineteen hundred]]."),
    ("[[Picasso||Pikasso]] miał dziewiętnaście lat i był w Paryżu na Wystawie Światowej.", "Picasso was nineteen and was in Paris for the World's Fair."),
    ("To nie fotografia, tylko portret.", "This is not a photograph, but a portrait."),
 ], shots=[("s00", [0, 1, 2], "in"), ("s00#2", [3, 4, 5], "out"), ("s01", [6, 7, 8], "in")]),
 dict(id="c2", n=2, name=("22–30 lat", "Ages 22–30"), pairs=[
    ("W [[1904||tysiąc dziewięćset czwartym]] roku zamieszkał w Paryżu na stałe.", "In [[1904||nineteen oh-four]] he moved to Paris for good."),
    ("Osiadł w słynnym domu pracowni [[Bateau-Lavoir||Bato Lawuar]] na Montmartre.", "He settled in the famous studio building [[Bateau-Lavoir||Bateau Lavwar]] in Montmartre."),
    ("To zdjęcie z [[1904||tysiąc dziewięćset czwartego]] roku zrobił [[Ricard Canals||Rikard Kanals]].", "[[Ricard Canals||Ricard Canals]] took this photo in [[1904||nineteen oh-four]]."),
    ("[[Picasso||Pikasso]] miał dwadzieścia dwa lub dwadzieścia trzy lata.", "Picasso was twenty-two or twenty-three."),
    ("Malował wtedy w tak zwanym okresie niebieskim, od [[1901||tysiąc dziewięćset pierwszego]] do [[1904||tysiąc dziewięćset czwartego]] roku.", "He was then painting in his so-called Blue Period, from [[1901||nineteen oh-one]] to [[1904||nineteen oh-four]]."),
    ("Zdjęcie z [[1908||tysiąc dziewięćset ósmego]] roku pokazuje go w pracowni na Montmartre.", "The photo from [[1908||nineteen oh-eight]] shows him in his studio in Montmartre."),
    ("Za nim stoją afrykańskie rzeźby.", "Behind him stand African sculptures."),
    ("W [[1907||tysiąc dziewięćset siódmym]] roku odkrył rzeźbę afrykańską i skończył obraz „[[Panny z Awinionu||Panny z Awinionu]]”.", "In [[1907||nineteen oh-seven]] he discovered African sculpture and finished the painting [[Les Demoiselles d'Avignon||Lay Demwazel Davin-yon]]."),
    ("Wtedy poznał też [[Georges'a Braque'a||Żorża Braka]].", "That was also when he met [[Georges Braque||Georges Brack]]."),
    ("Latem [[1912||tysiąc dziewięćset dwunastego]] roku sfotografował go [[George de Zayas||Dżordż de Zajas]] w miejscowości [[Sorgues||Sorg]], we Francji.", "In the summer of [[1912||nineteen twelve]], [[George de Zayas||George de Zayas]] photographed him in [[Sorgues||Sorg]], France."),
    ("[[Picasso||Pikasso]] ma tu trzydzieści lat i stoi przed własnym obrazem.", "Here Picasso is thirty and stands in front of his own painting."),
 ], shots=[("s02", [0, 1, 2], "in"), ("s02#2", [3, 4], "out"), ("s03", [5, 6, 7, 8], "in"), ("s04", [9, 10], "in")]),
 dict(id="c3", n=3, name=("33–42 lata", "Ages 33–42"), pairs=[
    ("Ten portret z około [[1915||tysiąc dziewięćset piętnastego]] roku namalował [[Amedeo Modigliani||Amedeo Modiliani]].", "[[Amedeo Modigliani||Amedeo Modigliani]] painted this portrait around [[1915||nineteen fifteen]]."),
    ("[[Picasso||Pikasso]] miał wtedy trzydzieści trzy lub trzydzieści cztery lata.", "Picasso was then thirty-three or thirty-four."),
    ("W sierpniu [[1916||tysiąc dziewięćset szesnastego]] roku ktoś sfotografował go w paryskiej kawiarni [[La Rotonde||La Rotond]].", "In August [[1916||nineteen sixteen]] someone photographed him in the Paris café [[La Rotonde||La Rotonde]]."),
    ("Ma tu trzydzieści cztery lata i fajkę w ustach.", "Here he is thirty-four, with a pipe in his mouth."),
    ("W [[1917||tysiąc dziewięćset siedemnastym]] roku pojechał do Włoch, żeby zaprojektować dekoracje i kostiumy do baletu „Parada”.", "In [[1917||nineteen seventeen]] he travelled to Italy to design the sets and costumes for the ballet Parade."),
    ("To zdjęcie z marca [[1917||tysiąc dziewięćset siedemnastego]] roku zrobił [[Jean Cocteau||Żan Kokto]] w Pompejach.", "[[Jean Cocteau||Jean Cocteau]] took this photo in Pompeii in March [[1917||nineteen seventeen]]."),
    ("Obok [[Picassa||Pikassa]] siedzi [[Léonide Massine||Leonid Masin]].", "Next to Picasso sits [[Léonide Massine||Leonid Massine]]."),
    ("W [[1918||tysiąc dziewięćset osiemnastym]] roku ożenił się z baletnicą [[Olgą Chochłową||Olgą Chochłową]].", "In [[1918||nineteen eighteen]] he married the ballerina [[Olga Khokhlova||Olga Khokhlova]]."),
    ("W [[1921||tysiąc dziewięćset dwudziestym pierwszym]] roku urodził się ich syn.", "In [[1921||nineteen twenty-one]] their son was born."),
    ("Ten portret wykonał około [[1923||tysiąc dziewięćset dwudziestego trzeciego]] roku [[Man Ray||Men Rej]].", "[[Man Ray||Man Ray]] made this portrait around [[1923||nineteen twenty-three]]."),
    ("[[Picasso||Pikasso]] miał wtedy czterdzieści jeden lub czterdzieści dwa lata.", "Picasso was then forty-one or forty-two."),
 ], shots=[("s05", [0, 1], "in"), ("s06", [2, 3], "in"), ("s07", [4, 5, 6], "in"), ("s07#2", [7, 8], "out"), ("s08", [9, 10], "in")]),
 dict(id="c4", n=4, name=("65–73 lata", "Ages 65–73"), pairs=[
    ("Z lat między [[1923||tysiąc dziewięćset dwudziestym trzecim]] a [[1946||tysiąc dziewięćset czterdziestym szóstym]] nie znaleziono nadających się wolnych zdjęć.", "From the years between [[1923||nineteen twenty-three]] and [[1946||nineteen forty-six]] no suitable free photos were found."),
    ("W [[1937||tysiąc dziewięćset trzydziestym siódmym]] roku namalował „[[Guernikę||Gernikę]]”.", "In [[1937||nineteen thirty-seven]] he painted [[Guernica||Gernika]]."),
    ("W [[1944||tysiąc dziewięćset czterdziestym czwartym]] roku, po wyzwoleniu Paryża, wstąpił do Francuskiej Partii Komunistycznej.", "In [[1944||nineteen forty-four]], after the liberation of Paris, he joined the French Communist Party."),
    ("Na zdjęciu z dziesiątego grudnia [[1946||tysiąc dziewięćset czterdziestego szóstego]] roku jest wśród delegacji hiszpańskich republikanów przy [[ONZ||Organizacji Narodów Zjednoczonych]].", "In the photo from the tenth of December [[1946||nineteen forty-six]] he is among a delegation of Spanish Republicans at the UN."),
    ("Miał sześćdziesiąt pięć lat.", "He was sixty-five."),
    ("W [[1949||tysiąc dziewięćset czterdziestym dziewiątym]] roku jego gołąb znalazł się na plakacie Światowego Kongresu Pokoju w Paryżu.", "In [[1949||nineteen forty-nine]] his dove appeared on the poster of the World Peace Congress in Paris."),
    ("Na zdjęciu z jedenastego listopada [[1950||tysiąc dziewięćset pięćdziesiątego]] roku przyjeżdża do Londynu, w drodze na kongres pokoju w [[Sheffield||Szeffild]].", "In the photo from the eleventh of November [[1950||nineteen fifty]] he arrives in London, on his way to a peace congress in [[Sheffield||Sheffield]]."),
    ("Brytyjskie władze odmówiły wiz wielu delegatom, więc kongres przeniesiono do Warszawy.", "The British authorities refused visas to many delegates, so the congress was moved to Warsaw."),
    ("Miał sześćdziesiąt dziewięć lat.", "He was sixty-nine."),
    ("Na zdjęciu z [[1954||tysiąc dziewięćset pięćdziesiątego czwartego]] roku odwiedza go w pracowni w [[Vallauris||Walloris]] japoński garncarz [[Rosanjin||Rozandzin]].", "In the photo from [[1954||nineteen fifty-four]] the Japanese potter [[Rosanjin||Rozanjin]] visits him in his studio in [[Vallauris||Valloris]]."),
    ("[[Picasso||Pikasso]] ma tu siedemdziesiąt dwa lub siedemdziesiąt trzy lata.", "Here Picasso is seventy-two or seventy-three."),
 ], shots=[("s08#2", [0, 1, 2], "out"), ("s09", [3, 4], "in"), ("s10", [5, 6], "in"), ("s10#2", [7, 8], "out"), ("s11", [9, 10], "in")]),
]
OUTRO = [
    ("Stwierdzono jego zgon w [[Mougins||Mużen]] [[8 kwietnia 1973||ósmego kwietnia tysiąc dziewięćset siedemdziesiątego trzeciego]] roku, miał dziewięćdziesiąt jeden lat.", "He died in [[Mougins||Moo-zhan]] on the eighth of April, [[1973||nineteen seventy-three]], at the age of ninety-one."),
    ("Z ostatnich dziewiętnastu lat jego życia nie znaleziono wolnych fotografii nadających się do tego filmu.", "No free photographs suitable for this film were found from the last nineteen years of his life."),
    ("Które zdjęcie pokazuje według ciebie prawdziwego [[Picassa||Pikassa]]?", "Which photo shows the real Picasso, in your view?"),
]
OUTRO_SHOTS = [("s11", [0, 1], "out"), ("s00", [2], "in")]
LANGS = ("pl", "en")

SOURCES = ["Biography.com: Pablo Picasso (biography.com/artists/pablo-picasso)",
           "Museu Nacional d'Art de Catalunya: Ramon Casas, Portrait of Pablo Picasso, around 1900 (museunacional.cat/en/node/58980)",
           "Frist Art Museum: Picasso chronology (fristartmuseum.org/picasso-chronology/)",
           "Picasso.fr: Painting peace, in the midst of armed conflict (picasso.fr/en/details/ojo-1-files-march-2022-ojo-41-to-read-picassos-political-thought-and-gestures-painting-peace-in-the-midst-of-armed-conflict)",
           "Hits Radio South Yorkshire: Statue of Picasso to be unveiled in Sheffield (hellorayo.co.uk/hits-radio/south-yorkshire/news/picasso-statue-sy)",
           "The History of Art: Picasso, peace, war, politics (thehistoryofart.org/pablo-picasso/peace-war-politics/)",
           "Deutsches Historisches Museum LeMO: Pablo Picasso 1881–1973 (dhm.de/lemo/biografie/pablo-picasso)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Biography.com, MNAC, Frist Art Museum, Picasso.fr, Hits Radio, The History of Art, DHM"
TITLE = ("Pablo Picasso: od 15 do 72 lat", "Pablo Picasso: from 15 to 72")
H1 = ("Pablo Picasso: od 15 do 72 lat", "Pablo Picasso: from 15 to 72")
HEAD = ("Pablo Picasso w wieku 14–73 lat: cztery etapy na dziesięciu fotografiach i dwóch portretach z Wikimedia Commons (domena publiczna i CC0). Każdy obraz ma datę i wiek. Dwa z nich to portrety namalowane przez znajomych (Ramon Casas, Amedeo Modigliani), nie zdjęcia. Nie znaleziono wolnych zdjęć z dzieciństwa ani z lat po 1954, o czym film mówi wprost.",
        "Pablo Picasso from age 14 to 73: four stages told with ten photographs and two portraits from Wikimedia Commons (public domain and CC0). Each image shows its date and his age. Two of them are portraits painted by acquaintances (Ramon Casas, Amedeo Modigliani), not photographs. No free photos were found from his childhood or from the years after 1954, and the film says so openly.")
CHECKED = "21.12.2026"
OUTNAME = "pablo_picasso"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
