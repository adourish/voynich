"""Blind reading 2: count the readers' claims on the real sheets and on 20 runs of the line maker.

The readers saw one made text. Here each claim is counted on the real 15 sheets and on 20 made texts with the same
shapes (different seeds), so a difference has to hold against the maker in general, not one run. Signs are counted
as signs (ch, sh and the like are one sign).

    python -I src/read2_count.py        (version 2 of the maker)
    python -I src/read2_count.py 3      (version 3)
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import line_make2 as lm
import verbose_run as vr
from loader import ROOT, glyphs
from under_run import one_away

OUT = ROOT / "results" / "read2"
GAL = {"t", "k", "p", "f"}
FRONT = {"y", "d", "s"}


def measures(text, shape):
    """text: sheets -> lines -> sign-tuples."""
    words = [w for pg in text for line in pg for w in line]
    n = len(words)
    freq = Counter(words)
    top10 = {w for w, _c in freq.most_common(10)}
    m = {}
    m["q not at the start of its word (per 1000 words)"] = 1000 * sum("q" in w[1:] for w in words) / n
    m["q not followed by o (per 1000 words)"] = 1000 * sum(any(a == "q" and b != "o" for a, b in zip(w, w[1:] + ("",))) for w in words) / n
    later = [w for pg, sh in zip(text, shape) for line, (st, _k) in zip(pg, sh) if not st for w in line]
    m["p or f words outside a paragraph's first line (per 1000)"] = 1000 * sum(any(s in ("p", "f") for s in w) for w in later) / len(later)
    m["two tall signs side by side in a word (per 1000)"] = 1000 * sum(any(a in GAL and b in GAL for a, b in zip(w, w[1:])) for w in words) / n
    firsts = [line[0] for pg in text for line in pg if len(line) > 1]
    m["line-first word starts with two of y, d, s (per 1000 line starts)"] = 1000 * sum(len(w) > 2 and w[0] in FRONT and w[1] in FRONT for w in firsts) / len(firsts)
    pairs = [(a, b) for pg in text for line in pg for a, b in zip(line, line[1:])]
    same = [a for a, b in pairs if a == b]
    m["same word twice in a row (per 1000 pairs)"] = 1000 * len(same) / len(pairs)
    m["  of those, one of the ten commonest words (share)"] = sum(a in top10 for a in same) / max(1, len(same))
    m["  of those, a rare word, 3 uses or fewer (share)"] = sum(freq[a] <= 3 for a in same) / max(1, len(same))
    runs = 0
    for pg in text:
        for line in pg:
            runs += sum(a == b == c for a, b, c in zip(line, line[1:], line[2:]))
    m["same word three times in a row (count)"] = runs
    m["neighbours one sign apart (per 1000 pairs)"] = 1000 * sum(one_away(a, b) for a, b in pairs) / len(pairs)
    le = ls = lp = share = 0
    for pg in text:
        for up, lo in zip(pg, pg[1:]):
            lp += 1
            le += up[-1] == lo[-1]
            ls += up[0] == lo[0]
            share += len(set(up) & set(lo)) / len(set(lo))
    m["two lines in a row end with the same word (per 1000 line pairs)"] = 1000 * le / lp
    m["two lines in a row start with the same word (per 1000 line pairs)"] = 1000 * ls / lp
    m["share of a line's words also in the line above"] = share / lp
    m["a word comes back later in its line, not next to itself (per 1000 words)"] = 1000 * sum(
        sum(w in line[:max(0, i - 1)] for i, w in enumerate(line)) for pg in text for line in pg) / n
    busy = []
    for w, c in freq.most_common(20):
        per = [sum(x == w for line in pg for x in line) for pg in text]
        busy.append(max(per) / c)
    m["twenty commonest words: share of uses on the busiest sheet"] = float(np.mean(busy))
    m["different words per 1000 words"] = 1000 * len(freq) / n
    m["share of words used once"] = sum(c == 1 for c in freq.values()) / n
    rare = [w for w, c in freq.items() if 2 <= c <= 3]
    where = {w: set() for w in rare}
    for i, pg in enumerate(text):
        for line in pg:
            for w in line:
                if w in where:
                    where[w].add(i)
    m["words used 2 or 3 times that turn up on more than one sheet (share)"] = sum(len(v) > 1 for v in where.values()) / max(1, len(rare))
    rates = []
    for pg in text:
        a = sum(w[-3:] == ("a", "i", "n") and w[-4:-3] != ("i",) for line in pg for w in line)
        b = sum(w[-4:] == ("a", "i", "i", "n") for line in pg for w in line)
        if a + b >= 10:
            rates.append(b / (a + b))
    m["sheet-to-sheet swing in -aiin against -ain (sd)"] = float(np.std(rates))
    mf = [(i == len(line) - 1) for pg in text for line in pg for i, w in enumerate(line) if w[-1] == "m"]
    m["words ending in m that are not last in the line (share)"] = 1 - sum(mf) / max(1, len(mf))
    m["words with three e in a row (per 1000)"] = 1000 * sum(any(w[i:i + 3] == ("e", "e", "e") for i in range(len(w))) for w in words) / n
    m["words of 1 to 3 signs (share)"] = sum(len(w) <= 3 for w in words) / n
    return m


def main():
    global lm
    tag, name = "line2", "counts.json"
    if sys.argv[-1] == "3":
        import line_make3
        lm, tag, name = line_make3, "line3", "counts_v3.json"
    key = json.loads((OUT / "key.json").read_text(encoding="utf-8"))
    side = vr.Side("explore", "B")
    L = lm.learn(side.pages)
    setting = json.loads((ROOT / "results" / f"{tag}_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
    by = {p.name: lm.page_rows([p])[0] for p in side.pages}
    rows = [by[n] for n in key["pages"]]
    shape = [[(s, len(ws)) for s, ws in r] for r in rows]
    real = measures([[list(ws) for _s, ws in r] for r in rows], shape)
    made = []
    for seed in range(20):
        t = lm.make(setting, L, shape, seed=71000 + seed)
        made.append(measures([[[tuple(glyphs(w)) for w in line] for line in pg] for pg in t], shape))
    out = {}
    for k, v in real.items():
        xs = [m[k] for m in made]
        lo, hi = min(xs), max(xs)
        out[k] = {"real": round(v, 3), "made, low to high": [round(lo, 3), round(hi, 3)],
                  "verdict": "real higher" if v > hi else "real lower" if v < lo else "inside the maker's range"}
    (OUT / name).write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, r in out.items():
        print(f"{k:72} {r['real']:>8} {str(r['made, low to high']):>20}  {r['verdict']}")


if __name__ == "__main__":
    main()
