# Seria „jak się starzeją” — tabela v3 (nowe przeszukanie 20.12.2026, rozszerzone)

Przeszukano Wikimedia Commons dla 388 osób (387 poprawnie rozpoznanych i z danymi). Dane surowe: `kandydaci_v4_2026-12-20.json` (każda osoba ma listę wszystkich użytecznych plików: tytuł, rok, wiek, licencja, rozmiar, dowód). Lista wejściowa: `lista_osob_v3.json`. Skaner: `people/life.py`, agregacja: `people/agg_life.py`.

**Co zmieniło się względem tabeli v2 (10.12.2026):** (1) kategorie przeszukiwane do głębokości 3 i do 80 podkategorii (było 2 i 40); (2) dodatkowe wyszukiwanie plików po strukturalnym znaczniku „przedstawia” (P180 = osoba) oraz po nazwie, także poza kategoriami osoby; (3) drugi próg szerokości: obok ≥1200 px liczone też ≥800 px (zdjęcia 800–1199 px są użyteczne w filmie, ale na pełnym ekranie 1080p są miękkie; w filmie o Taylor użyłem jednego 1172×1480); (4) lista wydłużona z 66 do 389 osób; (5) kolumna „ciąg” = najdłuższy ciąg kolejnych przedziałów wieku z ≥3 zdjęciami (film bez dziury w życiorysie).

**Liczone są tylko pliki CC0 / domena publiczna / CC BY**, z dowodem, że to ta osoba (znacznik „przedstawia” lub nazwa w tytule/opisie), z datą dającą się ustalić (z metadanych, opisu lub tytułu). Odrzucone: CC BY-SA, NC, ND, „do sprawdzenia”, pliki z ograniczeniami. Data bywa datą przesłania pliku, więc przed wyborem trzeba obejrzeć zdjęcia (w filmach część kandydatów odpada: okładki, kolaże, błędne daty, zdjęcia z dziećmi). Plakaty i okładki są w liczbie, ale w danych surowych oznaczone.

Kolumny: przedziały wieku = liczba zdjęć ≥1200 px, w nawiasie ≥800 px. Pokryte = przedziały z ≥3 zdjęciami (≥1200 px / ≥800 px). Ciąg = najdłuższy ciąg kolejnych przedziałów pokrytych (≥1200 / ≥800). „Dod.” = pliki znalezione dodatkowo wyszukiwaniem poza kategoriami.

## Wnioski (20.12.2026)

**Czy da się znaleźć większe pokrycie? Tak, ale umiarkowanie.** Osób z pełnym pokryciem wszystkich 5 przedziałów wieku (po ≥3 wolne zdjęcia ≥1200 px) jest 7, było 4: Shirley Temple, Albert Einstein, Winston Churchill, Elizabeth Taylor, Elizabeth II (wszyscy już zrobieni) oraz dwie nowe, **Franklin D. Roosevelt** i **Gerald Ford**. Przy progu ≥800 px dochodzą cztery: Charles de Gaulle, George W. Bush, Helen Keller, Theodore Roosevelt. Nowych bohaterów z pełnym pokryciem jest więc tylko dwóch, bo głównym ograniczeniem jest to, że na Commons prawie nie ma wolnych zdjęć z dzieciństwa i młodości większości sław. Wyjątek to zbiory archiwów państwowych (NARA, biblioteki prezydenckie): dlatego prezydenci USA mają pełne życiorysy (Ford 50 zdjęć z lat 0–12, FDR 46 z lat 0–12 i 97 z lat 13–19).

**4 z 5 przy ≥1200 px (18 osób):** Pelé, Mickey Rooney, Lyndon B. Johnson, Ginger Rogers, Muhammad Ali (zrobiony), George W. Bush, Fred Astaire, Marlene Dietrich, Mary Pickford, Mike Tyson, Pablo Picasso, Charlie Chaplin (w v2 miał 2 z 5), Liza Minnelli, Charles III, Ernest Hemingway, Helen Keller, Brooke Shields, Stevie Wonder. Przy ≥800 px dochodzą: Diego Maradona, Sophia Loren, Indira Gandhi, Dalajlama, Dolly Parton, książę Filip.

**Co wniosły nowe metody:** głębsze kategorie (głębokość 3) i wyszukiwanie po znaczniku „przedstawia” dodały pliki leżące poza kategorią osoby. Najwięcej zyskali politycy z archiwów (kolumna „Dod.”: setki dodatkowych plików, np. Ford 445, G. W. Bush 582), u aktorów starej Hollywood zysk jest mały. Próg 800 px daje pełne pokrycie u 4 dodatkowych osób, ale zdjęcia 800–1199 px są miękkie na pełnym ekranie 1080p.

**Ograniczenia, których nie wolno pominąć:**
- Liczby to pliki z licencją CC0/PD/CC BY z dowodem, że to ta osoba, i z datą, którą udało się odczytać. To jeszcze nie są użyteczne zdjęcia do filmu: część to zdjęcia grupowe, dokumenty, okładki, kolaże, zdjęcia z dziećmi, albo data pochodzi z opisu i bywa błędna. Przy Taylor z 157 plików uznanych za użyteczne w filmie wystąpiło 17. Przed wyborem bohatera trzeba obejrzeć zdjęcia.
- Pełne życiorysy prezydentów USA to w dużej części domowe fotografie rodzinne i serie z jednego albumu, więc różnorodność może być mniejsza, niż sugeruje liczba.
- Nie sprawdzałem zdjęć wzrokiem, tylko metadane z Commons. Daty „rok” bywają datą przesłania.
- Nie przeszukiwałem innych źródeł niż Wikimedia Commons (np. Library of Congress, Flickr Commons), więc bohaterowie z małą liczbą plików tu mogą mieć więcej gdzie indziej.
- Pierwsza próba skanu (20 zadań naraz) została odrzucona z powodu limitów zapytań (błędy 429); tabela pochodzi z drugiego skanu (10 zadań, z odczekiwaniem), w którym nie wystąpił żaden błąd zapytania.
- Yuri Gagarin: brak kategorii na Commons w danych Wikidata, więc bez wyniku.

## Podsumowanie liczbowe

| Pokryte przedziały (≥3 zdjęcia) | 5 z 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| osób, zdjęcia ≥1200 px | 7 | 18 | 71 | 153 | 116 | 22 |
| osób, zdjęcia ≥800 px | 11 | 22 | 89 | 156 | 102 | 7 |

Dla porównania tabela v2 (66 osób, ≥1200 px, mniejszy zasięg wyszukiwania): 5 z 5 miały 4 osoby (Churchill, Einstein, Taylor, Temple).

Ciąg 5 (pełne życie bez dziury): ≥1200 px — 7 osób, ≥800 px — 11 osób.

