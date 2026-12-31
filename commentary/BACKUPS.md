# Kopie zapasowe plikow roboczych (GitHub Releases)

Stan: 31.12.2026. Odtworzenie: w kazdym Release plik MANIFEST.txt (polecenie), sumy w SHA256SUMS.txt.
Ogolnie: `cat NAZWA.tar.gz.part* | tar -xzf - -C <katalog>`.

Numeracja: katalogi spN / cmN / ttsN / outN to film nr N+2 serii (np. sp24 = film #26 Trump).

| Release | Zawartosc |
|---|---|
| backup-cm{7..15,18}-{pl,en}-v1 | pliki posrednie renderu (grupa A), filmy do #16 (cm18 = #20) |
| backup-cm20-{pl,en}-v1 | cm20 = film #22 Picasso |
| backup-cm21-{pl,en}-v1 | cm21 = film #23 Roosevelt |
| backup-cm22-{pl,en}-v1 | cm22 = film #24 Chaplin |
| backup-cm23-{pl,en}-v1 | cm23 = film #25 Musk |
| backup-cm24-{pl,en}-v1 | cm24 = film #26 Trump |
| backup-tts1/2/3-v1 | glosy tts8..tts20 |
| backup-tts4-v1 | glosy tts21..tts24 (z wariantami _r1/_r2) = filmy #23..#26 |
| backup-foto1/2-v1 | zdjecia sp..sp20 (ph, phsrc, orig, cand), music8 |
| backup-foto3-v1 | zdjecia sp21..sp24 (ph, phsrc, orig) = filmy #23..#26 |
| backup-p720a..e-v1 | kopie 720p filmow do #22 |
| backup-p720f-v1 | kopie 720p: Roosevelt (#23), Chaplin (#24), Trump (#26) |
| backup-misc-v1 | skrypty pomocnicze, logi, json z wyszukiwania, cands*, inv, music, music8, asrin |
| filmNN-*-v1 | gotowe filmy 1080p + opisy + CREDITS (kazdy film osobno) |

Nie ma osobnej kopii: 720p filmu #25 Musk (skasowane jako duplikat, 1080p jest w film25-musk-v1); miniatur i arkuszy kontrolnych (jpg/png w /tmp/bcn); wariantow tytulowych 720p (out10v/out13v/out22v – 1080p sa w releasach *-tytuly-*).
Kod, teksty, tabele, notatki: w samym repozytorium (commentary/).
