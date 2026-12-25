"""Follow-up 16: the grid test (brainstorm round 5, Kober/Linear B ported to the tie).

Kober cracked Linear B by showing word endings changed in a patterned, grammar-like way. We
ask the same of our strongest signal, the "tie": the last sign of a word constrains the first
sign of the next word. Is the tie set by the boundary sign ALONE (a mechanical, sign-level
rule, or a stateful cipher), or does the WHOLE previous word carry extra information about the
next word's first sign, as grammar would (grammar works on whole words, not just final signs)?

For adjacent words on a line we compare two predictors of the next word's first sign F:
  - L, the last sign of the previous word (the boundary alone);
  - W, the whole previous word.
The statistic is the EXTRA information the whole word adds: I(W;F) - I(L;F), in bits. Because
W has many values, sample information is inflated by sparsity, so we read it only against a
permutation null that keeps L and the F-given-L distribution but breaks any link between the
word's identity and F beyond its last sign. Observed extra above that null = real word-level
structure in the tie.

Controls: the same statistic one word further on (gap 2, should fade) and across a line break
(should reset). Currier A and B are kept apart; held-back leaves are never read.

    python src/grid_run.py          # writes results/grid.json, prints a summary
"""
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
SHUF = 1000
SEED = 20261225


def line_words(page):
    """Paragraph lines as lists of sign-tuples."""
    out = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        row = [tuple(g) for w in line.words if (g := glyphs(w))]
        if row:
            out.append(row)
    return out


def same_line_pairs(pages, lang, gap):
    """(whole word W, last sign L, first sign F of the word `gap` later on the same line)."""
    triples = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        for row in line_words(p):
            for i in range(len(row) - gap):
                w = row[i]
                f = row[i + gap][0]
                triples.append((w, w[-1], f))
    return triples


def cross_line_pairs(pages, lang):
    """Last word of a line paired with the first word of the next line (the tie across a break)."""
    triples = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        rows = line_words(p)
        for r in range(len(rows) - 1):
            w = rows[r][-1]
            f = rows[r + 1][0][0]
            triples.append((w, w[-1], f))
    return triples


def mi(pairs):
    """Mutual information I(X;Y) in bits from a list of (x, y)."""
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    out = 0.0
    for (x, y), nxy in cxy.items():
        pxy = nxy / n
        out += pxy * math.log2(pxy / ((cx[x] / n) * (cy[y] / n)))
    return out


def extra_bits(triples):
    """I(W;F) - I(L;F): what the whole word adds over its last sign."""
    iwf = mi([(w, f) for (w, _l, f) in triples])
    ilf = mi([(l, f) for (_w, l, f) in triples])
    return iwf - ilf, iwf, ilf


def perm_null(triples, rng):
    """Shuffle F within each last-sign group: keeps L and F|L, breaks word->F beyond L."""
    by_l = defaultdict(list)
    for idx, (_w, l, _f) in enumerate(triples):
        by_l[l].append(idx)
    fs = [f for (_w, _l, f) in triples]
    new_f = list(fs)
    for l, idxs in by_l.items():
        picks = [fs[i] for i in idxs]
        rng.shuffle(picks)
        for i, f in zip(idxs, picks):
            new_f[i] = f
    shuffled = [(w, l, new_f[i]) for i, (w, l, _f) in enumerate(triples)]
    return extra_bits(shuffled)[0]


def z_against_null(triples, rng):
    obs, iwf, ilf = extra_bits(triples)
    null = [perm_null(triples, rng) for _ in range(SHUF)]
    m = sum(null) / len(null)
    sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
    ge = sum(1 for x in null if x >= obs)
    return {
        "pairs": len(triples),
        "I_word_first_bits": round(iwf, 4),
        "I_lastsign_first_bits": round(ilf, 4),
        "extra_bits_observed": round(obs, 4),
        "extra_bits_null_mean": round(m, 4),
        "extra_above_null_bits": round(obs - m, 4),
        "z": round((obs - m) / sd, 2) if sd else None,
        "p": (ge + 1) / (len(null) + 1),
    }


def analyse(pages, name):
    rng = random.Random(SEED)
    return {
        "group": name,
        "same_line_gap1": z_against_null(same_line_pairs(pages, lang_of(name), 1), rng),
        "same_line_gap2": z_against_null(same_line_pairs(pages, lang_of(name), 2), rng),
        "across_line_break": z_against_null(cross_line_pairs(pages, lang_of(name)), rng),
    }


def lang_of(name):
    return {"Currier B": "B", "Currier A": "A", "all open pages": "*"}[name]


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {
        "settings": {"shuffles": SHUF, "seed": SEED,
                     "statistic": "I(whole word; next first sign) - I(last sign; next first sign), bits"},
        "groups": [analyse(B, "Currier B"), analyse(A, "Currier A"), analyse(pages, "all open pages")],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "grid.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print("Grid test  (does the whole word predict the next word's first sign beyond its last sign?)\n")
    for g in out["groups"]:
        print(g["group"])
        for key, label in [("same_line_gap1", "next word, same line "),
                           ("same_line_gap2", "two words on, same line"),
                           ("across_line_break", "across a line break    ")]:
            s = g[key]
            print(f"  {label}: extra {s['extra_bits_observed']:.3f} bits, "
                  f"null {s['extra_bits_null_mean']:.3f}, above null {s['extra_above_null_bits']:.3f}  "
                  f"z {s['z']}  p {s['p']:.4f}  (n={s['pairs']})")
        print()


if __name__ == "__main__":
    main()