| # | Osoba | Lata | 0–12 | 13–19 | 20–39 | 40–59 | 60+ | Pokryte | Ciąg | Pliki kat. / użyt. łącznie | Dod. | v2 pokryte | Status (v2) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Gerald Ford | 1913–2006 | 50 (51) | 16 (17) | 39 (42) | 56 (59) | 433 (452) | 5 / 5 z 5 | 5 / 5 | 736 / 847 | 445 | – | nowa |
| 2 | Theodore Roosevelt | 1858–1919 | 2 (3) | 1 (7) | 12 (28) | 419 (463) | 14 (14) | 3 / 5 z 5 | 3 / 5 | 702 / 693 | 415 | – | nowa |
| 3 | Elizabeth II | 1926–2022 | 18 (21) | 10 (13) | 89 (139) | 59 (69) | 246 (272) | 5 / 5 z 5 | 5 / 5 | 686 / 529 | 485 | 4 z 5 | gotowy #11 |
| 4 | Franklin D. Roosevelt | 1882–1945 | 46 (46) | 97 (97) | 165 (166) | 82 (90) | 63 (91) | 5 / 5 z 5 | 5 / 5 | 700 / 608 | 73 | – | nowa |
| 5 | Winston Churchill | 1874–1965 | 10 (11) | 3 (3) | 24 (31) | 16 (21) | 283 (396) | 5 / 5 z 5 | 5 / 5 | 703 / 569 | 367 | 5 z 5 | gotowy #14 (PL+EN, 11.12.2026) |
| 6 | George W. Bush | 1946– | 3 (7) | 1 (5) | 14 (23) | 168 (216) | 163 (198) | 4 / 5 z 5 | 3 / 5 | 701 / 460 | 582 | – | nowa |
| 7 | Albert Einstein | 1879–1955 | 6 (7) | 7 (10) | 23 (29) | 119 (152) | 24 (31) | 5 / 5 z 5 | 5 / 5 | 708 / 312 | 127 | 5 z 5 | gotowy #12 |
| 8 | Charles de Gaulle | 1890–1970 | 2 (6) | 2 (3) | 3 (7) | 72 (109) | 45 (56) | 3 / 5 z 5 | 3 / 5 | 671 / 247 | 22 | – | nowa |
| 9 | Helen Keller | 1880–1968 | 2 (3) | 5 (7) | 93 (142) | 18 (20) | 5 (7) | 4 / 5 z 5 | 4 / 5 | 415 / 287 | 39 | – | nowa |
| 10 | Elizabeth Taylor | 1932–2011 | 4 (4) | 10 (17) | 54 (89) | 23 (30) | 7 (10) | 5 / 5 z 5 | 5 / 5 | 429 / 157 | 0 | 5 z 5 | gotowy #21 (kształt 9–55 lat) |
| 11 | Shirley Temple | 1928–2014 | 19 (29) | 5 (8) | 16 (17) | 9 (9) | 6 (7) | 5 / 5 z 5 | 5 / 5 | 154 / 76 | 3 | 5 z 5 | gotowy #10 |
| 12 | Muhammad Ali | 1942–2016 | 0 (2) | 24 (27) | 222 (286) | 28 (34) | 17 (23) | 4 / 4 z 5 | 4 / 4 | 590 / 395 | 9 | 4 z 5 | gotowy #16 (PL+EN, 14.12.2026) |
| 13 | Pelé | 1940–2022 | 2 (2) | 9 (13) | 56 (119) | 6 (30) | 70 (75) | 4 / 4 z 5 | 4 / 4 | 546 / 304 | 22 | – | nowa |
| 14 | Mary Pickford | 1892–1979 | 10 (10) | 8 (10) | 138 (190) | 10 (16) | 2 (2) | 4 / 4 z 5 | 4 / 4 | 637 / 248 | 12 | – | nowa |
| 15 | Diego Maradona | 1960–2020 | 1 (1) | 12 (37) | 34 (95) | 22 (26) | 1 (4) | 3 / 4 z 5 | 3 / 4 | 495 / 168 | 27 | – | nowa |
| 16 | Stevie Wonder | 1950– | 0 (0) | 4 (6) | 4 (6) | 28 (34) | 63 (65) | 4 / 4 z 5 | 4 / 4 | 183 / 111 | 0 | – | nowa |
| 17 | Mike Tyson | 1966– | 0 (0) | 5 (8) | 42 (58) | 9 (15) | 13 (13) | 4 / 4 z 5 | 4 / 4 | 172 / 94 | 1 | – | nowa |
| 18 | Ernest Hemingway | 1899–1961 | 9 (9) | 9 (9) | 25 (33) | 27 (33) | 2 (2) | 4 / 4 z 5 | 4 / 4 | 276 / 130 | 60 | – | nowa |
| 19 | Dolly Parton | 1946–2026 | 0 (0) | 3 (3) | 11 (13) | 2 (5) | 46 (52) | 3 / 4 z 5 | 2 / 4 | 270 / 73 | 1 | 3 z 5 | do zrobienia |
| 20 | Sophia Loren | 1934– | 0 (0) | 3 (4) | 32 (43) | 2 (3) | 11 (18) | 3 / 4 z 5 | 2 / 4 | 283 / 68 | 0 | 3 z 5 | do zrobienia |
| 21 | Ginger Rogers | 1911–1995 | 0 (0) | 3 (3) | 31 (54) | 4 (4) | 3 (3) | 4 / 4 z 5 | 4 / 4 | 134 / 68 | 6 | – | nowa |
| 22 | Mickey Rooney | 1920–2014 | 0 (0) | 4 (6) | 12 (15) | 4 (10) | 11 (12) | 4 / 4 z 5 | 4 / 4 | 128 / 47 | 2 | 4 z 5 | do zrobienia |
| 23 | Pablo Picasso | 1881–1973 | 0 (0) | 3 (3) | 13 (19) | 5 (6) | 9 (13) | 4 / 4 z 5 | 4 / 4 | 701 / 112 | 24 | – | nowa |
| 24 | Liza Minnelli | 1946– | 1 (2) | 5 (5) | 6 (9) | 5 (6) | 5 (7) | 4 / 4 z 5 | 4 / 4 | 74 / 29 | 0 | 4 z 5 | do zrobienia |
| 25 | Brooke Shields | 1965– | 2 (2) | 6 (7) | 8 (8) | 6 (8) | 3 (3) | 4 / 4 z 5 | 4 / 4 | 48 / 28 | 2 | 4 z 5 | do zrobienia |
| 26 | Lyndon B. Johnson | 1908–1973 | 3 (3) | 1 (1) | 273 (277) | 436 (532) | 76 (78) | 4 / 4 z 5 | 3 / 3 | 733 / 987 | 487 | – | nowa |
| 27 | Charles III | 1948– | 3 (5) | 0 (0) | 32 (41) | 19 (23) | 484 (527) | 4 / 4 z 5 | 3 / 3 | 703 / 598 | 416 | – | nowa |
| 28 | Prince Philip | 1921–2021 | 2 (3) | 0 (0) | 71 (116) | 23 (25) | 180 (202) | 3 / 4 z 5 | 3 / 3 | 704 / 354 | 160 | – | nowa |
| 29 | Charlie Chaplin | 1889–1977 | 3 (3) | 0 (0) | 120 (147) | 19 (31) | 13 (19) | 4 / 4 z 5 | 3 / 3 | 709 / 243 | 22 | 2 z 5 | do zrobienia |
| 30 | Dalai Lama | 1935– | 1 (3) | 1 (2) | 3 (6) | 2 (4) | 162 (172) | 2 / 4 z 5 | 1 / 3 | 738 / 189 | 181 | – | nowa |
| 31 | Marlene Dietrich | 1901–1992 | 3 (4) | 0 (1) | 26 (42) | 10 (21) | 47 (54) | 4 / 4 z 5 | 3 / 3 | 443 / 152 | 3 | – | nowa |
| 32 | Indira Gandhi | 1917–1984 | 2 (4) | 0 (0) | 1 (6) | 32 (48) | 14 (16) | 2 / 4 z 5 | 2 / 3 | 316 / 106 | 12 | – | nowa |
| 33 | Fred Astaire | 1899–1987 | 3 (3) | 0 (0) | 15 (18) | 8 (21) | 10 (10) | 4 / 4 z 5 | 3 / 3 | 128 / 56 | 3 | – | nowa |
| 34 | Ronald Reagan | 1911–2004 | 0 (0) | 1 (1) | 3 (3) | 10 (12) | 983 (999) | 3 / 3 z 5 | 3 / 3 | 728 / 1038 | 622 | 1 z 5 | do zrobienia |
| 35 | Nancy Reagan | 1921–2016 | 2 (2) | 0 (0) | 5 (6) | 38 (39) | 744 (772) | 3 / 3 z 5 | 3 / 3 | 700 / 827 | 354 | – | nowa |
| 36 | John F. Kennedy | 1917–1963 | 2 (2) | 2 (3) | 18 (22) | 327 (693) | 0 (0) | 2 / 3 z 5 | 2 / 3 | 725 / 864 | 553 | – | nowa |
| 37 | George H. W. Bush | 1924–2018 | 0 (0) | 0 (0) | 4 (5) | 41 (45) | 581 (618) | 3 / 3 z 5 | 3 / 3 | 717 / 728 | 501 | – | nowa |
| 38 | Donald Tusk | 1957– | 0 (0) | 0 (0) | 0 (4) | 327 (337) | 267 (277) | 2 / 3 z 5 | 2 / 3 | 709 / 618 | 456 | – | nowa |
| 39 | Richard Nixon | 1913–1994 | 1 (1) | 1 (1) | 25 (27) | 412 (442) | 107 (114) | 3 / 3 z 5 | 3 / 3 | 701 / 774 | 502 | – | nowa |
| 40 | Joe Biden | 1942– | 1 (1) | 0 (1) | 16 (19) | 25 (31) | 484 (530) | 3 / 3 z 5 | 3 / 3 | 387 / 586 | 592 | – | nowa |
| 41 | Dwight D. Eisenhower | 1890–1969 | 0 (0) | 1 (1) | 7 (10) | 210 (233) | 186 (196) | 3 / 3 z 5 | 3 / 3 | 702 / 534 | 0 | – | nowa |
| 42 | Thomas Edison | 1847–1931 | 1 (1) | 0 (0) | 41 (45) | 47 (56) | 255 (273) | 3 / 3 z 5 | 3 / 3 | 702 / 460 | 87 | – | nowa |
| 43 | Bernie Sanders | 1941– | 0 (0) | 0 (0) | 3 (5) | 6 (16) | 301 (335) | 3 / 3 z 5 | 3 / 3 | 708 / 356 | 343 | – | nowa |
| 44 | Józef Piłsudski | 1867–1935 | 1 (1) | 1 (2) | 3 (4) | 231 (258) | 76 (87) | 3 / 3 z 5 | 3 / 3 | 700 / 431 | 27 | – | nowa |
| 45 | Neil Armstrong | 1930–2012 | 2 (2) | 0 (0) | 226 (243) | 24 (26) | 57 (61) | 3 / 3 z 5 | 3 / 3 | 630 / 352 | 5 | – | nowa |
| 46 | John McCain | 1936–2018 | 0 (1) | 2 (2) | 32 (34) | 11 (11) | 234 (277) | 3 / 3 z 5 | 3 / 3 | 714 / 344 | 192 | – | nowa |
| 47 | Mahatma Gandhi | 1869–1948 | 1 (1) | 0 (0) | 11 (16) | 57 (65) | 185 (235) | 3 / 3 z 5 | 3 / 3 | 703 / 402 | 234 | – | nowa |
| 48 | Buzz Aldrin | 1930– | 0 (0) | 0 (0) | 167 (187) | 3 (5) | 107 (120) | 3 / 3 z 5 | 3 / 3 | 702 / 312 | 25 | – | nowa |
| 49 | John Glenn | 1921–2016 | 0 (0) | 0 (0) | 11 (14) | 174 (196) | 90 (97) | 3 / 3 z 5 | 3 / 3 | 731 / 346 | 7 | – | nowa |
| 50 | Madonna | 1958– | 0 (0) | 0 (0) | 7 (10) | 90 (152) | 106 (133) | 3 / 3 z 5 | 3 / 3 | 718 / 297 | 74 | 3 z 5 | do zrobienia |
| 51 | Paul McCartney | 1942– | 0 (0) | 0 (0) | 24 (30) | 5 (5) | 247 (254) | 3 / 3 z 5 | 3 / 3 | 706 / 289 | 126 | – | nowa |
| 52 | Harry S. Truman | 1884–1972 | 0 (0) | 1 (1) | 9 (9) | 41 (46) | 197 (228) | 3 / 3 z 5 | 3 / 3 | 712 / 537 | 121 | – | nowa |
| 53 | Bill Gates | 1955– | 0 (0) | 1 (1) | 3 (3) | 100 (115) | 147 (160) | 3 / 3 z 5 | 3 / 3 | 715 / 279 | 11 | – | nowa |
| 54 | Arnold Schwarzenegger | 1947– | 0 (0) | 0 (0) | 6 (8) | 30 (31) | 164 (193) | 3 / 3 z 5 | 3 / 3 | 738 / 232 | 6 | 3 z 5 | do zrobienia |
| 55 | Babe Ruth | 1895–1948 | 1 (2) | 9 (11) | 143 (182) | 16 (20) | 0 (0) | 3 / 3 z 5 | 3 / 3 | 409 / 240 | 1 | – | nowa |
| 56 | Tom Hanks | 1956– | 0 (0) | 0 (0) | 7 (17) | 37 (48) | 105 (119) | 3 / 3 z 5 | 3 / 3 | 274 / 185 | 3 | – | nowa |
| 57 | Jack Nicklaus | 1940– | 0 (0) | 0 (0) | 15 (15) | 77 (77) | 68 (71) | 3 / 3 z 5 | 3 / 3 | 190 / 165 | 0 | – | nowa |
| 58 | Tom Cruise | 1962– | 0 (0) | 0 (0) | 15 (26) | 84 (91) | 40 (42) | 3 / 3 z 5 | 3 / 3 | 363 / 159 | 1 | 3 z 5 | do zrobienia |
| 59 | Cher | 1946– | 0 (0) | 1 (1) | 15 (28) | 4 (8) | 116 (121) | 3 / 3 z 5 | 3 / 3 | 584 / 158 | 19 | – | nowa |
| 60 | Frank Sinatra | 1915–1998 | 0 (1) | 0 (0) | 34 (61) | 48 (79) | 12 (13) | 3 / 3 z 5 | 3 / 3 | 705 / 348 | 3 | 2 z 5 | do zrobienia |
| 61 | Michael Jackson | 1958–2009 | 0 (1) | 6 (13) | 77 (96) | 34 (40) | 0 (0) | 3 / 3 z 5 | 3 / 3 | 643 / 222 | 57 | 3 z 5 | film #20 gotowy do oceny (18.12.2026) |
| 62 | Ingrid Bergman | 1915–1982 | 0 (0) | 1 (2) | 33 (55) | 27 (35) | 56 (56) | 3 / 3 z 5 | 3 / 3 | 475 / 165 | 0 | 2 z 5 | do zrobienia |
| 63 | Paul Simon | 1941– | 0 (0) | 0 (0) | 1 (3) | 4 (4) | 130 (133) | 2 / 3 z 5 | 2 / 3 | 176 / 141 | 1 | – | nowa |
| 64 | Louis Armstrong | 1901–1971 | 1 (2) | 0 (0) | 3 (11) | 94 (113) | 11 (13) | 3 / 3 z 5 | 3 / 3 | 700 / 276 | 3 | – | nowa |
| 65 | Orson Welles | 1915–1985 | 1 (1) | 0 (0) | 86 (108) | 4 (9) | 2 (15) | 2 / 3 z 5 | 2 / 3 | 410 / 137 | 2 | – | nowa |
| 66 | Gloria Swanson | 1899–1983 | 0 (0) | 0 (4) | 75 (108) | 12 (17) | 1 (1) | 2 / 3 z 5 | 2 / 3 | 432 / 141 | 4 | – | nowa |
| 67 | Bob Hope | 1903–2003 | 0 (0) | 0 (0) | 4 (5) | 19 (24) | 91 (99) | 3 / 3 z 5 | 3 / 3 | 710 / 196 | 8 | – | nowa |
| 68 | John Wayne | 1907–1979 | 0 (0) | 0 (0) | 17 (57) | 39 (60) | 7 (9) | 3 / 3 z 5 | 3 / 3 | 577 / 174 | 3 | – | nowa |
| 69 | Mark Twain | 1835–1910 | 0 (0) | 0 (0) | 8 (10) | 19 (27) | 63 (85) | 3 / 3 z 5 | 3 / 3 | 423 / 180 | 9 | – | nowa |
| 70 | Leo Tolstoy | 1828–1910 | 0 (0) | 0 (1) | 9 (12) | 9 (10) | 64 (90) | 3 / 3 z 5 | 3 / 3 | 702 / 172 | 49 | – | nowa |
| 71 | Martina Navratilova | 1956– | 0 (0) | 0 (0) | 7 (7) | 84 (84) | 0 (15) | 2 / 3 z 5 | 2 / 3 | 148 / 106 | 0 | – | nowa |
| 72 | Joe Louis | 1914–1981 | 0 (0) | 0 (0) | 83 (99) | 2 (3) | 4 (4) | 2 / 3 z 5 | 1 / 3 | 257 / 114 | 1 | – | nowa |
| 73 | Alfred Hitchcock | 1899–1980 | 0 (1) | 0 (0) | 2 (4) | 16 (24) | 67 (77) | 2 / 3 z 5 | 2 / 3 | 374 / 183 | 4 | – | nowa |
| 74 | Fidel Castro | 1926–2016 | 0 (0) | 0 (0) | 24 (37) | 15 (25) | 39 (42) | 3 / 3 z 5 | 3 / 3 | 673 / 111 | 13 | – | nowa |
| 75 | Marie Curie | 1867–1934 | 1 (1) | 0 (0) | 32 (39) | 44 (58) | 4 (4) | 3 / 3 z 5 | 3 / 3 | 578 / 187 | 17 | – | nowa |
| 76 | Joan Crawford | 1905–1977 | 0 (0) | 1 (2) | 50 (68) | 16 (24) | 2 (4) | 2 / 3 z 5 | 2 / 3 | 318 / 105 | 4 | – | nowa |
| 77 | Mikhail Gorbachev | 1931–2022 | 0 (0) | 1 (1) | 3 (4) | 46 (48) | 34 (42) | 3 / 3 z 5 | 3 / 3 | 476 / 96 | 19 | – | nowa |
| 78 | Keith Richards | 1943– | 0 (0) | 0 (0) | 8 (13) | 1 (4) | 73 (77) | 2 / 3 z 5 | 1 / 3 | 499 / 94 | 15 | – | nowa |
| 79 | Gregory Peck | 1916–2003 | 0 (0) | 0 (1) | 31 (52) | 23 (32) | 6 (9) | 3 / 3 z 5 | 3 / 3 | 292 / 99 | 0 | 2 z 5 | do zrobienia |
| 80 | Yoko Ono | 1933– | 0 (0) | 0 (0) | 35 (42) | 4 (4) | 45 (48) | 3 / 3 z 5 | 3 / 3 | 654 / 94 | 5 | – | nowa |
| 81 | Cary Grant | 1904–1986 | 0 (0) | 0 (0) | 28 (40) | 19 (45) | 4 (6) | 3 / 3 z 5 | 3 / 3 | 277 / 99 | 6 | 3 z 5 | do zrobienia |
| 82 | Rita Hayworth | 1918–1987 | 0 (0) | 4 (7) | 49 (70) | 11 (13) | 0 (0) | 3 / 3 z 5 | 3 / 3 | 196 / 98 | 1 | 3 z 5 | do zrobienia |
| 83 | Bette Davis | 1908–1989 | 0 (0) | 0 (0) | 33 (48) | 14 (25) | 13 (16) | 3 / 3 z 5 | 3 / 3 | 215 / 93 | 0 | 3 z 5 | do zrobienia |
| 84 | Diana Ross | 1944– | 0 (0) | 1 (2) | 20 (22) | 0 (3) | 56 (59) | 2 / 3 z 5 | 1 / 3 | 159 / 86 | 1 | – | nowa |
| 85 | Robin Williams | 1951–2014 | 0 (0) | 0 (0) | 13 (20) | 50 (58) | 7 (8) | 3 / 3 z 5 | 3 / 3 | 173 / 87 | 0 | – | nowa |
| 86 | Barbra Streisand | 1942– | 0 (0) | 0 (0) | 10 (25) | 48 (50) | 8 (9) | 3 / 3 z 5 | 3 / 3 | 275 / 84 | 1 | – | nowa |
| 87 | Mark Hamill | 1951– | 0 (0) | 0 (0) | 3 (4) | 7 (8) | 70 (71) | 3 / 3 z 5 | 3 / 3 | 269 / 84 | 1 | – | nowa |
| 88 | Judy Garland | 1922–1969 | 1 (2) | 8 (17) | 41 (53) | 3 (4) | 0 (0) | 3 / 3 z 5 | 3 / 3 | 280 / 85 | 16 | 2 z 5 | do zrobienia |
| 89 | Jane Fonda | 1937– | 0 (0) | 0 (1) | 13 (20) | 9 (22) | 20 (20) | 3 / 3 z 5 | 3 / 3 | 202 / 63 | 3 | 3 z 5 | do zrobienia |
| 90 | Clark Gable | 1901–1960 | 0 (0) | 5 (5) | 24 (35) | 13 (23) | 0 (0) | 3 / 3 z 5 | 3 / 3 | 235 / 79 | 1 | – | nowa |
| 91 | Lucille Ball | 1911–1989 | 0 (0) | 1 (1) | 10 (15) | 16 (29) | 10 (18) | 3 / 3 z 5 | 3 / 3 | 416 / 69 | 0 | – | nowa |
| 92 | James Stewart | 1908–1997 | 0 (0) | 0 (0) | 18 (29) | 15 (23) | 6 (9) | 3 / 3 z 5 | 3 / 3 | 272 / 78 | 1 | – | nowa |
| 93 | Walt Disney | 1901–1966 | 0 (0) | 1 (1) | 20 (23) | 20 (28) | 8 (8) | 3 / 3 z 5 | 3 / 3 | 704 / 135 | 4 | – | nowa |
| 94 | Bing Crosby | 1903–1977 | 0 (1) | 0 (0) | 11 (18) | 18 (27) | 9 (11) | 3 / 3 z 5 | 3 / 3 | 211 / 68 | 0 | – | nowa |
| 95 | Nikola Tesla | 1856–1943 | 0 (0) | 0 (0) | 12 (21) | 16 (22) | 8 (11) | 3 / 3 z 5 | 3 / 3 | 700 / 166 | 43 | – | nowa |
| 96 | Gina Lollobrigida | 1927–2023 | 0 (0) | 0 (0) | 11 (25) | 16 (19) | 8 (9) | 3 / 3 z 5 | 3 / 3 | 161 / 56 | 1 | – | nowa |
| 97 | Lauren Bacall | 1924–2014 | 0 (0) | 2 (2) | 19 (31) | 13 (13) | 2 (3) | 2 / 3 z 5 | 2 / 3 | 111 / 50 | 2 | 2 z 5 | do zrobienia |
| 98 | David Bowie | 1947–2016 | 0 (0) | 0 (0) | 9 (22) | 3 (5) | 21 (22) | 3 / 3 z 5 | 3 / 3 | 487 / 57 | 8 | – | nowa |
| 99 | Clint Eastwood | 1930– | 0 (0) | 0 (0) | 3 (6) | 11 (18) | 17 (24) | 3 / 3 z 5 | 3 / 3 | 160 / 48 | 4 | 3 z 5 | do zrobienia |
| 100 | Doris Day | 1922–2019 | 1 (1) | 0 (0) | 8 (32) | 3 (8) | 3 (5) | 3 / 3 z 5 | 3 / 3 | 101 / 46 | 1 | – | nowa |
| 101 | Steve Jobs | 1955–2011 | 0 (0) | 1 (3) | 7 (8) | 25 (31) | 0 (0) | 2 / 3 z 5 | 2 / 3 | 577 / 57 | 3 | – | nowa |
| 102 | Stephen King | 1947– | 0 (0) | 0 (0) | 18 (28) | 3 (5) | 7 (9) | 3 / 3 z 5 | 3 / 3 | 124 / 42 | 29 | – | nowa |
| 103 | Malcolm X | 1925–1965 | 0 (0) | 5 (5) | 29 (30) | 2 (4) | 0 (0) | 2 / 3 z 5 | 2 / 3 | 126 / 65 | 3 | – | nowa |
| 104 | Sean Connery | 1930–2020 | 0 (0) | 0 (0) | 8 (10) | 13 (16) | 10 (10) | 3 / 3 z 5 | 3 / 3 | 123 / 36 | 8 | 3 z 5 | do zrobienia |
| 105 | Goldie Hawn | 1945– | 0 (0) | 0 (0) | 1 (3) | 2 (7) | 24 (25) | 1 / 3 z 5 | 1 / 3 | 52 / 35 | 0 | – | nowa |
| 106 | Gene Kelly | 1912–1996 | 0 (0) | 0 (0) | 12 (17) | 12 (15) | 1 (3) | 2 / 3 z 5 | 2 / 3 | 87 / 40 | 1 | – | nowa |
| 107 | Salvador Dalí | 1904–1989 | 0 (0) | 0 (0) | 10 (10) | 18 (19) | 4 (5) | 3 / 3 z 5 | 3 / 3 | 483 / 54 | 10 | – | nowa |
| 108 | Ray Charles | 1930–2004 | 0 (0) | 0 (0) | 8 (9) | 10 (11) | 8 (13) | 3 / 3 z 5 | 3 / 3 | 75 / 38 | 1 | – | nowa |
| 109 | Kirk Douglas | 1916–2020 | 0 (0) | 0 (0) | 5 (8) | 10 (16) | 8 (9) | 3 / 3 z 5 | 3 / 3 | 115 / 33 | 0 | 3 z 5 | do zrobienia |
| 110 | Groucho Marx | 1890–1977 | 0 (0) | 0 (0) | 5 (7) | 7 (17) | 5 (9) | 3 / 3 z 5 | 3 / 3 | 83 / 40 | 1 | – | nowa |
| 111 | Sigmund Freud | 1856–1939 | 1 (1) | 1 (1) | 1 (3) | 8 (10) | 14 (18) | 2 / 3 z 5 | 2 / 3 | 488 / 63 | 12 | – | nowa |
| 112 | Shirley MacLaine | 1934– | 0 (0) | 0 (0) | 10 (17) | 5 (7) | 4 (4) | 3 / 3 z 5 | 3 / 3 | 61 / 28 | 0 | – | nowa |
| 113 | Magic Johnson | 1959– | 0 (0) | 0 (0) | 11 (12) | 7 (8) | 7 (7) | 3 / 3 z 5 | 3 / 3 | 88 / 27 | 1 | – | nowa |
| 114 | Henry Fonda | 1905–1982 | 0 (0) | 0 (0) | 6 (9) | 8 (14) | 1 (4) | 2 / 3 z 5 | 2 / 3 | 80 / 30 | 0 | – | nowa |
| 115 | Chuck Berry | 1926–2017 | 0 (0) | 0 (0) | 10 (11) | 5 (6) | 6 (9) | 3 / 3 z 5 | 3 / 3 | 87 / 28 | 0 | – | nowa |
| 116 | Tina Turner | 1939–2023 | 0 (0) | 0 (0) | 12 (14) | 5 (5) | 5 (7) | 3 / 3 z 5 | 3 / 3 | 95 / 26 | 2 | – | nowa |
| 117 | Mae West | 1893–1980 | 0 (0) | 2 (3) | 2 (3) | 12 (18) | 0 (1) | 1 / 3 z 5 | 1 / 3 | 230 / 41 | 1 | – | nowa |
| 118 | Roger Moore | 1927–2017 | 0 (0) | 0 (0) | 2 (3) | 6 (8) | 8 (9) | 2 / 3 z 5 | 2 / 3 | 72 / 20 | 3 | – | nowa |
| 119 | Johan Cruyff | 1947–2016 | 1 (1) | 10 (10) | 65 (73) | 1 (2) | 2 (3) | 2 / 3 z 5 | 2 / 2 | 737 / 90 | 16 | – | nowa |
| 120 | Jackie Coogan | 1914–1984 | 34 (50) | 5 (5) | 1 (1) | 1 (3) | 0 (0) | 2 / 3 z 5 | 2 / 2 | 203 / 63 | 2 | 2 z 5 | do zrobienia |
| 121 | Carrie Fisher | 1956–2016 | 4 (5) | 2 (2) | 2 (3) | 7 (9) | 2 (2) | 2 / 3 z 5 | 1 / 2 | 74 / 21 | 0 | – | nowa |
| 122 | Bill Clinton | 1946– | 0 (0) | 0 (0) | 1 (2) | 194 (205) | 681 (743) | 2 / 2 z 5 | 2 / 2 | 731 / 955 | 600 | – | nowa |
| 123 | Michelle Obama | 1964– | 0 (0) | 0 (0) | 0 (0) | 763 (842) | 0 (6) | 1 / 2 z 5 | 1 / 2 | 700 / 849 | 490 | – | nowa |
| 124 | Hillary Clinton | 1947– | 0 (0) | 0 (0) | 0 (0) | 75 (79) | 603 (721) | 2 / 2 z 5 | 2 / 2 | 707 / 800 | 478 | – | nowa |
| 125 | Jimmy Carter | 1924–2024 | 1 (1) | 0 (0) | 2 (2) | 649 (671) | 98 (104) | 2 / 2 z 5 | 2 / 2 | 707 / 859 | 427 | – | nowa |
| 126 | Golda Meir | 1898–1978 | 0 (0) | 1 (1) | 2 (2) | 25 (26) | 704 (718) | 2 / 2 z 5 | 2 / 2 | 748 / 760 | 299 | – | nowa |
| 127 | Kamala Harris | 1964– | 0 (0) | 0 (1) | 0 (0) | 521 (550) | 77 (101) | 2 / 2 z 5 | 2 / 2 | 700 / 655 | 428 | – | nowa |
| 128 | Angela Merkel | 1954– | 0 (0) | 0 (0) | 0 (0) | 204 (223) | 324 (390) | 2 / 2 z 5 | 2 / 2 | 700 / 617 | 562 | – | nowa |
| 129 | Taylor Swift | 1989– | 0 (0) | 10 (12) | 520 (571) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 424 / 583 | 569 | 2 z 5 | gotowy #13 |
| 130 | Vladimir Putin | 1952– | 0 (0) | 0 (0) | 0 (0) | 158 (163) | 278 (348) | 2 / 2 z 5 | 2 / 2 | 721 / 518 | 625 | – | nowa |
| 131 | LeBron James | 1984– | 0 (0) | 0 (0) | 483 (493) | 4 (4) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 638 / 497 | 4 | – | nowa |
| 132 | Katy Perry | 1984– | 0 (0) | 0 (0) | 346 (372) | 55 (56) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 735 / 429 | 158 | – | nowa |
| 133 | Abraham Lincoln | 1809–1865 | 1 (1) | 0 (0) | 3 (4) | 293 (356) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 725 / 696 | 494 | – | nowa |
| 134 | Novak Djokovic | 1987– | 0 (0) | 1 (3) | 322 (336) | 0 (0) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 715 / 339 | 338 | – | nowa |
| 135 | Serena Williams | 1981– | 0 (0) | 0 (0) | 307 (325) | 8 (10) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 700 / 335 | 17 | – | nowa |
| 136 | Barack Obama | 1961– | 0 (0) | 0 (0) | 0 (0) | 282 (315) | 3 (4) | 2 / 2 z 5 | 2 / 2 | 708 / 320 | 95 | – | nowa |
| 137 | Catherine Princess of Wales | 1982– | 0 (0) | 0 (0) | 145 (178) | 111 (127) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 700 / 305 | 96 | – | nowa |
| 138 | Selena Gomez | 1992– | 0 (0) | 138 (146) | 128 (139) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 329 / 285 | 100 | – | nowa |
| 139 | Margaret Thatcher | 1925–2013 | 0 (0) | 0 (0) | 0 (0) | 98 (114) | 151 (160) | 2 / 2 z 5 | 2 / 2 | 641 / 281 | 57 | – | nowa |
| 140 | Colin Powell | 1937–2021 | 0 (0) | 0 (0) | 0 (0) | 38 (42) | 223 (226) | 2 / 2 z 5 | 2 / 2 | 541 / 277 | 1 | – | nowa |
| 141 | Miley Cyrus | 1992– | 0 (0) | 92 (139) | 116 (119) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 545 / 263 | 1 | – | nowa |
| 142 | Shakira | 1977– | 0 (0) | 0 (0) | 53 (68) | 187 (190) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 393 / 258 | 10 | – | nowa |
| 143 | Elon Musk | 1971– | 0 (0) | 0 (0) | 12 (13) | 224 (241) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 716 / 254 | 144 | – | nowa |
| 144 | Justin Bieber | 1994– | 0 (0) | 208 (214) | 16 (17) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 123 / 233 | 201 | – | nowa |
| 145 | Bruce Springsteen | 1949– | 0 (0) | 0 (0) | 0 (2) | 10 (10) | 206 (210) | 2 / 2 z 5 | 2 / 2 | 348 / 222 | 36 | – | nowa |
| 146 | Sammy Davis Jr. | 1925–1990 | 0 (0) | 0 (0) | 53 (56) | 158 (160) | 1 (1) | 2 / 2 z 5 | 2 / 2 | 272 / 223 | 0 | – | nowa |
| 147 | Lewis Hamilton | 1985– | 0 (0) | 0 (0) | 165 (200) | 17 (17) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 716 / 217 | 31 | – | nowa |
| 148 | Prince William | 1982– | 2 (2) | 0 (0) | 105 (130) | 70 (79) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 709 / 211 | 24 | – | nowa |
| 149 | Nelson Mandela | 1918–2013 | 0 (0) | 0 (1) | 0 (1) | 91 (92) | 98 (104) | 2 / 2 z 5 | 2 / 2 | 557 / 303 | 67 | – | nowa |
| 150 | Ruth Bader Ginsburg | 1933–2020 | 0 (0) | 0 (0) | 0 (0) | 2 (3) | 177 (188) | 1 / 2 z 5 | 1 / 2 | 733 / 193 | 6 | – | nowa |
| 151 | John Paul II | 1920–2005 | 0 (0) | 0 (0) | 2 (2) | 5 (7) | 150 (178) | 2 / 2 z 5 | 2 / 2 | 700 / 302 | 477 | 1 z 5 | do zrobienia |
| 152 | Cristiano Ronaldo | 1985– | 0 (0) | 0 (0) | 85 (152) | 10 (11) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 718 / 165 | 179 | – | nowa |
| 153 | Henry Ford | 1863–1947 | 1 (1) | 0 (0) | 2 (2) | 65 (75) | 71 (74) | 2 / 2 z 5 | 2 / 2 | 700 / 269 | 3 | – | nowa |
| 154 | Louise Brooks | 1906–1985 | 0 (0) | 18 (27) | 96 (123) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 220 / 154 | 1 | – | nowa |
| 155 | Will Smith | 1968– | 0 (0) | 0 (0) | 5 (6) | 136 (142) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 291 / 148 | 1 | – | nowa |
| 156 | Mariah Carey | 1969– | 0 (0) | 0 (0) | 2 (15) | 116 (125) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 245 / 140 | 1 | – | nowa |
| 157 | Billie Eilish | 2001– | 0 (0) | 111 (119) | 11 (17) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 384 / 136 | 9 | – | nowa |
| 158 | Beyoncé | 1981– | 0 (0) | 0 (0) | 68 (108) | 22 (26) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 424 / 134 | 16 | – | nowa |
| 159 | Greta Garbo | 1905–1990 | 1 (1) | 4 (6) | 84 (124) | 0 (2) | 1 (1) | 2 / 2 z 5 | 2 / 2 | 335 / 140 | 4 | – | nowa |
| 160 | Tiger Woods | 1975– | 0 (0) | 0 (0) | 39 (48) | 76 (79) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 327 / 127 | 0 | – | nowa |
| 161 | Michael Schumacher | 1969– | 0 (0) | 0 (0) | 31 (45) | 76 (81) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 700 / 126 | 8 | – | nowa |
| 162 | Harold Lloyd | 1893–1971 | 0 (1) | 0 (0) | 88 (113) | 8 (9) | 1 (1) | 2 / 2 z 5 | 2 / 2 | 358 / 156 | 0 | – | nowa |
| 163 | Elvis Presley | 1935–1977 | 0 (0) | 1 (1) | 63 (103) | 4 (6) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 709 / 378 | 50 | 2 z 5 | gotowy #17 (PL+EN, 15.12.2026) + #18 wersja kolorowa (PL+EN, 16.12.2026) + #19 teorie spiskowe o śmierci (PL+EN, 17.12.2026) |
| 164 | George Clooney | 1961– | 0 (0) | 0 (0) | 0 (0) | 36 (45) | 63 (65) | 2 / 2 z 5 | 2 / 2 | 266 / 110 | 73 | – | nowa |
| 165 | Angelina Jolie | 1975– | 0 (0) | 0 (0) | 31 (45) | 59 (65) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 334 / 110 | 4 | – | nowa |
| 166 | Ben Affleck | 1972– | 0 (0) | 0 (0) | 30 (33) | 62 (67) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 290 / 100 | 0 | – | nowa |
| 167 | John Lennon | 1940–1980 | 0 (0) | 0 (0) | 69 (87) | 3 (4) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 743 / 147 | 8 | 2 z 5 | do zrobienia |
| 168 | Leonardo DiCaprio | 1974– | 0 (0) | 1 (1) | 7 (10) | 72 (78) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 161 / 90 | 5 | 2 z 5 | do zrobienia |
| 169 | Jeff Bezos | 1964– | 0 (0) | 0 (0) | 1 (1) | 77 (82) | 3 (4) | 2 / 2 z 5 | 2 / 2 | 133 / 87 | 4 | – | nowa |
| 170 | Ariana Grande | 1993– | 0 (0) | 2 (3) | 62 (83) | 0 (0) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 173 / 86 | 31 | – | nowa |
| 171 | Oscar Wilde | 1854–1900 | 0 (0) | 1 (1) | 52 (64) | 13 (16) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 701 / 265 | 84 | – | nowa |
| 172 | Dwayne Johnson | 1972– | 0 (0) | 0 (0) | 8 (11) | 57 (68) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 272 / 79 | 4 | – | nowa |
| 173 | Rabindranath Tagore | 1861–1941 | 0 (1) | 1 (1) | 0 (1) | 27 (35) | 22 (37) | 2 / 2 z 5 | 2 / 2 | 744 / 135 | 27 | – | nowa |
| 174 | Marlon Brando | 1924–2004 | 0 (1) | 0 (2) | 40 (49) | 19 (19) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 222 / 76 | 0 | 2 z 5 | do zrobienia |
| 175 | Cate Blanchett | 1969– | 0 (0) | 0 (0) | 1 (4) | 62 (65) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 261 / 69 | 8 | – | nowa |
| 176 | Grace Kelly | 1929–1982 | 0 (0) | 0 (0) | 32 (50) | 18 (19) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 180 / 71 | 0 | 2 z 5 | do zrobienia |
| 177 | Morgan Freeman | 1937– | 0 (0) | 0 (0) | 0 (0) | 2 (7) | 53 (58) | 1 / 2 z 5 | 1 / 2 | 102 / 65 | 0 | 1 z 5 | do zrobienia |
| 178 | Brad Pitt | 1963– | 0 (0) | 0 (0) | 3 (4) | 55 (60) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 169 / 64 | 35 | 1 z 5 | do zrobienia |
| 179 | Michael Jordan | 1963– | 0 (0) | 1 (1) | 18 (20) | 37 (41) | 1 (1) | 2 / 2 z 5 | 2 / 2 | 282 / 63 | 2 | – | nowa |
| 180 | Ryan Gosling | 1980– | 0 (0) | 0 (0) | 21 (25) | 31 (37) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 110 / 62 | 13 | – | nowa |
| 181 | Johnny Cash | 1932–2003 | 0 (0) | 0 (0) | 46 (48) | 9 (11) | 1 (2) | 2 / 2 z 5 | 2 / 2 | 186 / 97 | 3 | – | nowa |
| 182 | Humphrey Bogart | 1899–1957 | 0 (0) | 0 (0) | 10 (15) | 26 (46) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 205 / 66 | 2 | – | nowa |
| 183 | Steven Spielberg | 1946– | 0 (0) | 0 (0) | 1 (1) | 6 (8) | 43 (46) | 2 / 2 z 5 | 2 / 2 | 202 / 56 | 2 | – | nowa |
| 184 | Clara Bow | 1905–1965 | 0 (0) | 11 (14) | 27 (41) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 225 / 61 | 0 | – | nowa |
| 185 | Stephen Hawking | 1942–2018 | 0 (2) | 0 (0) | 0 (1) | 7 (8) | 39 (41) | 2 / 2 z 5 | 2 / 2 | 118 / 58 | 8 | – | nowa |
| 186 | Benedict Cumberbatch | 1976– | 0 (0) | 0 (0) | 6 (18) | 32 (33) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 189 / 51 | 36 | – | nowa |
| 187 | Prince | 1958–2016 | 0 (0) | 0 (0) | 15 (28) | 22 (23) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 227 / 69 | 4 | – | nowa |
| 188 | Nicole Kidman | 1967– | 0 (0) | 0 (0) | 12 (16) | 30 (34) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 218 / 50 | 9 | – | nowa |
| 189 | Sally Ride | 1951–2012 | 0 (0) | 0 (0) | 39 (39) | 9 (10) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 151 / 82 | 0 | – | nowa |
| 190 | Jean Harlow | 1911–1937 | 2 (2) | 5 (5) | 21 (37) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 117 / 54 | 1 | – | nowa |
| 191 | Colin Firth | 1960– | 0 (0) | 0 (0) | 0 (0) | 35 (40) | 2 (3) | 1 / 2 z 5 | 1 / 2 | 109 / 43 | 0 | – | nowa |
| 192 | Jackie Robinson | 1919–1972 | 0 (0) | 0 (0) | 32 (35) | 5 (6) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 693 / 99 | 4 | – | nowa |
| 193 | Betty White | 1922–2021 | 0 (0) | 0 (0) | 1 (1) | 4 (16) | 16 (22) | 2 / 2 z 5 | 2 / 2 | 72 / 39 | 0 | 2 z 5 | do zrobienia |
| 194 | Katharine Hepburn | 1907–2003 | 0 (0) | 0 (0) | 27 (32) | 2 (6) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 166 / 42 | 0 | 1 z 5 | do zrobienia |
| 195 | Christina Aguilera | 1980– | 0 (0) | 0 (0) | 13 (20) | 11 (17) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 141 / 37 | 1 | – | nowa |
| 196 | Stan Laurel | 1890–1965 | 1 (1) | 0 (0) | 9 (29) | 4 (6) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 104 / 38 | 4 | – | nowa |
| 197 | Zinedine Zidane | 1972– | 0 (0) | 0 (0) | 12 (13) | 20 (23) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 117 / 36 | 3 | – | nowa |
| 198 | Michael J. Fox | 1961– | 0 (0) | 0 (0) | 15 (24) | 3 (9) | 1 (2) | 2 / 2 z 5 | 2 / 2 | 67 / 35 | 0 | – | nowa |
| 199 | Andrea Bocelli | 1958– | 0 (0) | 0 (0) | 0 (0) | 5 (5) | 29 (30) | 2 / 2 z 5 | 2 / 2 | 146 / 35 | 2 | – | nowa |
| 200 | Anne Frank | 1929–1945 | 22 (26) | 5 (7) | 0 (0) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 698 / 309 | 22 | – | nowa |
| 201 | Natalie Wood | 1938–1981 | 1 (2) | 4 (6) | 13 (23) | 1 (1) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 82 / 34 | 0 | 2 z 5 | do zrobienia |
| 202 | Meryl Streep | 1949– | 0 (0) | 0 (0) | 1 (1) | 8 (15) | 10 (15) | 2 / 2 z 5 | 2 / 2 | 90 / 31 | 9 | – | nowa |
| 203 | Nat King Cole | 1919–1965 | 0 (0) | 0 (2) | 2 (19) | 7 (10) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 66 / 39 | 0 | – | nowa |
| 204 | Pierce Brosnan | 1953– | 0 (0) | 0 (0) | 0 (0) | 2 (4) | 24 (25) | 1 / 2 z 5 | 1 / 2 | 58 / 30 | 3 | – | nowa |
| 205 | Queen Elizabeth The Queen Mother | 1900–2002 | 0 (0) | 0 (0) | 10 (13) | 10 (12) | 1 (2) | 2 / 2 z 5 | 2 / 2 | 415 / 41 | 8 | – | nowa |
| 206 | Paul Newman | 1925–2008 | 0 (0) | 0 (0) | 2 (7) | 16 (19) | 0 (1) | 1 / 2 z 5 | 1 / 2 | 111 / 36 | 0 | 1 z 5 | do zrobienia |
| 207 | Eminem | 1972– | 0 (0) | 0 (0) | 6 (6) | 19 (21) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 87 / 28 | 11 | – | nowa |
| 208 | Oprah Winfrey | 1954– | 0 (0) | 0 (0) | 2 (2) | 10 (12) | 9 (13) | 2 / 2 z 5 | 2 / 2 | 718 / 27 | 2 | – | nowa |
| 209 | Matt Damon | 1970– | 0 (0) | 0 (0) | 8 (11) | 12 (15) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 112 / 26 | 15 | – | nowa |
| 210 | Christian Bale | 1974– | 0 (0) | 0 (0) | 11 (12) | 10 (14) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 76 / 26 | 1 | – | nowa |
| 211 | David Beckham | 1975– | 0 (0) | 0 (0) | 17 (21) | 2 (4) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 104 / 25 | 0 | – | nowa |
| 212 | Faye Dunaway | 1941– | 0 (0) | 0 (0) | 3 (7) | 10 (16) | 0 (1) | 2 / 2 z 5 | 2 / 2 | 58 / 24 | 14 | – | nowa |
| 213 | Raquel Welch | 1940–2023 | 0 (0) | 0 (0) | 12 (17) | 4 (6) | 1 (1) | 2 / 2 z 5 | 2 / 2 | 46 / 24 | 1 | – | nowa |
| 214 | Robert De Niro | 1943– | 0 (0) | 0 (0) | 1 (1) | 4 (4) | 14 (18) | 2 / 2 z 5 | 2 / 2 | 749 / 23 | 20 | – | nowa |
| 215 | Zbigniew Boniek | 1956– | 0 (0) | 0 (0) | 6 (8) | 3 (14) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 53 / 22 | 0 | – | nowa |
| 216 | Daniel Craig | 1968– | 0 (0) | 0 (0) | 2 (4) | 14 (18) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 74 / 22 | 0 | – | nowa |
| 217 | Sugar Ray Robinson | 1921–1989 | 0 (0) | 0 (1) | 14 (15) | 3 (6) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 50 / 22 | 0 | – | nowa |
| 218 | Bruce Willis | 1955– | 0 (0) | 0 (0) | 4 (7) | 9 (13) | 1 (2) | 2 / 2 z 5 | 2 / 2 | 127 / 22 | 0 | – | nowa |
| 219 | Shaquille O'Neal | 1972– | 0 (0) | 0 (0) | 8 (10) | 10 (11) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 99 / 21 | 4 | – | nowa |
| 220 | Oliver Hardy | 1892–1957 | 0 (0) | 0 (0) | 5 (11) | 6 (9) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 75 / 20 | 7 | – | nowa |
| 221 | Kate Winslet | 1975– | 0 (0) | 0 (0) | 9 (13) | 3 (7) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 103 / 20 | 29 | – | nowa |
| 222 | Dean Martin | 1917–1995 | 0 (0) | 0 (0) | 2 (5) | 9 (14) | 1 (1) | 1 / 2 z 5 | 1 / 2 | 71 / 24 | 0 | – | nowa |
| 223 | Burt Lancaster | 1913–1994 | 0 (0) | 0 (0) | 5 (10) | 6 (10) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 62 / 21 | 0 | – | nowa |
| 224 | Jackie Chan | 1954– | 0 (0) | 0 (0) | 0 (0) | 11 (15) | 3 (4) | 2 / 2 z 5 | 2 / 2 | 338 / 20 | 4 | 1 z 5 | do zrobienia |
| 225 | Arnold Palmer | 1929–2016 | 0 (0) | 0 (0) | 0 (1) | 7 (8) | 9 (10) | 2 / 2 z 5 | 2 / 2 | 91 / 25 | 0 | – | nowa |
| 226 | Elijah Wood | 1981– | 0 (0) | 0 (0) | 14 (14) | 3 (4) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 115 / 18 | 13 | – | nowa |
| 227 | Virginia Woolf | 1882–1941 | 0 (1) | 0 (0) | 7 (7) | 7 (10) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 189 / 28 | 5 | – | nowa |
| 228 | Truman Capote | 1924–1984 | 0 (0) | 0 (0) | 5 (5) | 10 (12) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 109 / 20 | 1 | – | nowa |
| 229 | Dustin Hoffman | 1937– | 0 (0) | 0 (0) | 4 (8) | 3 (7) | 2 (2) | 2 / 2 z 5 | 2 / 2 | 57 / 17 | 2 | – | nowa |
| 230 | Jerry Lewis | 1926–2017 | 0 (0) | 0 (0) | 6 (13) | 2 (3) | 0 (1) | 1 / 2 z 5 | 1 / 2 | 66 / 19 | 0 | – | nowa |
| 231 | Albert Schweitzer | 1875–1965 | 0 (0) | 0 (0) | 0 (1) | 4 (5) | 8 (11) | 2 / 2 z 5 | 2 / 2 | 560 / 127 | 1 | – | nowa |
| 232 | Sergey Brin | 1973– | 0 (0) | 0 (0) | 9 (11) | 5 (5) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 29 / 16 | 0 | – | nowa |
| 233 | Bertrand Russell | 1872–1970 | 0 (0) | 0 (0) | 1 (1) | 5 (6) | 8 (9) | 2 / 2 z 5 | 2 / 2 | 93 / 25 | 3 | – | nowa |
| 234 | Denzel Washington | 1954– | 0 (0) | 0 (0) | 1 (1) | 2 (7) | 8 (8) | 1 / 2 z 5 | 1 / 2 | 84 / 16 | 9 | – | nowa |
| 235 | Daniel Radcliffe | 1989– | 0 (0) | 10 (12) | 3 (3) | 0 (0) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 97 / 15 | 1 | – | nowa |
| 236 | Kevin Costner | 1955– | 0 (0) | 0 (0) | 0 (1) | 6 (7) | 7 (7) | 2 / 2 z 5 | 2 / 2 | 39 / 15 | 2 | – | nowa |
| 237 | Larry Bird | 1956– | 0 (0) | 0 (0) | 4 (8) | 6 (6) | 0 (1) | 2 / 2 z 5 | 2 / 2 | 34 / 15 | 0 | – | nowa |
| 238 | Marcello Mastroianni | 1924–1996 | 0 (0) | 0 (0) | 3 (10) | 2 (5) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 181 / 28 | 0 | – | nowa |
| 239 | Natalie Portman | 1981– | 0 (0) | 0 (0) | 4 (4) | 4 (5) | 0 (0) | 2 / 2 z 5 | 2 / 2 | 135 / 9 | 2 | – | nowa |
| 240 | Julia Roberts | 1967– | 0 (0) | 0 (0) | 1 (3) | 5 (6) | 0 (0) | 1 / 2 z 5 | 1 / 2 | 127 / 9 | 1 | – | nowa |
| 241 | Richard Feynman | 1918–1988 | 0 (0) | 0 (0) | 2 (3) | 2 (3) | 2 (2) | 0 / 2 z 5 | 0 / 2 | 317 / 21 | 1 | – | nowa |
| 242 | Lillian Gish | 1893–1993 | 3 (3) | 0 (0) | 84 (100) | 1 (2) | 1 (3) | 2 / 3 z 5 | 1 / 1 | 283 / 116 | 1 | – | nowa |
| 243 | Justin Trudeau | 1971– | 5 (5) | 0 (0) | 1 (2) | 724 (769) | 0 (0) | 2 / 2 z 5 | 1 / 1 | 731 / 776 | 411 | – | nowa |
| 244 | Donald Trump | 1946– | 0 (0) | 0 (0) | 7 (8) | 0 (0) | 581 (648) | 2 / 2 z 5 | 1 / 1 | 718 / 656 | 592 | – | nowa |
| 245 | Elton John | 1947– | 0 (0) | 0 (0) | 19 (22) | 1 (2) | 157 (168) | 2 / 2 z 5 | 1 / 1 | 550 / 192 | 29 | – | nowa |
| 246 | Bob Dylan | 1941– | 0 (0) | 0 (0) | 50 (54) | 1 (1) | 107 (114) | 2 / 2 z 5 | 1 / 1 | 287 / 169 | 5 | – | nowa |
| 247 | Roger Waters | 1943– | 0 (0) | 0 (0) | 3 (4) | 0 (0) | 140 (150) | 2 / 2 z 5 | 1 / 1 | 234 / 154 | 244 | – | nowa |
| 248 | Debbie Reynolds | 1932–2016 | 0 (0) | 0 (0) | 22 (29) | 1 (2) | 109 (111) | 2 / 2 z 5 | 1 / 1 | 190 / 142 | 1 | – | nowa |
| 249 | Mick Jagger | 1943– | 0 (0) | 0 (0) | 31 (42) | 0 (0) | 98 (100) | 2 / 2 z 5 | 1 / 1 | 374 / 142 | 9 | – | nowa |
| 250 | Audrey Hepburn | 1929–1993 | 0 (0) | 0 (0) | 99 (117) | 1 (2) | 4 (4) | 2 / 2 z 5 | 1 / 1 | 475 / 136 | 5 | 2 z 5 | do zrobienia |
| 251 | Neil Young | 1945– | 0 (0) | 1 (1) | 0 (3) | 0 (0) | 90 (102) | 1 / 2 z 5 | 1 / 1 | 215 / 106 | 3 | – | nowa |
| 252 | Eric Clapton | 1945– | 0 (0) | 0 (0) | 0 (4) | 1 (1) | 84 (91) | 1 / 2 z 5 | 1 / 1 | 346 / 97 | 0 | – | nowa |
| 253 | Al Pacino | 1940– | 0 (0) | 0 (0) | 9 (11) | 0 (0) | 67 (71) | 2 / 2 z 5 | 1 / 1 | 129 / 82 | 9 | 2 z 5 | do zrobienia |
| 254 | Lionel Richie | 1949– | 0 (0) | 0 (0) | 3 (4) | 1 (1) | 52 (53) | 2 / 2 z 5 | 1 / 1 | 160 / 58 | 1 | – | nowa |
| 255 | Brian May | 1947– | 0 (0) | 0 (0) | 2 (4) | 1 (1) | 46 (47) | 1 / 2 z 5 | 1 / 1 | 188 / 52 | 3 | – | nowa |
| 256 | Joe Frazier | 1944–2011 | 0 (0) | 0 (0) | 39 (47) | 0 (0) | 2 (5) | 1 / 2 z 5 | 1 / 1 | 92 / 54 | 0 | – | nowa |
| 257 | Jodie Foster | 1962– | 1 (1) | 1 (1) | 3 (11) | 1 (2) | 32 (34) | 2 / 2 z 5 | 1 / 1 | 147 / 49 | 3 | 2 z 5 | do zrobienia |
| 258 | Alain Delon | 1935–2024 | 0 (0) | 0 (1) | 27 (38) | 0 (0) | 4 (7) | 2 / 2 z 5 | 1 / 1 | 136 / 47 | 1 | – | nowa |
| 259 | Ringo Starr | 1940– | 0 (0) | 0 (0) | 12 (16) | 0 (0) | 27 (29) | 2 / 2 z 5 | 1 / 1 | 223 / 45 | 5 | – | nowa |
| 260 | Ozzy Osbourne | 1948–2025 | 0 (0) | 0 (0) | 5 (12) | 2 (2) | 29 (31) | 2 / 2 z 5 | 1 / 1 | 556 / 46 | 0 | – | nowa |
| 261 | Buster Keaton | 1895–1966 | 3 (3) | 2 (2) | 23 (33) | 0 (1) | 2 (2) | 2 / 2 z 5 | 1 / 1 | 37 / 43 | 40 | – | nowa |
| 262 | Joan Collins | 1933– | 0 (0) | 1 (1) | 1 (6) | 1 (2) | 30 (32) | 1 / 2 z 5 | 1 / 1 | 92 / 41 | 2 | – | nowa |
| 263 | David Attenborough | 1926– | 0 (0) | 0 (0) | 3 (3) | 0 (0) | 31 (37) | 2 / 2 z 5 | 1 / 1 | 181 / 40 | 0 | – | nowa |
| 264 | Sylvester Stallone | 1946– | 0 (0) | 0 (0) | 19 (23) | 1 (2) | 6 (14) | 2 / 2 z 5 | 1 / 1 | 374 / 39 | 32 | – | nowa |
| 265 | Claudia Cardinale | 1938–2025 | 0 (0) | 0 (0) | 19 (30) | 0 (0) | 9 (9) | 2 / 2 z 5 | 1 / 1 | 117 / 39 | 0 | – | nowa |
| 266 | Michael Caine | 1933–2026 | 0 (0) | 0 (0) | 28 (31) | 0 (0) | 3 (6) | 2 / 2 z 5 | 1 / 1 | 88 / 37 | 0 | – | nowa |
| 267 | Franz Beckenbauer | 1945–2024 | 0 (0) | 0 (0) | 9 (17) | 0 (0) | 13 (14) | 2 / 2 z 5 | 1 / 1 | 163 / 61 | 0 | – | nowa |
| 268 | Frida Kahlo | 1907–1954 | 6 (6) | 2 (2) | 14 (20) | 1 (1) | 0 (0) | 2 / 2 z 5 | 1 / 1 | 596 / 88 | 9 | – | nowa |
| 269 | Robert Redford | 1936–2025 | 0 (0) | 0 (0) | 8 (10) | 0 (1) | 12 (15) | 2 / 2 z 5 | 1 / 1 | 70 / 26 | 0 | – | nowa |
| 270 | Julie Andrews | 1935– | 0 (0) | 0 (0) | 13 (19) | 1 (1) | 5 (5) | 2 / 2 z 5 | 1 / 1 | 69 / 25 | 0 | – | nowa |
| 271 | Brigitte Bardot | 1934–2025 | 0 (0) | 0 (1) | 11 (16) | 0 (0) | 6 (6) | 2 / 2 z 5 | 1 / 1 | 166 / 25 | 3 | 2 z 5 | do zrobienia |
| 272 | Billie Jean King | 1943– | 0 (0) | 0 (0) | 6 (7) | 0 (0) | 11 (14) | 2 / 2 z 5 | 1 / 1 | 119 / 21 | 3 | – | nowa |
| 273 | Agatha Christie | 1890–1976 | 1 (2) | 0 (0) | 3 (4) | 2 (2) | 10 (12) | 2 / 2 z 5 | 1 / 1 | 675 / 44 | 17 | – | nowa |
| 274 | Daniel Olbrychski | 1945– | 10 (10) | 0 (0) | 1 (1) | 0 (1) | 3 (8) | 2 / 2 z 5 | 1 / 1 | 50 / 20 | 0 | 2 z 5 | do zrobienia |
| 275 | Mia Farrow | 1945– | 0 (1) | 2 (2) | 2 (10) | 0 (0) | 5 (6) | 1 / 2 z 5 | 1 / 1 | 39 / 19 | 0 | – | nowa |
| 276 | Catherine Deneuve | 1943– | 0 (0) | 0 (0) | 6 (10) | 0 (0) | 9 (9) | 2 / 2 z 5 | 1 / 1 | 223 / 19 | 0 | – | nowa |
| 277 | Jack Nicholson | 1937– | 0 (0) | 0 (0) | 4 (7) | 0 (2) | 6 (8) | 2 / 2 z 5 | 1 / 1 | 63 / 18 | 0 | – | nowa |
| 278 | Drew Barrymore | 1975– | 2 (3) | 2 (2) | 1 (3) | 0 (0) | 0 (0) | 0 / 2 z 5 | 0 / 1 | 53 / 8 | 1 | 0 z 5 | do zrobienia |
| 279 | Britney Spears | 1981– | 0 (0) | 0 (0) | 726 (793) | 2 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 700 / 802 | 344 | 1 z 5 | do zrobienia |
| 280 | Emmanuel Macron | 1977– | 0 (0) | 0 (0) | 2 (2) | 629 (664) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 729 / 666 | 495 | – | nowa |
| 281 | Lady Gaga | 1986– | 0 (0) | 0 (0) | 589 (652) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 712 / 652 | 437 | – | nowa |
| 282 | Volodymyr Zelenskyy | 1978– | 0 (0) | 0 (0) | 0 (0) | 365 (406) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 724 / 406 | 42 | – | nowa |
| 283 | Mark Zuckerberg | 1984– | 0 (0) | 0 (0) | 304 (337) | 1 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 504 / 339 | 9 | – | nowa |
| 284 | Lionel Messi | 1987– | 0 (0) | 0 (0) | 261 (313) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 737 / 315 | 64 | – | nowa |
| 285 | Roger Federer | 1981– | 0 (0) | 0 (0) | 264 (287) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 638 / 288 | 1 | – | nowa |
| 286 | Jennifer Lopez | 1969– | 0 (0) | 0 (0) | 1 (2) | 160 (280) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 387 / 282 | 2 | – | nowa |
| 287 | Pope Francis | 1936–2025 | 0 (1) | 0 (1) | 0 (0) | 0 (0) | 200 (278) | 1 / 1 z 5 | 1 / 1 | 710 / 284 | 516 | – | nowa |
| 288 | Rafael Nadal | 1986– | 0 (0) | 0 (0) | 176 (239) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 720 / 239 | 84 | – | nowa |
| 289 | Rihanna | 1988– | 0 (0) | 1 (1) | 147 (179) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 484 / 180 | 5 | – | nowa |
| 290 | Pope Benedict XVI | 1927–2022 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 140 (177) | 1 / 1 z 5 | 1 / 1 | 730 / 186 | 57 | – | nowa |
| 291 | Usain Bolt | 1986– | 0 (0) | 0 (2) | 161 (171) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 353 / 174 | 1 | – | nowa |
| 292 | Lech Wałęsa | 1943– | 0 (0) | 0 (0) | 1 (1) | 1 (1) | 123 (137) | 1 / 1 z 5 | 1 / 1 | 616 / 140 | 7 | – | nowa |
| 293 | Jacqueline Kennedy Onassis | 1929–1994 | 0 (0) | 0 (0) | 79 (130) | 0 (1) | 1 (1) | 1 / 1 z 5 | 1 / 1 | 703 / 204 | 78 | – | nowa |
| 294 | Martin Luther King Jr. | 1929–1968 | 0 (0) | 0 (0) | 89 (131) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 715 / 357 | 74 | – | nowa |
| 295 | Rudolph Valentino | 1895–1926 | 2 (2) | 1 (1) | 96 (127) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 388 / 158 | 5 | – | nowa |
| 296 | Marilyn Monroe | 1926–1962 | 1 (1) | 1 (1) | 70 (119) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 748 / 173 | 12 | 1 z 5 | do zrobienia |
| 297 | Scarlett Johansson | 1984– | 0 (0) | 0 (1) | 93 (115) | 1 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 310 / 117 | 36 | – | nowa |
| 298 | Patrick Stewart | 1940–2026 | 0 (0) | 0 (0) | 1 (1) | 2 (2) | 93 (110) | 1 / 1 z 5 | 1 / 1 | 315 / 113 | 0 | – | nowa |
| 299 | Kobe Bryant | 1978–2020 | 0 (0) | 0 (0) | 94 (106) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 391 / 117 | 10 | – | nowa |
| 300 | Keanu Reeves | 1964– | 0 (0) | 0 (0) | 1 (1) | 81 (90) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 209 / 91 | 36 | 1 z 5 | do zrobienia |
| 301 | Timothée Chalamet | 1995– | 0 (0) | 0 (0) | 75 (79) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 153 / 79 | 1 | – | nowa |
| 302 | Pola Negri | 1897–1987 | 1 (1) | 0 (0) | 52 (71) | 0 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 242 / 82 | 5 | – | nowa |
| 303 | Jane Goodall | 1934–2025 | 0 (0) | 0 (0) | 1 (1) | 0 (1) | 45 (63) | 1 / 1 z 5 | 1 / 1 | 193 / 65 | 3 | – | nowa |
| 304 | Ian McKellen | 1939– | 0 (0) | 0 (0) | 0 (0) | 0 (2) | 52 (58) | 1 / 1 z 5 | 1 / 1 | 116 / 60 | 1 | – | nowa |
| 305 | Robert Kubica | 1984– | 0 (0) | 0 (0) | 50 (55) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 337 / 55 | 0 | – | nowa |
| 306 | Stevie Nicks | 1948– | 0 (0) | 0 (0) | 0 (1) | 0 (0) | 44 (53) | 1 / 1 z 5 | 1 / 1 | 446 / 54 | 2 | – | nowa |
| 307 | Adam Małysz | 1977– | 0 (0) | 0 (0) | 6 (48) | 0 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 182 / 49 | 0 | – | nowa |
| 308 | Margot Robbie | 1990– | 0 (0) | 0 (0) | 33 (45) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 191 / 45 | 0 | – | nowa |
| 309 | Jennifer Lawrence | 1990– | 0 (0) | 0 (0) | 40 (43) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 194 / 43 | 13 | – | nowa |
| 310 | Diana, Princess of Wales | 1961–1997 | 0 (0) | 1 (1) | 33 (40) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 279 / 66 | 11 | 1 z 5 | do zrobienia |
| 311 | Judi Dench | 1934– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 40 (41) | 1 / 1 z 5 | 1 / 1 | 86 / 41 | 0 | – | nowa |
| 312 | Jon Bon Jovi | 1962– | 0 (0) | 0 (0) | 1 (2) | 28 (29) | 2 (2) | 1 / 1 z 5 | 1 / 1 | 84 / 33 | 1 | – | nowa |
| 313 | Robert Lewandowski | 1988– | 0 (0) | 0 (0) | 18 (33) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 194 / 33 | 3 | – | nowa |
| 314 | Ayrton Senna | 1960–1994 | 0 (0) | 0 (0) | 26 (32) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 518 / 120 | 6 | – | nowa |
| 315 | George Harrison | 1943–2001 | 0 (0) | 0 (0) | 16 (30) | 0 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 243 / 51 | 4 | – | nowa |
| 316 | George Foreman | 1949–2025 | 0 (0) | 1 (1) | 18 (24) | 0 (1) | 0 (2) | 1 / 1 z 5 | 1 / 1 | 83 / 28 | 0 | – | nowa |
| 317 | Andy Warhol | 1928–1987 | 0 (0) | 0 (0) | 1 (2) | 16 (24) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 539 / 121 | 7 | – | nowa |
| 318 | Wilt Chamberlain | 1936–1999 | 0 (0) | 0 (0) | 17 (24) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 48 / 25 | 0 | – | nowa |
| 319 | Jimi Hendrix | 1942–1970 | 0 (0) | 0 (0) | 21 (24) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 337 / 70 | 3 | – | nowa |
| 320 | Che Guevara | 1928–1967 | 0 (0) | 1 (1) | 13 (22) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 713 / 82 | 15 | – | nowa |
| 321 | Aretha Franklin | 1942–2018 | 0 (0) | 1 (2) | 0 (2) | 0 (0) | 17 (19) | 1 / 1 z 5 | 1 / 1 | 72 / 23 | 11 | – | nowa |
| 322 | Roy Orbison | 1936–1988 | 0 (0) | 0 (0) | 17 (20) | 1 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 64 / 33 | 0 | – | nowa |
| 323 | Maryla Rodowicz | 1945– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 19 (20) | 1 / 1 z 5 | 1 / 1 | 67 / 20 | 0 | – | nowa |
| 324 | Harrison Ford | 1942– | 0 (0) | 0 (0) | 1 (1) | 0 (0) | 11 (19) | 1 / 1 z 5 | 1 / 1 | 128 / 22 | 4 | 1 z 5 | do zrobienia |
| 325 | Jesse Owens | 1913–1980 | 0 (0) | 2 (2) | 9 (15) | 2 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 121 / 27 | 4 | – | nowa |
| 326 | Rowan Atkinson | 1955– | 0 (0) | 0 (0) | 0 (0) | 17 (18) | 1 (1) | 1 / 1 z 5 | 1 / 1 | 123 / 19 | 0 | – | nowa |
| 327 | Andrzej Wajda | 1926–2016 | 0 (0) | 0 (0) | 0 (1) | 2 (2) | 6 (16) | 1 / 1 z 5 | 1 / 1 | 52 / 20 | 4 | – | nowa |
| 328 | Céline Dion | 1968– | 0 (0) | 0 (0) | 0 (0) | 15 (18) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 58 / 19 | 3 | – | nowa |
| 329 | James Dean | 1931–1955 | 0 (0) | 0 (0) | 9 (18) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 67 / 20 | 1 | 1 z 5 | do zrobienia |
| 330 | Roman Polański | 1933– | 1 (1) | 0 (0) | 11 (14) | 1 (1) | 2 (2) | 1 / 1 z 5 | 1 / 1 | 104 / 20 | 0 | – | nowa |
| 331 | Johnny Depp | 1963– | 0 (0) | 0 (0) | 1 (1) | 9 (14) | 1 (1) | 1 / 1 z 5 | 1 / 1 | 218 / 17 | 4 | 1 z 5 | do zrobienia |
| 332 | Zendaya | 1996– | 0 (0) | 2 (2) | 8 (14) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 89 / 16 | 7 | – | nowa |
| 333 | Kamil Stoch | 1987– | 0 (0) | 0 (0) | 4 (15) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 263 / 15 | 0 | – | nowa |
| 334 | Emma Stone | 1988– | 0 (0) | 0 (0) | 11 (14) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 168 / 14 | 0 | – | nowa |
| 335 | Joni Mitchell | 1943– | 0 (0) | 0 (0) | 0 (1) | 0 (0) | 12 (13) | 1 / 1 z 5 | 1 / 1 | 28 / 14 | 1 | – | nowa |
| 336 | Karl Lagerfeld | 1933–2019 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 10 (14) | 1 / 1 z 5 | 1 / 1 | 114 / 16 | 0 | – | nowa |
| 337 | Bob Marley | 1945–1981 | 0 (0) | 0 (0) | 9 (14) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 163 / 45 | 5 | 1 z 5 | do zrobienia |
| 338 | Gérard Depardieu | 1948– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 13 (13) | 1 / 1 z 5 | 1 / 1 | 98 / 13 | 0 | – | nowa |
| 339 | Millie Bobby Brown | 2004– | 0 (0) | 6 (11) | 0 (1) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 95 / 13 | 12 | – | nowa |
| 340 | J. K. Rowling | 1965– | 0 (0) | 0 (0) | 0 (0) | 11 (12) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 737 / 12 | 1 | – | nowa |
| 341 | Bruce Lee | 1940–1973 | 1 (2) | 0 (0) | 10 (10) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 304 / 53 | 8 | 1 z 5 | gotowy #15 (PL+EN, 12.12.2026) |
| 342 | Anna Jantar | 1950–1980 | 1 (2) | 0 (0) | 2 (9) | 0 (0) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 35 / 13 | 0 | – | nowa |
| 343 | Jean-Paul Belmondo | 1933–2021 | 0 (0) | 0 (0) | 10 (11) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 209 / 16 | 0 | – | nowa |
| 344 | Mel Gibson | 1956– | 0 (0) | 0 (0) | 3 (6) | 2 (2) | 2 (2) | 1 / 1 z 5 | 1 / 1 | 47 / 12 | 1 | – | nowa |
| 345 | Mother Teresa | 1910–1997 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 9 (10) | 1 / 1 z 5 | 1 / 1 | 281 / 37 | 45 | – | nowa |
| 346 | Emma Watson | 1990– | 0 (0) | 0 (0) | 6 (9) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 73 / 9 | 1 | – | nowa |
| 347 | Larry Page | 1973– | 0 (0) | 0 (0) | 6 (8) | 1 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 24 / 9 | 0 | – | nowa |
| 348 | Buddy Holly | 1936–1959 | 0 (0) | 0 (0) | 5 (9) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 71 / 31 | 1 | – | nowa |
| 349 | Ennio Morricone | 1928–2020 | 0 (0) | 0 (0) | 0 (0) | 0 (1) | 7 (8) | 1 / 1 z 5 | 1 / 1 | 63 / 14 | 0 | – | nowa |
| 350 | Whitney Houston | 1963–2012 | 0 (0) | 0 (0) | 4 (8) | 1 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 59 / 11 | 4 | 1 z 5 | do zrobienia |
| 351 | Freddie Mercury | 1946–1991 | 0 (0) | 0 (0) | 4 (7) | 1 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 134 / 42 | 13 | 1 z 5 | do zrobienia |
| 352 | Macaulay Culkin | 1980– | 4 (5) | 0 (0) | 1 (1) | 2 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 20 / 8 | 0 | 1 z 5 | do zrobienia |
| 353 | Nadia Comăneci | 1961– | 0 (2) | 0 (4) | 0 (0) | 1 (2) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 61 / 8 | 0 | – | nowa |
| 354 | Janis Joplin | 1943–1970 | 0 (0) | 0 (0) | 5 (8) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 68 / 18 | 1 | – | nowa |
| 355 | Maggie Smith | 1934–2024 | 0 (0) | 0 (0) | 0 (7) | 0 (0) | 1 (1) | 0 / 1 z 5 | 0 / 1 | 18 / 8 | 0 | – | nowa |
| 356 | Romy Schneider | 1938–1982 | 0 (0) | 0 (0) | 6 (8) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 567 / 20 | 1 | – | nowa |
| 357 | Farrah Fawcett | 1947–2009 | 0 (0) | 0 (0) | 1 (6) | 0 (0) | 1 (2) | 0 / 1 z 5 | 0 / 1 | 35 / 8 | 0 | – | nowa |
| 358 | Czesław Niemen | 1939–2004 | 0 (0) | 0 (0) | 1 (7) | 0 (0) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 43 / 11 | 0 | – | nowa |
| 359 | Alan Turing | 1912–1954 | 0 (0) | 1 (3) | 1 (2) | 1 (2) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 174 / 63 | 11 | – | nowa |
| 360 | Vivien Leigh | 1913–1967 | 0 (0) | 0 (0) | 4 (5) | 2 (2) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 43 / 8 | 2 | – | nowa |
| 361 | Eddie Murphy | 1961– | 0 (0) | 0 (0) | 1 (2) | 3 (5) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 18 / 7 | 1 | – | nowa |
| 362 | Little Richard | 1932–2020 | 0 (0) | 1 (1) | 0 (1) | 2 (3) | 1 (2) | 0 / 1 z 5 | 0 / 1 | 26 / 8 | 1 | – | nowa |
| 363 | Coco Chanel | 1883–1971 | 0 (0) | 0 (0) | 1 (2) | 4 (4) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 124 / 12 | 3 | – | nowa |
| 364 | Luciano Pavarotti | 1935–2007 | 0 (0) | 0 (0) | 0 (0) | 4 (4) | 0 (2) | 1 / 1 z 5 | 1 / 1 | 48 / 9 | 1 | – | nowa |
| 365 | Christopher Reeve | 1952–2004 | 0 (0) | 0 (0) | 5 (5) | 1 (1) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 18 / 6 | 1 | – | nowa |
| 366 | Sandra Bullock | 1964– | 0 (0) | 0 (0) | 0 (0) | 4 (5) | 1 (1) | 1 / 1 z 5 | 1 / 1 | 59 / 6 | 1 | – | nowa |
| 367 | Jean-Claude Van Damme | 1960– | 0 (0) | 0 (0) | 0 (0) | 0 (4) | 1 (1) | 0 / 1 z 5 | 0 / 1 | 446 / 5 | 0 | – | nowa |
| 368 | Heath Ledger | 1979–2008 | 0 (0) | 0 (0) | 3 (5) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 45 / 6 | 2 | – | nowa |
| 369 | Jack Kerouac | 1922–1969 | 0 (0) | 0 (0) | 3 (5) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 106 / 34 | 0 | – | nowa |
| 370 | Justyna Kowalczyk | 1983– | 0 (0) | 0 (0) | 4 (5) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 50 / 5 | 0 | – | nowa |
| 371 | Jude Law | 1972– | 0 (0) | 0 (0) | 1 (1) | 4 (4) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 65 / 5 | 0 | – | nowa |
| 372 | Zbigniew Cybulski | 1927–1967 | 0 (0) | 0 (0) | 3 (5) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 16 / 7 | 2 | – | nowa |
| 373 | Carl Sagan | 1934–1996 | 0 (0) | 0 (0) | 2 (2) | 3 (3) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 142 / 11 | 1 | – | nowa |
| 374 | Jerzy Skolimowski | 1938– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 3 (4) | 1 / 1 z 5 | 1 / 1 | 11 / 4 | 0 | – | nowa |
| 375 | Kurt Cobain | 1967–1994 | 0 (0) | 0 (1) | 2 (3) | 0 (0) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 118 / 21 | 3 | – | nowa |
| 376 | Hayley Mills | 1946– | 0 (0) | 2 (3) | 0 (0) | 0 (0) | 1 (1) | 0 / 1 z 5 | 0 / 1 | 17 / 4 | 2 | 0 z 5 | do zrobienia |
| 377 | Peter Sellers | 1925–1980 | 0 (0) | 0 (0) | 1 (1) | 2 (3) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 38 / 4 | 0 | – | nowa |
| 378 | Iga Świątek | 2001– | 0 (0) | 0 (0) | 0 (3) | 0 (0) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 544 / 3 | 0 | – | nowa |
| 379 | Paul Walker | 1973–2013 | 0 (0) | 0 (0) | 2 (3) | 0 (0) | 0 (0) | 0 / 1 z 5 | 0 / 1 | 10 / 3 | 0 | – | nowa |
| 380 | J. R. R. Tolkien | 1892–1973 | 0 (0) | 0 (0) | 3 (3) | 0 (0) | 0 (0) | 1 / 1 z 5 | 1 / 1 | 718 / 24 | 6 | – | nowa |
| 381 | Krystyna Janda | 1952– | 1 (1) | 0 (0) | 0 (1) | 1 (1) | 0 (0) | 0 / 0 z 5 | 0 / 0 | 25 / 3 | 0 | 0 z 5 | do zrobienia |
| 382 | Hugh Grant | 1960– | 0 (0) | 0 (0) | 0 (0) | 2 (2) | 1 (1) | 0 / 0 z 5 | 0 / 0 | 39 / 3 | 0 | – | nowa |
| 383 | Bogusław Linda | 1952– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 1 (2) | 0 / 0 z 5 | 0 / 0 | 22 / 2 | 0 | – | nowa |
| 384 | Kazimierz Górski | 1921–2006 | 0 (0) | 0 (0) | 1 (1) | 0 (0) | 0 (0) | 0 / 0 z 5 | 0 / 0 | 32 / 11 | 0 | – | nowa |
| 385 | Anthony Hopkins | 1937– | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (1) | 0 / 0 z 5 | 0 / 0 | 26 / 1 | 1 | – | nowa |
| 386 | Tom Holland | 1996– | 0 (0) | 0 (0) | 1 (1) | 0 (0) | 0 (0) | 0 / 0 z 5 | 0 / 0 | 46 / 1 | 10 | – | nowa |
| 387 | Krzysztof Kieślowski | 1941–1996 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 / 0 z 5 | 0 / 0 | 27 / 4 | 0 | – | nowa |

