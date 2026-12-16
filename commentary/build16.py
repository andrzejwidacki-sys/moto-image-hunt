#!/usr/bin/env python3
"""Film #17 „Elvis Presley: od 19 do 42 lat” (PL/EN) — własny montaż zdjęć z Wikimedia Commons, lektor, muzyka. Środowisko: SP, TTS15_PL, TTS15_EN, MUSIC.
Zdjęcia: $SP/ph (prep8.py).   build8.py plan|render|concat|mix|master LANG  |  docs"""
import json, math, os, subprocess, sys, wave
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import build as b
b.PH = b.SP / "ph"
import build2 as v2
import data16 as d

v2.d = d
W, H, FPS, SR = b.W, b.H, b.FPS, b.SR
SP = b.SP
WD = SP / "cm16"
PH = b.PH
ACCENT = b.ACCENT
LI = {"pl": 0, "en": 1}
NCH = len(d.CH)

NAMES = {"s00": "Cash Box Publishing Co.", "s01": "Don Wright (Miami Herald)", "s02": "Charles Trainor (Miami News)", "s03": "Metro-Goldwyn-Mayer",
         "s04": "Vittoriano Rastelli", "s05": "autor nieznany / unknown", "s06": "Los Angeles Times (UCLA Library)", "s07": "autor nieznany / unknown",
         "s08": "Associated Press", "s09": "UPI", "s10": "Ollie Atkins / White House", "s11": "George R. Fry, Los Angeles Times",
         "s12": "RCA Records", "s13": "Associated Press"}
b.ARTIST.clear(); b.ARTIST.update(NAMES); b.ARTIST_NOTE.clear()
b.LIC_URL["Public domain"] = ""

# ruch kamery: tryby in/out (szeroko), tin/tout (zbliżenie na twarz; punkt w układzie zdjęcia, zoom start→koniec), klucze z '#' = wariant tego samego zdjęcia
WIDE = {}   # nadpisania szerokiego ruchu per zdjęcie
TIGHT = {   # klucz: (px, py, z0, z1)
    "s12": (0.47, 0.55, 1.5, 1.7),
}

def conv(pid, px, py):
    """współrzędne względem zdjęcia -> względem przygotowanego pliku (kompozyt 16:9 dla zdjęć o proporcji <1.3)."""
    sw, sh = Image.open(SP / "phsrc" / f"{d.base(pid)}.jpg").size
    if sw / sh >= 1.3:
        return px, py
    fh = 2000; fw = int(sw * fh / sh)
    if fw > 3720:
        fw = 3720; fh = int(sh * 3720 / sw)
    return ((3840 - fw) / 2 + px * fw) / 3840, ((2160 - fh) / 2 + py * fh) / 2160


def move_for(pid, mode):
    if mode in ("tin", "tout"):
        px, py, z0, z1 = TIGHT[pid]
        cx, cy = conv(pid, px, py)
        m0, m1 = (cx, cy, z0), (cx, min(cy + 0.012, 0.98), z1)
    else:
        m0, m1 = WIDE.get(pid, ((0.50, 0.50, 1.00), (0.53, 0.50, 1.10)))
        sw, sh = Image.open(SP / "phsrc" / f"{d.base(pid)}.jpg").size
        if sw / sh >= 1.3:      # szeroki kadr: przesuw w bok
            m0, m1 = (0.38, 0.5, 1.00), (0.62, 0.5, 1.10)
    return (m1, m0) if mode in ("out", "tout") else (m0, m1)


def li_of(lang):
    return LI[lang]


PAD = {("en", "v15c1"): {8: 1.1}, ("en", "v15c2"): {4: 1.4}, ("en", "v15c3"): {0: 0.6, 1: 0.8, 2: 0.7}}

SPLICE = {}


