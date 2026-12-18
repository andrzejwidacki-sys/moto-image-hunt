"""Waliduje data19.py i dopisuje teksty mówione v19 (Elizabeth Taylor, PL/EN) do tts/texts.json. Klucze v19h, v19c1..v19c5, v19o."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import data19 as d
LI = {"pl": 0, "en": 1}
def split_sentences(t): return [x for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x]
def main():
    tp = Path(__file__).parent.parent / "tts" / "texts.json"
    T = json.loads(tp.read_text(encoding="utf-8")); keys = []; words = {"pl": 0, "en": 0}
    for key, pairs, shots in d.blocks():
        cov = sorted(i for _, idx, _ in shots for i in idx)
        assert cov == list(range(len(pairs))), (key, "shots", cov)
        for _, idx, _ in shots: assert idx == list(range(idx[0], idx[-1] + 1)), (key, idx)
        for pid, _, _ in shots: assert d.base(pid) in d.AGE, pid
        T["v19" + key] = T.get("v19" + key, {})
        for l, li in LI.items():
            sp = " ".join(d.spoken(p[li]) for p in pairs)
            assert not re.search(r"\d", sp), (key, l, sp)
            assert len(split_sentences(sp)) == len(pairs), (key, l, len(split_sentences(sp)), len(pairs), sp)
            T["v19" + key][l] = sp; words[l] += len(sp.split())
        keys.append("v19" + key)
    tp.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK", keys, words)
if __name__ == "__main__": main()
