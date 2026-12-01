"""Film #8 — komentarz do „The 15 Most Dangerous Places on Earth” (History X, CC BY, 1XTmxNKOwqY). PL + EN + HI.

Teza: wideo podaje liczby i twierdzenia. Z każdego z piętnastu miejsc sprawdzam jedno twierdzenie ze źródeł otwartych
w sesji (1.12.2026) i daję stempel: POTWIERDZONE / NIEŚCISŁE / BŁĘDNE. Werdykty to moje oceny „twierdzenie wideo kontra
źródło”, wpisane ręcznie na podstawie FACTS; make_texts6.py sprawdza, czy słowo w tekście zgadza się z kodem.

Składnia tekstu: [[napis||mowa]] — napis (cyfry, poprawna pisownia) do podpisu, mowa do syntezatora.
Zdania we wszystkich językach muszą mieć tę samą liczbę. Zdania nie mogą zawierać wewnętrznych . ! ? ।
Kody werdyktu: F = potwierdzone, T = nieścisłe, N = błędne. Krotki zdań: (pl, en, hi).
"""
import re

SRC = {
    "id": "1XTmxNKOwqY",
    "title": "The 15 Most Dangerous Places on Earth",
    "author": "History X",
    "url": "https://www.youtube.com/watch?v=1XTmxNKOwqY",
    "license": "Creative Commons Attribution license (reuse allowed)",
}

# okna oryginału (s źródła); początek/koniec na granicach słów z ASR
WINDOWS = {"oym": (55.92, 60.88), "dar": (126.84, 133.10), "fra": (241.18, 247.04), "skel": (320.00, 325.64),
           "nat": (428.85, 434.99), "lut": (505.05, 511.49), "dan": (614.03, 620.25), "sen": (740.99, 747.73),
           "dv": (814.17, 820.03), "drk": (866.23, 871.27), "snk": (919.36, 925.16), "cat": (953.60, 959.88),
           "ata": (991.38, 998.06), "k2": (1075.04, 1080.98), "kiv": (1113.88, 1120.30)}

VERDICT = {
    "F": {"pl": "POTWIERDZONE", "en": "CONFIRMED", "hi": "पुष्टि हुई", "rgb": (86, 204, 130)},
    "T": {"pl": "NIEŚCISŁE", "en": "INEXACT", "hi": "सटीक नहीं", "rgb": (255, 196, 61)},
    "N": {"pl": "BŁĘDNE", "en": "WRONG", "hi": "गलत", "rgb": (255, 105, 97)},
}
WORD = {"pl": {"F": "potwierdzone", "T": "nieścisłe", "N": "błędne"},
        "en": {"F": "confirmed", "T": "inexact", "N": "wrong"},
        "hi": {"F": "पुष्टि", "T": "सटीक नहीं", "N": "गलत"}}
VERDICT_START = {"pl": "Werdykt", "en": "Verdict", "hi": "फैसला"}

# Fakty (strony otwarte w tej sesji 30.11–1.12.2026). Wideo = co mówi wideo (ASR); źródło = co podają strony.
FACTS = {
    "oym": "Wideo: odnotowano minus 71 °C. Wikipedia (Oymyakon): oficjalny rekord −67,7 °C, 6.02.1933; −71,2 °C ze stycznia 1924 to "
           "'unofficial reading' z pomnika; 'coldest permanently inhabited human settlement on Earth'. Zdjęcia: Wierchojańsk, nie Ojmiakon "
           "(brak wolnych zdjęć Ojmiakonu).",
    "dar": "Wideo: dzicz przerywa Drogę Panamerykańską. Wikipedia (Darién Gap): droga urywa się w Yaviza (Panama) i wznawia w Turbo (Kolumbia), "
           "'roughly 106 km (66 mi) away'; 'no road, not even a primitive one'. Zdjęcia z 1927 (Puerto Piñas, chata nad Sambú) są archiwalne.",
    "fra": "Wideo: tajpan pustynny, paraliż w kilka minut, na wyspie Fraser. Wikipedia (K'gari): 18 gatunków węży, jedna trzecia groźna, "
           "wymieniony wąż brunatny wschodni, tajpana nie wymieniono. Wikipedia (Inland taipan): 'endemic to semiarid regions of central-eastern "
           "Australia' (Channel Country); 'Neurotoxic paralysis usually takes 2–4 hours to become clinically detectable'; ciężkie zatrucie "
           "w skrajnych przypadkach śmiertelne w ok. 45 min.",
    "skel": "Wideo: gęsta mgła i nieprzewidywalne prądy winne wrakom. Wikipedia (Skeleton Coast): 'upwelling of the cold Benguela current gives "
            "rise to dense ocean fogs'; wraki 'caused by offshore rocks and fog'; prądy nie są nazwane przyczyną; 'Hundreds of vessels'.",
    "nat": "Wideo: pH do 10,5. Live Science: 'the lake's pH can reach 10.5', woda do 60 °C. Wikipedia (Lake Natron): pH 'greater than 12', woda do "
           "60 °C, powietrze 'frequently above 40 °C', 2,5 mln flamingów małych. Źródła różnią się.",
    "lut": "Wideo: powierzchnia powyżej 70 °C wg satelitów. Wikipedia (Lut Desert): 70,7 °C powierzchni piasku w 2005 (MODIS, NASA Aqua), "
           "'hottest land surface on Earth'; w 2019 autorzy podali 80,83 °C; solniska.",
    "dan": "Wideo: często ponad 50 °C. Wikipedia (Danakil Desert): 'highest temperature ever recorded is 49 °C (121 °F)'; Dallol średnia roczna "
           "34,6 °C (1960–66); średnia roczna maksimów 41,2 °C; Dallol 92 m p.p.m.",
    "sen": "Wideo: strzały w stronę helikoptera, mieszkańcy żywi. Wikipedia/wikiwand (North Sentinel Island): koniec grudnia 2004, ok. 3 dni po "
           "trzęsieniu ziemi, helikopter: mieszkańcy 'shot arrows and threw spears and stones'; strefa zakazu 5 mil morskich.",
    "dv": "Wideo: powyżej 56 °C. NPS (Death Valley weather): '134°F (57°C) on July 10, 1913', rekord świata.",
    "drk": "Wideo: fale do 12 m. Wikipedia (Drake Passage): 'waves top 40 feet (12 m)', szerokość 800 km, między Cape Horn a Szetlandami "
           "Południowymi.",
    "snk": "Wideo: do pięciu węży na m². Wikipedia (Ilha da Queimada Grande): 43 ha, 2000–4000 węży, starsza ocena ok. 430 000 "
           "'revised downward'. Rachunek: 430 000 m² / 4 000 = 107 m², / 2 000 = 215 m² na węża (mój).",
    "cat": "Wideo: widoczne do 300 nocy w roku. Wikipedia (Catatumbo lightning): 140–160 nocy w roku, do dziewięciu godzin dziennie. "
           "Mental Floss: 260 nocy w roku.",
    "ata": "Wideo: najsuchsze miejsce na planecie. Wikipedia (Atacama Desert): 'driest nonpolar desert in the world', druga najsuchsza w ogóle; "
           "'commonly known as the driest place in the world'; możliwy brak znaczącego deszczu 1570–1971; NASA testuje tu przyrządy dla Marsa.",
    "k2": "Wideo: na czterech zdobywców jeden ginie przy zejściu. Wikipedia (K2): 8611 m; 'prior to 2021, approximately one person had died on the "
          "mountain for every four who reached the summit'; do sierpnia 2023 ok. 800 wejść i 96 ofiar podczas prób; 145 wejść 22.07.2022. "
          "Rachunek 96/800 ≈ 1 na 8 (mój).",
    "kiv": "Wideo: miliardy m³ metanu i CO2, bomba zegarowa. Wikipedia (Lake Kivu): 65 km³ metanu, 256 km³ CO2, 'chance of suffering a limnic "
           "eruption every 1000 years', 'two million people living nearby'; granica DR Konga i Rwandy.",
}

