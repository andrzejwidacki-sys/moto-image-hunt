"""Film #9 — komentarz do „Top Most Attractions Of Beautiful Barcelona Beach, Spain” (Tuber Ls, CC BY, y5FYGbUWe5Y). PL + EN.

Oryginał jest niemy (muzyka + znak wodny; ASR nie wykrył mowy), więc „twierdzenia filmu” to zdania z jego opisu na YouTube.
Z każdego z pięciu sprawdzam fakt ze źródeł otwartych w sesji (2–3.12.2026) i daję stempel: POTWIERDZONE / NIEŚCISŁE / BŁĘDNE.
Werdykty to moje oceny „twierdzenie opisu kontra źródło”, wpisane ręcznie na podstawie FACTS.

Składnia tekstu: [[napis||mowa]] — napis (cyfry, poprawna pisownia) do podpisu, mowa do syntezatora.
Zdania w obu językach muszą mieć tę samą liczbę; nie mogą zawierać wewnętrznych . ! ? Krotki zdań: (pl, en).
Kody werdyktu: F = potwierdzone, T = nieścisłe, N = błędne.
"""
import re

SRC = {
    "id": "y5FYGbUWe5Y",
    "title": "Top Most Attractions Of Beautiful Barcelona Beach, Spain",
    "author": "Tuber Ls",
    "url": "https://www.youtube.com/watch?v=y5FYGbUWe5Y",
    "license": "Creative Commons Attribution license (reuse allowed)",
}

# okna oryginału (s źródła); ujęcia sprawdzone klatka po klatce (co 1 s), bez zbliżeń twarzy
WINDOWS = {"beach": (51.5, 57.5), "kite": (28.0, 33.0), "todo": (312.0, 319.0), "seg": (78.0, 83.0), "apt": (110.0, 115.8)}

VERDICT = {
    "F": {"pl": "POTWIERDZONE", "en": "CONFIRMED", "rgb": (86, 204, 130)},
    "T": {"pl": "NIEŚCISŁE", "en": "INEXACT", "rgb": (255, 196, 61)},
    "N": {"pl": "BŁĘDNE", "en": "WRONG", "rgb": (255, 105, 97)},
}
WORD = {"pl": {"F": "potwierdzone", "T": "nieścisłe", "N": "błędne"},
        "en": {"F": "confirmed", "T": "inexact", "N": "wrong"}}
VERDICT_START = {"pl": "Werdykt", "en": "Verdict"}

