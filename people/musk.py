"""Dokładne przeszukanie Commons pod kątem zdjęć Elona Muska (wszystkie licencje zapisane, filtr później)."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
OUT = os.environ.get("OUT", "musk-out"); os.makedirs(OUT, exist_ok=True)
UA = "musk-scan/1.0 (https://github.com/andrzejwidacki-sys/moto-image-hunt; licence-checked commentary video project)"
QID = "Q317521"
def get(url):
    err = None
    for i in range(7):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            err = e; ra = e.headers.get("Retry-After") if e.headers else None
            time.sleep(min(90, float(ra)) if ra and ra.replace(".", "").isdigit() else (15 * (i + 1) if e.code in (429, 503) else 3 + 4 * i))
        except Exception as e: err = e; time.sleep(3 + 4 * i)
    raise err
def capi(**p): p.update(format="json", formatversion="2"); return get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))
def strip(h): return re.sub(r"<[^>]+>", "", h or "").strip()
def klass(lic, url):
    l = (lic or "").lower()
    if "cc0" in l or "public domain dedication" in l or "publicdomain/zero" in (url or ""): return "CC0"
    if "public domain" in l or l in ("pd", "pd-self") or l.startswith("pd-") or l.startswith("pdm"): return "PD"
    if re.search(r"\bnc\b|non-?commercial|-nd\b| nd\b", l): return "NO"
    if "cc by-sa" in l or "cc-by-sa" in l: return "BY-SA"
    if "cc by" in l or "cc-by" in l: return "BY"
    return "CHECK"
IIP = dict(prop="imageinfo", iiprop="url|size|mime|extmetadata", iiextmetadatafilter="LicenseShortName|LicenseUrl|Artist|ImageDescription|DateTimeOriginal|DateTime|Restrictions|Categories")
ALL = {}
def add(r, src):
    n = 0
    for pg in r.get("query", {}).get("pages", []) or []:
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        if ii.get("mime", "") not in ("image/jpeg", "image/png", "image/tiff", "image/webp"): continue
        lic = md.get("LicenseShortName", {}).get("value", ""); lu = md.get("LicenseUrl", {}).get("value", "")
        t = pg["title"]
        rec = dict(pid=pg.get("pageid"), title=t, w=ii.get("width", 0), h=ii.get("height", 0), lic=lic, k=klass(lic, lu), artist=strip(md.get("Artist", {}).get("value", ""))[:90],
            date=strip(md.get("DateTimeOriginal", {}).get("value", "") or md.get("DateTime", {}).get("value", ""))[:40], desc=strip(md.get("ImageDescription", {}).get("value", ""))[:300],
            restr=strip(md.get("Restrictions", {}).get("value", "")), page=ii.get("descriptionurl", ""), cats=strip(md.get("Categories", {}).get("value", ""))[:300])
        if t not in ALL: ALL[t] = rec; ALL[t]["src"] = [src]; n += 1
        elif src not in ALL[t]["src"]: ALL[t]["src"].append(src)
    return n
def search(q, src, cap=3000):
    off = 0; titles = []
    while off < cap:
        hits = []
        for attempt in range(5):
            time.sleep(2)
            try: r = capi(action="query", list="search", srsearch=q, srnamespace=6, srlimit=50, sroffset=off)
            except Exception as ex: print("FAIL search", q, ex); r = {}
            hits = r.get("query", {}).get("search", []) or []
            if hits or off > 0 or "error" in r or attempt >= 2 and r.get("query", {}).get("searchinfo", {}).get("totalhits", 1) == 0: break
            time.sleep(8)
        titles += [h["title"] for h in hits]
        if "continue" in r and hits: off = r["continue"]["sroffset"]
        else: break
    n = 0
    for i in range(0, len(titles), 50):
        try: n += add(capi(action="query", titles="|".join(titles[i:i + 50]), **IIP), src)
        except Exception as ex: print("FAIL info", ex)
    print(f"search {q!r}: {len(titles)} trafień, nowych {n}, razem {len(ALL)}", flush=True)
def tree(root, maxdepth, maxcats):
    todo = [(root, 0)]; vis = set(); log = []
    while todo and len(vis) < maxcats:
        c, d = todo.pop(0)
        if c in vis: continue
        vis.add(c); cont = {}; nf = 0
        while True:
            try: r = capi(action="query", generator="categorymembers", gcmtitle="Category:" + c, gcmtype="file", gcmlimit=50, **IIP, **cont)
            except Exception as ex: print("FAIL cat", c, ex); break
            nf += add(r, "cat:" + c)
            if "continue" in r: cont = r["continue"]
            else: break
        log.append((d, c, nf))
        if d < maxdepth:
            try:
                r = capi(action="query", list="categorymembers", cmtitle="Category:" + c, cmtype="subcat", cmlimit=200)
                for m in r.get("query", {}).get("categorymembers", []): todo.append((m["title"][9:], d + 1))
            except Exception as ex: print("FAIL subcat", c, ex)
    print("tree", root, len(vis), "kategorii,", len(ALL), "plików razem", flush=True)
    return log
mode = os.environ.get("MODE", "all")
if mode != "search":
    clog = tree("Elon Musk", int(os.environ.get("DEPTH", "5")), int(os.environ.get("MAXCATS", "700")))
    json.dump(dict(cats=clog), open(f"{OUT}/cats.json", "w"), ensure_ascii=False, indent=1)
search("haswbstatement:P180=" + QID, "depicts")
search("Musk", "text:Musk", 5000)
search("Elon", "text:Elon", 3000)
for q in ['"Elon Musk"', '"Elon Reeve Musk"', 'Musk SpaceX', 'Musk Tesla', 'Musk PayPal', 'Musk Zip2', 'Musk Neuralink', 'Musk "X Corp" OR Twitter', 'Musk Boring Company', 'Musk "Falcon 9" OR Starship', '"Errol Musk"', '"Maye Musk"', '"Kimbal Musk"', '"Tosca Musk"', 'Musk "Queen\'s University"', 'Musk Pretoria', 'Musk "University of Pennsylvania"', 'Musk "Stanford" 1995', 'Musk "DOGE"', 'Musk Trump']:
    search(q, "text:" + q, 1500)
for y in range(1984, 2027):
    search(f'"Elon Musk" {y}', f"year:{y}", 300)
for q in ['Musk "Tesla Roadster"', 'Musk "Model S" launch', 'Musk "Crew Dragon"', 'Musk "Hyperloop"', 'Musk "World Government Summit"', 'Musk "Web Summit"', 'Musk "SXSW"', 'Musk "TED"', 'Musk "Gigafactory"', 'Musk "Grimes"', 'Musk "Justine"', 'Musk "Talulah Riley"', 'Musk "OpenAI"', 'Musk "Starlink"', 'Musk "Bundeswehr" OR "Berlin" Tesla']:
    search(q, "text:" + q, 800)
for f in ALL.values():
    tx = (f["title"] + " " + f["desc"] + " " + f["cats"]).lower()
    f["name_ev"] = bool(re.search(r"elon|musk", tx))
json.dump(list(ALL.values()), open(f"{OUT}/musk_all.json", "w"), ensure_ascii=False, indent=1)
print("RAZEM", len(ALL))
