"""Pokrycie zdjęciami z Wikimedia Commons (CC0 / PD / CC BY) na etapach życia osoby.
Env: PEOPLE = JSON lista nazw (lub "Nazwa|QID"), OUT, MINW (domyślnie 1200), CAP (max plików na osobę)."""
import json, os, re, time, urllib.error, urllib.parse, urllib.request
OUT = os.environ.get("OUT", "life-out"); os.makedirs(OUT, exist_ok=True)
UA = "life-coverage/1.0 (https://github.com/andrzejwidacki-sys/moto-image-hunt; licence-checked commentary video project)"
PEOPLE = json.loads(os.environ["PEOPLE"]); MINW = int(os.environ.get("MINW", "1200")); CAP = int(os.environ.get("CAP", "700"))
DEPTH = int(os.environ.get("DEPTH", "2")); VISCAP = int(os.environ.get("VISCAP", "40")); SEARCH = int(os.environ.get("SEARCH", "0")); MINW_LOW = int(os.environ.get("MINW_LOW", "0")) or MINW
ERRS = [0]; THROTTLE = float(os.environ.get("THROTTLE", "0"))
def get(url):
    err = None
    for i in range(7):
        try:
            if THROTTLE: time.sleep(THROTTLE)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            err = e; ra = e.headers.get("Retry-After") if e.headers else None
            time.sleep(min(90, float(ra)) if ra and ra.replace(".", "").isdigit() else (15 * (i + 1) if e.code in (429, 503) else 3 + 4 * i))
        except Exception as e: err = e; time.sleep(3 + 4 * i)
    ERRS[0] += 1
    raise err