def narr(lang, key, n):
    dd = Path(os.environ["TTS15_" + lang.upper()])
    f = dd / {"pl": f"piper_{key}_pl_pl_PL-gosia-medium.wav", "en": f"kokoro_{key}_en_af_heart.wav"}[lang]
    x, sr = b.read_wav(f)
    segs = [b.to48(s_, sr) for s_ in b.split_by_silence(x, sr, n)]
    for i, f2 in SPLICE.get((lang, key), {}).items():   # zdanie z innej syntezy (Piper czasem źle czyta pojedyncze słowo)
        x2, sr2 = b.read_wav(f2)
        segs[i] = b.to48(b.split_by_silence(x2, sr2, n)[i], sr2)
    for i, sec in PAD.get((lang, key), {}).items():   # cisza po zdaniu, żeby ujęcie miało co najmniej 5 s
        segs[i] = np.concatenate([segs[i], np.zeros(int(sec * 48000), dtype=segs[i].dtype)])
    return segs


def name8(pid, lang):
    a = b.artist(pid, lang)
    if " / unknown" in a or " / not credited" in a:
        a = a.split(" / ")[0] if lang == "pl" else a.split(" / ")[-1]
    return a


def credit_tag8(pid, lang):
    w = {"pl": "Foto", "en": "Photo"}[lang]
    return f"{w}: {name8(pid, lang)} · {b.lic_of(pid)} · {d.stamp(pid, lang)}"


b.credit_tag = credit_tag8
v2.li_of = li_of
v2.narr = narr


def spec_out(spec, lang):
    return WD / lang / f"{spec['id']}.mp4"


def plan(lang):
    P = [dict(id="hook", kind="photos", key="v15h", pairs=d.HOOK, shots=d.HOOK_SHOTS, tail=0.10)]
    for ch in d.CH:
        P.append(dict(id=ch["id"], kind="photos", key="v15" + ch["id"], pairs=ch["pairs"], shots=ch["shots"], ch=ch, tail=0.35))
    P.append(dict(id="outro", kind="photos", key="v15o", pairs=d.OUTRO, shots=d.OUTRO_SHOTS, tail=0.9))
    P.append(dict(id="credits", kind="credits"))
    return P


def chap_chip(ch, lang):
    return f"{ch['n']}/{NCH} · {ch['name'][li_of(lang)]}"


