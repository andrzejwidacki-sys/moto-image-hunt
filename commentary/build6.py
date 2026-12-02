#!/usr/bin/env python3
"""Montaż komentarza v6 („The 15 Most Dangerous Places on Earth”, werdykty twierdzeń; PL/EN/HI). Środowisko: SP, SRC,
TTS6_PL, TTS6_EN, TTS6_HI (katalogi wav z kluczami v6..), MUSIC. Zdjęcia: $SP/hx/phall (prep6.py).
  build6.py plan LANG | render LANG | concat LANG | mix LANG | master LANG | docs
Zasady jak v3: lektor od pierwszej klatki klipu, stały podpis źródła w rogu, stempel werdyktu w trakcie sceny
(potem plakietka w rogu), licznik werdyktów w rogu, twarde cięcia."""
import json, math, os, subprocess, sys, wave
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import build as b
b.PH = b.SP / "hx" / "phall"          # zdjęcia tego filmu (przed importem build2)
import build2 as v2
import data6 as d

v2.d = d
W, H, FPS, SR = b.W, b.H, b.FPS, b.SR
SP = b.SP
WD4 = SP / "cm6"
PH = b.PH
ACCENT = b.ACCENT
CARD_S, CARD_HIT = 1.4, 0.42
VDELAY = 0.5
ORIG_TAIL = 0.55
NCH = len(d.CH)
NAMES_ARTIST = {"oym1": "Becker0804", "oym2": "Becker0804", "oym3": "Becker0804",
                "dar1": "Päivi & Santeri", "dar2": "Sigvald Linné", "dar3": "Sigvald Linné",
                "nat1": "NASA", "nat2": "Richard Mortel", "nat3": "Richard Mortel",
                "lut1": "Lrkrol", "lut2": "Lrkrol", "lut3": "Ninara",
                "sen1": "NASA Earth Observatory", "sen2": "NASA MODIS",
                "drk1": "lwolfartist", "drk2": "lwolfartist", "drk3": "lwolfartist",
                "cat1": "Fernando Flores", "cat2": "NASA MODIS", "cat3": "NASA SVS",
                "ata1": "S. Otarola/ESO", "ata2": "H. Sommer/ESO", "ata3": "Pablo Garcia Saldaña",
                "k21": "Maria Ly", "k22": "Sonic Velvet", "k23": "simonsimages",
                "kiv1": "Fanny Schertzer", "kiv2": "Fanny Schertzer", "kiv3": "François Terrier",
                "dan1": "Hervé Sthioul", "dan2": "Petr Meissner", "dan3": "SentinelHub",
                "skel1": "Sonse", "skel2": "Sonse", "skel3": "Anagoria",
                "dv1": "Rachel Baskerville", "dv2": "HappyJake", "dv3": "Anthony Quintano",
                "fra1": "Matt Lamers", "fra2": "Brian Gratwicke", "fra3": "John Robert McPherson",
                "snk1": "Otavio A. Marques", "snk2": "Otavio A. Marques"}
b.ARTIST.clear(); b.ARTIST.update(NAMES_ARTIST)
b.ARTIST_NOTE.clear()
_NOTE = {"Wierchojańsk": ("Wierchojańsk", "Verkhoyansk", "वेरखोयांस्क")}
for _p in ("oym1", "oym2", "oym3"):
    b.ARTIST_NOTE[_p] = {"pl": "Wierchojańsk", "en": "Verkhoyansk", "hi": "वेरखोयांस्क"}
for _p in ("dar2", "dar3"):
    b.ARTIST_NOTE[_p] = {"pl": "1927", "en": "1927", "hi": "1927"}
b.ARTIST_NOTE["sen1"] = {"pl": "satelita", "en": "satellite", "hi": "उपग्रह"}
b.LIC_URL["CC BY 2.5"] = "https://creativecommons.org/licenses/by/2.5/"

# ruch kamery: baza (cx, cy, zoom początek) -> (cx, cy, zoom koniec); warianty: pid~2 (odwrócony), pid@x (mocniejszy zoom, odwrócony)
BASE_MOVES = {   # nadpisania per zdjęcie (po podglądzie klatek)
    "fra2": ((0.55, 0.50, 1.00), (0.58, 0.50, 1.06)),
    "fra3": ((0.35, 0.55, 1.00), (0.42, 0.55, 1.10)),
    "k23": ((0.27, 0.55, 1.00), (0.73, 0.55, 1.00)),
    "oym2": ((0.50, 0.45, 1.00), (0.50, 0.40, 1.08)),
    "cat3": ((0.50, 0.50, 1.00), (0.60, 0.50, 1.08)),
}


class AutoMoves(dict):
    def __missing__(self, key):
        pid = key.split("@")[0].split("~")[0]
        m0, m1 = BASE_MOVES.get(pid, ((0.50, 0.50, 1.00), (0.55, 0.52, 1.12)))
        if "@" in key:
            m0 = (m1[0], m1[1], 1.25); m1 = (m0[0] - 0.08, m0[1] - 0.03, 1.00)
        elif "~" in key:
            m0, m1 = m1, m0
        self[key] = (m0, m1)
        return self[key]


b.MOVES = AutoMoves()


LI = {"pl": 0, "en": 1, "hi": 2}
HI = False      # ustawiane w main() przed Pool (fork dziedziczy)
NOTO = {b.FONT_R: SP / "fonts" / "NotoSansDevanagari-400.ttf", b.FONT_M: SP / "fonts" / "NotoSansDevanagari-500.ttf",
        b.FONT_B: SP / "fonts" / "NotoSansDevanagari-700.ttf"}