FACTS = {
    "beach": "Opis wideo: „10 Best Beaches in Barcelona” + lista: Barceloneta, Nova Icària, Bogatell, Mar Bella, Ocata, Caldetes, St Pol de Mar, "
             "Castelldefels, Garraf, Sitges. barcelona.cat (lista plaż miasta): Sant Sebastià, Sant Miquel, Barceloneta, Somorrostro, Nova Icària, "
             "Bogatell, Mar Bella, Nova Mar Bella, Llevant, strefa Fòrum — brak Ocata, Caldetes, Sant Pol, Castelldefels, Garraf, Sitges. "
             "Barcelona Metropolitan („Beyond Barceloneta”): pociąg z Barcelony: Ocata 40 min (R1), Caldes d'Estrac 1 h (R1), Sant Pol de Mar 1 h (R1), "
             "Castelldefels ok. 20 min (R2S), Garraf 30 min (R2S), Sitges 30–40 min (R2S). Cztery plaże z listy opisu są na liście miasta, sześć nie.",
    "kite": "Opis wideo: „Windsurfing and kite surfing are popular.” barcelona.cat (sport na plaży): „Kitesurfing is not allowed in the swimming areas "
            "of Barcelona's beaches between 1 June and 30 September.”; strona surfingu: „No kitesurfing in the bathing area or the boat lanes.” "
            "Windsurfingu strony nie omawiają. Barcelona.cat (Mar Bella): „nautical centre with water sports facilities at the western end of the beach”. "
            "Zdjęcia: windsurferzy przed miastem (Franganillo), latawiec nad Mar Bella (Gerardo nuñez). W oknie oryginału (0:28–0:33) nikt nie surfuje.",
    "todo": "Opis wideo: „There are plenty of things to do on the beach besides swim.” barcelona.cat — Nova Icària: „two volleyball courts near the "
            "Olympic Harbour”, „Drinks and ice-cream kiosks”; Mar Bella: „Volleyball courts”, „Basketball baskets”, „Table tennis tables”, strefa "
            "deskorolek, kioski z napojami i lodami; Barceloneta: restauracje, wypożyczalnia leżaków i parasoli, rowerów.",
    "seg": "Opis wideo: ogłoszenie wypożyczalni Segwayów w sercu Barcelonety. The Local (20.07.2016): miasto zakazało „personal mobility vehicles”, głównie "
           "Segwayów, na nadmorskim odcinku Ciutat Vella między hotelem W a Portem Olimpijskim, do 1 października; 7 firm, 136 pojazdów. "
           "El Nacional (9.08.2017): dekret ogranicza używanie Segwayów do turystyki w całej dzielnicy Ciutat Vella z dwoma wyjątkowymi trasami; "
           "dotyczy firm wypożyczających, nie mieszkańców; na pół roku, w styczniu ocena. Dzielnica Ciutat Vella ma cztery części, w tym Barcelonetę "
           "(ajuntament.barcelona.cat). Guardia Urbana: „Barcelona has had this ban since 2017”. Nie sprawdziłem stanu prawnego w kwietniu 2018.",
    "apt": "Opis wideo: „Beach front hotel accommodation is expensive… apartment rental instead of hotel.” Time Out (24.06.2024): ok. 10 000 mieszkań "
           "turystycznych, licencje mają być cofnięte w listopadzie 2028. Idealista (12.06.2025): „more than 10,000 legally licensed apartments”, "
           "burmistrz Collboni: miasto „will not renew any licences … once they expire in November 2028”. Reuters przez The Star (14.03.2025): "
           "Trybunał Konstytucyjny odrzucił skargę na dekret (właściciele; prawo własności); Catalan News (14.03.2025): wyrok daje pewność prawną decyzji "
           "o nieodnawianiu 10 000 licencji w listopadzie 2028. Stan z grudnia 2026 nie sprawdzany poza tymi źródłami.",
}

# ---------- zimny start ----------
HOOK1 = [("Dziesięć najlepszych plaż w Barcelonie?", "The ten best beaches in Barcelona?"),
         ("Tak opisuje to wideo.", "That is how the video puts it."),
         ("Ale sześć z nich leży poza Barceloną.", "But six of them lie outside Barcelona."),
         ("Do [[Sitges||Siczes]] jedzie się pociągiem do czterdziestu minut.", "To [[Sitges||Seechess]] the train takes up to forty minutes."),
         ("To spory kawałek jak na plażę miejską.", "That is a long way for a city beach.")]
HOOK1_SHOTS = [("aer1", [0, 1], "aer1@h1"), ("sit1", [2, 3, 4], None)]
HOOK1_POPS = {0: ("10 plaż w Barcelonie?", "10 beaches in Barcelona?"), 2: ("6 z 10 poza miastem", "6 of 10 outside the city"),
              3: ("pociąg do Sitges: 30–40 min", "train to Sitges: 30–40 min")}

HOOK2 = [("Zamiast hotelu wynajmij apartament?", "Rent an apartment instead of a hotel?"),
         ("Tak radzi opis wideo.", "That is the advice in the video's description."),
         ("Barcelona nie odnowi około dziesięciu tysięcy takich licencji.", "Barcelona will not renew about ten thousand such licences."),
         ("Wygasają w listopadzie dwa tysiące dwudziestego ósmego.", "They expire in November twenty twenty-eight.")]
HOOK2_SHOTS = [("hot1", [0, 1], "hot1@h2"), ("nic1", [2, 3], None)]
HOOK2_POPS = {0: ("apartament zamiast hotelu?", "apartment instead of a hotel?"), 2: ("≈ 10 000 licencji", "≈ 10,000 licences"),
              3: ("listopad 2028", "November 2028")}

# obietnica: stemple na zdaniach 2, 3, 4
HOOK3 = [("Pięć zdań z opisu wideo o plażach Barcelony.", "Five sentences from the description of a video about Barcelona's beaches."),
         ("Każde sprawdzam w źródłach.", "I check each one against sources."),
         ("Zgadza się: potwierdzone.", "It checks out: confirmed."),
         ("Z zastrzeżeniem: nieścisłe.", "Fine print: inexact."),
         ("Fakty mówią co innego: błędne.", "The source says otherwise: wrong."),
         ("Ile z pięciu się obroni?", "How many of the five hold up?"),
         ("Zaczynamy od dziesięciu plaż.", "We start with the ten beaches.")]