def render_photos8(args):
    spec, lang = args
    out = spec_out(spec, lang)
    sents = narr(lang, spec["key"], len(spec["pairs"]))
    dur, starts, frames = v2.timeline2(sents, spec["tail"])
    if b.valid(out, frames):
        return str(out), frames
    ch = spec.get("ch")
    shots = [(pid, idx, ov, Image.open(PH / f"{d.base(pid)}.jpg").convert("RGB")) for pid, idx, ov in spec["shots"]]
    bounds = [0.0]
    for k in range(1, len(shots)):
        a = shots[k - 1][1][-1]; c = shots[k][1][0]
        bounds.append((starts[a] + dur[a] + starts[c]) / 2)
    bounds.append(frames / FPS)
    XF = 0.12
    caps = v2.caption_boxes(spec["pairs"], lang)
    chip = v2.chip_box(chap_chip(ch, lang)) if ch else None
    dchip = [v2.chip_box(d.chip_text(pid, lang)) for pid, _, _, _ in shots]
    tags = {pid: v2.credit_tag2(d.base(pid), lang) for pid, _, _, _ in shots}
    pipe, tmp = b.ffmpeg_pipe(out)
    ydate = 124 if ch else 36
    for fr in range(frames):
        t = fr / FPS
        acc = np.zeros((H, W, 3), np.float32); wsum = 0.0; cur = 0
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
            mvk = move_for(pid, ov)
            p = (t - lo) / (hi - lo)
            acc += b.photo_frame(im, mvk, p).astype(np.float32) * a
            wsum += a
            if a >= 0.5:
                cur = k
        frame = (acc / max(wsum, 1e-6)).astype(np.uint8)
        if chip is not None:
            b.blend(frame, chip, 40, 36)
        q = t - bounds[cur]
        s = 1.0 + 0.25 * max(0.0, 1 - q / 0.2) ** 2
        b.blend(frame, v2.scaled(dchip[cur], s), 40, ydate)
        tg = tags[shots[cur][0]]
        b.blend(frame, tg, W - tg.shape[1] - 40, 36)
        for si in range(len(dur)):
            s0, s1 = starts[si] - 0.05, starts[si] + dur[si] + 0.25
            if s0 <= t <= s1:
                al = min(1.0, (t - s0) / 0.12)
                c = caps[si]
                b.blend(frame, c, (W - c.shape[1]) // 2, H - c.shape[0] - 56, al)
        pipe.stdin.write(frame.tobytes())
    b.finish_pipe(pipe, tmp, out)
    return str(out), frames


CREDITS_S = 12.0
FACT_SRC = d.FACT_SRC


def used_photos():
    seen = []
    for key, pairs, shots in d.blocks():
        for pid, _, _ in shots:
            if d.base(pid) not in seen:
                seen.append(d.base(pid))
    return seen


def credit_rows(lang):
    m = b.manifest()
    rows = [f"{name8(p, lang)} ({m[p]['license']}; {d.stamp(p, lang)}) — {d.chip_text(p, lang).split(' · ')[0]}" for p in used_photos()]
    return list(dict.fromkeys(rows))


def render_credits8(args):
    spec, lang = args
    out = spec_out(spec, lang)
    frames = int(round(CREDITS_S * FPS))
    if b.valid(out, frames):
        return str(out), frames
    base = v2.bg_gradient()
    S = {"pl": (d.TITLE[0], "Zdjęcia (Wikimedia Commons, kolejność jak w filmie):", "Fakty: " + FACT_SRC + ".",
                "Muzyka: „Sunflower Slow Drag” (Joplin, Hayden), United States Marine Band, domena publiczna. Lektor: mowa syntetyczna. Kolorowanie: DDColor (Apache-2.0)."),
         "en": (d.TITLE[1], "Photos (Wikimedia Commons, in film order):", "Facts: " + FACT_SRC + ".",
                "Music: “Sunflower Slow Drag” (Joplin, Hayden), United States Marine Band, public domain. Voice: synthetic speech. Colourisation: DDColor (Apache-2.0).")}[lang]
    hb = b.text_box(S[0], size=40, maxw=1740, path=b.FONT_B, bg=None, pad=(0, 0))
    sb = b.text_box(S[1], size=26, maxw=1740, path=b.FONT_B, bg=None, pad=(0, 0), fill=(255, 196, 61))
    rb = [b.text_box(r, size=23, maxw=850, path=b.FONT_M, bg=None, pad=(0, 0)) for r in credit_rows(lang)]
    half = (len(rb) + 1) // 2
    fb = [b.text_box(S[2], size=24, maxw=1740, path=b.FONT_M, bg=None, pad=(0, 0)), b.text_box(S[3], size=24, maxw=1740, path=b.FONT_M, bg=None, pad=(0, 0))]
    items = []; y = 80
    items.append((hb, 90, y)); y += hb.shape[0] + 30
    items.append((sb, 90, y)); y += sb.shape[0] + 20
    y0 = y; yend = y
    for col, grp in enumerate((rb[:half], rb[half:])):
        yy = y0
        for bx in grp:
            items.append((bx, 90 + col * 930, yy)); yy += bx.shape[0] + 16
        yend = max(yend, yy)
    y = yend + 30
    for bx in fb:
        items.append((bx, 90, y)); y += bx.shape[0] + 14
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


RENDER = {"photos": render_photos8, "credits": render_credits8}


def run_one(args):
    spec, lang = args
    return spec["id"], RENDER[spec["kind"]](args)


def cmd_plan(lang):
    t = 0.0
    for sp in plan(lang):
        if sp["kind"] == "credits":
            dur = CREDITS_S
        else:
            sents = narr(lang, sp["key"], len(sp["pairs"]))
            dd, st, fr = v2.timeline2(sents, sp["tail"])
            dur = fr / FPS
            bd = [0.0]
            for k in range(1, len(sp["shots"])):
                a = sp["shots"][k - 1][1][-1]; c = sp["shots"][k][1][0]
                bd.append((st[a] + dd[a] + st[c]) / 2)
            bd.append(dur)
            print("   shots:", [(s[0], round(bd[i + 1] - bd[i], 1)) for i, s in enumerate(sp["shots"])])
        print(f"{t:7.1f}s  {sp['id']:10s} {dur:5.1f}s")
        t += dur
    print(f"RAZEM {t:.1f} s ({t / 60:.2f} min)")


def cmd_render(lang):
    (WD / lang).mkdir(parents=True, exist_ok=True)
    with Pool(int(os.environ.get("NPROC", "2"))) as pool:
        for sid, r in pool.imap(run_one, [(s, lang) for s in plan(lang)]):
            print("ok", sid, r[1], flush=True)


def cmd_concat(lang):
    specs = plan(lang)
    lst = WD / lang / "concat.txt"
    lst.write_text("".join(f"file '{spec_out(s, lang)}'\n" for s in specs))
    out = WD / lang / "video_silent.mp4"
    tmp = str(out) + ".tmp.mp4"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-f", "mp4", tmp])
    os.replace(tmp, out)
    print("concat ok", out)


def cmd_mix(lang, music_below=15.0):
    import pyloudnorm as pyln
    specs = plan(lang)
    durs, starts_s = [], []
    t = 0.0
    for sp in specs:
        fr = b.nframes(spec_out(sp, lang))
        durs.append(fr / FPS); starts_s.append(t); t += fr / FPS
    total = t
    N = int(round(total * SR))
    voice = np.zeros((N, 2), np.float32); music = np.zeros((N, 2), np.float32)
    mask = np.zeros(N, bool)
    meter = pyln.Meter(SR)
    segs = []
    for sp, dur, t0 in zip(specs, durs, starts_s):
        if sp["kind"] == "credits":
            continue
        s = int(round(t0 * SR))
        sents = narr(lang, sp["key"], len(sp["pairs"]))
        dd, st, _ = v2.timeline2(sents, sp.get("tail", 0.2))
        for sn, ts in zip(sents, st):
            a = s + int(ts * SR)
            voice[a:a + len(sn), 0] += sn; voice[a:a + len(sn), 1] += sn
            mask[a:a + len(sn)] = True
            segs.append((t0 + ts, t0 + ts + len(sn) / SR))
    mus = b.read_f32(os.environ["MUSIC"])
    mus *= 10 ** ((-16 - meter.integrated_loudness(mus)) / 20)
    reps = int(math.ceil(N / len(mus)))
    music[:] = np.concatenate([mus] * reps)[:N]
    f_in, f_out = int(0.5 * SR), int(2.0 * SR)
    music[:f_in] *= np.linspace(0, 1, f_in)[:, None]; music[-f_out:] *= np.linspace(1, 0, f_out)[:, None]
    voice *= 10 ** ((-16 - meter.integrated_loudness(voice[mask])) / 20)
    music *= 10 ** (((-16 - music_below) - meter.integrated_loudness(music[mask])) / 20)
    mix = voice + music
    sf = WD / lang
    np.save(sf / "stem_voice.npy", voice.astype(np.float16)); np.save(sf / "stem_music.npy", music.astype(np.float16)); np.save(sf / "stem_mask.npy", mask)
    segs.sort()
    gaps = sorted([(segs[i + 1][0] - segs[i][1], segs[i][1]) for i in range(len(segs) - 1)], reverse=True)
    words = sum(len(" ".join(d.spoken(p[li_of(lang)]) for p in sp["pairs"]).split()) for sp in specs if "pairs" in sp)
    speech_s = sum(e - s_ for s_, e in segs)
    stats = {"total_s": total, "speech_s": speech_s, "speech_share": speech_s / total, "words": words, "wpm": words / (total / 60),
             "words_per_speech_min": words / (speech_s / 60), "longest_gaps_s": [(round(g, 2), round(at, 1)) for g, at in gaps[:6]],
             "voice_on_speech_LUFS": float(meter.integrated_loudness(voice[mask])), "music_on_speech_LUFS": float(meter.integrated_loudness(music[mask])),
             "peak_mix": float(np.abs(mix).max())}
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
    sf = WD / lang
    raw = sf / "mix_raw.wav"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    j = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    flt = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
           f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true:print_format=summary,alimiter=limit=0.72:level=disabled")
    mast = sf / "mix_master.wav"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", flt, "-ar", str(SR), "-c:a", "pcm_s16le", str(mast)])
    out = sf / f"elvis_presley_kolor_{lang}.mp4"
    tmp = str(out) + ".tmp.mp4"
    b.sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sf / "video_silent.mp4"), "-i", str(mast), "-map", "0:v", "-map", "1:a",
          "-c:v", "copy", "-af", "volume=-0.7dB", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-f", "mp4", tmp])
    os.replace(tmp, out)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = m[m.rfind("Summary:"):]
    print("final", out); print(tail)
    (sf / "final_measure.txt").write_text(tail)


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
    L = ["# Źródła i licencje / Credits and licences (film #18, Elvis Presley w kolorze / in colour)", "", "## Zdjęcia / Photos (Wikimedia Commons)", ""]
    for pid in used:
        x = m[pid]
        lu = b.LIC_URL.get(x["license"], "") or x.get("license_url", "")
        L.append(f"- **{x['title'].replace('File:', '')}** — {b.artist(pid, 'en')} — {x['license']}" + (f" ({lu})" if lu else "") + f" — {x['page']} — {d.chip_text(pid, 'en')} — {d.stamp(pid, 'en')} / {d.stamp(pid, 'pl')}")
    L += ["", "Licencje to etykiety z poszczególnych stron plików na Commons (sprawdzone 15.12.2026); to nie jest porada prawna. Zdjęcia osoby mogą podlegać prawom osobistym niezależnie od licencji. / "
          "Licences are the per-file labels on Commons (checked 15 Dec 2026); this is not legal advice. Personality rights may apply regardless of the copyright licence.", "",
          "## Źródła faktów / Fact sources", ""]
    L += [f"- {s}" for s in d.SOURCES]
    L += ["", "## Zmiany / Changes", "- Kadrowanie 16:9 (zdjęcia o innych proporcjach: całe zdjęcie na rozmytym tle), ruch kamery, nakładki z datą i wiekiem; zdjęcia czarno-białe pokolorowane komputerowo (patrz niżej). / 16:9 crop (other aspect ratios: whole photo on a blurred background), camera move, date and age overlays; black-and-white photos colourised by computer (see below).", "",
          "## Kolorowanie / Colourisation",
          "- Model: DDColor (Apache-2.0), kod https://github.com/piddnad/DDColor, wagi ddcolor_artistic.pth z https://huggingface.co/piddnad/DDColor-models (Apache-2.0). Model zgaduje tylko kanały barwy (ab); jasność i ostrość zostają z oryginału. Kolory są domysłem programu, nie zapisem rzeczywistości. / Model: DDColor (Apache-2.0), weights ddcolor_artistic.pth. The model guesses only the colour channels; luminance and sharpness come from the original. The colours are the program's guess, not a record of reality.",
          "- Poprawki: wygaszenie barwy na bardzo jasnych obszarach (białe tło); wzmocnienie barwy zmniejszone do 55% (s04, żołnierz przy czołgu), 60% (s10, Nixon) i 85% (s01, Miami). Zdjęcia już kolorowe (s09, s12) bez zmian; s00 pozostaje czarno-białe (model nie dodał barwy). / Adjustments: colour faded on very bright areas (white backgrounds); colour strength reduced to 55% (soldier by tank), 60% (Nixon) and 85% (Miami). Photos already in colour (s09, s12) unchanged; s00 stays black and white (the model added no colour).",
          "- Zdjęcia CC BY (Los Angeles Times, 1960 i 1973) są pokolorowane, co jest zaznaczone w filmie i tutaj. / The CC BY photos (Los Angeles Times, 1960 and 1973) were colourised, as stated in the film and here.", "",
          "## Dźwięk / Sound", f"- Muzyka / Music: {d.MUSIC['title']} — {d.MUSIC['page']} — {d.MUSIC['licence']}",
          "- Lektor PL: Piper pl_PL-gosia-medium. Lektor EN: Kokoro-82M, af_heart. Mowa syntetyczna / synthetic speech.", "- Czcionki / Fonts: Inter (OFL).", ""]
    (WD / "CREDITS_v16.md").write_text("\n".join(L), encoding="utf-8")
    print("wrote CREDITS_v16.md")
    T = {"en": dict(h1=d.H1[1], end="Your verdict", src="Sources:", ph="Photos (Wikimedia Commons):", head=[d.HEAD[1]]),
         "pl": dict(h1=d.H1[0], end="Twoja odpowiedź", src="Źródła:", ph="Zdjęcia (Wikimedia Commons):", head=[d.HEAD[0]])}
    for lang in ("pl", "en"):
        try:
            st, total = scene_starts(lang)
        except Exception as e:
            print("no timings for", lang, e); continue
        t_ = T[lang]
        chap = [(0, t_["h1"])] + [(st[ch["id"]], f"{ch['n']}. {ch['name'][li_of(lang)]}") for ch in d.CH] + [(st["outro"], t_["end"])]
        lines = ["", "Chapters:" if lang == "en" else "Rozdziały:"] + [f"{fmt_t(t)} {n}" for t, n in chap]
        cred = ["", t_["src"]] + [f"- {s}" for s in d.SOURCES] + ["", t_["ph"]] + [f"- {m[p]['title'].replace('File:', '')} — {b.artist(p, 'en')} — {m[p]['license']} — {d.stamp(p, lang)} — {m[p]['page']}" for p in used]
        cred += ["", ("Music: " if lang == "en" else "Muzyka: ") + d.MUSIC["title"] + " — " + d.MUSIC["page"], "Voice: synthetic (Piper / Kokoro)." if lang == "en" else "Lektor: mowa syntetyczna (Piper / Kokoro).",
                 "", ("Colourisation: DDColor (Apache-2.0, github.com/piddnad/DDColor); colours are the program's guess. The CC BY photos by Los Angeles Times were colourised. Licence note: some photos (advertising, press and agency material) are public domain according to Wikimedia Commons' own assessment; this is not legal advice; personality rights may apply regardless of the copyright licence."
                  if lang == "en" else "Kolorowanie: DDColor (Apache-2.0, github.com/piddnad/DDColor); kolory są domysłem programu. Zdjęcia CC BY z Los Angeles Times zostały pokolorowane. Uwaga o licencjach: część zdjęć (reklama, materiały prasowe i agencyjne) ma na Commons status domeny publicznej wynikający z tamtejszej oceny; to nie jest porada prawna; zdjęcia osoby mogą podlegać prawom osobistym niezależnie od licencji.")]
        (WD / f"description_{lang}.txt").write_text("\n".join(t_["head"] + lines + cred), encoding="utf-8")
        print("wrote description", lang, f"{total:.1f}s")


if __name__ == "__main__":
    c = sys.argv[1]
    WD.mkdir(parents=True, exist_ok=True)
    if c == "plan": cmd_plan(sys.argv[2])
    elif c == "render": cmd_render(sys.argv[2])
    elif c == "concat": cmd_concat(sys.argv[2])
    elif c == "mix": cmd_mix(sys.argv[2])
    elif c == "master": cmd_master(sys.argv[2])
    elif c == "docs": cmd_docs()
    else: raise SystemExit(c)
