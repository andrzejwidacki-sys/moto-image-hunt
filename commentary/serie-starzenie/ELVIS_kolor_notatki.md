# Film #18 — Elvis Presley w kolorze (16.12.2026)

Te same teksty, lektor i montaż co w filmie #17; zdjęcia czarno-białe pokolorowane komputerowo.

**Model:** DDColor (kod: github.com/piddnad/DDColor, Apache-2.0; wagi `ddcolor_artistic.pth` z huggingface.co/piddnad/DDColor-models). Workflow: `.github/workflows/colorize.yml`, skrypt `colorize/run.py`. Model dopowiada tylko kanały barwy (ab); jasność i ostrość zostają z oryginału. Wejście: gałąź `col-in-elvis`; wyniki testowe: `col-out-elvis` (wariant „paper", bez ochrony bieli), `col-out-elvis-b` (paper), `col-out-elvis-art` (artistic, użyty). Nie kasować bez zgody J.

**Wybór wariantu:** „paper" dawał zielone plamy na jasnym tle (Jailhouse Rock) i prawie nie kolorował części zdjęć; „artistic" był czysty i naturalniejszy.

**Poprawki po modelu:** wygaszenie barwy na bardzo jasnych obszarach (L>80→92); siła barwy ×0,55 (s04 żołnierz przy czołgu — brązowy odcień), ×0,6 (s10 Nixon — żółty odcień), ×0,85 (s01 Miami). Zdjęcia już kolorowe (s09 UPI 1968, s12 reklama RCA 1977) bez zmian; s00 (1954–55) zostaje czarno-białe — model nie dodał barwy (średnia chroma 3,0). Statystyki: ELVIS_kolor_statystyki.json.

**Oznaczenia w filmie:** w każdym zdjęciu w rogu „pokolorowane komputerowo / colourised by AI" (lub „oryginał kolorowy", „oryginał czarno-biały"); karta końcowa i opis zawierają to samo oraz informację o DDColor. Dwa zdjęcia CC BY (Los Angeles Times 1960 i 1973) są pokolorowane — to jest zaznaczone (wymóg CC BY: oznaczenie zmian).

**Słabe punkty:** kolory to domysł modelu (mundur, garnitur, tło sceny); s01 ma mocno czerwone tło sceny; s13 (tłum) prawie bez barwy; zdjęcia s01/s05 niskiej rozdzielczości; status PD zdjęć prasowych/agencyjnych wg etykiet Commons (nie porada prawna); prawo do wizerunku osoby zmarłej niezależnie od licencji. Głosu nie odsłuchiwałem (jak w #17).
