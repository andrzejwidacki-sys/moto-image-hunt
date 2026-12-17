"""Film #19 — „Teorie spiskowe o śmierci Elvisa: co jest udokumentowane, a co plotką” (PL + EN). Zdjęcia: Wikimedia Commons (CC0/PD/CC BY) i własne grafiki (plansze z liczbami).
Fakty (otwarte 16.12.2026): Wikipedia „Elvis Presley death conspiracy theories”, HISTORY.com „Elvis Presley death cause”, AP 1994 (Deseret News) o akcie zgonu,
AOL/NYT o próbie kradzieży ciała, Wikipedia „Elvis Presley”, „George C. Nichopoulos”, „FBI files on Elvis Presley”, Smithsonian „When Elvis met Nixon”, Newsweek, The Week, Jalopnik.
Składnia [[napis||mowa]] jak w data8–data16."""
import re

PERSON = "Elvis Presley"

def disp(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\1", t)
def spoken(t): return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", r"\2", t)
def base(pid): return pid.split("#")[0]

DOC = ("UDOKUMENTOWANE", "DOCUMENTED")
RUM = ("PLOTKA · brak dowodów", "RUMOUR · no evidence")
THE = ("TEORIA · niepotwierdzona", "THEORY · unconfirmed")
DIS = ("SPÓR · przyczyna niejasna", "DISPUTED · cause unclear")

# napis na zdjęciu = status tego, co mówi dane ujęcie (klucz pełny z '#' albo bazowy)
CHIP = {
    "lane": THE, "grave2": THE, "glwall": THE, "cT": ("4 TEORIE", "4 THEORIES"),
    "crowd": ("UDOKUMENTOWANE · 17 sierpnia 1977", "DOCUMENTED · 17 Aug 1977"),
    "glfront": ("UDOKUMENTOWANE · 16 sierpnia 1977", "DOCUMENTED · 16 Aug 1977"),
    "cH": ("UDOKUMENTOWANE · 16 sierpnia 1977", "DOCUMENTED · 16 Aug 1977"),
    "ad": ("UDOKUMENTOWANE · 1977", "DOCUMENTED · 1977"),
    "imp": THE, "airport": RUM, "airport#2": ("UDOKUMENTOWANE · loty z Memphis", "DOCUMENTED · flights from Memphis"),
    "grave": ("UDOKUMENTOWANE · napis na płycie", "DOCUMENTED · the plaque"),
    "div": ("UDOKUMENTOWANE · podpis Elvisa", "DOCUMENTED · Elvis's signature"),
    "sun": RUM, "sight": RUM, "imp2": ("UDOKUMENTOWANE · akta stanu Tennessee", "DOCUMENTED · Tennessee records"),
    "face": THE, "nixon": ("UDOKUMENTOWANE · 21 grudnia 1970", "DOCUMENTED · 21 Dec 1970"), "nixon#2": ("UDOKUMENTOWANE · odznaka honorowa", "DOCUMENTED · honorary badge"),
    "cF": ("UDOKUMENTOWANE · akta FBI", "DOCUMENTED · FBI files"), "ad#2": ("UDOKUMENTOWANE · operacja FBI 1977", "DOCUMENTED · FBI operation 1977"),
    "glfront#2": RUM, "face#2": ("UDOKUMENTOWANE · telewizja 1992", "DOCUMENTED · TV special 1992"),
    "diaz": THE, "diaz#2": ("UDOKUMENTOWANE · toksykologia", "DOCUMENTED · toxicology"), "cD": ("UDOKUMENTOWANE · proces 1981", "DOCUMENTED · 1981 trial"),
    "div#2": ("UDOKUMENTOWANE · uniewinnienie 1981", "DOCUMENTED · acquitted 1981"), "ad#3": ("UDOKUMENTOWANE · AP 1994", "DOCUMENTED · AP 1994"),
    "imp2#2": ("UDOKUMENTOWANE · stan Tennessee 1994", "DOCUMENTED · Tennessee 1994"), "sun#2": DIS,
    "grave2#2": ("UDOKUMENTOWANE · 2 października 1977", "DOCUMENTED · 2 Oct 1977"),
    "cA": ("UDOKUMENTOWANE · 29 sierpnia 1977", "DOCUMENTED · 29 Aug 1977"), "cA#2": ("UDOKUMENTOWANE · zarzuty wycofano", "DOCUMENTED · charges dropped"),
    "grave#2": ("UDOKUMENTOWANE · grób w Graceland", "DOCUMENTED · the grave at Graceland"), "grave2#3": RUM,
    "cV": ("WERDYKT", "VERDICT"), "face#3": ("TWOJA ODPOWIEDŹ", "YOUR VERDICT"),
}

# opis zdjęcia do kredytów (PL, EN)
LABEL = {
    "lane": ("ulica „Elvis Lives Lane”, Ottawa", "“Elvis Lives Lane” street sign, Ottawa"),
    "grave": ("płyta nagrobna Elvisa, Graceland", "Elvis's grave plaque, Graceland"),
    "grave2": ("grób Elvisa, Graceland", "Elvis's grave, Graceland"),
    "glfront": ("Graceland, front domu", "Graceland, front of the house"),
    "glwall": ("mur Graceland z napisami fanów", "Graceland wall with fans' messages"),
    "sight": ("przebrany za Elvisa (zdjęcie ilustracyjne)", "man dressed as Elvis (illustrative photo)"),
    "imp": ("naśladowca Elvisa (zdjęcie ilustracyjne)", "Elvis impersonator (illustrative photo)"),
    "imp2": ("naśladowca Elvisa (zdjęcie ilustracyjne)", "Elvis impersonator (illustrative photo)"),
    "airport": ("lotnisko w Memphis, zdjęcie współczesne (ilustracyjne)", "Memphis International Airport, modern photo (illustrative)"),
    "sun": ("Sun Studio, Memphis", "Sun Studio, Memphis"),
    "diaz": ("ampułka diazepamu (zdjęcie ilustracyjne)", "diazepam ampoule (illustrative photo)"),
    "crowd": ("tłum pod Graceland, 17 sierpnia 1977", "crowd outside Graceland, 17 Aug 1977"),
    "nixon": ("Elvis i prezydent Nixon, 21 grudnia 1970", "Elvis and President Nixon, 21 Dec 1970"),
    "ad": ("reklama płyty „Elvis in Concert”, 1977", "advert for the album Elvis in Concert, 1977"),
    "div": ("Elvis i Priscilla po rozprawie rozwodowej, 1973", "Elvis and Priscilla after the divorce hearing, 1973"),
    "face": ("Elvis Presley, 1958", "Elvis Presley, 1958"),
    "cT": ("plansza z grafiką własną", "title card (own graphic)"), "cH": ("plansza z grafiką własną", "card (own graphic)"),
    "cF": ("plansza z grafiką własną", "card (own graphic)"), "cD": ("plansza z grafiką własną", "card (own graphic)"),
    "cA": ("plansza z grafiką własną", "card (own graphic)"), "cV": ("plansza z grafiką własną", "card (own graphic)"),
}

def chip_text(pid, lang):
    k = CHIP[pid] if pid in CHIP else CHIP[base(pid)]
    return k[0 if lang == "pl" else 1]

def label(pid, lang):
    return LABEL[base(pid)][0 if lang == "pl" else 1]

# plansze: (duży napis PL/EN, podpis PL/EN)
CARDS = {
    "cT": (("4 TEORIE", "4 THEORIES"), ("fakty czy plotka?", "fact or rumour?")),
    "cH": (("15:30", "3:30 PM"), ("16 sierpnia 1977, szpital Baptist Memorial w Memphis", "16 August 1977, Baptist Memorial Hospital, Memphis")),
    "cF": (("683", "683"), ("strony akt FBI o Elvisie", "pages of FBI files on Elvis")),
    "cD": (("19 000+", "19,000+"), ("dawek leków w niecałe 3 lata (zarzut w procesie 1981)", "doses in under 3 years (1981 prosecution)")),
    "cA": (("29.08.1977", "29 AUG 1977"), ("aresztowania przy cmentarzu Forest Hill", "arrests at Forest Hill Cemetery")),
    "cV": (("4 teorie · 0 potwierdzonych", "4 theories · 0 confirmed"), ("każda wyrosła z prawdziwego faktu", "each one grew from a real fact")),
}

HOOK = [
    ("Od ponad czterdziestu lat ktoś twierdzi, że widział Elvisa już po jego śmierci.", "For more than forty years, people have claimed to have seen Elvis after his death."),
    ("Niecałe dwa tygodnie po jego pochówku policja aresztowała ludzi, którzy mieli wykraść jego ciało.", "Less than two weeks after his burial, police arrested men accused of trying to steal his body."),
    ("Wokół jego śmierci narosło tyle plotek, że trudno je policzyć.", "So many rumours have grown around his death that they are hard to count."),
    ("Sprawdzamy cztery teorie i przy każdej oddzielamy fakty od zmyśleń.", "We check four theories and separate fact from fiction in each."),
    ("Zaczynamy od tego, co jest udokumentowane.", "We start with what is documented."),
]
HOOK_SHOTS = [("lane", [0], "in"), ("grave2", [1], "in"), ("glwall", [2], "in"), ("cT", [3], "in"), ("crowd", [4], "out")]

CH = [
 dict(id="c1", n=1, name=("Co jest udokumentowane", "What is documented"), pairs=[
    ("Szesnastego sierpnia [[1977||tysiąc dziewięćset siedemdziesiątego siódmego]] roku narzeczona Elvisa, [[Ginger Alden||Dżindżer Oldin]], znalazła go nieprzytomnego w łazience w [[Graceland||Grejslend]].", "On the sixteenth of August [[1977||nineteen seventy-seven]], his fiancée Ginger Alden found him unresponsive in a bathroom at Graceland."),
    ("W szpitalu [[Baptist Memorial||Baptist Memoriał]] w [[Memphis||Memfis]] stwierdzono jego zgon o wpół do czwartej po południu.", "At Baptist Memorial Hospital in Memphis he was pronounced dead at three thirty in the afternoon."),
    ("Lekarz sądowy [[Jerry Francisco||Dżeri Fransisko]] podał jako przyczynę zatrzymanie akcji serca i powiedział, że leki nie miały w tym żadnej roli.", "Medical examiner Jerry Francisco announced cardiac arrest and said drugs had played no role."),
    ("Pochówek odbył się osiemnastego sierpnia, a trumnę złożono na cmentarzu [[Forest Hill||Forest Hil]] obok jego matki.", "The funeral was held on the eighteenth of August, and he was buried at Forest Hill Cemetery beside his mother."),
    ("Na zdjęciu ludzie czekają pod bramą Graceland dzień po jego śmierci.", "In the photo people wait outside Graceland the day after he died."),
 ], shots=[("glfront", [0], "in"), ("cH", [1], "in"), ("ad", [2], "in"), ("crowd", [3, 4], "in")]),
 dict(id="c2", n=2, name=("Teoria 1: Elvis żyje", "Theory 1: Elvis is alive"), pairs=[
    ("Pierwsza teoria mówi, że Elvis upozorował własną śmierć i nadal żyje.", "The first theory says Elvis faked his death and is still alive."),
    ("Według jednej wersji dzień po jego śmierci ktoś podobny do niego kupił na lotnisku w [[Memphis||Memfis]] bilet do [[Buenos Aires||Buenos Ajres]].", "According to one version, the day after his death a man resembling him bought a ticket to Buenos Aires at Memphis airport."),
    ("Rzekomo użył nazwiska [[Jon Burrows||Dżon Beroz]], pod którym Elvis naprawdę meldował się w hotelach.", "He supposedly used the name Jon Burrows, an alias Elvis really used in hotels."),
    ("Ale w [[1977||tysiąc dziewięćset siedemdziesiątym siódmym]] roku z [[Memphis||Memfis]] nie latały żadne loty międzynarodowe, a do [[Buenos Aires||Buenos Ajres]] nigdy nie było tam połączenia.", "But in [[1977||nineteen seventy-seven]] no international flights left Memphis, and it has never had service to Buenos Aires."),
    ("Inna wersja widzi wskazówkę w zapisie imienia na jego grobie, gdzie drugie imię to Aaron, a nie Aron.", "Another version sees a clue in the spelling on his grave, where his middle name is Aaron, not Aron."),
    ("Ale Elvis sam pisał swoje drugie imię także z podwójnym a, na przykład w papierach rozwodowych.", "But Elvis himself also spelled his middle name with two a's, for example on his divorce papers."),
    ("Teorię rozpędziła powieść „[[Orion||Orajon]]” z końca lat siedemdziesiątych, w której bohater fałszuje własną śmierć.", "The theory took off with the novel Orion from the late seventies, whose hero fakes his own death."),
    ("Płyty wydawał pod nazwą [[Orion||Orajon]] maskowany piosenkarz o głosie podobnym do głosu Elvisa.", "Records came out under the name Orion by a masked singer whose voice resembled Elvis's."),
    ("Pod koniec lat osiemdziesiątych jedna kobieta twierdziła, że zobaczyła go w [[Burger Kingu||Burger Kingu]] w [[Michigan||Miszigan]].", "In the late eighties a woman claimed to have seen him in a Burger King in Michigan."),
    ("Nikt nie przedstawił dowodu, że przeżył, a akt zgonu i raport z sekcji są w dokumentach stanu [[Tennessee||Tenesi]].", "Nobody has shown proof that he survived, and the death certificate and autopsy report are on file with the State of Tennessee."),
 ], shots=[("imp", [0], "in"), ("airport", [1, 2], "in"), ("airport#2", [3], "out"), ("grave", [4], "tin"), ("div", [5], "in"), ("sun", [6, 7], "in"), ("sight", [8], "in"), ("imp2", [9], "in")]),
 dict(id="c3", n=3, name=("Teoria 2: agent i mafia", "Theory 2: agent and mafia"), pairs=[
    ("Druga teoria mówi, że Elvis pomagał rządowi, po akcji policji trafił pod ochronę świadków i zniknął ze strachu przed zemstą mafii.", "The second theory says Elvis helped the government, entered witness protection after a sting and vanished for fear of mafia revenge."),
    ("W grudniu [[1970||tysiąc dziewięćset siedemdziesiątego]] roku prezydent [[Nixon||Nikson]] rzeczywiście przyznał mu odznakę federalnego biura do walki z narkotykami.", "In December [[1970||nineteen seventy]] President Nixon really did give him a badge from the federal Bureau of Narcotics and Dangerous Drugs."),
    ("Spotkanie odbyło się na jego własną prośbę, a odznaka była tylko honorowa.", "The meeting was at his own request, and the badge was purely honorary."),
    ("W aktach [[FBI||Ef Bi Aj]] o Elvisie jest sześćset osiemdziesiąt trzy strony.", "The FBI's files on Elvis run to six hundred and eighty-three pages."),
    ("Dotyczą głównie gróźb i prób wymuszeń wobec niego, a nie śledztwa przeciw niemu.", "They mostly concern threats and extortion attempts against him, not an investigation of him."),
    ("W [[1977||tysiąc dziewięćset siedemdziesiątym siódmym]] roku [[FBI||Ef Bi Aj]] prowadziło też operację przeciw oszustom, którzy próbowali wyłudzić pieniądze od rodziny Elvisa.", "In [[1977||nineteen seventy-seven]] the FBI also ran an operation against swindlers who tried to cheat Elvis's family out of money."),
    ("Zwolennicy teorii widzą w tym dowód na jego tajną rolę, ale według opisów chodziło o oszustwo wobec jego ojca.", "Supporters see proof of a secret role in this, but accounts say it was a fraud against his father."),
    ("Telewizyjny program z [[1992||tysiąc dziewięćset dziewięćdziesiątego drugiego]] roku, który badał tę teorię, uznał jednak, że Elvis nie żyje.", "A television special from [[1992||nineteen ninety-two]] that investigated the theory concluded that Elvis was dead."),
 ], shots=[("face", [0], "in"), ("nixon", [1], "in"), ("nixon#2", [2], "out"), ("cF", [3, 4], "in"), ("ad#2", [5], "in"), ("glfront#2", [6], "in"), ("face#2", [7], "in")]),
 dict(id="c4", n=4, name=("Teoria 3: leki, nie serce", "Theory 3: drugs, not the heart"), pairs=[
    ("Trzecia teoria mówi, że prawdziwą przyczyną były leki, a nie serce.", "The third theory says the real cause was drugs, not the heart."),
    ("Badania toksykologiczne wykazały w jego organizmie kilkanaście leków, między innymi morfinę, [[kodeinę||kodejinę]] i [[Valium||Walium]].", "Toxicology reports listed more than a dozen drugs in his body, including morphine, codeine and Valium."),
    ("Jego lekarz, [[George Nichopoulos||Dżordż Nikopulos]], przepisał ponad dziewiętnaście tysięcy dawek w niecałe trzy lata, twierdziła w [[1981||tysiąc dziewięćset osiemdziesiątym pierwszym]] roku prokuratura.", "His doctor, [[George Nichopoulos||George Nikopoulos]], prescribed more than nineteen thousand doses in under three years, the prosecution said in [[1981||nineteen eighty-one]]."),
    ("Ława przysięgłych uniewinniła go w [[1981||tysiąc dziewięćset osiemdziesiątym pierwszym]] roku, ale lekarz później stracił licencję.", "A jury acquitted him in [[1981||nineteen eighty-one]], but he later lost his medical licence."),
    ("Pełny raport z sekcji nigdy nie został upubliczniony i należy do rodziny, podała agencja [[AP||Ej Pi]].", "The full autopsy report has never been made public and belongs to the family, the AP reported."),
    ("W [[1994||tysiąc dziewięćset dziewięćdziesiątym czwartym]] roku urzędnicy stanu [[Tennessee||Tenesi]] nie znaleźli dowodów, że świadectwo zgonu sfałszowano.", "In [[1994||nineteen ninety-four]] Tennessee officials found no evidence that the death certificate was falsified."),
    ("Sam [[Nichopoulos||Nikopulos]] mówił później, że przyczyną mogły być przewlekłe problemy jelitowe.", "[[Nichopoulos||Nikopoulos]] himself later said chronic bowel problems may have been the cause."),
 ], shots=[("diaz", [0], "in"), ("diaz#2", [1], "out"), ("cD", [2], "in"), ("div#2", [3], "in"), ("ad#3", [4], "in"), ("imp2#2", [5], "in"), ("sun#2", [6], "in")]),
 dict(id="c5", n=5, name=("Teoria 4: pusty grób", "Theory 4: the empty grave"), pairs=[
    ("Czwarta teoria mówi, że w grobie Elvisa nikogo nie ma.", "The fourth theory says there is nobody in Elvis's grave."),
    ("Dwudziestego dziewiątego sierpnia [[1977||tysiąc dziewięćset siedemdziesiątego siódmego]] roku policja aresztowała mężczyzn przy cmentarzu [[Forest Hill||Forest Hil]] w [[Memphis||Memfis]].", "On the twenty-ninth of August [[1977||nineteen seventy-seven]] police arrested men at Forest Hill Cemetery in Memphis."),
    ("Oskarżono ich o próbę wykradzenia ciała, ale adwokat podejrzanych nazwał to żartem, a zarzuty ostatecznie wycofano.", "They were accused of trying to steal the body, but a lawyer for the suspects called it a hoax, and the charges were eventually dropped."),
    ("Drugiego października szczątki Elvisa i jego matki przeniesiono do posiadłości [[Graceland||Grejslend]].", "On the second of October the remains of Elvis and his mother were moved to the Graceland estate."),
    ("Dziś jego grób stoi tuż przy domu, a na płycie jest napis Elvis Aaron Presley.", "Today his grave stands right beside the house, and the plaque reads Elvis Aaron Presley."),
    ("Nikt nie przedstawił dowodu, że grób jest pusty.", "Nobody has presented proof that the grave is empty."),
 ], shots=[("grave2", [0], "in"), ("cA", [1], "in"), ("cA#2", [2], "out"), ("grave2#2", [3], "in"), ("grave#2", [4], "in"), ("grave2#3", [5], "out")]),
]
OUTRO = [
    ("Żadna z czterech teorii nie ma dowodu, ale każda wyrosła z prawdziwego faktu.", "None of the four theories has proof, but each one grew from a real fact."),
    ("Którą z nich uważasz za najbardziej przekonującą?", "Which one do you find the most convincing?"),
]
OUTRO_SHOTS = [("cV", [0], "in"), ("face#3", [1], "out")]
LANGS = ("pl", "en")

SOURCES = ["Wikipedia: Elvis Presley death conspiracy theories (en.wikipedia.org/wiki/Elvis_Presley_death_conspiracy_theories)",
           "HISTORY.com: How did Elvis Presley die? (history.com/articles/elvis-presley-death-cause)",
           "AP (Deseret News, 30.09.1994): Probe uncovers no lies on Elvis death certificate (deseret.com/1994/9/30/19133712/probe-uncovers-no-lies-on-elvis-death-certificate/)",
           "AOL/The New York Times: Elvis Presley's would-be body snatchers arrested (aol.com/elvis-presley-body-snatchers-arrested-161952554.html)",
           "Wikipedia: Elvis Presley, George C. Nichopoulos, FBI files on Elvis Presley",
           "Smithsonian Magazine: When Elvis met Nixon (smithsonianmag.com/history/when-elvis-met-nixon-69892425)",
           "Newsweek: Revisiting the conspiracies that have kept Elvis Presley alive; The Week: Elvis Presley death conspiracies",
           "Jalopnik: Elvis Presley's private jets were caught up in an FBI sting (jalopnik.com/1851687804)"]
MUSIC = {"title": "Sunflower Slow Drag (Scott Joplin & Scott Hayden), wykonanie United States Marine Band, 1994",
         "page": "https://commons.wikimedia.org/wiki/File:Scott_Joplin%27s_%22Sunflower_Slow_Drag%22_performed_by_the_United_States_Marine_Band.oga",
         "licence": "domena publiczna (dzieło rządu USA; kompozycja ok. 1901) / public domain (US government work; composition c. 1901)"}

FACT_SRC = "Wikipedia, HISTORY.com, AP, AOL/NYT, Smithsonian, Newsweek"
TITLE = ("Teorie spiskowe o śmierci Elvisa: co jest udokumentowane, a co plotką", "Elvis death conspiracy theories: what is documented and what is rumour")
H1 = TITLE
HEAD = ("Cztery teorie spiskowe o śmierci Elvisa Presleya sprawdzone jedna po drugiej: „Elvis żyje”, „agent rządu i mafia”, „leki, nie serce” i „pusty grób”. Przy każdym ujęciu napis mówi, czy to, co słyszysz, jest udokumentowane, sporne czy plotką bez dowodów. Źródła podane poniżej. Część zdjęć ma charakter ilustracyjny (np. lotnisko i leki z innych lat), co jest zaznaczone.",
        "Four conspiracy theories about the death of Elvis Presley checked one by one: “Elvis is alive”, “government agent and the mafia”, “drugs, not the heart” and “the empty grave”. On every shot a label says whether what you hear is documented, disputed or rumour without proof. Sources are listed below. Some photos are illustrative (for example the airport and the medicine, from other years), which is marked.")
CHECKED = "16.12.2026"
OUTNAME = "elvis_teorie_spiskowe"

def blocks():
    yield "h", HOOK, HOOK_SHOTS
    for c in CH: yield c["id"], c["pairs"], c["shots"]
    yield "o", OUTRO, OUTRO_SHOTS
