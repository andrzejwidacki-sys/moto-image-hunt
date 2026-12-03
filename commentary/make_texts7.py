"""Waliduje data7.py i dopisuje teksty mówione v7 (Barcelona, PL/EN) do tts/texts.json.
Klucze: v7h1, v7h2, v7h3, v7{n}a / v7{n}b, v7o."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import data7 as d

LI = {"pl": 0, "en": 1}


def split_sentences(t):
    return [x for x in re.split(r"(?<=[.!?।])\s+", t.strip()) if x]


def blocks():
    yield "h1", d.HOOK1
    yield "h2", d.HOOK2
    yield "h3", d.HOOK3
    for ch in d.CH:
        yield f"{ch['n']}a", ch["a"]
        yield f"{ch['n']}b", ch["b"]
    yield "o", d.OUTRO


def main():
    tp = Path(__file__).parent.parent / "tts" / "texts.json"
    T = json.loads(tp.read_text(encoding="utf-8"))
    keys = []
    for key, pairs in blocks():
        for l, li in LI.items():
            assert all(len(p) == 2 for p in pairs), (key, "krotka != 2")
            sp = " ".join(d.spoken(p[li]) for p in pairs)
            assert not re.search(r"\d", sp), (key, l, "cyfra w tekście mówionym", sp)
            n = len(split_sentences(sp))
            assert n == len(pairs), (key, l, n, len(pairs), sp)
            T["v7" + key] = T.get("v7" + key, {})
            T["v7" + key][l] = sp
        keys.append("v7" + key)
    for ch in d.CH:
        assert set(ch["name"]) == set(LI), ch["id"]
        cov = sorted(i for _, idx, _ in ch["shots"] for i in idx)
        assert cov == list(range(len(ch["b"]))), (ch["id"], "shots", cov)
        for _, idx, _ in ch["shots"]:
            assert idx == list(range(idx[0], idx[-1] + 1)), (ch["id"], idx)
        for k, v in list(ch["pops"].items()) + list(ch["apop"].items()):
            assert len(v) == 2, (ch["id"], k)
        for k in ch["pops"]:
            assert k < len(ch["b"]), (ch["id"], k)
        for k in ch["apop"]:
            assert k < len(ch["a"]), (ch["id"], k)
        vi = ch["vi"]
        assert vi == len(ch["b"]) - 2, (ch["id"], "werdykt ma być przedostatni")
        for l, li in LI.items():
            s = ch["b"][vi][li]
            assert s.startswith(d.VERDICT_START[l]), (ch["id"], l, s)
            assert d.WORD[l][ch["verdict"]] in s, (ch["id"], l, "werdykt != kod", ch["verdict"])
            # żadne inne zdanie nie ma słowa werdyktu na początku
        assert ch["id"] in d.FACTS and ch["sources"], ch["id"]
    t = d.tally()
    assert t == {"F": 1, "T": 4}, t
    for code, idx in d.HOOK3_STAMPS:
        for l, li in LI.items():
            assert d.WORD[l][code] in d.HOOK3[idx][li].lower() or d.WORD[l][code] in d.HOOK3[idx][li], (code, idx, l)
    for code, idx in d.OUTRO_TALLY:
        for l, li in LI.items():
            assert d.OUTRO[idx][li].startswith(d.OUTRO_WORDS[l][code]), (code, idx, l)
            assert d.WORD[l][code] in d.OUTRO[idx][li], (code, idx, l)
    assert sorted(d.ORDER) == sorted(d.WINDOWS)
    for k, (a, b) in d.WINDOWS.items():
        assert 4.5 <= b - a <= 7.0, (k, b - a)
    for pid in set(d.PROMISE_BG):
        pass
    assert len(d.PROMISE_BG) == len(d.HOOK3)
    for l, li in LI.items():
        w = sum(len(" ".join(d.spoken(p[li]) for p in pairs).split()) for _, pairs in blocks())
        print("słowa mowy", l, w)
    tp.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK", len(keys), "kluczy")


if __name__ == "__main__":
    main()
