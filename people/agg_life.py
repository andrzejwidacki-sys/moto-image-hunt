"""Zbiera wyniki life4-*.json w TABELA_v3.md i scalony plik JSON. Użycie: agg_life.py <katalog_z_life4-*.json> <katalog_serie-starzenie>"""
import json, glob, os, re, sys
raw, out = sys.argv[1], sys.argv[2]
lst = json.load(open(f"{out}/lista_osob_v3.json"))
hint = {}
for o in lst["old"]: hint[o[0].lower()] = o[2]
for n in lst["new"]: hint[n[0].lower()] = n[1]
BK = ["0-12", "13-19", "20-39", "40-59", "60+"]
people = []
for f in sorted(glob.glob(f"{raw}/life4-*.json")): people += json.load(open(f))
_d = {}
for p_ in people: _d[p_["query"].lower()] = p_ if ("buckets" in p_ or p_["query"].lower() not in _d) else _d[p_["query"].lower()]
people = list(_d.values())
v2 = {}
for l in open(f"{out}/TABELA_v2.md", encoding="utf-8"):
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) == 10 and c[2].isdigit(): v2[c[0]] = dict(cov=c[7], status=c[9])
def run(ns):  # najdłuższy ciąg kolejnych przedziałów z >=3 zdjęciami
    best = cur = 0
    for n in ns:
        cur = cur + 1 if n >= 3 else 0; best = max(best, cur)
    return best
rows = []; bad = []; missing = []; errs = []
for p in people:
    q = p["query"]
    h = hint.get(q.lower())
    if p.get("errors"): errs.append((q, p["errors"]))
    if "buckets" not in p: missing.append((q, p.get("note", "brak danych"), p.get("label"))); continue
    if h and p.get("birth") and abs(h - p["birth"]) > 1: bad.append((q, p["label"], p["desc"], p["birth"], h)); continue
    hi = [p["buckets"][k]["n"] for k in BK]; lo = [p["buckets"][k]["n_low"] for k in BK]; cat = [p["buckets"][k]["n_cat"] for k in BK]
    rows.append(dict(name=q, label=p["label"], birth=p["birth"], death=p["death"], hi=hi, lo=lo, cat=cat, cov_hi=sum(1 for n in hi if n >= 3), cov_lo=sum(1 for n in lo if n >= 3),
                     run_hi=run(hi), run_lo=run(lo), files=p["files_total"], useful=p["usable_with_evidence"], qid=p["qid"], extra=p.get("search_extra_files", 0)))