# ---------- zimny start ----------
HOOK1 = [("Najbardziej suche miejsce na Ziemi?", "The driest place on Earth?", "धरती की सबसे सूखी जगह?"),
         ("Tak wideo opisuje pustynię Atakama.", "That is how the video describes the Atacama.", "वीडियो अटाकामा को ऐसे ही बताता है।"),
         ("A to jest ulewa nad Atakamą.", "And this is a downpour over the Atacama.", "और यह अटाकामा के ऊपर मूसलाधार बारिश है।"),
         ("Wikipedia: najbardziej sucha pustynia poza biegunami.", "Wikipedia: the driest desert outside the poles.", "विकिपीडिया: ध्रुवों के बाहर सबसे सूखा रेगिस्तान।"),
         ("Druga na świecie, nie pierwsza.", "Second in the world, not first.", "दुनिया में दूसरा, पहला नहीं।")]
HOOK1_SHOTS = [("ata1", [0, 1], "ata1@h1"), ("ata1", [2], "ata1@h2"), ("ata3", [3, 4], None)]
HOOK1_POPS = {0: ("najsuchsze?", "driest?", "सबसे सूखा?"), 2: ("ulewa", "downpour", "बारिश"), 4: ("nr 2, nie nr 1", "No. 2, not No. 1", "नंबर 2, नंबर 1 नहीं")}

HOOK2 = [("Wąż, który paraliżuje w kilka minut?", "A snake that paralyses in minutes?", "एक साँप जो कुछ मिनटों में लकवा मार दे?"),
         ("Tak wideo straszy na wyspie Fraser.", "That is how the video scares us on Fraser Island.", "वीडियो फ़्रेज़र द्वीप पर ऐसे ही डराता है।"),
         ("Ale tajpan pustynny żyje na półpustyniach w głębi lądu.", "But the inland taipan lives on semi-arid plains far inland.", "लेकिन इनलैंड टाइपन महाद्वीप के भीतरी अर्ध-रेगिस्तानी मैदानों में रहता है।"),
         ("Wikipedia o wyspie go nie wymienia.", "Wikipedia's page on the island never names it.", "द्वीप के बारे में विकिपीडिया उसका नाम नहीं लेता।")]
HOOK2_SHOTS = [("fra1", [0, 1], "fra1@h2"), ("fra2", [2, 3], None)]
HOOK2_POPS = {0: ("w kilka minut?", "in minutes?", "कुछ मिनटों में?"), 3: ("nie na wyspie", "not on the island", "द्वीप पर नहीं")}

# obietnica: stemple na zdaniach 2, 3, 4
HOOK3 = [("Piętnaście miejsc z jednego wideo o najniebezpieczniejszych miejscach Ziemi.", "Fifteen places from one video about the most dangerous places on Earth.", "धरती की सबसे ख़तरनाक जगहों पर बने एक वीडियो से पंद्रह जगहें।"),
         ("Z każdego sprawdzam jedną liczbę.", "From each, I check one claim.", "हर जगह का एक दावा हम जाँचते हैं।"),
         ("Zgadza się: potwierdzone.", "It checks out: confirmed.", "सही निकला: पुष्टि।"),
         ("Z zastrzeżeniem: nieścisłe.", "Fine print: inexact.", "शर्त के साथ: सटीक नहीं।"),
         ("Źródło mówi co innego: błędne.", "The source says otherwise: wrong.", "स्रोत कुछ और कहता है: गलत।"),
         ("Ile z piętnastu się obroni?", "How many of the fifteen hold up?", "पंद्रह में से कितने टिकेंगे?"),
         ("Zaczynamy od [[Ojmiakonu||Ojmiakonu]].", "We start with [[Oymyakon||Oymiakon]].", "शुरुआत [[ओयम्याकोन||ओयम्याकोन]] से।")]
HOOK3_STAMPS = [("F", 2), ("T", 3), ("N", 4)]
PROMISE_BG = ["lut1", "dan1", "drk2", "ata2", "k21", "kiv2", "oym3"]

