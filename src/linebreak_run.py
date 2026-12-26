"""Round 7, test 2: is the line the unit of the text? Does the word-level tie cross a line break?

Our grid test (GRID.md) found that within a line the whole previous word carries a little extra
information about the next word's first sign, beyond its last sign (and beyond its last two signs).
lit1337's audit found almost no carry-over across line breaks, but measured single signs only.
Nobody has asked whether our WORD-LEVEL tie survives a line break.

If the text is built line by line, the word-level tie should be strong within a line and vanish
across the break. If it is running prose, a line break is only where the page ran out, so the tie
should survive the break about as well as it holds within a line.

We measure the same "extra" bits (I(word;F) - I(last sign;F), and the beyond-last-two version) for
(a) adjacent within-line word pairs and (b) break-spanning pairs: the last word of one line with the
first word of the next. R = cross-break extra / within-line extra.

Positive control: real prose (Latin, Italian) wrapped into lines of the same lengths as Voynich.
There a line break is arbitrary, so the test MUST find the tie surviving the break (R near 1). If a
control fails, the test is too weak and we say so.

    python -I src/linebreak_run.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
from grid_run import line_words, mi
import grid_recheck_run as gr

gr.SHUF = 2000
SEED = 20261225
RESULTS = ROOT / "results"


def row(prev, nxt, page, rep):
    return {"w": prev, "l1": prev[-1], "l2": prev[-2:], "f": nxt[0],
            "page": page, "pos": 0, "rep": prev == nxt}


def within_rows(lines, page):
    out = []
    for line in lines:
        for i in range(len(line) - 1):
            out.append(row(line[i], line[i + 1], page, None))
    return out


def cross_rows(lines, page):
    out = []
    for i in range(len(lines) - 1):
        if lines[i] and lines[i + 1]:
            out.append(row(lines[i][-1], lines[i + 1][0], page, None))
    return out


def voynich_lines(pages, lang):
    """Per page: list of lines, each a list of sign-tuples (paragraph lines only)."""
    return [(p.name, line_words(p)) for p in pages if lang == "*" or p.language == lang]


def measure(within, cross, rng, schemes):
    out = {"within_pairs": len(within), "cross_pairs": len(cross)}
    for kind in ("word", "two"):
        w = {s: gr.against(within, kind, s, rng) for s in schemes}
        c = {s: gr.against(cross, kind, s, rng) for s in schemes}
        main = schemes[-1]
        wa, ca = w[main]["above_null"], c[main]["above_null"]
        out[kind] = {"within": w, "cross": c,
                     "R_cross_over_within": round(ca / wa, 3) if wa else None}
    return out


def run_voynich(name, pages, lang):
    rng = random.Random(SEED)
    vlines = voynich_lines(pages, lang)
    within, cross = [], []
    for page, lines in vlines:
        within += within_rows(lines, page)
        cross += cross_rows(lines, page)
    res = measure(within, cross, rng, schemes=("corpus", "page"))
    res["group"] = name
    return res


def wrap(words, lengths):
    """Chunk a word stream into lines following the given line-length sequence (cycled)."""
    lines, i, k = [], 0, 0
    while i < len(words):
        n = lengths[k % len(lengths)] or 1
        chunk = words[i:i + n]
        if chunk:
            lines.append([tuple(w) for w in chunk])
        i += n
        k += 1
    return lines


def run_control(name, path, lengths, limit, rng):
    words = Path(path).read_text(encoding="utf-8").split()
    words = [w.lower() for w in words if w][:limit]
    lines = wrap(words, lengths)
    within = within_rows(lines, "ctrl")
    cross = cross_rows(lines, "ctrl")
    res = measure(within, cross, rng, schemes=("corpus",))
    res["group"] = name
    res["tokens"] = len(words)
    return res


def main():
    pages = load()
    B = [p for p in pages if p.language == "B"]
    A = [p for p in pages if p.language == "A"]

    out = {"settings": {"shuffles": gr.SHUF, "seed": SEED,
                        "measure": "extra bits: I(word;F)-I(last sign;F) [word], -I(last two;F) [two]"},
           "voynich": [run_voynich("Currier B", pages, "B"),
                       run_voynich("Currier A", pages, "A"),
                       run_voynich("all open pages", pages, "*")]}

    # line-length sequence from Currier B paragraph lines
    lengths = [len(l) for _n, lines in voynich_lines(B, "B") for l in lines if l]
    btoks = sum(len(l) for _n, lines in voynich_lines(B, "B") for l in lines)
    rng = random.Random(SEED)
    controls = [("Latin (1484 travel)", "data/compare/latin_1484_travel.txt"),
                ("Italian (1350s chronicle)", "data/compare/italian_1350s_chronicle.txt")]
    out["controls"] = [run_control(nm, ROOT / p, lengths, btoks, rng) for nm, p in controls]

    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "linebreak.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    def show(r, schemes):
        print(f"{r['group']}  (within {r['within_pairs']}, cross {r['cross_pairs']} pairs)")
        for kind, lab in (("word", "beyond last sign"), ("two", "beyond last two")):
            k = r[kind]; s = schemes[-1]
            wi, cr = k["within"][s], k["cross"][s]
            print(f"   {lab:16} within {wi['above_null']:+.3f} (z {wi['z']})   "
                  f"cross {cr['above_null']:+.3f} (z {cr['z']}, p {cr['p']:.3f})   "
                  f"R={k['R_cross_over_within']}")

    print("Does the word-level tie survive a line break? (null: page for Voynich, corpus for controls)\n")
    print("VOYNICH:")
    for r in out["voynich"]:
        show(r, ("corpus", "page"))
    print("\nPOSITIVE CONTROLS (real prose wrapped to Voynich line lengths; break is arbitrary):")
    for r in out["controls"]:
        show(r, ("corpus",))
    print("\n[wrote results/linebreak.json]")


if __name__ == "__main__":
    main()
