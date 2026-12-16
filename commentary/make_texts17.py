"""Waliduje data17.py i dopisuje teksty mówione v17 (Elvis — teorie spiskowe, PL/EN) do tts/texts.json. Klucze v17h, v17c1..v17c4, v17o."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import data17 as d
LI = {"pl": 0, "en": 1}
def split_sentences(t): return [x for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x]
def main():
    tp = Path(__file__).parent.parent / "tts" / "texts.json"
    T = json.loads(tp.read_text(encoding="utf-8")); keys = []; words = {"pl": 0, "en": 0}
    for key, pairs, shots in d.blocks():
        cov = sorted(i for _, idx, _ in shots for i in idx)
        assert cov == list(range(len(pairs))), (key, "shots", cov)
        for _, idx, _ in shots: assert idx == list(range(idx[0], idx[-1] + 1)), (key, idx)
        for pid, _, _ in shots: assert pid in d.CHIP or d.base(pid) in d.CHIP, pid; assert d.base(pid) in d.LABEL, pid
        T["v17" + key] = T.get("v17" + key, {})
        for l, li in LI.items():
            sp = " ".join(d.spoken(p[li]) for p in pairs)
            assert not re.search(r"\d", sp), (key, l, sp)
            assert len(split_sentences(sp)) == len(pairs), (key, l, len(split_sentences(sp)), len(pairs), sp)
            T["v17" + key][l] = sp; words[l] += len(sp.split())
        keys.append("v17" + key)
    tp.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK", keys, words)
if __name__ == "__main__": main()
