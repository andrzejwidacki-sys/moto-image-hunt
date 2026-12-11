"""Popularność tematów: YouTube (yt-dlp, wyszukiwanie bez pobierania, PL i EN) + odsłony haseł Wikipedii (12 pełnych miesięcy).
Użycie: python popular.py <tematy.tsv> <katalog wyjścia>"""
import json, sys, os, time, urllib.parse, urllib.request
import yt_dlp
IN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
def search(q):
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "extract_flat": "in_playlist"}) as y:
        r = y.extract_info(f"ytsearch20:{q}", download=False) or {}
    return [{"id": e.get("id"), "title": e.get("title"), "channel": e.get("channel") or e.get("uploader"), "views": e.get("view_count"), "dur": e.get("duration")} for e in r.get("entries", []) if e]
def wiki(lang, art):
    if art == "-": return None
    u = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/{urllib.parse.quote(art, safe='')}/monthly/2025120100/2026113000"
    for t in range(4):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "topic-popularity/1.0 (github.com/andrzejwidacki-sys/moto-image-hunt)"})
            items = json.load(urllib.request.urlopen(req, timeout=30))["items"]
            return {"views": sum(i["views"] for i in items), "months": len(items)}
        except Exception as e:
            err = str(e)[:80]; time.sleep(2 * (t + 1))
    return {"error": err}
res = []
for line in open(IN, encoding="utf-8"):
    n, name, qpl, qen, rx, wpl, wen = line.rstrip("\n").split("\t")
    o = {"n": int(n), "name": name, "rx": rx, "qpl": qpl, "qen": qen, "wiki_pl_art": wpl, "wiki_en_art": wen}
    for k, q in (("pl", qpl), ("en", qen)):
        try: o[k] = search(q)
        except Exception as e: o[k] = []; o[k + "_error"] = str(e)[:150]
    o["wiki_pl"] = wiki("pl", wpl); o["wiki_en"] = wiki("en", wen)
    print(n, name, len(o["pl"]), len(o["en"]), o["wiki_pl"], o["wiki_en"], flush=True)
    res.append(o)
json.dump(res, open(f"{OUT}/popular.json", "w"), ensure_ascii=False, indent=1)
