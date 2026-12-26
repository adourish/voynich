"""Follow-up 19: round-6 robustness check of the corrected grid result.

Round 6's top "tighten" ask: does a finding hold on a SECOND transliteration and a SECOND way of
grouping the signs? We re-run the corrected grid re-check (GRID.md round-6 section) across both axes:

  transliteration : ZL3b-n (default)  vs  IT2a-n (an independent reading of the script)
  sign-grouping   : glyph  (ch, sh, cth, ckh, cph, cfh merged to one sign -- the default)
                    char   (every EVA letter its own sign -- no merging)

For each of the four combinations we report the word-level extra -- I(word;F) - I(last sign;F) and the
beyond-last-two version I(word;F) - I(last two;F) -- against the OLD corpus null and the STRICTEST
page x line-third null, for Currier B, Currier A and all open pages. If the corrected finding is real
it should survive on both transliterations and both groupings (numbers may move, the sign and
significance should not). Held-back leaves never read.

    python src/grid_robust_run.py        # writes results/grid_robust.json, prints a table
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, IT, glyphs
import grid_recheck_run as gr

gr.SHUF = 1000                      # robustness: survival, not a precise p; keep runtime sane
SEED = 20261225
RESULTS = ROOT / "results"

SPLIT = {"glyph": lambda w: tuple(glyphs(w)), "char": lambda w: tuple(w)}


def line_words(page, split):
    out = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        row = [g for w in line.words if (g := split(w))]
        if row:
            out.append(row)
    return out


def pairs(pages, lang, split):
    out = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        for row in line_words(p, split):
            n = len(row)
            for i in range(n - 1):
                w = row[i]
                third = 0 if i < n / 3 else (1 if i < 2 * n / 3 else 2)
                out.append({"w": w, "l1": w[-1], "l2": w[-2:], "f": row[i + 1][0],
                            "page": p.name, "pos": third, "rep": w == row[i + 1]})
    return out


def analyse(pages, name, lang, split):
    rng = random.Random(SEED)
    rows = pairs(pages, lang, split)
    out = {"group": name, "pairs": len(rows),
           "boundary_last_sign_bits": round(gr.mi([(r["l1"], r["f"]) for r in rows]), 4)}
    for kind in ("word", "two"):
        out[kind] = {"corpus": gr.against(rows, kind, "corpus", rng),
                     "pagepos": gr.against(rows, kind, "pagepos", rng)}
    return out


def main():
    combos = [("ZL3b", None, "glyph"), ("ZL3b", None, "char"),
              ("IT2a", IT, "glyph"), ("IT2a", IT, "char")]
    out = {"settings": {"shuffles": gr.SHUF, "seed": SEED,
                        "word": "I(word;F) - I(last sign;F)", "two": "I(word;F) - I(last two;F)"},
           "cells": []}
    for tname, path, gname in combos:
        pages = load() if path is None else load(path=path)
        split = SPLIT[gname]
        A = [p for p in pages if p.language == "A"]
        B = [p for p in pages if p.language == "B"]
        cell = {"transliteration": tname, "grouping": gname,
                "groups": [analyse(B, "Currier B", "B", split),
                           analyse(A, "Currier A", "A", split),
                           analyse(pages, "all open pages", "*", split)]}
        out["cells"].append(cell)
        print(f"\n=== {tname} x {gname} ===")
        for g in cell["groups"]:
            print(f"{g['group']}  (n={g['pairs']}, boundary {g['boundary_last_sign_bits']:.3f} bits)")
            for kind, lab in (("word", "beyond last sign"), ("two", "beyond last two ")):
                c, pp = g[kind]["corpus"], g[kind]["pagepos"]
                print(f"  {lab}: corpus {c['above_null']:+.3f} (z {c['z']})  ->  "
                      f"page x third {pp['above_null']:+.3f} (z {pp['z']}, p {pp['p']:.4f})")
        sys.stdout.flush()
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "grid_robust.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("\n[wrote results/grid_robust.json]")


if __name__ == "__main__":
    main()
