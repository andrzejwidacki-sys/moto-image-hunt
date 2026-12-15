"""Film #18 — wersja KOLOROWA filmu #17 (te same teksty i lektor; zdjęcia czarno-białe pokolorowane modelem DDColor).
Wszystko poza tytułem, opisem i oznaczeniami kolorowania bierze się z data15."""
from data15 import *   # noqa
import data15 as _d

# zdjęcia: kolorowane komputerowo / oryginalnie kolorowe / czarno-białe (model nie dodał barwy)
COLOURISED = {"s01", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s10", "s11", "s13"}
ORIG_COLOUR = {"s09", "s12"}
BW = {"s00"}
STAMP = {"pl": "pokolorowane komputerowo", "en": "colourised by AI"}
STAMP_BW = {"pl": "oryginał czarno-biały", "en": "original black and white"}
STAMP_ORIG = {"pl": "oryginał kolorowy", "en": "original colour"}

def stamp(pid, lang):
    p = base(pid)
    if p in COLOURISED: return STAMP[lang]
    if p in BW: return STAMP_BW[lang]
    return STAMP_ORIG[lang]

TITLE = ("Elvis Presley w kolorze: od 19 do 42 lat", "Elvis Presley in colour: from 19 to 42")
H1 = TITLE
HEAD = ("Elvis Presley w wieku 19–22, 23–25, 29–33, 35–38 i 42 lat, na czternastu zdjęciach z Wikimedia Commons (domena publiczna i CC BY). Czarno-białe zdjęcia zostały pokolorowane komputerowo modelem DDColor, więc kolory są domysłem programu, a nie zapisem rzeczywistości; każde zdjęcie jest oznaczone. Każde zdjęcie ma datę i wiek. Nie znaleziono wolnych zdjęć z dzieciństwa ani z większości lat siedemdziesiątych, o czym film mówi wprost.",
        "Elvis Presley at 19–22, 23–25, 29–33, 35–38 and 42, on fourteen photos from Wikimedia Commons (public domain and CC BY). The black-and-white photos were colourised by computer with the DDColor model, so the colours are the program's guess, not a record of reality; every photo is labelled. Each photo shows its date and his age. No free photos were found from his childhood or most of the seventies, and the film says so.")
OUTNAME = "elvis_presley_kolor"