def capi(**p): p.update(format="json", formatversion="2"); return get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))
def wapi(**p): p.update(format="json"); return get("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(p))
def strip(h): return re.sub(r"<[^>]+>", "", h or "").strip()
def klass(lic, url):
    l = (lic or "").lower()
    if "cc0" in l or "public domain dedication" in l or "publicdomain/zero" in (url or ""): return "CC0"
    if "public domain" in l or l in ("pd", "pd-self") or l.startswith("pd-") or l.startswith("pdm"): return "PD"
    if re.search(r"\bnc\b|non-?commercial|-nd\b| nd\b", l): return "NO"
    if "cc by-sa" in l or "cc-by-sa" in l: return "BY-SA"
    if "cc by" in l or "cc-by" in l: return "BY"
    return "CHECK"
def yr(s):
    m = re.search(r"\b(1[89]\d\d|20[0-2]\d)\b", s or ""); return int(m.group(1)) if m else None
def claim_year(c, pid):
    try: return int(c["claims"][pid][0]["mainsnak"]["datavalue"]["value"]["time"][1:5])
    except Exception: return None
def resolve(nm):
    q = None; hint = None
    if "@" in nm: nm, hint = nm.split("@", 1); hint = int(hint)
    if "|" in nm: nm, q = nm.split("|", 1)
    if not q and hint:
        r = wapi(action="wbsearchentities", search=nm, language="en", type="item", limit=12)
        ids = [e["id"] for e in r.get("search", [])]
        if ids:
            ents = wapi(action="wbgetentities", ids="|".join(ids), props="claims", languages="en")["entities"]
            for i in ids:
                if claim_year(ents[i], "P569") == hint and "P373" in ents[i].get("claims", {}): q = i; break
    if not q:
        r = wapi(action="wbsearchentities", search=nm, language="en", type="item", limit=7)
        for e in r.get("search", []):
            if re.search(r"(?i)actor|actress|singer|musician|film|boxer|model|politician|queen|princess|entertainer|comedian|bodybuilder|director|athlete|rapper|dancer|monarch|icon", e.get("description", "")): q = e["id"]; break
        q = q or (r["search"][0]["id"] if r.get("search") else None)
    if not q: return None
    e = wapi(action="wbgetentities", ids=q, props="claims|labels|descriptions", languages="en")["entities"][q]
    cat = None
    try: cat = e["claims"]["P373"][0]["mainsnak"]["datavalue"]["value"]
    except Exception: pass
    return dict(query=nm, qid=q, label=e["labels"].get("en", {}).get("value"), desc=e["descriptions"].get("en", {}).get("value"), birth=claim_year(e, "P569"), death=claim_year(e, "P570"), cat=cat)
SKIP = re.compile(r"(?i)grave|statue|stamp|poster|memorial|museum|popular culture|impersonat|wax|tribute|album|discograph|book|video|concert|film|movie|television|tv |cover|signature|autograph|logo|monument|mural|sculpture|bust|plaque|street|house|home|portrait of|paintings?|drawings?|caricature|fan|tomb|funeral|cemetery|family|graceland|disc|record|single|song")
def files_of(cat, cap):
    seen = {}; todo = [(cat, 0)]; visited = set()
    while todo and len(seen) < cap and len(visited) < VISCAP:
        c, d = todo.pop(0)
        if c in visited: continue
        visited.add(c); cont = {}
        while len(seen) < cap:
            try: r = capi(action="query", generator="categorymembers", gcmtitle="Category:" + c, gcmtype="file", gcmlimit=50, prop="imageinfo", iiprop="url|size|mime|extmetadata",
                          iiextmetadatafilter="LicenseShortName|LicenseUrl|Artist|ImageDescription|DateTimeOriginal|DateTime|Restrictions", **cont)
            except Exception as ex: print("  FAIL", c, ex); break
            for pg in r.get("query", {}).get("pages", []) or []:
                ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
                if ii.get("mime", "") not in ("image/jpeg", "image/png", "image/tiff", "image/webp"): continue
                lic = md.get("LicenseShortName", {}).get("value", ""); lu = md.get("LicenseUrl", {}).get("value", "")
                seen[pg["title"]] = dict(pid=pg.get("pageid"), title=pg["title"], w=ii.get("width", 0), h=ii.get("height", 0), lic=lic, k=klass(lic, lu), artist=strip(md.get("Artist", {}).get("value", ""))[:70],
                    date=strip(md.get("DateTimeOriginal", {}).get("value", "") or md.get("DateTime", {}).get("value", ""))[:30], desc=strip(md.get("ImageDescription", {}).get("value", ""))[:140],
                    restr=strip(md.get("Restrictions", {}).get("value", "")), page=ii.get("descriptionurl", ""), cat=c)
            if "continue" in r: cont = r["continue"]
            else: break
        if d < DEPTH:
            try:
                r = capi(action="query", list="categorymembers", cmtitle="Category:" + c, cmtype="subcat", cmlimit=60)
                for m in r.get("query", {}).get("categorymembers", []):
                    n = m["title"][9:]
                    if not SKIP.search(n): todo.append((n, d + 1))
            except Exception as ex: print("  FAIL subcat", c, ex)
    return list(seen.values()), sorted(visited)
def search_files(q, cap):
    seen = {}; cont = {}
    while len(seen) < cap:
        try: r = capi(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=50, prop="imageinfo", iiprop="url|size|mime|extmetadata",
                      iiextmetadatafilter="LicenseShortName|LicenseUrl|Artist|ImageDescription|DateTimeOriginal|DateTime|Restrictions", **cont)
        except Exception as ex: print("  FAIL search", q, ex); break
        for pg in r.get("query", {}).get("pages", []) or []:
            ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
            if ii.get("mime", "") not in ("image/jpeg", "image/png", "image/tiff", "image/webp"): continue
            lic = md.get("LicenseShortName", {}).get("value", ""); lu = md.get("LicenseUrl", {}).get("value", "")
            seen[pg["title"]] = dict(pid=pg.get("pageid"), title=pg["title"], w=ii.get("width", 0), h=ii.get("height", 0), lic=lic, k=klass(lic, lu), artist=strip(md.get("Artist", {}).get("value", ""))[:70],
                date=strip(md.get("DateTimeOriginal", {}).get("value", "") or md.get("DateTime", {}).get("value", ""))[:30], desc=strip(md.get("ImageDescription", {}).get("value", ""))[:140],
                restr=strip(md.get("Restrictions", {}).get("value", "")), page=ii.get("descriptionurl", ""), cat="(search)")
        if "continue" in r: cont = r["continue"]
        else: break
    return list(seen.values())
def depicts(pids, qid):
    res = set()
    for i in range(0, len(pids), 50):
        ch = pids[i:i + 50]
        try: r = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="wbgetentities", ids="|".join("M%d" % x for x in ch), props="claims", format="json")))
        except Exception as ex: print("  depicts FAIL", ex); continue
        for k, e in (r.get("entities") or {}).items():
            for c in (e.get("statements") or e.get("claims") or {}).get("P180", []):
                try:
                    if c["mainsnak"]["datavalue"]["value"]["id"] == qid: res.add(int(k[1:]))
                except Exception: pass
    return res