# ---------- rozdziały ----------
# a: lektor na fragmencie oryginału; b: lektor na zdjęciach; shots: (zdjęcie, [zdania b], klucz ruchu lub None)
CH = [
 {"id": "oym", "n": 1, "name": {"pl": "Ojmiakon (Rosja)", "en": "Oymyakon (Russia)", "hi": "ओयम्याकोन (रूस)"}, "verdict": "T",
  "a": [("Wideo: minus siedemdziesiąt jeden stopni.", "The video: minus seventy-one degrees.", "वीडियो: माइनस इकहत्तर डिग्री।")],
  "b": [("Wolnych zdjęć Ojmiakonu nie znalazłem.", "I found no free photo of Oymyakon.", "ओयम्याकोन की कोई मुक्त-लाइसेंस तस्वीर मुझे नहीं मिली।"),
        ("To pomnik w [[Wierchojańsku||Wierchojańsku]], który też mieni się biegunem zimna.", "This is a monument in [[Verkhoyansk||Verhoyansk]], another town that claims the cold pole.", "यह [[वेरखोयांस्क||वेरखोयांस्क]] का स्मारक है, जो खुद को ठंड का ध्रुव कहता है।"),
         ("Wikipedia: oficjalny rekord to minus [[67,7 °C||sześćdziesiąt siedem i siedem dziesiątych]].", "Wikipedia: the official record is minus [[67.7 °C||sixty-seven point seven]].", "विकिपीडिया: आधिकारिक रिकॉर्ड माइनस [[67.7 °C||सड़सठ दशमलव सात]] डिग्री सेल्सियस है।"),
         ("Zmierzono go szóstego lutego tysiąc dziewięćset trzydziestego trzeciego.", "It was measured on the sixth of February, nineteen thirty-three.", "यह छह फ़रवरी उन्नीस सौ तैंतीस को मापा गया था।"),
         ("Minus [[71,2||siedemdziesiąt jeden i dwie dziesiąte]] to odczyt z tysiąc dziewięćset dwudziestego czwartego.", "Minus [[71.2||seventy-one point two]] is a reading from nineteen twenty-four.", "माइनस [[71.2||इकहत्तर दशमलव दो]] उन्नीस सौ चौबीस की रीडिंग है।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem liczba jest prawdziwa, ale nieoficjalna.", "My read: a real reading, but an unofficial one.", "मेरी राय: रीडिंग असली है, पर अनौपचारिक।")],
  "shots": [("oym1", [0, 1], None), ("oym2", [2, 3], None), ("oym3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {2: ("oficjalnie: −67,7 °C", "official: −67.7 °C", "आधिकारिक: −67.7 °C"), 4: ("1924: −71,2 °C (nieoficjalne)", "1924: −71.2 °C (unofficial)", "1924: −71.2 °C (अनौपचारिक)")},
  "apop": {0: ("wideo: −71 °C", "video: −71 °C", "वीडियो: −71 °C")},
  "sources": ["https://en.wikipedia.org/wiki/Oymyakon"]},

 {"id": "dar", "n": 2, "name": {"pl": "Szczelina Darién (Panama)", "en": "Darién Gap (Panama)", "hi": "दारियन गैप (पनामा)"}, "verdict": "F",
  "a": [("Wideo: tak dziko, że przerywa Drogę Panamerykańską.", "The video: so wild it breaks the Pan-American Highway.", "वीडियो: इतना जंगली कि पैन-अमेरिकन हाईवे टूट जाता है।")],
  "b": [("Ścieżka w dżungli [[Darién||Darien]], rok dwa tysiące trzynasty.", "A jungle path in the [[Darién||Dahryen]], photographed in twenty thirteen.", "[[दारियन||दारियन]] के जंगल की पगडंडी, दो हज़ार तेरह की तस्वीर।"),
        ("Wikipedia: nie ma tam drogi, nawet prymitywnej.", "Wikipedia: no road there, not even a primitive one.", "विकिपीडिया: वहाँ कोई सड़क नहीं, आदिम सड़क भी नहीं।"),
        ("To Puerto Piñas, zdjęcie archiwalne z tysiąc dziewięćset dwudziestego siódmego.", "This is Puerto Piñas, an archive photo from nineteen twenty-seven.", "यह पुएर्तो पिन्यास है, उन्नीस सौ सत्ताईस की पुरानी तस्वीर।"),
        ("Wikipedia: Droga Panamerykańska urywa się w [[Yaviza||Jawiza]] w Panamie.", "Wikipedia: the Pan-American Highway stops at [[Yaviza||Yaveeza]] in Panama.", "विकिपीडिया: पैन-अमेरिकन हाईवे पनामा के [[यावीज़ा||यावीज़ा]] में रुक जाता है।"),
         ("Wznawia się w Turbo w Kolumbii, jakieś [[106 km||sto sześć kilometrów]] dalej.", "It resumes at Turbo in Colombia, about [[106 km||one hundred six kilometres]] away.", "यह कोलंबिया के तुर्बो में फिर शुरू होता है, लगभग [[106 km||एक सौ छह किलोमीटर]] दूर।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem wideo ma rację: droga naprawdę się tu urywa.", "My read: the video is right, the road really breaks here.", "मेरी राय: वीडियो सही है, सड़क सचमुच यहाँ टूटती है।")],
  "shots": [("dar1", [0, 1], None), ("dar2", [2, 3], None), ("dar3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {4: ("≈ 106 km bez drogi", "≈ 106 km, no road", "≈ 106 km, सड़क नहीं")},
  "apop": {},
  "sources": ["https://en.wikipedia.org/wiki/Dari%C3%A9n_Gap"]},

 {"id": "fra", "n": 3, "name": {"pl": "K'gari / Fraser (Australia)", "en": "K'gari / Fraser Island (Australia)", "hi": "के'गारी / फ़्रेज़र द्वीप (ऑस्ट्रेलिया)"}, "verdict": "N",
  "a": [("Wideo: tajpan pustynny, paraliż w kilka minut.", "The video: the inland taipan, paralysis in minutes.", "वीडियो: इनलैंड टाइपन, कुछ मिनटों में लकवा।")],
  "b": [("Wrak statku [[Maheno||Maheno]] na plaży wyspy [[K'gari||Gari]].", "The Maheno shipwreck on the beach of [[K'gari||Gurri]].", "[[के'गारी||गारी]] द्वीप के तट पर महेनो जहाज़ का मलबा।"),
        ("Wikipedia: osiemnaście gatunków węży, jedna trzecia groźna.", "Wikipedia: eighteen species of snakes, a third dangerous.", "विकिपीडिया: साँपों की अठारह प्रजातियाँ, एक तिहाई ख़तरनाक।"),
        ("A to dingo, inny mieszkaniec wyspy.", "And a dingo, another resident of the island.", "और यह डिंगो है, द्वीप का एक और निवासी।"),
        ("Wikipedia wymienia węża brunatnego, nie tajpana.", "Wikipedia names the eastern brown snake, not the taipan.", "विकिपीडिया भूरे साँप का नाम लेता है, टाइपन का नहीं।"),
        ("Tajpan żyje na półpustyniach, a paraliż wykrywa się po [[2–4 godzinach||dwóch do czterech godzinach]].", "The taipan lives on semi-arid plains, and paralysis shows after [[2–4 hours||two to four hours]].", "टाइपन अर्ध-रेगिस्तानी मैदानों में रहता है, और लकवा [[2–4 घंटे||दो से चार घंटे]] बाद दिखता है।"),
         ("Werdykt: błędne.", "Verdict: wrong.", "फैसला: गलत।"),
         ("Moim zdaniem wideo przeniosło węża z innej części kontynentu.", "My read: the video moved a snake in from another part of the continent.", "मेरी राय: वीडियो ने महाद्वीप के दूसरे हिस्से का साँप यहाँ रख दिया।")],
  "shots": [("fra1", [0, 1], None), ("fra2", [2, 3], None), ("fra3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {3: ("tajpana tu nie ma", "no taipan listed", "सूची में टाइपन नहीं"), 4: ("paraliż: 2–4 godziny", "paralysis: 2–4 hours", "लकवा: 2–4 घंटे")},
  "apop": {0: ("wideo: w kilka minut", "video: in minutes", "वीडियो: कुछ मिनटों में")},
  "sources": ["https://www.wikiwand.com/en/K'gari", "https://en.wikipedia.org/wiki/Inland_taipan"]},

 {"id": "skel", "n": 4, "name": {"pl": "Wybrzeże Szkieletów (Namibia)", "en": "Skeleton Coast (Namibia)", "hi": "स्केलेटन कोस्ट (नामीबिया)"}, "verdict": "T",
  "a": [("Wideo: winne mgła i nieprzewidywalne prądy.", "The video blames fog and unpredictable currents.", "वीडियो: दोष कोहरे और अनिश्चित धाराओं का।")],
  "b": [("Wrak [[Suiderkus||Sajderkus]] na [[Wybrzeżu Szkieletów||Wybrzeżu Szkieletów]].", "The Suiderkus wreck on the Skeleton Coast.", "स्केलेटन कोस्ट पर सुइडरकस जहाज़ का मलबा।"),
        ("Wikipedia: setki statków.", "Wikipedia: hundreds of vessels.", "विकिपीडिया: सैकड़ों जहाज़।"),
        ("Tu [[Zeila||Zejla]] w przyboju.", "Here, the Zeila in the surf.", "यहाँ ज़ीला लहरों में।"),
        ("Zimny prąd [[Benguela||Bengela]] rodzi gęste mgły.", "The cold Benguela current gives rise to dense fogs.", "ठंडी बेंगुएला धारा घना कोहरा पैदा करती है।"),
        ("Wrak [[Eduard Bohlen||Eduard Bolen]]: wraki to skutek skał przybrzeżnych i mgły.", "The Eduard Bohlen wreck: Wikipedia ties wrecks to offshore rocks and fog.", "एडुआर्ड बोलेन का मलबा: विकिपीडिया मलबों को तटीय चट्टानों और कोहरे से जोड़ता है।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem wideo pomija skały, które źródło stawia obok mgły.", "My read: the video skips the rocks that the source puts next to the fog.", "मेरी राय: वीडियो उन चट्टानों को छोड़ देता है जिन्हें स्रोत कोहरे के साथ रखता है।")],
  "shots": [("skel1", [0, 1], None), ("skel2", [2, 3], None), ("skel3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {1: ("setki statków", "hundreds of ships", "सैकड़ों जहाज़"), 4: ("skały + mgła", "rocks + fog", "चट्टानें + कोहरा")},
  "apop": {},
  "sources": ["https://en.wikipedia.org/wiki/Skeleton_Coast"]},

 {"id": "nat", "n": 5, "name": {"pl": "Jezioro Natron (Tanzania)", "en": "Lake Natron (Tanzania)", "hi": "नैट्रॉन झील (तंज़ानिया)"}, "verdict": "T",
  "a": [("Wideo: pH dochodzi do dziesięciu i pół.", "The video: pH reaches ten point five.", "वीडियो: पीएच दस दशमलव पाँच तक पहुँचता है।")],
  "b": [("Jezioro [[Natron||Natron]] z satelity, marzec dwa tysiące siedemnastego.", "Lake [[Natron||Naytron]] from space, March twenty seventeen.", "उपग्रह से [[नैट्रॉन||नैट्रॉन]] झील, मार्च दो हज़ार सत्रह।"),
        ("Wikipedia: woda dochodzi do sześćdziesięciu stopni.", "Wikipedia: the water reaches sixty degrees Celsius.", "विकिपीडिया: पानी साठ डिग्री सेल्सियस तक पहुँचता है।"),
        ("Flamingi małe nad brzegiem jeziora.", "Lesser flamingos at the lake's edge.", "झील के किनारे छोटे फ़्लेमिंगो।"),
        ("Wikipedia: dwa i pół miliona flamingów małych.", "Wikipedia: two and a half million lesser flamingos.", "विकिपीडिया: पच्चीस लाख छोटे फ़्लेमिंगो।"),
        ("[[Live Science||Lajf Sajens]] podaje pH do [[10,5||dziesięciu i pół]], Wikipedia: ponad [[12||dwanaście]].", "Live Science gives a pH up to [[10.5||ten point five]]; Wikipedia says over [[12||twelve]].", "लाइव साइंस पीएच [[10.5||दस दशमलव पाँच]] तक बताता है, विकिपीडिया [[12||बारह]] से ऊपर।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem to kwestia źródła, a liczba wideo jest dolną granicą.", "My read: it depends on the source, and the video's number is the low end.", "मेरी राय: यह स्रोत पर निर्भर है, और वीडियो की संख्या निचली सीमा है।")],
  "shots": [("nat1", [0, 1], None), ("nat2", [2, 3], None), ("nat3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {4: ("10,5 vs ponad 12", "10.5 vs over 12", "10.5 बनाम 12 से ऊपर")},
  "apop": {0: ("wideo: pH 10,5", "video: pH 10.5", "वीडियो: पीएच 10.5")},
  "sources": ["https://www.livescience.com/planet-earth/geology/lake-natron-the-caustic-blood-red-lake-in-tanzania-that-turns-animals-to-stone", "https://www.wikiwand.com/en/articles/Lake_Natron"]},

 {"id": "lut", "n": 6, "name": {"pl": "Pustynia Lut (Iran)", "en": "Lut Desert (Iran)", "hi": "लूत रेगिस्तान (ईरान)"}, "verdict": "F",
  "a": [("Wideo: powierzchnia powyżej siedemdziesięciu stopni.", "The video: a surface above seventy degrees.", "वीडियो: सतह सत्तर डिग्री से ऊपर।")],
  "b": [("Pustynia [[Lut||Lut]] w Iranie, styczeń dwa tysiące dwudziestego.", "The [[Lut||Loot]] Desert in Iran, January twenty twenty.", "ईरान का [[लूत||लूत]] रेगिस्तान, जनवरी दो हज़ार बीस।"),
        ("Wideo mówi o powierzchni, nie o powietrzu.", "The video speaks of the surface, not the air.", "वीडियो सतह की बात करता है, हवा की नहीं।"),
        ("Wikipedia: pustynię pokrywają solne równiny.", "Wikipedia: salt flats cover the desert.", "विकिपीडिया: रेगिस्तान में नमक के मैदान फैले हैं।"),
        ("W dwa tysiące piątym satelita NASA zmierzył [[70,7 °C||siedemdziesiąt i siedem dziesiątych]].", "In twenty oh five, a NASA satellite measured [[70.7 °C||seventy point seven]].", "दो हज़ार पाँच में नासा के उपग्रह ने [[70.7 °C||सत्तर दशमलव सात]] डिग्री सेल्सियस मापा।"),
         ("Wikipedia: to najgorętsza powierzchnia lądu na Ziemi.", "Wikipedia: the hottest land surface on Earth.", "विकिपीडिया: धरती की सबसे गर्म ज़मीनी सतह।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem wideo ma rację, ale to temperatura gruntu.", "My read: the video is right, but it is ground temperature.", "मेरी राय: वीडियो सही है, पर यह ज़मीन का तापमान है।")],
  "shots": [("lut1", [0, 1], None), ("lut2", [2, 3], None), ("lut3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {3: ("2005: 70,7 °C", "2005: 70.7 °C", "2005: 70.7 °C")},
  "apop": {0: ("wideo: > 70 °C", "video: > 70 °C", "वीडियो: > 70 °C")},
  "sources": ["https://en.wikipedia.org/wiki/Lut_Desert"]},

 {"id": "dan", "n": 7, "name": {"pl": "Danakil (Etiopia)", "en": "Danakil (Ethiopia)", "hi": "दानाकिल (इथियोपिया)"}, "verdict": "T",
  "a": [("Wideo: często ponad pięćdziesiąt stopni.", "The video: often above fifty degrees.", "वीडियो: अक्सर पचास डिग्री से ऊपर।")],
  "b": [("Jezioro lawy [[Erta Ale||Erta Ale]] w Etiopii.", "The [[Erta Ale||Erta Ahleh]] lava lake in Ethiopia.", "इथियोपिया में [[एर्टा आले||एर्टा आले]] की लावा झील।"),
        ("Wikipedia: najwyższa zmierzona temperatura to [[49 °C||czterdzieści dziewięć]].", "Wikipedia: the highest recorded temperature is [[49 °C||forty-nine]].", "विकिपीडिया: दर्ज उच्चतम तापमान [[49 °C||उनचास]] डिग्री सेल्सियस है।"),
         ("To znowu [[Erta Ale||Erta Ale]], inne ujęcie.", "Another view of [[Erta Ale||Erta Ahleh]].", "यह फिर [[एर्टा आले||एर्टा आले]] है, दूसरा दृश्य।"),
         ("Średnia roczna maksimów to [[41,2 °C||czterdzieści jeden i dwie dziesiąte]].", "The annual average high is [[41.2 °C||forty-one point two]].", "सालाना औसत अधिकतम तापमान [[41.2 °C||इकतालीस दशमलव दो]] डिग्री सेल्सियस है।"),
         ("Cała [[Danakil||Dannakill]] z satelity: [[Dallol||Dalol]] leży dziewięćdziesiąt dwa metry pod poziomem morza.", "The whole [[Danakil||Dannakill]] seen from a satellite: [[Dallol||Dalol]] lies ninety-two metres below sea level.", "पूरा [[दानाकिल||दानाकिल]] उपग्रह से: [[दालोल||दालोल]] समुद्र तल से बयानवे मीटर नीचे है।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem upał jest ekstremalny, ale rekord to czterdzieści dziewięć, nie pięćdziesiąt.", "My read: extreme heat, but the record is forty-nine, not fifty.", "मेरी राय: गर्मी चरम है, पर रिकॉर्ड उनचास है, पचास नहीं।")],
  "shots": [("dan1", [0, 1], None), ("dan2", [2, 3], None), ("dan3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {1: ("rekord: 49 °C", "record: 49 °C", "रिकॉर्ड: 49 °C"), 3: ("średnia maks.: 41,2 °C", "avg. high: 41.2 °C", "औसत अधिकतम: 41.2 °C")},
  "apop": {0: ("wideo: > 50 °C", "video: > 50 °C", "वीडियो: > 50 °C")},
  "sources": ["https://en.wikipedia.org/wiki/Danakil_Desert"]},

 {"id": "sen", "n": 8, "name": {"pl": "North Sentinel (Indie)", "en": "North Sentinel Island (India)", "hi": "नॉर्थ सेंटिनल द्वीप (भारत)"}, "verdict": "F",
  "a": [("Wideo: strzały w stronę helikoptera.", "The video: arrows towards the helicopter.", "वीडियो: हेलीकॉप्टर की ओर तीर।")],
  "b": [("[[North Sentinel||Nort Sentinel]] z satelity: las otoczony rafą.", "[[North Sentinel||North Sentinel]] from space: forest ringed by a reef.", "उपग्रह से [[नॉर्थ सेंटिनल||नॉर्थ सेंटिनल]]: चट्टानी रीफ़ से घिरा जंगल।"),
        ("Zdjęć z ziemi nie ma: obowiązuje strefa zakazu pięciu mil morskich.", "No ground photos exist: a five-nautical-mile exclusion zone applies.", "ज़मीन की तस्वीरें नहीं हैं: पाँच समुद्री मील का प्रतिबंधित क्षेत्र लागू है।"),
        ("Andamany z satelity, pierwszego lutego dwa tysiące osiemnastego.", "The Andaman Islands from space, first of February, twenty eighteen.", "उपग्रह से अंडमान द्वीप, एक फ़रवरी दो हज़ार अठारह।"),
        ("Wikipedia: pod koniec grudnia dwa tysiące czwartego, trzy dni po trzęsieniu ziemi.", "Wikipedia: late December, two thousand four, three days after the earthquake.", "विकिपीडिया: दिसंबर दो हज़ार चार के अंत में, भूकंप के तीन दिन बाद।"),
         ("Do helikoptera strzelano z łuków i rzucano włóczniami i kamieniami.", "Islanders shot arrows at the helicopter and threw spears and stones.", "हेलीकॉप्टर पर तीर चलाए गए और भाले और पत्थर फेंके गए।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem wideo ma rację, a to zdarzenie jest dobrze opisane.", "My read: the video is right, and the event is well documented.", "मेरी राय: वीडियो सही है, और घटना अच्छी तरह दर्ज है।")],
  "shots": [("sen1", [0, 1], None), ("sen2", [2, 3], None), ("sen1", [4, 5, 6], "sen1~2")],
  "vi": 5,
  "pops": {1: ("strefa zakazu: 5 mil morskich", "exclusion zone: 5 nm", "प्रतिबंधित क्षेत्र: 5 समुद्री मील")},
  "apop": {},
  "sources": ["https://www.wikiwand.com/en/articles/North_Sentinel_Island"]},

 {"id": "dv", "n": 9, "name": {"pl": "Dolina Śmierci (USA)", "en": "Death Valley (USA)", "hi": "डेथ वैली (अमेरिका)"}, "verdict": "F",
  "a": [("Wideo: może przekroczyć pięćdziesiąt sześć stopni.", "The video: it can exceed fifty-six degrees.", "वीडियो: छप्पन डिग्री से ऊपर जा सकता है।")],
  "b": [("Okolice [[Furnace Creek||Fyrnys Krik]] w Dolinie Śmierci.", "The area around Furnace Creek in Death Valley.", "डेथ वैली में फ़र्नेस क्रीक का इलाक़ा।"),
        ("Park Narodowy: rekord świata to sto trzydzieści cztery stopnie Fahrenheita.", "The National Park Service: the world record is one hundred thirty-four degrees Fahrenheit.", "राष्ट्रीय उद्यान सेवा: विश्व रिकॉर्ड एक सौ चौंतीस डिग्री फ़ारेनहाइट है।"),
         ("[[Badwater||Badłoter]] widziany z punktu [[Dante's View||Dantes Wiu]].", "Badwater seen from Dante's View.", "डैंटेज़ व्यू से दिखता बैडवॉटर।"),
         ("Dziesiątego lipca tysiąc dziewięćset trzynastego: [[57 °C||pięćdziesiąt siedem stopni Celsjusza]].", "The tenth of July, nineteen thirteen: [[57 °C||fifty-seven degrees Celsius]].", "दस जुलाई उन्नीस सौ तेरह: [[57 °C||सत्तावन डिग्री सेल्सियस]]।"),
         ("Wydmy [[Mesquite||Meskit]] w tej samej dolinie.", "The Mesquite dunes in the same valley.", "उसी घाटी के मेस्कीट रेत के टीले।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem wideo mówi „może przekroczyć”, a rekord to potwierdza.", "My read: the video says it can exceed, and the record confirms that.", "मेरी राय: वीडियो कहता है ऊपर जा सकता है, और रिकॉर्ड इसे पक्का करता है।")],
  "shots": [("dv1", [0, 1], None), ("dv2", [2, 3], None), ("dv3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {1: ("134 °F", "134 °F", "134 °F"), 3: ("1913: 57 °C", "1913: 57 °C", "1913: 57 °C")},
  "apop": {0: ("wideo: > 56 °C", "video: > 56 °C", "वीडियो: > 56 °C")},
  "sources": ["https://home.nps.gov/deva/learn/nature/weather-and-climate.htm"]},

 {"id": "drk", "n": 10, "name": {"pl": "Cieśnina Drake'a", "en": "Drake Passage", "hi": "ड्रेक जलडमरूमध्य"}, "verdict": "F",
  "a": [("Wideo: fale do dwunastu metrów.", "The video: waves up to twelve metres.", "वीडियो: बारह मीटर तक की लहरें।")],
  "b": [("Albatros nad [[Cieśniną Drake'a||Cieśniną Dreka]], szesnastego stycznia dwa tysiące dwudziestego piątego.", "An albatross over the Drake Passage, sixteenth of January, twenty twenty-five.", "ड्रेक जलडमरूमध्य के ऊपर एक एल्बाट्रॉस, सोलह जनवरी दो हज़ार पच्चीस।"),
        ("Wikipedia: cieśnina ma osiemset kilometrów szerokości.", "Wikipedia: the passage is eight hundred kilometres wide.", "विकिपीडिया: यह जलडमरूमध्य आठ सौ किलोमीटर चौड़ा है।"),
        ("Tego dnia morze było wyraźnie wzburzone.", "That day the sea was clearly rough.", "उस दिन समुद्र साफ़ तौर पर उबल रहा था।"),
        ("Wikipedia: fale przekraczają czterdzieści stóp, czyli [[12 m||dwanaście metrów]].", "Wikipedia: waves top forty feet, which is [[12 m||twelve metres]].", "विकिपीडिया: लहरें चालीस फ़ुट से ऊपर जाती हैं, यानी [[12 m||बारह मीटर]]।"),
         ("Inny albatros w tej samej cieśninie.", "Another albatross in the same passage.", "उसी जलडमरूमध्य में एक और एल्बाट्रॉस।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem wideo ma rację, bo mówi o maksimum.", "My read: the video is right, because it speaks of a maximum.", "मेरी राय: वीडियो सही है, क्योंकि वह अधिकतम की बात करता है।")],
  "shots": [("drk1", [0, 1], None), ("drk2", [2, 3], None), ("drk3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {3: ("40 stóp = 12 m", "40 ft = 12 m", "40 फ़ुट = 12 m")},
  "apop": {0: ("wideo: do 12 m", "video: up to 12 m", "वीडियो: 12 m तक")},
  "sources": ["https://www.wikiwand.com/en/articles/Drake_Passage"]},

 {"id": "snk", "n": 11, "name": {"pl": "Wyspa Węży (Brazylia)", "en": "Snake Island (Brazil)", "hi": "साँपों का द्वीप (ब्राज़ील)"}, "verdict": "N",
  "a": [("Wideo: nawet pięć węży na metr kwadratowy.", "The video: up to five snakes per square metre.", "वीडियो: प्रति वर्ग मीटर पाँच साँप तक।")],
  "b": [("[[Bothrops insularis||Botrops insularis]], mieszkaniec tej wyspy.", "[[Bothrops insularis||Bothrops insularis]], the island's resident.", "[[बोथ्रोप्स इंसुलैरिस||बोथ्रोप्स इंसुलैरिस]], इस द्वीप का निवासी।"),
        ("Wyspa ma [[43 ha||czterdzieści trzy hektary]].", "The island covers [[43 ha||forty-three hectares]].", "द्वीप [[43 ha||तैंतालीस हेक्टेयर]] का है।"),
        ("Węży jest od [[2000||dwóch]] do [[4000||czterech tysięcy]].", "It holds [[2,000||two]] to [[4,000||four thousand]] snakes.", "यहाँ [[2000||दो]] से [[4000||चार हज़ार]] साँप हैं।"),
        ("Wychodzi jeden wąż na [[107||sto siedem]] do [[215||dwustu piętnastu]] metrów kwadratowych.", "That works out to one snake per [[107||one hundred seven]] to [[215||two hundred fifteen]] square metres.", "यानी [[107||एक सौ सात]] से [[215||दो सौ पंद्रह]] वर्ग मीटर पर एक साँप।"),
         ("Starsze szacunki mówiły o czterystu trzydziestu tysiącach, potem je obniżono.", "Older estimates said four hundred thirty thousand, later revised downward.", "पुराने अनुमान चार लाख तीस हज़ार के थे, बाद में घटाए गए।"),
         ("Werdykt: błędne.", "Verdict: wrong.", "फैसला: गलत।"),
         ("Moim zdaniem pięć na metr to setki razy za dużo, to mój rachunek.", "My read: five per metre is hundreds of times too many, by my arithmetic.", "मेरी राय: प्रति मीटर पाँच सैकड़ों गुना ज़्यादा है, यह मेरा हिसाब है।")],
  "shots": [("snk1", [0, 1], None), ("snk2", [2, 3], None), ("snk1", [4, 5, 6], "snk1~2")],
  "vi": 5,
  "pops": {2: ("2000–4000 węży", "2,000–4,000 snakes", "2000–4000 साँप"), 3: ("1 wąż / 107–215 m²", "1 snake / 107–215 m²", "1 साँप / 107–215 m²")},
  "apop": {0: ("wideo: 5 węży / m²", "video: 5 snakes / m²", "वीडियो: 5 साँप / m²")},
  "sources": ["https://en.wikipedia.org/wiki/Ilha_da_Queimada_Grande"]},

 {"id": "cat", "n": 12, "name": {"pl": "Błyskawice Catatumbo (Wenezuela)", "en": "Catatumbo Lightning (Venezuela)", "hi": "कैटाटुम्बो बिजली (वेनेज़ुएला)"}, "verdict": "T",
  "a": [("Wideo: widoczne nawet trzysta nocy w roku.", "The video: visible up to three hundred nights a year.", "वीडियो: साल में तीन सौ रातों तक दिखती है।")],
  "b": [("Błyskawice [[Catatumbo||Katatumbo]], zdjęcie z poziomu wody.", "[[Catatumbo||Katatoombo]] lightning, photographed from the water.", "[[कैटाटुम्बो||कैटाटुम्बो]] की बिजली, पानी के स्तर से ली गई तस्वीर।"),
        ("Wikipedia: od [[140||stu czterdziestu]] do [[160||stu sześćdziesięciu]] nocy w roku.", "Wikipedia: [[140||one hundred forty]] to [[160||one hundred sixty]] nights a year.", "विकिपीडिया: साल में [[140||एक सौ चालीस]] से [[160||एक सौ साठ]] रातें।"),
         ("Jezioro [[Maracaibo||Maracajbo]] z satelity, grudzień dwa tysiące osiemnastego.", "Lake [[Maracaibo||Maracybo]] from space, December twenty eighteen.", "उपग्रह से [[माराकाइबो||माराकाइबो]] झील, दिसंबर दो हज़ार अठारह।"),
         ("[[Mental Floss||Mental Flos]] podaje [[260||dwieście sześćdziesiąt]] nocy.", "Mental Floss says [[260||two hundred sixty]] nights.", "मेंटल फ़्लॉस [[260||दो सौ साठ]] रातें बताता है।"),
         ("Mapa błyskawic NASA opisuje to miejsce.", "NASA's lightning map labels this place.", "नासा का बिजली का नक्शा इस जगह को चिह्नित करता है।"),
         ("Wikipedia: burze trwają do dziewięciu godzin dziennie.", "Wikipedia: storms last up to nine hours a day.", "विकिपीडिया: तूफ़ान दिन में नौ घंटे तक चलते हैं।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem trzysta to górna granica, której żadne źródło nie podaje.", "My read: three hundred is a ceiling that no source gives.", "मेरी राय: तीन सौ ऐसी ऊपरी सीमा है जो कोई स्रोत नहीं देता।")],
  "shots": [("cat1", [0, 1], None), ("cat2", [2, 3], None), ("cat3", [4, 5, 6, 7], None)],
  "vi": 6,
  "pops": {1: ("140–160 nocy", "140–160 nights", "140–160 रातें"), 3: ("260 nocy", "260 nights", "260 रातें")},
  "apop": {0: ("wideo: do 300 nocy", "video: up to 300 nights", "वीडियो: 300 रातों तक")},
  "sources": ["https://www.wikiwand.com/en/Catatumbo_lightning", "https://www.mentalfloss.com/posts/catatumbo-lightning-storm-facts"]},

 {"id": "ata", "n": 13, "name": {"pl": "Atakama (Chile)", "en": "Atacama (Chile)", "hi": "अटाकामा (चिली)"}, "verdict": "T",
  "a": [("Wideo: najbardziej suche miejsce na planecie.", "The video: the driest place on the planet.", "वीडियो: ग्रह की सबसे सूखी जगह।")],
  "b": [("Ulewa nad [[Atakamą||Atakamą]], zdjęcie obserwatorium ESO.", "A downpour over the [[Atacama||Atakahma]], photographed by the ESO observatory.", "[[अटाकामा||अटाकामा]] के ऊपर मूसलाधार बारिश, ईएसओ वेधशाला की तस्वीर।"),
        ("Wikipedia: możliwe, że przez setki lat nie spadł tu znaczący deszcz.", "Wikipedia: possibly no significant rain for hundreds of years.", "विकिपीडिया: संभव है सैकड़ों साल तक यहाँ कोई ख़ास बारिश नहीं हुई।"),
        ("NASA testowała tu przyrządy dla Marsa.", "NASA has tested instruments for Mars here.", "नासा ने यहाँ मंगल ग्रह के उपकरणों का परीक्षण किया है।"),
        ("Wikipedia: najbardziej sucha pustynia poza biegunami.", "Wikipedia: the driest nonpolar desert in the world.", "विकिपीडिया: दुनिया का सबसे सूखा गैर-ध्रुवीय रेगिस्तान।"),
         ("Ale druga pod względem suchości w ogóle.", "But only second driest overall.", "लेकिन कुल मिलाकर दूसरी सबसे सूखी।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem „najbardziej suche” wymaga dopisku „poza biegunami”.", "My read: “driest” needs the footnote “outside the poles”.", "मेरी राय: सबसे सूखी के साथ ध्रुवों को छोड़कर जोड़ना चाहिए।")],
  "shots": [("ata1", [0, 1], None), ("ata2", [2, 3], None), ("ata3", [4, 5, 6], None)],
  "vi": 5,
  "pops": {3: ("najsuchsza poza biegunami", "driest outside the poles", "ध्रुवों के बाहर सबसे सूखी"), 4: ("nr 2 w ogóle", "No. 2 overall", "कुल मिलाकर नंबर 2")},
  "apop": {},
  "sources": ["https://www.wikiwand.com/en/articles/Atacama_Desert"]},

 {"id": "k2", "n": 14, "name": {"pl": "K2 (Pakistan / Chiny)", "en": "K2 (Pakistan / China)", "hi": "के2 (पाकिस्तान / चीन)"}, "verdict": "T",
  "a": [("Wideo: na czterech zdobywców jeden ginie.", "The video: one death for every four summiteers.", "वीडियो: हर चार शिखर-विजेताओं पर एक मौत।")],
  "b": [("[[K2||Ka dwa]] ma [[8611 m||osiem tysięcy sześćset jedenaście metrów]], to drugi szczyt świata.", "[[K2||K two]] stands [[8,611 m||eight thousand six hundred eleven metres]] high, second in the world.", "[[K2||के टू]] की ऊँचाई [[8611 m||आठ हज़ार छह सौ ग्यारह मीटर]] है, दुनिया में दूसरा।"),
        ("Wikipedia: przed rokiem dwa tysiące dwudziestym pierwszym jedna ofiara na czterech zdobywców.", "Wikipedia: before twenty twenty-one, one death for every four who summited.", "विकिपीडिया: दो हज़ार इक्कीस से पहले हर चार शिखर-विजेताओं पर एक मौत।"),
         ("Dwudziestego drugiego lipca dwa tysiące dwudziestego drugiego było [[145||sto czterdzieści pięć]] wejść.", "On the twenty-second of July, twenty twenty-two, there were [[145||one hundred forty-five]] summits.", "बाईस जुलाई दो हज़ार बाईस को [[145||एक सौ पैंतालीस]] चढ़ाइयाँ हुईं।"),
         ("Do sierpnia dwa tysiące dwudziestego trzeciego: około [[800||ośmiuset]] wejść i [[96||dziewięćdziesiąt sześć]] ofiar.", "By August twenty twenty-three: about [[800||eight hundred]] summits and [[96||ninety-six]] deaths.", "अगस्त दो हज़ार तेईस तक: लगभग [[800||आठ सौ]] चढ़ाइयाँ और [[96||छियानवे]] मौतें।"),
         ("To z grubsza jeden zgon na osiem wejść, to mój rachunek.", "Roughly one death per eight summits, by my arithmetic.", "यह लगभग आठ चढ़ाइयों पर एक मौत है, यह मेरा हिसाब है।"),
         ("Werdykt: nieścisłe.", "Verdict: inexact.", "फैसला: सटीक नहीं।"),
         ("Moim zdaniem wideo podaje stare dane jak dzisiejsze.", "My read: the video presents an old figure as today's.", "मेरी राय: वीडियो पुराना आँकड़ा आज का बताकर देता है।")],
  "shots": [("k21", [0, 1], None), ("k22", [2, 3], None), ("k23", [4, 5, 6], None)],
  "vi": 5,
  "pops": {1: ("przed 2021: 1 na 4", "before 2021: 1 in 4", "2021 से पहले: 4 में 1"), 3: ("≈ 800 wejść, 96 ofiar", "≈ 800 summits, 96 deaths", "≈ 800 चढ़ाइयाँ, 96 मौतें")},
  "apop": {0: ("wideo: 1 na 4", "video: 1 in 4", "वीडियो: 4 में 1")},
  "sources": ["https://www.wikiwand.com/en/articles/K2"]},

 {"id": "kiv", "n": 15, "name": {"pl": "Jezioro Kivu (DR Konga / Rwanda)", "en": "Lake Kivu (DR Congo / Rwanda)", "hi": "किवु झील (कांगो / रवांडा)"}, "verdict": "F",
  "a": [("Wideo: miliardy metrów sześciennych gazu.", "The video: billions of cubic metres of gas.", "वीडियो: अरबों घन मीटर गैस।")],
  "b": [("Jezioro [[Kivu||Kiwu]] od strony Konga.", "Lake [[Kivu||Keevoo]], seen from the Congo side.", "कांगो की ओर से [[किवु||किवु]] झील।"),
        ("Wikipedia: leży na granicy Konga i Rwandy.", "Wikipedia: it lies on the border of the Congo and Rwanda.", "विकिपीडिया: यह कांगो और रवांडा की सीमा पर है।"),
        ("Wikipedia: na dnie jest [[65 km³||sześćdziesiąt pięć kilometrów sześciennych]] metanu.", "Wikipedia: the lake bed holds [[65 km³||sixty-five cubic kilometres]] of methane.", "विकिपीडिया: तल में [[65 km³||पैंसठ घन किलोमीटर]] मीथेन है।"),
        ("I [[256 km³||dwieście pięćdziesiąt sześć kilometrów sześciennych]] dwutlenku węgla.", "And [[256 km³||two hundred fifty-six cubic kilometres]] of carbon dioxide.", "और [[256 km³||दो सौ छप्पन घन किलोमीटर]] कार्बन डाइऑक्साइड।"),
         ("Wikipedia: wybuch gazu może się zdarzyć raz na tysiąc lat.", "Wikipedia: a gas eruption could come once every thousand years.", "विकिपीडिया: गैस विस्फोट का मौक़ा हर हज़ार साल में एक बार है।"),
         ("W pobliżu mieszka dwa miliony ludzi.", "Two million people live nearby.", "पास में बीस लाख लोग रहते हैं।"),
         ("Werdykt: potwierdzone.", "Verdict: confirmed.", "फैसला: पुष्टि हुई।"),
         ("Moim zdaniem „bomba zegarowa” to metafora, ale liczby są prawdziwe.", "My read: “time bomb” is a metaphor, but the numbers are real.", "मेरी राय: टाइम बम एक रूपक है, पर संख्याएँ असली हैं।")],
  "shots": [("kiv1", [0, 1], None), ("kiv2", [2, 3], None), ("kiv3", [4, 5, 6, 7], None)],
  "vi": 6,
  "pops": {2: ("65 km³ metanu", "65 km³ methane", "65 km³ मीथेन"), 3: ("256 km³ CO₂", "256 km³ CO₂", "256 km³ CO₂")},
  "apop": {0: ("wideo: miliardy m³", "video: billions of m³", "वीडियो: अरबों m³")},
  "sources": ["https://en.wikipedia.org/wiki/Lake_Kivu"]},
]
CH_BY = {c["id"]: c for c in CH}
ORDER = [c["id"] for c in CH]

# ---------- zakończenie ----------
OUTRO = [("Podsumujmy.", "Let's count.", "चलिए गिनती करें।"),
         ("Sześć razy: potwierdzone.", "Six times: confirmed.", "छह बार: पुष्टि।"),
         ("Siedem razy: nieścisłe.", "Seven times: inexact.", "सात बार: सटीक नहीं।"),
         ("Dwa razy: błędne.", "Twice: wrong.", "दो बार: गलत।"),
         ("Wideo rzadko zmyśla, częściej upraszcza.", "The video rarely invents, more often it simplifies.", "वीडियो कम गढ़ता है, ज़्यादा सरल बना देता है।"),
         ("Rekordy się starzeją, a wideo nie.", "Records get old, the video does not.", "रिकॉर्ड पुराने होते हैं, वीडियो नहीं।"),
         ("Liczby i źródła są w opisie.", "The numbers and sources are in the description.", "संख्याएँ और स्रोत विवरण में हैं।"),
         ("Teraz pytanie do ciebie.", "Now a question for you.", "अब आपसे एक सवाल।"),
         ("Które z tych piętnastu miejsc odwiedziłbyś mimo ostrzeżeń?", "Which of these fifteen places would you visit despite the warnings?", "इन पंद्रह जगहों में से आप चेतावनियों के बावजूद किसे देखने जाएँगे?"),
         ("Napisz w komentarzu, a następny film będzie o miejscu z największą liczbą głosów.", "Tell me in the comments, and the next video will be about the place with the most votes.", "टिप्पणी में लिखिए, और अगला वीडियो सबसे ज़्यादा वोट वाली जगह पर होगा।")]
OUTRO_TALLY = [("F", 1), ("T", 2), ("N", 3)]
OUTRO_WORDS = {"pl": {"F": "Sześć", "T": "Siedem", "N": "Dwa"}, "en": {"F": "Six", "T": "Seven", "N": "Twice"},
               "hi": {"F": "छह", "T": "सात", "N": "दो"}}
LANGS = ("pl", "en", "hi")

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
