"""Przygotowanie zdjęć filmu #9 (Barcelona): wspólny katalog $SP/ph (jpg + manifest.json). Zdjęcia o proporcjach <1.3
dostają kompozyt 16:9 (rozmyte tło + całe zdjęcie), reszta jest kopiowana bez zmian."""
import json, os, shutil, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, str(Path(__file__).parent))
import data17 as d

SP = Path(os.environ["SP"])
OUT = SP / "ph"
OUT.mkdir(parents=True, exist_ok=True)
SRC_DIRS = [SP / "phsrc"]
CARD_IDS = set(d.CARDS)
FIT_FORCE = set()
FIT_BELOW = 1.3


def used_ids():
    ids = []
    for key, pairs, shots in d.blocks():
        for pid, _, _ in shots:
            if d.base(pid) not in ids:
                ids.append(d.base(pid))
    return ids


def fit_composite(im):
    W, H = 3840, 2160
    bg = im.copy()
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1), Image.BICUBIC)
    x0, y0 = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(45))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    fh = 2000
    fg = im.resize((int(im.width * fh / im.height), fh), Image.LANCZOS)
    if fg.width > W - 120:
        fg = im.resize((W - 120, int(im.height * (W - 120) / im.width)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    return bg


FONT_B = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
FONT_R = "/usr/share/fonts/opentype/inter/InterDisplay-Regular.otf"


def make_card(pid, li, path):
    """plansza 3840x2160: ciemne tło, duży napis (akcent) + podpis; marginesy bezpieczne na zoom kamery ~1.1 (tekst w środkowych 70%)."""
    from PIL import ImageDraw, ImageFont
    big_pl, cap_pl = d.CARDS[pid]
    W, H = 3840, 2160
    im = Image.new("RGB", (W, H), (14, 16, 22))
    dr = ImageDraw.Draw(im)
    for y in range(H):   # delikatny pionowy gradient
        c = int(14 + 14 * y / H)
        dr.line([(0, y), (W, y)], fill=(c, c + 2, c + 8))
    big, cap = big_pl[li], cap_pl[li]
    maxw = int(W * 0.72)
    size = 520
    while True:
        f = ImageFont.truetype(FONT_B, size)
        bb = dr.textbbox((0, 0), big, font=f)
        if bb[2] - bb[0] <= maxw or size < 120:
            break
        size -= 12
    dr.text(((W - (bb[2] - bb[0])) // 2 - bb[0], H // 2 - (bb[3] - bb[1]) // 2 - bb[1] - 90), big, font=f, fill=(255, 196, 61))
    ys = H // 2 + (bb[3] - bb[1]) // 2 + 20
    dr.rectangle([(W // 2 - 220, ys), (W // 2 + 220, ys + 8)], fill=(255, 196, 61))
    cs = 140
    while True:
        fc = ImageFont.truetype(FONT_R, cs)
        cb = dr.textbbox((0, 0), cap, font=fc)
        if cb[2] - cb[0] <= maxw or cs < 50:
            break
        cs -= 4
    dr.text(((W - (cb[2] - cb[0])) // 2 - cb[0], ys + 80 - cb[1]), cap, font=fc, fill=(236, 238, 242))
    im.save(path, quality=93)
    print(pid, "card", big, "/", cap)


def main():
    man = {}
    for sd in SRC_DIRS:
        for x in json.load(open(sd / "manifest.json")):
            man.setdefault(x["id"], (sd, x))
    out = []
    for pid in used_ids():
        if pid in CARD_IDS:
            make_card(pid, 0, OUT / f"{pid}.jpg"); make_card(pid, 0, SP / "phsrc" / f"{pid}.jpg"); make_card(pid, 1, OUT / f"{pid}_en.jpg")
            out.append({"id": pid, "title": "File:" + pid + ".jpg", "license": "own work", "license_url": "", "artist": "autor filmu / the film's author", "page": "", "description": "plansza z grafiką własną"})
            continue
        sd, x = man[pid]
        im = Image.open(sd / f"{pid}.jpg").convert("RGB")
        ar = im.width / im.height
        if ar < FIT_BELOW or pid in FIT_FORCE:
            fit_composite(im).save(OUT / f"{pid}.jpg", quality=93)
            print(pid, "fit", im.size)
        else:
            shutil.copy(sd / f"{pid}.jpg", OUT / f"{pid}.jpg")
        out.append({k: x.get(k, "") for k in ("id", "title", "license", "license_url", "artist", "page", "description")})
    json.dump(out, open(OUT / "manifest.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "zdjęć")


if __name__ == "__main__":
    main()