BK = [("0-12", 0, 12), ("13-19", 13, 19), ("20-39", 20, 39), ("40-59", 40, 59), ("60+", 60, 200)]
out = []
for nm in PEOPLE:
  try:
    ERRS[0] = 0
    try: p = resolve(nm)
    except Exception as ex: print("RESOLVE FAIL", nm, ex); continue
    if not p: print("NOT FOUND", nm); continue
    if not p.get("label"): p["label"] = nm.split("@")[0].split("|")[0]; p["note_label"] = "etykieta z listy (błąd Wikidata)"
    print(f"== {nm} -> {p['qid']} {p['label']} | {p['desc']} | {p['birth']}-{p['death']} | cat={p['cat']}", flush=True)
    if not p["cat"] or not p["birth"]: p["note"] = "brak kategorii lub daty urodzenia"; out.append(p); continue
    fs, vis = files_of(p["cat"], CAP); p["files_total"] = len(fs); p["cats_visited"] = len(vis)
    for f in fs: f["src"] = "cat"
    if SEARCH:
        have = {f["title"] for f in fs}; s1 = search_files("haswbstatement:P180=%s" % p["qid"], 600); s2 = search_files('"%s" filetype:bitmap' % p["label"], 300) if SEARCH == 1 else []
        p["search_depicts_n"] = len(s1); p["search_text_n"] = len(s2); ex = []
        for f in s1 + s2:
            if f["title"] not in have: have.add(f["title"]); ex.append(f)
        for f in ex: f["src"] = "search"
        p["search_extra_files"] = len(ex); fs = fs + ex
    end = p["death"] or 2026; ok = [f for f in fs if f["k"] in ("CC0", "PD", "BY") and not f["restr"] and f["w"] >= MINW_LOW]
    p["usable_licence_size"] = len(ok); p["unlicensed_or_other"] = sum(1 for f in fs if f["k"] not in ("CC0", "PD", "BY"))
    dep = depicts([f["pid"] for f in ok if f.get("pid")], p["qid"]); p["depicts_count"] = len(dep)
    toks = [t.lower() for t in re.split(r"[\s,]+", p["label"]) if len(t) > 2]; sur = (p["label"].split(",")[0].split()[-1] if "," not in p["label"] else p["label"].split(",")[0]).lower()
    for f in ok:
        tx = (f["title"] + " " + f["desc"]).lower()
        f["ev"] = "depicts" if f.get("pid") in dep else ("name" if (p["label"].lower() in tx or (sur in tx and f.get("src") != "search")) else "")
        f["poster"] = bool(re.search(r"(?i)poster|promo|publicity|lobby|cover|magazine|stamp", f["title"]))
    ok_all = len(ok); ok = [f for f in ok if f["ev"]]; p["usable_with_evidence"] = len(ok); p["usable_licence_size"] = ok_all
    b = {k: [] for k, _, _ in BK}; und = 0
    for f in ok:
        y = yr(f["date"]); f["ysrc"] = "date"
        if not y: y = yr(f["desc"]) or yr(f["title"]); f["ysrc"] = "text"
        if not y or y < p["birth"] or y > end: und += 1; continue
        a = y - p["birth"]; f["year"] = y; f["age"] = a
        for k, lo, hi in BK:
            if lo <= a <= hi: b[k].append(f)
    p["undated_or_out_of_life"] = und
    p["buckets"] = {k: dict(n=sum(1 for x in v if x["w"] >= MINW), n_low=len(v), n_cat=sum(1 for x in v if x["w"] >= MINW and x.get("src") == "cat"), n_date=sum(1 for x in v if x["ysrc"] == "date"), n_photo=sum(1 for x in v if not x["poster"]), sample=[dict(ev=x["ev"], ysrc=x["ysrc"], poster=x["poster"], k=x["k"], title=x["title"], year=x["year"], age=x["age"], lic=x["lic"], artist=x["artist"], w=x["w"], h=x["h"], page=x["page"]) for x in sorted(v, key=lambda x: (x["w"] < MINW, x["poster"], x["ysrc"] != "date", x["ev"] != "depicts", -x["w"]))[:int(os.environ.get("NS", "5"))]]) for k, v in b.items()}
    p["all"] = [[f["title"], f.get("year"), f.get("age"), f["k"], f["w"], f["h"], f["ev"], int(f["poster"]), f.get("src", "cat"), f["ysrc"]] for f in ok if f.get("year")]
    print("   ", p["files_total"], "plików;", len(ok), "użytecznych;", {k: v["n"] for k, v in p["buckets"].items()}, flush=True)
    p["errors"] = ERRS[0]
    out.append(p); json.dump(out, open(f"{OUT}/life.json", "w"), ensure_ascii=False, indent=1)
  except Exception as ex:
    print("PERSON FAIL", nm, repr(ex), flush=True); out.append(dict(query=nm.split("@")[0].split("|")[0], note="błąd: %r" % ex, errors=ERRS[0]))
json.dump(out, open(f"{OUT}/life.json", "w"), ensure_ascii=False, indent=1)
