"""Round 7, test 2b: the line-break test at matched sample size.

linebreak_run.py showed the cross-break word-level tie is not detected in the manuscript, but the
real-prose controls recovered only 21-42% of their within-line figure: with ~2,000 breaks against
~16,700 within-line pairs the estimate is compressed by sample size. So here the within-line pairs
are cut down to the number of break-spanning pairs (200 random subsamples) and the cross-break value
is placed in that distribution. If the tie survives the break (as it must in wrapped prose), the
cross value sits inside the matched within-line range; if the line is a unit, it sits below it.

Three layers, each "above its own shuffle null" (F shuffled within page x shorter-unit groups):
  sec  : I(last two signs;F) - I(last sign;F)   what the second-to-last sign adds (least sparse)
  word : I(word;F) - I(last sign;F)
  two  : I(word;F) - I(last two signs;F)

    python -I src/linebreak_matched.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
from grid_run import mi
import linebreak_run as lb

SEED = 20261225
SUBS = 200          # matched-size subsamples of within-line pairs
S_SUB = 100         # shuffles per subsample (to estimate its null mean)
S_CROSS = 1000      # shuffles for the cross-break value
KINDS = {"sec": ("l2", "l1"), "word": ("w", "l1"), "two": ("w", "l2")}


def extra(rows, fs, full, short):
    return mi([(r[full], f) for r, f in zip(rows, fs)]) - mi([(r[short], f) for r, f in zip(rows, fs)])


def above_null(rows, kind, shuffles, rng):
    full, short = KINDS[kind]
    fs = [r["f"] for r in rows]
    obs = extra(rows, fs, full, short)
    by = defaultdict(list)
    for i, r in enumerate(rows):
        by[(r[short], r["page"])].append(i)
    null = []
    for _ in range(shuffles):
        newf = list(fs)
        for idxs in by.values():
            picks = [fs[i] for i in idxs]
            rng.shuffle(picks)
            for i, pk in zip(idxs, picks):
                newf[i] = pk
        null.append(extra(rows, newf, full, short))
    m = sum(null) / len(null)
    sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
    return obs - m, ((obs - m) / sd if sd else 0.0)


def compare(name, within, cross, rng):
    out = {"group": name, "within_pairs": len(within), "cross_pairs": len(cross)}
    n = len(cross)
    for kind in KINDS:
        c_val, c_z = above_null(cross, kind, S_CROSS, rng)
        subs = sorted(above_null(rng.sample(within, n), kind, S_SUB, rng)[0] for _ in range(SUBS))
        mean = sum(subs) / len(subs)
        lo, hi = subs[int(0.025 * SUBS)], subs[int(0.975 * SUBS) - 1]
        below = sum(1 for s in subs if s <= c_val) / SUBS      # share of matched within-line draws at or below cross
        out[kind] = {"cross": round(c_val, 4), "cross_z": round(c_z, 2),
                     "within_matched_mean": round(mean, 4),
                     "within_matched_95": [round(lo, 4), round(hi, 4)],
                     "share_of_within_draws_at_or_below_cross": round(below, 3),
                     "ratio": round(c_val / mean, 3) if mean else None}
    return out


def main():
    pages = load()
    rng = random.Random(SEED)
    groups = []
    for name, lang in (("Currier B", "B"), ("Currier A", "A"), ("all open pages", "*")):
        within, cross = [], []
        for page, lines in lb.voynich_lines(pages, lang):
            within += lb.within_rows(lines, page)
            cross += lb.cross_rows(lines, page)
        groups.append(compare(name, within, cross, rng))

    B = [p for p in pages if p.language == "B"]
    lengths = [len(l) for _n, lines in lb.voynich_lines(B, "B") for l in lines if l]
    btoks = sum(lengths)
    controls = []
    for nm, path in (("Latin (1484 travel)", "data/compare/latin_1484_travel.txt"),
                     ("Italian (1350s chronicle)", "data/compare/italian_1350s_chronicle.txt"),
                     ("German (1464 building)", "data/compare/german_1464_building.txt")):
        words = [w.lower() for w in (ROOT / path).read_text(encoding="utf-8").split()][:btoks]
        lines = lb.wrap(words, lengths)
        controls.append(compare(nm, lb.within_rows(lines, "ctrl"), lb.cross_rows(lines, "ctrl"), rng))

    out = {"settings": {"subsamples": SUBS, "shuffles_per_subsample": S_SUB,
                        "shuffles_cross": S_CROSS, "seed": SEED}, "voynich": groups, "controls": controls}
    (ROOT / "results/linebreak_matched.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    labs = {"sec": "2nd-last sign adds", "word": "word beyond last sign", "two": "word beyond last two"}
    for title, rows in (("VOYNICH", groups), ("CONTROLS (wrapped real prose)", controls)):
        print(f"\n{title}")
        for g in rows:
            print(f"{g['group']}  (cross {g['cross_pairs']} pairs; within cut to the same size)")
            for kind in KINDS:
                k = g[kind]
                print(f"   {labs[kind]:22} cross {k['cross']:+.4f} (z {k['cross_z']})   "
                      f"within at same size {k['within_matched_mean']:+.4f} "
                      f"[{k['within_matched_95'][0]:+.4f}, {k['within_matched_95'][1]:+.4f}]   "
                      f"ratio {k['ratio']}   within draws <= cross: {k['share_of_within_draws_at_or_below_cross']}")
    print("\n[wrote results/linebreak_matched.json]")


if __name__ == "__main__":
    main()