HOOK3_STAMPS = [("F", 2), ("T", 3), ("N", 4)]
PROMISE_BG = ["bog1", "sit2", "prm1", "win1", "vol1", "hot1", "aer1"]

# ---------- rozdziały ----------
# a: lektor na fragmencie oryginału; b: lektor na zdjęciach; shots: (zdjęcie, [zdania b], klucz ruchu lub None)
CH = [
 {"id": "beach", "n": 1, "name": {"pl": "Dziesięć plaż „w Barcelonie”", "en": "Ten beaches “in Barcelona”"}, "verdict": "T",
  "a": [("Opis: dziesięć najlepszych plaż w Barcelonie.", "Description: ten best beaches in Barcelona.")],
  "b": [("Opis wymienia dziesięć plaż.", "The description lists ten beaches."),
        ("Cztery leżą w mieście: [[Barceloneta||Barselonieta]], [[Nova Icària||Nowa Ikaria]], [[Bogatell||Bogatel]] i [[Mar Bella||Mar Bela]].",
         "Four are in the city: [[Barceloneta||Barselonetta]], [[Nova Icària||Nova Ikaria]], Bogatell and Mar Bella."),
        ("Pozostałe sześć to inne miejscowości.", "The other six are other towns."),
        ("Do [[Garraf||Garaf]] pociąg jedzie trzydzieści minut, do [[Sitges||Siczes]] do czterdziestu.",
         "To [[Garraf||Garaff]] the train takes thirty minutes, to [[Sitges||Seechess]] up to forty."),
        ("Do Sant Pol de Mar jedzie się godzinę.", "To [[Sant Pol de Mar||San Pol de Mar]] the train takes an hour."),
        ("Werdykt: nieścisłe.", "Verdict: inexact."),
        ("Moim zdaniem „w Barcelonie” znaczy tu „wokół Barcelony”.", "My read: “in Barcelona” here means “around Barcelona”.")],
  "shots": [("aer1", [0, 1, 2], None), ("sit2", [3, 4], None), ("spm1", [5, 6], None)],
  "vi": 5,
  "pops": {1: ("w mieście: 4 z 10", "in the city: 4 of 10"), 3: ("Garraf 30 min · Sitges do 40 min", "Garraf 30 min · Sitges up to 40 min"),
           4: ("Sant Pol de Mar: 1 godz.", "Sant Pol de Mar: 1 h")},
  "apop": {0: ("opis: 10 plaż", "description: 10 beaches")},
  "sources": ["https://www.barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/barcelona-beach-beach",
              "https://www.barcelona-metropolitan.com/features/features-beyond-barceloneta/"]},

 {"id": "kite", "n": 2, "name": {"pl": "Windsurfing i kitesurfing", "en": "Windsurfing and kitesurfing"}, "verdict": "T",
  "a": [("Opis: [[windsurfing||łindserfing]] i [[kitesurfing||kajtserfing]] są popularne.", "Description: windsurfing and kitesurfing are popular.")],
  "b": [("W pokazanym ujęciu nikt nie surfuje.", "In the shot shown, nobody is surfing."),
        ("[[Windsurferów||Łindserferów]] widać na wodzie przed miastem.", "Windsurfers can be seen on the water off the city."),
        ("Latawiec [[kitesurfera||kajtserfera]] widać nad plażą [[Mar Bella||Mar Bela]].", "A kitesurfer's kite shows over Mar Bella beach."),
        ("Ale od pierwszego czerwca do trzydziestego września [[kitesurfing||kajtserfing]] jest zakazany w strefach kąpielowych.",
         "But from the first of June to the thirtieth of September, kitesurfing is banned in the swimming areas."),
        ("Werdykt: nieścisłe.", "Verdict: inexact."),
        ("Moim zdaniem słowo „popularne” jest tu na wyrost.", "My read: “popular” is a stretch here.")],
  "shots": [("win1", [0, 1], None), ("kit1", [2, 3], None), ("kit1", [4, 5], "kit1~2")],
  "vi": 4,
  "pops": {1: ("windsurfing: otwarta woda", "windsurfing: open water"),
           3: ("kitesurfing: zakaz 1.06–30.09 w strefach kąpielowych", "kitesurfing: banned 1 Jun–30 Sep in swimming areas")},
  "apop": {0: ("opis: „popularne”", "description: “popular”")},
  "sources": ["https://barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/sport-beach",
              "https://barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/sport-beach/surfing"]},

 {"id": "todo", "n": 3, "name": {"pl": "Co robić poza pływaniem", "en": "What to do besides swimming"}, "verdict": "F",
  "a": [("Opis: poza pływaniem jest dużo do roboty.", "Description: plenty to do besides swimming.")],
  "b": [("Na [[Nova Icària||Nowa Ikaria]] są dwa boiska do siatkówki, tuż przy Porcie Olimpijskim.",
         "Nova Icària has two volleyball courts, right by the Olympic Harbour."),
        ("Na [[Mar Bella||Mar Bela]]: siatkówka, koszykówka, tenis stołowy i deskorolki.",
         "On Mar Bella: volleyball, basketball, table tennis and skateboarding."),
        ("Do tego kioski z napojami i lodami.", "Plus kiosks with drinks and ice cream."),
        ("Przy plaży są też restauracje.", "There are restaurants by the beach too."),
        ("Werdykt: potwierdzone.", "Verdict: confirmed."),
        ("Moim zdaniem to najuczciwsze zdanie z całego opisu.", "My read: the most honest sentence in the whole description.")],
  "shots": [("vol1", [0], None), ("kio1", [1, 2], None), ("chi1", [3, 4, 5], None)],
  "vi": 4,
  "pops": {0: ("2 boiska siatkówki", "2 volleyball courts"),
           1: ("siatkówka · koszykówka · tenis stołowy · deskorolki", "volleyball · basketball · table tennis · skateboarding")},
  "apop": {0: ("opis: dużo do roboty", "description: plenty to do")},
  "sources": ["https://www.barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/nova-icaria-beach",
              "https://www.barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/mar-bella-beach",
              "https://www.barcelona.cat/en/what-to-do-in-bcn/bathing-and-beaches/barceloneta-beach"]},

 {"id": "seg", "n": 4, "name": {"pl": "Segwaye w Barcelonecie", "en": "Segways in Barceloneta"}, "verdict": "T",
  "a": [("Opis: [[segwaye||segłeje]] do wynajęcia w sercu Barcelonety.", "Description: [[Segways||Seg-ways]] for hire in the heart of [[Barceloneta||Barselonetta]].")],
  "b": [("W dwa tysiące szesnastym miasto zakazało [[segwayów||segłejów]] na nadmorskiej promenadzie.", "In twenty sixteen the city banned [[Segways||Seg-ways]] on the seafront promenade."),
        ("Od hotelu [[W||Wu]] do Portu Olimpijskiego.", "From the W Hotel to the Olympic Port."),
        ("W sierpniu dwa tysiące siedemnastego zakaz objął całą dzielnicę [[Ciutat Vella||Siutad Beja]].",
         "In August twenty seventeen the ban covered the whole Ciutat Vella district."),
        ("[[Barceloneta||Barselonieta]] jest jedną z jej czterech części.", "[[Barceloneta||Barselonetta]] is one of its four neighbourhoods."),
        ("Zakaz dotyczył firm wypożyczających, z wyjątkiem dwóch tras.", "It applied to rental companies, except on two routes."),
        ("Werdykt: nieścisłe.", "Verdict: inexact."),
        ("Nie sprawdziłem, co obowiązywało w kwietniu dwa tysiące osiemnastego.", "I did not check what applied in April twenty eighteen.")],
  "shots": [("prm1", [0, 1], None), ("prm2", [2, 3, 4], None), ("prm1", [5, 6], "prm1~2")],
  "vi": 5,
  "pops": {0: ("2016: zakaz na promenadzie", "2016: ban on the promenade"),
           2: ("sierpień 2017: cała Ciutat Vella", "August 2017: all of Ciutat Vella")},
  "apop": {0: ("opis: segwaye", "description: Segways")},
  "sources": ["https://www.thelocal.es/20160720/barcelona-bans-segways-from-tourist-clogged-waterfront",
              "https://www.elnacional.cat/en/life/barcelona-bans-segways-ciutat-vella_181533_102.html",
              "https://ajuntament.barcelona.cat/ciutatvella/en/district-0"]},

 {"id": "apt", "n": 5, "name": {"pl": "Apartament zamiast hotelu", "en": "An apartment instead of a hotel"}, "verdict": "T",
  "a": [("Opis: zamiast hotelu wynajmij apartament.", "Description: rent an apartment instead of a hotel.")],
  "b": [("W Barcelonie jest około dziesięciu tysięcy legalnych apartamentów turystycznych.", "Barcelona has about ten thousand licensed tourist apartments."),
        ("Burmistrz [[Collboni||Kolboni]]: licencje wygasną w listopadzie dwa tysiące dwudziestego ósmego i nie zostaną odnowione.",
         "Mayor Collboni: the licences expire in November twenty twenty-eight and will not be renewed."),
        ("Trybunał Konstytucyjny odrzucił skargę na katalońskie przepisy.", "The Constitutional Court rejected a challenge to the Catalan rules."),
        ("Rada z opisu ma więc termin ważności.", "So the description's advice has an expiry date."),
        ("Werdykt: nieścisłe.", "Verdict: inexact."),
        ("Moim zdaniem to dobra rada na dziś, a nie na zawsze.", "My read: good advice for today, not for good.")],
  "shots": [("hot1", [0, 1], None), ("nic1", [2, 3], None), ("hot2", [4, 5], None)],
  "vi": 4,
  "pops": {0: ("≈ 10 000 apartamentów", "≈ 10,000 apartments"), 1: ("koniec licencji: XI 2028", "licences end: Nov 2028"),
           2: ("wyrok: 14.03.2025", "ruling: 14 Mar 2025")},
  "apop": {0: ("opis: apartament zamiast hotelu", "description: apartment instead of a hotel")},
  "sources": ["https://www.timeout.com/news/why-is-barcelona-banning-holiday-apartments-062424",
              "https://www.idealista.com/en/news/property-for-rent-in-spain/2025/06/12/848193-goodbye-airbnb-barcelona-sets-2028-deadline-to-phase-out-tourist-apartments",
              "https://www.thestar.com.my/news/world/2025/03/14/spain039s-top-court-backs-barcelona039s-plan-to-ban-holiday-apartments",
              "https://www.catalannews.com/society-science/item/barcelona-mayor-welcomes-constitutional-court-ruling-on-tourist-apartment-restrictions"]},
]
CH_BY = {c["id"]: c for c in CH}
ORDER = [c["id"] for c in CH]