## Bez danych (brak kategorii Commons, daty urodzenia lub nie znaleziono)

- Yuri Gagarin: brak kategorii lub daty urodzenia


*Dopisek 22.12.2026: film #22 (Picasso) powstał; liczby dla Picassa w tabeli są zawyżone przez obrazy i rzeźby, realnie ok. 10 fotografii (1896–1954) + 2 portrety — patrz PABLO_PICASSO_zdjecia.md.*

## Addendum (26.12.2026): film #23 Franklin D. Roosevelt
Wykonany: 17 zdjęć (ok. 3–63 lata), release film23-roosevelt-v1, notatki: FRANKLIN_ROOSEVELT_zdjecia.md. Z 31 pobranych kandydatów użyto 17; luka 1934–1942 (powiedziana w filmie).

## Addendum (27.12.2026): film #24 Charlie Chaplin
Wykonany: 17 zdjęć (ok. 20–82 lata), release film24-chaplin-v1, notatki: CHARLIE_CHAPLIN_zdjecia.md. Z 35 pobranych kandydatów (Q882) użyto 17; luki 1934–1940, 1946–1964, 1966–1971 (powiedziane w filmie).

## Addendum 30.12.2026 – film #25
- Elon Musk: zrobiony (od 33 do 54 lat, 18 zdjęć, PL+EN). Wolnych zdjęć dopiero od 2005. Tag release: film25-musk-v1. Notatki: ELON_MUSK_zdjecia.md.

## Addendum 31.12.2026 – film #26
- Donald Trump: zrobiony (od 38 do 80 lat, 19 zdjęć, PL+EN). Luki: dzieciństwo, młodość, 1986–2007, 2010–2014, 2023–2024. Tag release: film26-trump-v1. Notatki: TRUMP_zdjecia.md.