_HI_SUBS = [("km³", "घन किमी"), ("m³", "घन मी"), ("m²", "वर्ग मी"), ("CO₂", "CO2"), ("≈", "~")]


def hi_clean(t):
    for a, c in _HI_SUBS:
        t = t.replace(a, c)
    return t


_orig_font = b.font


def _font(path, size):
    if HI and path in NOTO:
        return ImageFont.truetype(str(NOTO[path]), size, layout_engine=ImageFont.Layout.RAQM)
    return _orig_font(path, size)


b.font = _font
_orig_text_box, _orig_shadow = b.text_box, v2.shadow_text


def _text_box(text, *a, **k):
    return _orig_text_box(hi_clean(text) if HI else text, *a, **k)


def _shadow(text, *a, **k):
    return _orig_shadow(hi_clean(text) if HI else text, *a, **k)


b.text_box, v2.shadow_text = _text_box, _shadow


def set_lang(lang):
    global HI
    HI = lang == "hi"
    b.LH = 1.6 if HI else 1.3
    b.LH_SHADOW = 1.55 if HI else 1.22


def li_of(lang):
    return LI[lang]


def narr(lang, key, n):
    dd = Path(os.environ["TTS6_" + lang.upper()])
    f = dd / {"pl": f"piper_{key}_pl_pl_PL-gosia-medium.wav", "en": f"kokoro_{key}_en_af_heart.wav",
              "hi": f"kokoro_{key}_hi_hf_alpha.wav"}[lang]
    x, sr = b.read_wav(f)
    return [b.to48(s_, sr) for s_ in b.split_by_silence(x, sr, n)]


def src_tag6(lang):
    w = {"pl": "Źródło", "en": "Source", "hi": "स्रोत"}[lang]
    return b.text_box(f"{w}: {d.SRC['author']} · CC BY", size=28, maxw=900, path=b.FONT_M, bg=(8, 10, 14, 170), pad=(20, 12))


def credit_tag6(pid, lang):
    w = {"pl": "Foto", "en": "Photo", "hi": "फ़ोटो"}[lang]
    return f"{w}: {b.artist(pid, lang)} · {b.lic_of(pid)}"


v2.li_of = li_of
v2.narr = narr
v2.src_tag = src_tag6
b.credit_tag = credit_tag6


def spec_out(spec, lang):
    return WD4 / lang / f"{spec['id']}.mp4"


def win_frames(wid):
    s, e = d.WINDOWS[wid]
    return int(round((e - s) * FPS))


def chip_text(ch, lang):
    return f"{ch['n']}/{NCH} · {ch['name'][lang]}"


def plan(lang):
    P = []
    P.append(dict(id="hook1", kind="photos", key="v6h1", pairs=d.HOOK1, shots=d.HOOK1_SHOTS, pops=d.HOOK1_POPS, tail=0.10))
    P.append(dict(id="hook2", kind="photos", key="v6h2", pairs=d.HOOK2, shots=d.HOOK2_SHOTS, pops=d.HOOK2_POPS, tail=0.10))
    P.append(dict(id="promise", kind="promise", key="v6h3", pairs=d.HOOK3, tail=0.25))
    for cid in d.ORDER:
        ch = d.CH_BY[cid]
        n = ch["n"]
        P.append(dict(id=f"{cid}_orig", kind="orig", key=f"v6{n}a", pairs=ch["a"], win=cid, ch=ch))
        P.append(dict(id=f"{cid}_card", kind="card", ch=ch))
        P.append(dict(id=f"{cid}_photos", kind="photos", key=f"v6{n}b", pairs=ch["b"], shots=ch["shots"], pops=ch["pops"], ch=ch, tail=1.1))
    P.append(dict(id="outro", kind="outro", key="v6o", pairs=d.OUTRO, tail=0.6))
    P.append(dict(id="credits", kind="credits"))
    return P


# ---------- elementy graficzne ----------
def tally_img(codes):
    """sześć kółek: wypełnione kolorem werdyktu albo obrys."""
    r, gap = 15, 12
    w, h = NCH * (2 * r + gap) + 6, 2 * r + 10
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, w - 1, h - 1), radius=12, fill=(8, 10, 14, 170))
    for i in range(NCH):
        cx = 12 + r + i * (2 * r + gap) - 4
        cy = h // 2
        if i < len(codes) and codes[i]:
            dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=d.VERDICT[codes[i]]["rgb"] + (255,))
        else:
            dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(150, 158, 172, 255), width=3)
    return np.asarray(im)


def codes_before(n):
    return [d.CH[i]["verdict"] for i in range(n - 1)]