# ---------- zakończenie ----------
OUTRO = [("Podsumujmy.", "Let's count."),
         ("Raz: potwierdzone.", "Once: confirmed."),
         ("Cztery razy: nieścisłe.", "Four times: inexact."),
         ("Ani razu: błędne.", "Never: wrong."),
         ("Opis rzadko zmyśla, częściej rozciąga słowa.", "The description rarely invents, more often it stretches words."),
         ("Barcelona sięga aż do [[Sitges||Siczes]], a dobra rada kończy się w dwa tysiące dwudziestym ósmym.",
          "Barcelona reaches all the way to [[Sitges||Seechess]], and good advice ends in twenty twenty-eight."),
         ("Liczby i źródła są w opisie.", "The numbers and sources are in the description."),
         ("Teraz pytanie do ciebie.", "Now a question for you."),
         ("Gdzie wolisz leżeć: na plaży w mieście czy w [[Sitges||Siczes]]?", "Where would you rather lie: on a city beach or in [[Sitges||Seechess]]?"),
         ("Napisz w komentarzu, co wolisz.", "Tell me in the comments.")]
OUTRO_TALLY = [("F", 1), ("T", 2), ("N", 3)]
OUTRO_WORDS = {"pl": {"F": "Raz", "T": "Cztery", "N": "Ani"}, "en": {"F": "Once", "T": "Four", "N": "Never"}}
LANGS = ("pl", "en")

_RX = re.compile(r"\[\[(.*?)\|\|(.*?)\]\]")


def disp(t):
    return _RX.sub(lambda m: m.group(1), t)


def spoken(t):
    return _RX.sub(lambda m: m.group(2), t)


def tally():
    from collections import Counter
    return dict(Counter(ch["verdict"] for ch in CH))


if __name__ == "__main__":
    print(tally())