rows.sort(key=lambda r: (-r["run_lo"], -r["cov_lo"], -sum(r["lo"])))
json.dump(dict(people=people, bad=bad, missing=missing), open(f"{out}/kandydaci_v4_2026-12-20.json", "w"), ensure_ascii=False)
L = []
L.append("# Seria „jak się starzeją” — tabela v3 (nowe przeszukanie 20.12.2026, rozszerzone)\n")
L.append(f"Przeszukano Wikimedia Commons dla {len(people)} osób ({len(rows)} poprawnie rozpoznanych i z danymi). Dane surowe: `kandydaci_v4_2026-12-20.json` (każda osoba ma listę wszystkich użytecznych plików: tytuł, rok, wiek, licencja, rozmiar, dowód). Lista wejściowa: `lista_osob_v3.json`. Skaner: `people/life.py`, agregacja: `people/agg_life.py`.\n")
L.append("**Co zmieniło się względem tabeli v2 (10.12.2026):** (1) kategorie przeszukiwane do głębokości 3 i do 80 podkategorii (było 2 i 40); (2) dodatkowe wyszukiwanie plików po strukturalnym znaczniku „przedstawia” (P180 = osoba) oraz po nazwie, także poza kategoriami osoby; (3) drugi próg szerokości: obok ≥1200 px liczone też ≥800 px (zdjęcia 800–1199 px są użyteczne w filmie, ale na pełnym ekranie 1080p są miękkie; w filmie o Taylor użyłem jednego 1172×1480); (4) lista wydłużona z 66 do 389 osób; (5) kolumna „ciąg” = najdłuższy ciąg kolejnych przedziałów wieku z ≥3 zdjęciami (film bez dziury w życiorysie).\n")
L.append("**Liczone są tylko pliki CC0 / domena publiczna / CC BY**, z dowodem, że to ta osoba (znacznik „przedstawia” lub nazwa w tytule/opisie), z datą dającą się ustalić (z metadanych, opisu lub tytułu). Odrzucone: CC BY-SA, NC, ND, „do sprawdzenia”, pliki z ograniczeniami. Data bywa datą przesłania pliku, więc przed wyborem trzeba obejrzeć zdjęcia (w filmach część kandydatów odpada: okładki, kolaże, błędne daty, zdjęcia z dziećmi). Plakaty i okładki są w liczbie, ale w danych surowych oznaczone.\n")
L.append("Kolumny: przedziały wieku = liczba zdjęć ≥1200 px, w nawiasie ≥800 px. Pokryte = przedziały z ≥3 zdjęciami (≥1200 px / ≥800 px). Ciąg = najdłuższy ciąg kolejnych przedziałów pokrytych (≥1200 / ≥800). „Dod.” = pliki znalezione dodatkowo wyszukiwaniem poza kategoriami.\n")
from collections import Counter
if os.path.exists(f"{out}/wnioski_v3.md"): L.append(open(f"{out}/wnioski_v3.md", encoding="utf-8").read())
c_hi = Counter(r["cov_hi"] for r in rows); c_lo = Counter(r["cov_lo"] for r in rows); r_hi = Counter(r["run_hi"] for r in rows); r_lo = Counter(r["run_lo"] for r in rows)
L.append("## Podsumowanie liczbowe\n")
L.append("| Pokryte przedziały (≥3 zdjęcia) | 5 z 5 | 4 | 3 | 2 | 1 | 0 |\n|---|---|---|---|---|---|---|")
L.append("| osób, zdjęcia ≥1200 px | " + " | ".join(str(c_hi.get(k, 0)) for k in (5, 4, 3, 2, 1, 0)) + " |")
L.append("| osób, zdjęcia ≥800 px | " + " | ".join(str(c_lo.get(k, 0)) for k in (5, 4, 3, 2, 1, 0)) + " |")
L.append("\nDla porównania tabela v2 (66 osób, ≥1200 px, mniejszy zasięg wyszukiwania): 5 z 5 miały 4 osoby (Churchill, Einstein, Taylor, Temple).\n")
L.append("Ciąg 5 (pełne życie bez dziury): ≥1200 px — %d osób, ≥800 px — %d osób.\n" % (r_hi.get(5, 0), r_lo.get(5, 0)))
L.append("| # | Osoba | Lata | 0–12 | 13–19 | 20–39 | 40–59 | 60+ | Pokryte | Ciąg | Pliki kat. / użyt. łącznie | Dod. | v2 pokryte | Status (v2) |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    cells = " | ".join(f"{h} ({l})" for h, l in zip(r["hi"], r["lo"]))
    st = v2.get(r["name"], {}).get("status", "nowa")
    L.append(f"| {i} | {r['name']} | {r['birth']}–{r['death'] or ''} | {cells} | {r['cov_hi']} / {r['cov_lo']} z 5 | {r['run_hi']} / {r['run_lo']} | {r['files']} / {r['useful']} | {r['extra']} | {v2.get(r['name'], {}).get('cov', '–')} | {st} |")
if bad:
    L.append("\n## Osoby odrzucone jako prawdopodobnie źle rozpoznane (rok urodzenia nie zgadza się z oczekiwanym)\n")
    for b in bad: L.append(f"- {b[0]} → znaleziono „{b[1]}” ({b[2]}, ur. {b[3]}), oczekiwano ur. {b[4]}")
if missing:
    L.append("\n## Bez danych (brak kategorii Commons, daty urodzenia lub nie znaleziono)\n")
    for m in missing: L.append(f"- {m[0]}: {m[1]}")
if errs:
    L.append("\n## Osoby, przy których wystąpiły błędy zapytań (wynik może być zaniżony)\n")
    for e in errs: L.append(f"- {e[0]}: {e[1]} nieudanych zapytań")
open(f"{out}/TABELA_v3.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print(len(people), len(rows), len(bad), len(missing))
