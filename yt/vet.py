"""Dla listy id: licencja ze strony (wiersz License), opis, data, kanał, czas, wyświetlenia, rozdziały, komentarze-ryzyka.
Args: <id,id,...> <outdir>. Najpierw yt-dlp (opis, data), potem regex ze strony jako uzupełnienie."""
import json, re, sys, os, urllib.request
import yt_dlp
ids = [i for i in sys.argv[1].replace("|", ",").split(",") if i.strip()]; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36", "Accept-Language": "en-US,en;q=0.9", "Cookie": "CONSENT=YES+1; SOCS=CAI"}
RISK = r"(?i)re-?upload|not my (own )?(video|content)|no copyright (infringement )?intended|all (video|image|rights)[^.\n]{0,40}(belong|reserved)|rights reserved|©|fair use|credit|courtesy|source|music|song|getty|shutterstock|footage|clips? (from|belong)|belongs? to|owner"
res = []
for vid in ids:
    o = {"id": vid, "url": f"https://www.youtube.com/watch?v={vid}"}
    try:
        p = urllib.request.urlopen(urllib.request.Request(o["url"] + "&hl=en", headers=UA), timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'"text":"License"\}\]\},"contents":\[\{"runs":\[\{"text":"([^"]+)"', p); o["license_row"] = m.group(1) if m else None
        m = re.search(r'"ownerChannelName":"([^"]+)"', p); o["owner"] = m.group(1) if m else None
    except Exception as e: o["page_error"] = str(e)[:150]
    try:
        with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True}) as y: i = y.extract_info(o["url"], download=False)
        for k in ("title", "channel", "uploader", "license", "upload_date", "duration", "view_count", "like_count", "comment_count", "categories", "tags", "channel_follower_count", "availability", "live_status"):
            o[k] = i.get(k)
        o["description"] = i.get("description"); o["chapters"] = [(c.get("start_time"), c.get("title")) for c in (i.get("chapters") or [])]
        o["subtitles"] = sorted((i.get("subtitles") or {}).keys())[:10]; o["auto_captions"] = bool(i.get("automatic_captions"))
        o["risk_lines"] = [l.strip()[:220] for l in re.split(r"[\r\n]+", i.get("description") or "") if re.search(RISK, l)][:10]
    except Exception as e:
        o["ytdlp_error"] = str(e)[:100]
        HOSTS = ["inv.nadeko.net", "invidious.nerdvpn.de", "yt.chocolatemoo53.com", "invidious.tiekoetter.com", "yewtu.be", "invidious.privacyredirect.com", "iv.melmac.space", "invidious.f5.si", "invidious.materialio.us", "inv.thepixora.com", "invidious.lunar.icu", "invidious.jing.rocks", "invidious.perennialte.ch", "yt.artemislena.eu", "invidious.protokolla.fi"]
        for h in HOSTS:
            try:
                j = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://{h}/api/v1/videos/{vid}?local=true", headers=UA), timeout=40).read().decode())
            except Exception as e2: o.setdefault("inv_fail", []).append(h + ":" + str(e2)[:40]); continue
            if "error" in j: o.setdefault("inv_fail", []).append(h + ":" + str(j["error"])[:40]); continue
            o["inv_host"] = h
            for k, kk in (("title", "title"), ("channel", "author"), ("duration", "lengthSeconds"), ("view_count", "viewCount"), ("like_count", "likeCount"), ("published", "published"), ("inv_license", "license"), ("genre", "genre"), ("description", "description")):
                o[k] = j.get(kk)
            o["risk_lines"] = [l.strip()[:220] for l in re.split(r"[\r\n]+", j.get("description") or "") if re.search(RISK, l)][:10]
            break
    os.makedirs(f"{OUT}/thumbs", exist_ok=True); o["thumbs"] = []
    for q in ("maxresdefault", "hq1", "hq2", "hq3", "hqdefault"):
        try:
            b = urllib.request.urlopen(urllib.request.Request(f"https://i.ytimg.com/vi/{vid}/{q}.jpg", headers=UA), timeout=25).read()
            if len(b) > 2000: open(f"{OUT}/thumbs/{vid}_{q}.jpg", "wb").write(b); o["thumbs"].append(q)
        except Exception: pass
    res.append(o); print(vid, o.get("license_row"), o.get("upload_date"), len(o.get("description") or ""), o.get("ytdlp_error", ""), flush=True)
json.dump(res, open(f"{OUT}/vet.json", "w"), ensure_ascii=False, indent=1)