def overlay4(frame, t, dur, starts, caps, pops, popbox, chip, chip_t, tags, tally=None):
    if chip is not None and t >= chip_t:
        q = t - chip_t
        s = 1.0 + 0.25 * max(0.0, 1 - q / 0.2) ** 2
        b.blend(frame, v2.scaled(chip, s), 40, 36)
    if tally is not None:
        b.blend(frame, tally, 40, 224)
    y = 36
    for tg in tags:
        b.blend(frame, tg, W - tg.shape[1] - 40, y)
        y += tg.shape[0] + 8
    for si in range(len(dur)):
        s0, s1 = starts[si] - 0.05, starts[si] + dur[si] + 0.25
        if s0 <= t <= s1:
            al = min(1.0, (t - s0) / 0.12)
            c = caps[si]
            b.blend(frame, c, (W - c.shape[1]) // 2, H - c.shape[0] - 56, al)
        if si in pops and starts[si] - 0.02 <= t <= starts[si] + dur[si] + 0.45:
            q = t - starts[si]
            s = 1.0 + 0.28 * max(0.0, 1 - q / 0.18) ** 2
            v2.blend_c(frame, v2.scaled(popbox[si], s), W * 0.5, H * 0.34)
    return frame


# ---------- sceny ----------
def render_photos4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    sents = narr(lang, spec["key"], len(spec["pairs"]))
    dur, starts, frames = v2.timeline2(sents, spec["tail"])
    if b.valid(out, frames):
        return str(out), frames
    ch = spec.get("ch")
    shots = [(pid, idx, ov, Image.open(PH / f"{pid}.jpg").convert("RGB")) for pid, idx, ov in spec["shots"]]
    bounds = [0.0]
    for k in range(1, len(shots)):
        a = shots[k - 1][1][-1]; c = shots[k][1][0]
        bounds.append((starts[a] + dur[a] + starts[c]) / 2)
    bounds.append(frames / FPS)
    XF = 0.12
    caps = v2.caption_boxes(spec["pairs"], lang)
    pops = spec.get("pops") or {}
    popbox = v2.pop_boxes(pops, lang) if pops else {}
    chip = None
    big = small = None
    tl_before = tl_after = None
    if ch:
        chip = v2.chip_box(chip_text(ch, lang))
        code = ch["verdict"]
        big = v2.stamp_img(code, lang, 100)
        small = v2.stamp_img(code, lang, 40)
        t_v = starts[ch["vi"]] + VDELAY
        hold = 1.4
        tl_before = tally_img(codes_before(ch["n"]))
        tl_after = tally_img(codes_before(ch["n"]) + [code])
    tags = {pid: v2.credit_tag2(pid, lang) for pid, _, _, _ in shots}
    srct = v2.src_tag(lang)
    pipe, tmp = b.ffmpeg_pipe(out)
    for fr in range(frames):
        t = fr / FPS
        acc = np.zeros((H, W, 3), np.float32); wsum = 0.0; cur = shots[0][0]
        for k, (pid, idx, ov, im) in enumerate(shots):
            lo = bounds[k] - (XF if k > 0 else 0)
            hi = bounds[k + 1] + (XF if k < len(shots) - 1 else 0)
            if not (lo <= t <= hi):
                continue
            if k > 0 and t < bounds[k] + XF:
                a = b.smooth((t - (bounds[k] - XF)) / (2 * XF))
            elif k < len(shots) - 1 and t > bounds[k + 1] - XF:
                a = 1 - b.smooth((t - (bounds[k + 1] - XF)) / (2 * XF))
            else:
                a = 1.0
            mvk = b.MOVES[ov] if ov else b.MOVES[pid]
            p = (t - lo) / (hi - lo)
            acc += b.photo_frame(im, mvk, p).astype(np.float32) * a
            wsum += a
            if a >= 0.5:
                cur = pid
        frame = (acc / max(wsum, 1e-6)).astype(np.uint8)
        tl = None
        if ch:
            tl = tl_after if t >= t_v else tl_before
        frame = overlay4(frame, t, dur, starts, caps, pops, popbox, chip, 0.0, [srct, tags[cur]], tl)
        if ch and t >= t_v:
            q = t - t_v
            pos1 = (40 + small.shape[1] / 2, 114 + small.shape[0] / 2)
            if q < hold:
                frame = v2.slam_frame(frame, big, q, W * 0.5, H * 0.42)
            else:
                u = min(1.0, (q - hold) / 0.35)
                if u < 1.0:
                    e = b.smooth(u)
                    ratio = small.shape[1] / big.shape[1]
                    x = W * 0.5 + (pos1[0] - W * 0.5) * e; y = H * 0.42 + (pos1[1] - H * 0.42) * e
                    v2.blend_c(frame, v2.scaled(big, 1 + (ratio - 1) * e), x, y)
                else:
                    v2.blend_c(frame, small, *pos1)
        pipe.stdin.write(frame.tobytes())
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


def orig_times(lang, spec):
    sents = narr(lang, spec["key"], len(spec["pairs"]))
    dur, starts, _ = v2.timeline2(sents, 0.0, 0.10)
    return sents, dur, starts


def orig_frames_used(lang, spec):
    frames = win_frames(spec["win"])
    _, dur, starts = orig_times(lang, spec)
    end = starts[-1] + dur[-1]
    if end > frames / FPS - 0.12:
        raise RuntimeError(f"{spec['id']} {lang}: lektor {end:.2f}s dłuższy niż fragment {frames / FPS:.2f}s")
    return min(frames, int(math.ceil((end + ORIG_TAIL) * FPS)))


def render_orig4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    s0, _ = d.WINDOWS[spec["win"]]
    sents, dur, starts = orig_times(lang, spec)
    frames = orig_frames_used(lang, spec)
    if b.valid(out, frames):
        return str(out), frames
    caps = v2.caption_boxes(spec["pairs"], lang)
    ch = spec["ch"]
    chip = v2.chip_box(chip_text(ch, lang))
    tl = tally_img(codes_before(ch["n"]))
    apop = ch.get("apop") or {}
    popbox = v2.pop_boxes(apop, lang)
    srct = v2.src_tag(lang)
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", f"{s0:.3f}", "-i", os.environ["SRC"], "-t", f"{frames / FPS + 0.2:.3f}",
           "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1", "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    dec = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    pipe, tmp = b.ffmpeg_pipe(out)
    for fr in range(frames):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            raise RuntimeError(f"{spec['id']}: za mało klatek ({fr}/{frames})")
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
        frame = overlay4(frame, fr / FPS, dur, starts, caps, apop, popbox, chip, 0.0, [srct], tl)
        pipe.stdin.write(frame.tobytes())
    dec.stdout.close(); dec.terminate()
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


def render_card4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    frames = int(round(CARD_S * FPS))
    if b.valid(out, frames):
        return str(out), frames
    ch = spec["ch"]
    main = b.text_box(CARD_TEXT[lang], size=104, maxw=1700, path=b.FONT_B, bg=None, pad=(0, 0))
    sub = b.text_box(ch["name"][lang], size=46, maxw=1500, path=b.FONT_M, bg=None, fill=(210, 215, 225), pad=(0, 0))
    srct = v2.src_tag(lang)
    tl = tally_img(codes_before(ch["n"]))
    chip = v2.chip_box(chip_text(ch, lang))
    base = v2.bg_gradient()
    pipe, tmp = b.ffmpeg_pipe(out)
    hit = CARD_HIT
    for fr in range(frames):
        t = fr / FPS
        f = base.copy()
        lw = int(900 * b.smooth(t / hit))
        f[H // 2 + 90:H // 2 + 96, (W - lw) // 2:(W + lw) // 2] = ACCENT
        if t >= hit:
            a = b.smooth((t - hit) / 0.18)
            b.blend(f, main, (W - main.shape[1]) // 2, H // 2 - 80 - int(10 * (1 - a)), a)
            b.blend(f, sub, (W - sub.shape[1]) // 2, H // 2 + 130, b.smooth((t - hit - 0.1) / 0.2))
            if t - hit < 0.06:
                f = np.clip(f.astype(np.float32) + 90 * (1 - (t - hit) / 0.06), 0, 255).astype(np.uint8)
        b.blend(f, chip, 40, 36)
        b.blend(f, tl, 40, 224)
        b.blend(f, srct, W - srct.shape[1] - 40, 36)
        pipe.stdin.write(f.tobytes())
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


CARD_TEXT = {"pl": "A tak to wygląda naprawdę", "en": "And what it really looks like", "hi": "और असल में यह ऐसा दिखता है"}
LIMITS = {"F": ("źródło się zgadza", "the source agrees", "स्रोत सहमत है"), "T": ("z zastrzeżeniem", "with fine print", "शर्त के साथ"), "N": ("źródło mówi co innego", "the source says otherwise", "स्रोत कुछ और कहता है")}


def render_promise4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    li = li_of(lang)
    sents = narr(lang, spec["key"], len(spec["pairs"]))
    dur, starts, frames = v2.timeline2(sents, spec["tail"])
    if b.valid(out, frames):
        return str(out), frames
    n = len(sents)
    bounds = [0.0] + [(starts[k] + dur[k] + starts[k + 1]) / 2 for k in range(n - 1)] + [frames / FPS]
    imgs = {pid: Image.open(PH / f"{pid}.jpg").convert("RGB") for pid in set(d.PROMISE_BG)}
    tags = {pid: v2.credit_tag2(pid, lang) for pid in imgs}
    srct = v2.src_tag(lang)
    stamp_idx = {idx: code for code, idx in d.HOOK3_STAMPS}
    texts = {}
    for k, p in enumerate(spec["pairs"]):
        if k in stamp_idx:
            continue
        top = k >= 5
        texts[k] = v2.shadow_text(d.disp(p[li]), 72 if top else 86, 1450 if top else 1400, (255, 255, 255))
    stamps = {idx: v2.stamp_img(code, lang, 62) for code, idx in d.HOOK3_STAMPS}
    limits = {idx: v2.shadow_text(LIMITS[code][li], 54, 800, (255, 255, 255)) for code, idx in d.HOOK3_STAMPS}
    caps = v2.caption_boxes(spec["pairs"], lang)
    pipe, tmp = b.ffmpeg_pipe(out)
    for fr in range(frames):
        t = fr / FPS
        k = max(i for i in range(n) if bounds[i] <= t + 1e-9) if t < bounds[-1] else n - 1
        pid = d.PROMISE_BG[k]
        prog = (t - bounds[k]) / max(bounds[k + 1] - bounds[k], 1e-6)
        m0, m1 = b.MOVES[pid]
        mvk = (m0, m1) if k % 2 == 0 else (m1, m0)
        frame = b.photo_frame(imgs[pid], mvk, prog)
        frame = (frame.astype(np.float32) * 0.42).astype(np.uint8)
        for row, (code, idx) in enumerate(d.HOOK3_STAMPS):
            if t >= starts[idx]:
                yy = 420 + row * 140
                v2.blend_c(frame, limits[idx], W / 2 - 330, yy)
                frame = v2.slam_frame(frame, stamps[idx], t - starts[idx], W / 2 + 300, yy)
        if k in texts:
            q = t - starts[k]
            s = 1.0 + 0.22 * max(0.0, 1 - q / 0.16) ** 2
            v2.blend_c(frame, v2.scaled(texts[k], s), W / 2, 210 if k >= 5 else H / 2 - 20)
        b.blend(frame, srct, W - srct.shape[1] - 40, 36)
        tg = tags[pid]
        b.blend(frame, tg, W - tg.shape[1] - 40, 36 + srct.shape[0] + 8)
        c = caps[k]
        if k not in texts and starts[k] - 0.05 <= t <= starts[k] + dur[k] + 0.25:
            b.blend(frame, c, (W - c.shape[1]) // 2, H - c.shape[0] - 56, min(1.0, (t - starts[k] + 0.05) / 0.12))
        pipe.stdin.write(frame.tobytes())
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


def render_outro4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    li = li_of(lang)
    sents = narr(lang, spec["key"], len(spec["pairs"]))
    dur, starts, frames = v2.timeline2(sents, spec["tail"])
    if b.valid(out, frames):
        return str(out), frames
    tally = d.tally()
    stamp_idx = {idx for _, idx in d.OUTRO_TALLY}
    stamps = [(code, idx, v2.stamp_img(code, lang, 70)) for code, idx in d.OUTRO_TALLY]
    counts = {c: v2.shadow_text(f"{tally.get(c, 0)}×", 120, 400, d.VERDICT[c]["rgb"]) for c, _ in d.OUTRO_TALLY}
    texts = {k: v2.shadow_text(d.disp(p[li]), 64 if k in (6,) else 76, 1500, (255, 255, 255)) for k, p in enumerate(spec["pairs"]) if k not in stamp_idx}
    caps = v2.caption_boxes(spec["pairs"], lang)
    srct = v2.src_tag(lang)
    base = v2.bg_gradient()
    pipe, tmp = b.ffmpeg_pipe(out)
    for fr in range(frames):
        t = fr / FPS
        f = base.copy()
        k = max([i for i in range(len(starts)) if starts[i] - 0.05 <= t] or [0])
        if k < 7:
            for row, (code, idx, st) in enumerate(stamps):
                if t >= starts[idx]:
                    y = 200 + row * 160
                    v2.blend_c(f, counts[code], 700, y)
                    f = v2.slam_frame(f, st, t - starts[idx], 1230, y)
        if k in texts:
            q = t - starts[k]
            s = 1.0 + 0.2 * max(0.0, 1 - q / 0.16) ** 2
            y = 520 if k == 0 else (800 if k < 7 else H / 2 - 40)
            v2.blend_c(f, v2.scaled(texts[k], s), W / 2, y)
        b.blend(f, srct, W - srct.shape[1] - 40, 36)
        pipe.stdin.write(f.tobytes())
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


CREDITS_S = 12.0
FACT_SRC = "Wikipedia, NPS, Live Science, Mental Floss"


def credit_rows(lang):
    m = b.manifest()
    rows = []
    for ch in d.CH:
        ids = []
        for pid, _, _ in ch["shots"]:
            if pid not in ids:
                ids.append(pid)
        parts = [f"{b.artist(p, lang)} ({m[p]['license']})" for p in ids]
        rows.append(f"{ch['n']}. {ch['name'][lang]}: " + " · ".join(parts))
    return rows


def render_credits4(args):
    spec, lang = args
    out = spec_out(spec, lang)
    frames = int(round(CREDITS_S * FPS))
    if b.valid(out, frames):
        return str(out), frames
    base = v2.bg_gradient()
    S = {"pl": ("Wideo źródłowe", "Zdjęcia (Wikimedia Commons, kolejność jak w filmie):", "Fakty: " + FACT_SRC + " (pełna lista w opisie).",
                "Muzyka: „Transformations 3”, HoliznaCC0 (CC0). Lektor: mowa syntetyczna."),
         "en": ("Source video", "Photos (Wikimedia Commons, in film order):", "Facts: " + FACT_SRC + " (full list in the description).",
                "Music: “Transformations 3”, HoliznaCC0 (CC0). Voice: synthetic speech."),
         "hi": ("स्रोत वीडियो", "तस्वीरें (विकिमीडिया कॉमन्स, फ़िल्म के क्रम में):", "तथ्य: " + FACT_SRC + " (पूरी सूची विवरण में)।",
                "संगीत: “Transformations 3”, HoliznaCC0 (CC0)। आवाज़: कृत्रिम वाणी।")}[lang]
    head = f"{S[0]}: “{d.SRC['title']}” — {d.SRC['author']} (CC BY) — {d.SRC['url']}"
    hb = b.text_box(head, size=26, maxw=1740, path=b.FONT_B, bg=None, pad=(0, 0))
    sb = b.text_box(S[1], size=26, maxw=1740, path=b.FONT_B, bg=None, pad=(0, 0), fill=(255, 196, 61))
    rows = credit_rows(lang)
    rb = [b.text_box(r, size=23, maxw=850, path=b.FONT_M, bg=None, pad=(0, 0)) for r in rows]
    half = (len(rb) + 1) // 2
    fb = [b.text_box(S[2], size=24, maxw=1740, path=b.FONT_M, bg=None, pad=(0, 0)),
          b.text_box(S[3], size=24, maxw=1740, path=b.FONT_M, bg=None, pad=(0, 0))]
    items = []   # (img, x, y)
    y = 70
    items.append((hb, 90, y)); y += hb.shape[0] + 26
    items.append((sb, 90, y)); y += sb.shape[0] + 18
    y0 = y
    for col, grp in enumerate((rb[:half], rb[half:])):
        yy = y0
        for bx in grp:
            items.append((bx, 90 + col * 930, yy)); yy += bx.shape[0] + 14
        y = max(y, yy) if col == 0 else max(y, yy)
    y += 20
    for bx in fb:
        items.append((bx, 90, y)); y += bx.shape[0] + 12
    if y > H - 20:
        raise RuntimeError(f"napisy końcowe ({lang}) nie mieszczą się: y={y}")
    pipe, tmp = b.ffmpeg_pipe(out)
    f = base.copy()
    for bx, xx, yy in items:
        b.blend(f, bx, xx, yy)
    raw = f.tobytes()
    for fr in range(frames):
        pipe.stdin.write(raw)
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


RENDER = {"photos": render_photos4, "orig": render_orig4, "card": render_card4, "promise": render_promise4,
          "outro": render_outro4, "credits": render_credits4}


def run_one(args):
    spec, lang = args
    return spec["id"], RENDER[spec["kind"]](args)


# ---------- komendy ----------
def cmd_plan(lang):
    t = 0.0
    for sp in plan(lang):
        if sp["kind"] == "card":
            dur = CARD_S
        elif sp["kind"] == "credits":
            dur = CREDITS_S
        elif sp["kind"] == "orig":
            sents, dd, st = orig_times(lang, sp)
            full = win_frames(sp["win"]) / FPS
            try:
                dur = orig_frames_used(lang, sp) / FPS
            except RuntimeError as e:
                print("   !!!", e); dur = win_frames(sp["win"]) / FPS
            print(f"   voice {st[0]:.2f}-{st[-1] + dd[-1]:.2f} / okno {full:.2f}, użyte {dur:.2f}")
        else:
            sents = narr(lang, sp["key"], len(sp["pairs"]))
            dd, st, fr = v2.timeline2(sents, sp["tail"])
            dur = fr / FPS
            shots = sp.get("shots")
            if shots:
                bd = [0.0]
                for k in range(1, len(shots)):
                    a = shots[k - 1][1][-1]; c = shots[k][1][0]
                    bd.append((st[a] + dd[a] + st[c]) / 2)
                bd.append(dur)
                print("   shots:", [(s[0], round(bd[i + 1] - bd[i], 1)) for i, s in enumerate(shots)])
        print(f"{t:7.1f}s  {sp['id']:16s} {sp['kind']:8s} {dur:5.1f}s")
        t += dur
    print(f"RAZEM {t:.1f} s ({t / 60:.2f} min)")


def cmd_render(lang):
    (WD4 / lang).mkdir(parents=True, exist_ok=True)
    specs = plan(lang)
    with Pool(int(os.environ.get("NPROC", "2"))) as pool:
        for sid, r in pool.imap(run_one, [(s, lang) for s in specs]):
            print("ok", sid, r[1], flush=True)


def cmd_concat(lang):
    specs = plan(lang)
    lst = WD4 / lang / "concat.txt"
    lst.write_text("".join(f"file '{spec_out(s, lang)}'\n" for s in specs))
    out = WD4 / lang / "video_silent.mp4"
    tmp = str(out) + ".tmp.mp4"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-f", "mp4", tmp])
    os.replace(tmp, out)
    print("concat ok", out)


def orig_audio(wid):
    s, e = d.WINDOWS[wid]
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s:.3f}", "-t", f"{win_frames(wid) / FPS:.3f}", "-i", os.environ["SRC"],
                        "-vn", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype="<f4").reshape(-1, 2).copy()


def stamp_times(sp, st):
    k = sp["kind"]
    if k == "photos" and sp.get("ch"):
        return [st[sp["ch"]["vi"]] + VDELAY]
    if k == "promise":
        return [st[i] for _, i in d.HOOK3_STAMPS]
    if k == "outro":
        return [st[i] for _, i in d.OUTRO_TALLY]
    return []


def cmd_mix(lang, orig_lufs=-26.0, music_below=15.0):
    import pyloudnorm as pyln
    specs = plan(lang)
    durs, starts_s = [], []
    t = 0.0
    for sp in specs:
        fr = b.nframes(spec_out(sp, lang))
        durs.append(fr / FPS); starts_s.append(t); t += fr / FPS
    total = t
    N = int(round(total * SR))
    voice = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32)
    orig = np.zeros((N, 2), np.float32); music = np.zeros((N, 2), np.float32)
    mask = np.zeros(N, bool)
    meter = pyln.Meter(SR)
    v2.CARD2_S, v2.CARD2_HIT = CARD_S, CARD_HIT
    cfx = v2.synth_card_fx2()
    sfx = v2.synth_stamp_fx()
    segs = []
    for sp, dur, t0 in zip(specs, durs, starts_s):
        s = int(round(t0 * SR))
        k = sp["kind"]
        if k == "card":
            fx[s:s + len(cfx)] += cfx[:N - s]
            continue
        if k == "credits":
            continue
        sents = narr(lang, sp["key"], len(sp["pairs"]))
        if k == "orig":
            dd, st, _ = v2.timeline2(sents, 0, 0.10)
            x = orig_audio(sp["win"])
            x *= 10 ** ((orig_lufs - meter.integrated_loudness(x)) / 20)
            n = min(len(x), int(dur * SR), N - s)
            ramp = np.ones(n, np.float32); a = int(0.2 * SR)
            ramp[:a] = np.linspace(0, 1, a); ramp[-a:] = np.linspace(1, 0, a)
            orig[s:s + n] += x[:n] * ramp[:, None]
        else:
            dd, st, _ = v2.timeline2(sents, sp.get("tail", 0.2))
        for sn, ts in zip(sents, st):
            a = s + int(ts * SR)
            voice[a:a + len(sn), 0] += sn; voice[a:a + len(sn), 1] += sn
            mask[a:a + len(sn)] = True
            segs.append((t0 + ts, t0 + ts + len(sn) / SR))
        for ts in stamp_times(sp, st):
            a = s + int(ts * SR)
            if a < N:
                seg = sfx[:N - a]
                fx[a:a + len(seg)] += seg
    mus = b.read_f32(os.environ["MUSIC"])
    mus *= 10 ** ((-16 - meter.integrated_loudness(mus)) / 20)
    reps = int(math.ceil(N / len(mus)))
    music[:] = np.concatenate([mus] * reps)[:N]
    f_in, f_out = int(0.5 * SR), int(1.5 * SR)
    music[:f_in] *= np.linspace(0, 1, f_in)[:, None]; music[-f_out:] *= np.linspace(1, 0, f_out)[:, None]
    gv = 10 ** ((-16 - meter.integrated_loudness(voice[mask])) / 20)
    voice *= gv
    gm = 10 ** (((-16 - music_below) - meter.integrated_loudness(music[mask])) / 20)
    music *= gm
    fx *= 10 ** (-3 / 20)
    mix = voice + music + fx + orig
    sf = WD4 / lang
    np.save(sf / "stem_voice.npy", voice.astype(np.float16)); np.save(sf / "stem_music.npy", music.astype(np.float16))
    np.save(sf / "stem_orig.npy", orig.astype(np.float16)); np.save(sf / "stem_mask.npy", mask)
    segs.sort()
    gaps = sorted([(segs[i + 1][0] - segs[i][1], segs[i][1]) for i in range(len(segs) - 1)], reverse=True)
    words = sum(len(" ".join(d.spoken(p[li_of(lang)]) for p in sp["pairs"]).split()) for sp in specs if "pairs" in sp)
    speech_s = sum(e - s_ for s_, e in segs)
    stats = {"total_s": total, "speech_s": speech_s, "speech_share": speech_s / total, "words": words,
             "wpm": words / (total / 60), "words_per_speech_min": words / (speech_s / 60),
             "longest_gaps_s": [(round(g, 2), round(at, 1)) for g, at in gaps[:6]],
             "voice_on_speech_LUFS": float(meter.integrated_loudness(voice[mask])),
             "music_on_speech_LUFS": float(meter.integrated_loudness(music[mask])),
             "orig_target_LUFS": orig_lufs, "peak_mix": float(np.abs(mix).max())}
    stats["voice_minus_music_dB"] = stats["voice_on_speech_LUFS"] - stats["music_on_speech_LUFS"]
    json.dump(stats, open(sf / "mix_stats.json", "w"), indent=1)
    print(json.dumps(stats, indent=1))
    pk = float(np.abs(mix).max())
    if pk > 0.9:
        mix = mix * (0.9 / pk)
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
    with wave.open(str(sf / "mix_raw.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def cmd_master(lang):
    sf = WD4 / lang
    raw = sf / "mix_raw.wav"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    j = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    flt = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
           f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true:print_format=summary,alimiter=limit=0.75:level=disabled")
    mast = sf / "mix_master.wav"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", flt, "-ar", str(SR), "-c:a", "pcm_s16le", str(mast)])
    out = sf / f"places15_{lang}.mp4"
    tmp = str(out) + ".tmp.mp4"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sf / "video_silent.mp4"), "-i", str(mast), "-map", "0:v", "-map", "1:a",
          "-c:v", "copy", "-af", "alimiter=limit=1:level=disabled", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-f", "mp4", tmp])
    os.replace(tmp, out)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = m[m.rfind("Summary:"):]
    print("final", out); print(tail)
    (sf / "final_measure.txt").write_text(tail)


def used_photos():
    seen = []
    for pid in ([s[0] for s in d.HOOK1_SHOTS] + [s[0] for s in d.HOOK2_SHOTS] + list(d.PROMISE_BG)):
        if pid not in seen:
            seen.append(pid)
    for cid in d.ORDER:
        for pid, _, _ in d.CH_BY[cid]["shots"]:
            if pid not in seen:
                seen.append(pid)
    return seen


def scene_starts(lang):
    t, out = 0.0, {}
    for sp in plan(lang):
        out[sp["id"]] = t
        t += (CREDITS_S if sp["kind"] == "credits" else b.nframes(spec_out(sp, lang)) / FPS)
    return out, t


def fmt_t(x):
    x = int(x)
    return f"{x // 60}:{x % 60:02d}"


def cmd_docs():
    m = b.manifest()
    used = used_photos()
    L = ["# Źródła i licencje / Credits and licences (v6, The 15 Most Dangerous Places on Earth)", "", "## Film oryginalny / Original video", "",
         f"- „{d.SRC['title']}” — {d.SRC['author']} — {d.SRC['url']}",
         f"- Licencja / Licence: {d.SRC['license']} (sprawdzona na stronie filmu / checked on the video page)",
         "- Użyte fragmenty / Excerpts used (s): " + ", ".join(f"{k} {a:.1f}–{e:.1f}" for k, (a, e) in d.WINDOWS.items()),
         "- Uwaga / Note: w oryginale są ujęcia stockowe osób trzecich; prawa do nich nie są weryfikowalne z poziomu strony filmu. / The original contains third-party stock footage whose rights cannot be verified from the video page.", "",
         "## Zdjęcia / Photos (Wikimedia Commons)", ""]
    notes = {"oym1": "Wierchojańsk / Verkhoyansk, nie Ojmiakon / not Oymyakon", "oym2": "Wierchojańsk / Verkhoyansk", "oym3": "Wierchojańsk / Verkhoyansk",
             "dar2": "1927", "dar3": "1927", "sen1": "satelita / satellite", "sen2": "satelita / satellite", "nat1": "satelita / satellite",
             "cat2": "satelita / satellite", "cat3": "mapa / map"}
    for pid in used:
        x = m[pid]
        lu = b.LIC_URL.get(x["license"], "") or x.get("license_url", "")
        L.append(f"- **{x['title'].replace('File:', '')}** — {b.artist(pid, 'en')} — {x['license']}" + (f" ({lu})" if lu else "") + f" — {x['page']}"
                 + (f" [{notes[pid]}]" if pid in notes else ""))
    L += ["", "## Źródła faktów i werdykty / Fact sources and verdicts", "",
          "Werdykt to moja ocena „twierdzenie wideo kontra źródło”. / A verdict is my judgement of the video's claim against the source.", ""]
    for ch in d.CH:
        L.append(f"- **{ch['n']}. {ch['name']['en']} — {d.VERDICT[ch['verdict']]['en']}**: " + d.FACTS[ch["id"]])
        L.append("  " + ", ".join(ch["sources"]))
    L += ["", "## Zmiany / Changes",
          "- Zdjęcia: kadrowanie 16:9 (zdjęcia o innych proporcjach: całe zdjęcie na rozmytym tle), ruch kamery, nakładki (stempel, liczniki); bez korekty kolorów. / Photos: 16:9 crop (other aspect ratios: the whole photo on a blurred background), camera move, overlays (stamp, counters); no colour grading.",
          "- Oryginał: fragmenty 4,5–7 s, dźwięk oryginału ściszony pod lektorem. / Original: 4.5–7 s excerpts, original sound lowered under the voice-over.", "",
          "## Dźwięk i czcionki / Sound and fonts",
          "- Muzyka / Music: „Transformations 3”, HoliznaCC0, CC0 1.0 — https://freemusicarchive.org/music/holiznacc0/transformations/transformations-3/",
          "- Lektor PL: Piper pl_PL-gosia-medium. Lektor EN: Kokoro-82M, af_heart. Lektor HI: Kokoro-82M, hf_alpha (Apache-2.0). Mowa syntetyczna / synthetic speech.",
          "- Czcionki / Fonts: Inter (OFL), Noto Sans Devanagari (OFL).",
          "- Dźwięki planszy i stempla generowane w kodzie. / Card and stamp sounds generated in code.", ""]
    out = WD4 / "CREDITS_v6.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print("wrote", out)
    T = {
        "en": dict(h1="The driest place on Earth?", pr="The test: fifteen claims, three stamps", end="The count and your vote", src="Sources:", ph="Photos (Wikimedia Commons):",
                   mu="Music: Transformations 3 by HoliznaCC0 (CC0).", vo="Voice: synthetic (Piper / Kokoro).",
                   head=["Fifteen places from one video about the most dangerous places on Earth: from each I check one claim against sources and give it a stamp (confirmed / inexact / wrong). The verdicts are my judgement of the video's claim against the source.",
                         f"Original footage: \"{d.SRC['title']}\" by {d.SRC['author']} (CC BY) — {d.SRC['url']}"]),
        "pl": dict(h1="Najbardziej suche miejsce na Ziemi?", pr="Test: piętnaście twierdzeń, trzy stemple", end="Podsumowanie i Twój głos", src="Źródła:", ph="Zdjęcia (Wikimedia Commons):",
                   mu="Muzyka: Transformations 3, HoliznaCC0 (CC0).", vo="Lektor: mowa syntetyczna (Piper / Kokoro).",
                   head=["Piętnaście miejsc z jednego wideo o najniebezpieczniejszych miejscach Ziemi: z każdego sprawdzam jedno twierdzenie ze źródłami i daję stempel (potwierdzone / nieścisłe / błędne). Werdykty to moja ocena twierdzenia z wideo kontra źródło.",
                         f"Materiał źródłowy: „{d.SRC['title']}” — {d.SRC['author']} (CC BY) — {d.SRC['url']}"]),
        "hi": dict(h1="धरती की सबसे सूखी जगह?", pr="परीक्षण: पंद्रह दावे, तीन मुहरें", end="गिनती और आपका वोट", src="स्रोत:", ph="तस्वीरें (विकिमीडिया कॉमन्स):",
                   mu="संगीत: Transformations 3, HoliznaCC0 (CC0)।", vo="आवाज़: कृत्रिम वाणी (Kokoro)।",
                   head=["धरती की सबसे ख़तरनाक जगहों पर बने एक वीडियो से पंद्रह जगहें: हर जगह का एक दावा मैं स्रोतों से जाँचता हूँ और मुहर लगाता हूँ (पुष्टि / सटीक नहीं / गलत)। फ़ैसले वीडियो के दावे बनाम स्रोत पर मेरी राय हैं।",
                         f"मूल फ़ुटेज: \"{d.SRC['title']}\" — {d.SRC['author']} (CC BY) — {d.SRC['url']}"]),
    }
    for lang in ("pl", "en", "hi"):
        try:
            st, total = scene_starts(lang)
        except Exception as e:
            print("no timings for", lang, e); continue
        t_ = T[lang]
        chap = [(0, t_["h1"]), (st["promise"], t_["pr"])]
        for cid in d.ORDER:
            ch = d.CH_BY[cid]
            chap.append((st[f"{cid}_orig"], f"{ch['n']}. {ch['name'][lang]} — {d.VERDICT[ch['verdict']][lang].title()}"))
        chap.append((st["outro"], t_["end"]))
        lines = [f"{fmt_t(t)} {n}" for t, n in chap]
        src_lines = [f"- {ch['name'][lang]}: " + ", ".join(ch["sources"]) for ch in d.CH]
        cred = ["", t_["src"]] + src_lines
        cred += ["", t_["ph"]] + [f"- {m[p]['title'].replace('File:', '')} — {b.artist(p, 'en')} — {m[p]['license']} — {m[p]['page']}" for p in used]
        cred += ["", t_["mu"], t_["vo"]]
        txt = "\n".join(t_["head"] + [""] + lines + cred)
        (WD4 / f"description_{lang}.txt").write_text(txt, encoding="utf-8")
        print("wrote description", lang, f"{total:.1f}s")


if __name__ == "__main__":
    c = sys.argv[1]
    WD4.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) > 2:
        set_lang(sys.argv[2])
    if c == "plan": cmd_plan(sys.argv[2])
    elif c == "render": cmd_render(sys.argv[2])
    elif c == "concat": cmd_concat(sys.argv[2])
    elif c == "mix": cmd_mix(sys.argv[2])
    elif c == "master": cmd_master(sys.argv[2])
    elif c == "docs": cmd_docs()
    else: raise SystemExit(c)
