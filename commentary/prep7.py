"""Przygotowanie zdjęć filmu #9 (Barcelona): wspólny katalog $SP/ph (jpg + manifest.json). Zdjęcia o proporcjach <1.3
dostają kompozyt 16:9 (rozmyte tło + całe zdjęcie), reszta jest kopiowana bez zmian."""
import json, os, shutil, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, str(Path(__file__).parent))
import data7 as d

SP = Path(os.environ["SP"])
OUT = SP / "ph"
OUT.mkdir(parents=True, exist_ok=True)
SRC_DIRS = [SP / "phsrc"]
FIT_FORCE = {"hot2"}
FIT_BELOW = 1.3


def used_ids():
    ids = []
    def add(x):
        if x not in ids:
            ids.append(x)
    for s in d.HOOK1_SHOTS + d.HOOK2_SHOTS:
        add(s[0])
    for p in d.PROMISE_BG:
        add(p)
    for ch in d.CH:
        for s in ch["shots"]:
            add(s[0])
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


def main():
    man = {}
    for sd in SRC_DIRS:
        for x in json.load(open(sd / "manifest.json")):
            man.setdefault(x["id"], (sd, x))
    out = []
    for pid in used_ids():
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
