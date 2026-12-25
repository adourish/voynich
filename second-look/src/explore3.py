"""Half 1: (a) gradient of adjacent-sign MI: within word > unsure space > sure space?;
(b) does the cross-space tie have the same PATTERN as within-word bigrams / comma pairs?;
(c) same last->first MI for the comparison books."""
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import loader
from common import load_half, lang_lines
from mi import mi_bits, perm_null


def pmi_map(pairs, min_exp=5.0):
    n = len(pairs)
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    out = {}
    for (x, y), c in cxy.items():
        exp = cx[x] * cy[y] / n
        if exp >= min_exp:
            out[(x, y)] = math.log2(c / exp)
    # also zero cells with high expectation
    for x in cx:
        for y in cy:
            exp = cx[x] * cy[y] / n
            if exp >= min_exp and (x, y) not in cxy:
                out[(x, y)] = math.log2(0.5 / exp)
    return out


def corr(m1, m2):
    keys = sorted(set(m1) & set(m2))
    if len(keys) < 5:
        return float("nan"), 0
    a = [m1[k] for k in keys]
    b = [m2[k] for k in keys]
    n = len(keys)
    ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    return cov / math.sqrt(va * vb), n


def excess(pairs, reps=100):
    obs = mi_bits(pairs)
    nm, nsd = perm_null(pairs, reps=reps)
    return obs, nm, nsd


def main():
    pages = load_half(1)
    g = loader.glyphs
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        within_word, dot, comma = [], [], []
        for p, ln in lines:
            gl = [g(w) for w in ln.words]
            for k, gs in enumerate(gl):
                for a, b in zip(gs, gs[1:]):
                    within_word.append((a, b))
            for k in range(len(ln.words) - 1):
                pair = (gl[k][-1], gl[k + 1][0])
                (dot if ln.gaps[k] == "." else comma if ln.gaps[k] == "," else []).append(pair)
        print(f"=== Currier {lang} ===")
        for name, pairs in (("within word", within_word), ("comma gap", comma), ("dot gap", dot)):
            obs, nm, nsd = excess(pairs)
            print(f"  {name:12} n={len(pairs):6d} MI={obs:.4f} chance={nm:.4f} excess={obs-nm:.4f}")
        pw = pmi_map(within_word)
        pc = pmi_map(comma, min_exp=3.0)
        pd = pmi_map(dot)
        r1, n1 = corr(pw, pd)
        r2, n2 = corr(pc, pd)
        r3, n3 = corr(pw, pc)
        print(f"  PMI pattern corr: withinword~dot r={r1:.3f} ({n1} cells); comma~dot r={r2:.3f} ({n2}); withinword~comma r={r3:.3f} ({n3})")
        # top shared cells for inspection
        shared = sorted(set(pd) & set(pw), key=lambda k: -abs(pd[k]))[:8]
        for k in shared:
            print(f"    {k[0]!r}->{k[1]!r}: dot {pd[k]:+.2f}  withinword {pw[k]:+.2f}" + (f"  comma {pc[k]:+.2f}" if k in pc else ""))

    print("=== comparison books: last char -> first char of next word ===")
    comp = Path(loader.ROOT, "data/compare")
    for f in sorted(comp.glob("*.train.txt")) + [comp / "latin_1753_catalogue.txt"]:
        words = f.read_text(encoding="utf-8").split()
        pairs = [(w1[-1], w2[0]) for w1, w2 in zip(words, words[1:])]
        rng = random.Random(5)
        if len(pairs) > 9000:
            pairs = rng.sample(pairs, 9000)  # match Voynich B sample size
        obs, nm, nsd = excess(pairs)
        # also their within-word char MI
        ww = [(a, b) for w in words for a, b in zip(w, w[1:])]
        if len(ww) > 30000:
            ww = rng.sample(ww, 30000)
        obs2, nm2, _ = excess(ww, reps=20)
        print(f"  {f.name:35} n={len(pairs):5d} boundary excess={obs-nm:.4f}  withinword excess={obs2-nm2:.4f}")


if __name__ == "__main__":
    main()
