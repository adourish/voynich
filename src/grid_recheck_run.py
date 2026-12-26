"""Follow-up 18: the round-6 audit re-check of the grid test's wider-word claim.

Round 6 (the method audit) flagged the grid test's "the whole word adds information beyond its
last sign" result (GRID.md, tests 5 and 6) as the one most likely to be an artifact. The named
flaw: the old null shuffles the next word's first sign F within last-sign groups ACROSS THE WHOLE
corpus. That breaks word-to-word adjacency, but it also breaks page locality. Voynich pages differ
in vocabulary, so the whole previous word partly tells you WHICH PAGE you are on, and the page
alone predicts the next first sign. Line position could do the same. So the "extra" information
might be page drift or line-position habit, not wider-word structure.

This re-runs the same statistic -- extra = I(whole word; F) - I(last sign; F), and the two-sign
version I(word; F) - I(last two signs; F) -- against stricter nulls that hold locality fixed:

  corpus      : shuffle F within last-sign groups, whole corpus          (the OLD null, for compare)
  within page : shuffle F within (last sign x page)                       (kills page drift)
  within pos  : shuffle F within (last sign x line-third)                 (kills line-position habit)
  page x pos  : shuffle F within (last sign x page x line-third)          (both at once, strictest)

Also a "drop repeats" variant of the strictest null that first removes back-to-back exact repeats
(e.g. "daiin daiin"), and a page-level block bootstrap 95% range on the observed extra. If the
extra collapses toward zero under the within-page / page x pos null, the "genuine wider-word
structure" claim falls. The boundary term I(last sign; F) is not nulled and is reported as-is.

Currier A and B apart; held-back leaves never read.

    python src/grid_recheck_run.py        # writes results/grid_recheck.json, prints a summary
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
from grid_run import mi, line_words

RESULTS = ROOT / "results"
SHUF = 2000
BOOT = 1000
SEED = 20261225


def pairs(pages, lang):
    """For adjacent words on a line: dict with word, last sign, last two, next first sign,
    page name, and line-third bucket."""
    out = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        for row in line_words(p):
            n = len(row)
            for i in range(n - 1):
                w = row[i]
                third = 0 if i < n / 3 else (1 if i < 2 * n / 3 else 2)
                out.append({"w": w, "l1": w[-1], "l2": w[-2:], "f": row[i + 1][0],
                            "page": p.name, "pos": third, "rep": w == row[i + 1]})
    return out


def extra(rows, kind):
    """extra information the fuller unit gives about F beyond the shorter one, in bits.
    kind 'word': I(word;F) - I(last sign;F).  kind 'two': I(word;F) - I(last two;F)."""
    iwf = mi([(r["w"], r["f"]) for r in rows])
    short = "l1" if kind == "word" else "l2"
    isf = mi([(r[short], r["f"]) for r in rows])
    return iwf - isf


def group_key(r, scheme, short):
    base = (r[short],)
    if scheme == "page":
        return base + (r["page"],)
    if scheme == "pos":
        return base + (r["pos"],)
    if scheme == "pagepos":
        return base + (r["page"], r["pos"])
    return base                      # "corpus"


def null_extra(rows, kind, scheme, rng):
    """One permutation draw of `extra` with F shuffled within the scheme's groups."""
    short = "l1" if kind == "word" else "l2"
    by = defaultdict(list)
    for i, r in enumerate(rows):
        by[group_key(r, scheme, short)].append(i)
    fs = [r["f"] for r in rows]
    newf = list(fs)
    for _k, idxs in by.items():
        picks = [fs[i] for i in idxs]
        rng.shuffle(picks)
        for i, pk in zip(idxs, picks):
            newf[i] = pk
    swapped = [dict(r, f=newf[i]) for i, r in enumerate(rows)]
    return extra(swapped, kind)


def against(rows, kind, scheme, rng):
    obs = extra(rows, kind)
    null = [null_extra(rows, kind, scheme, rng) for _ in range(SHUF)]
    m = sum(null) / len(null)
    sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
    ge = sum(1 for x in null if x >= obs)
    return {"observed": round(obs, 4), "null_mean": round(m, 4),
            "above_null": round(obs - m, 4),
            "z": round((obs - m) / sd, 2) if sd else None,
            "p": (ge + 1) / (len(null) + 1)}


def boot_ci(rows, kind, rng):
    """Page-level block bootstrap 95% range on the observed extra (resample whole pages)."""
    by_page = defaultdict(list)
    for r in rows:
        by_page[r["page"]].append(r)
    names = list(by_page)
    vals = []
    for _ in range(BOOT):
        sample = []
        for _ in names:
            sample.extend(by_page[rng.choice(names)])
        vals.append(extra(sample, kind))
    vals.sort()
    lo = vals[int(0.025 * len(vals))]
    hi = vals[int(0.975 * len(vals))]
    return round(lo, 4), round(hi, 4)


def analyse(pages, name, lang):
    rng = random.Random(SEED)
    rows = pairs(pages, lang)
    no_rep = [r for r in rows if not r["rep"]]
    out = {"group": name, "pairs": len(rows), "repeat_pairs_dropped": len(rows) - len(no_rep),
           "boundary_last_sign_bits": round(mi([(r["l1"], r["f"]) for r in rows]), 4)}
    for kind in ("word", "two"):
        block = {}
        for scheme in ("corpus", "page", "pos", "pagepos"):
            block[scheme] = against(rows, kind, scheme, rng)
        block["pagepos_no_repeats"] = against(no_rep, kind, "pagepos", rng)
        block["observed_bootstrap95"] = boot_ci(rows, kind, rng)
        out[kind] = block
    return out


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {"settings": {"shuffles": SHUF, "bootstrap": BOOT, "seed": SEED,
                        "word": "I(word;F) - I(last sign;F)", "two": "I(word;F) - I(last two;F)"},
           "groups": [analyse(B, "Currier B", "B"), analyse(A, "Currier A", "A"),
                      analyse(pages, "all open pages", "*")]}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "grid_recheck.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print("Grid re-check: does the whole word add info beyond its last sign, under local nulls?\n")
    for g in out["groups"]:
        print(f"{g['group']}  (n={g['pairs']}, boundary last sign {g['boundary_last_sign_bits']:.3f} bits)")
        for kind, lab in (("word", "whole word beyond LAST sign"), ("two", "whole word beyond LAST TWO")):
            b = g[kind]
            lo, hi = b["observed_bootstrap95"]
            print(f"  {lab}: observed {b['corpus']['observed']:.3f} bits  (page-bootstrap 95% {lo:.3f}..{hi:.3f})")
            for scheme, slab in (("corpus", "old corpus null  "), ("page", "within page      "),
                                 ("pos", "within line-third"), ("pagepos", "page x line-third"),
                                 ("pagepos_no_repeats", "page x third, no repeats")):
                s = b[scheme]
                print(f"      vs {slab}: above null {s['above_null']:+.3f}  z {s['z']}  p {s['p']:.4f}")
        print()


if __name__ == "__main__":
    main()
