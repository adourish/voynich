"""Follow-up 16b: is the grid test's "word-level" part really the wider word, or just a
two-sign boundary rule?

The grid test (grid_run.py) found that the whole previous word adds a real slice of information
about the next word's first sign, beyond the word's last sign. But that slice might be carried by
the SECOND-TO-LAST sign alone — a two-sign boundary rule — not by the wider word. This splits the
tie into three debiased layers, for the next word on the same line:

  1. the last sign alone:            I(last sign ; next first sign)
  2. what the 2nd-last sign adds:     I(last two signs ; F) - I(last sign ; F), above a null that
                                      shuffles F within last-sign groups
  3. what the rest of the word adds:  I(whole word ; F) - I(last two signs ; F), above a null that
                                      shuffles F within last-two-sign groups

If layer 3 is near zero, the word-level signal is really a two-sign rule (still mechanical). If it
stays well above its null, the wider word genuinely matters. Currier A and B apart; held-back
leaves never read.

    python src/grid_twosign_run.py        # writes results/grid_twosign.json, prints a summary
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
SHUF = 500
SEED = 20261225


def quads(pages, lang):
    """(whole word, last two signs, last sign, next word's first sign) for neighbours on a line."""
    out = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        for row in line_words(p):
            for i in range(len(row) - 1):
                w = row[i]
                out.append((w, w[-2:], w[-1], row[i + 1][0]))
    return out


def debias(xs, group_keys, fs, rng):
    """Observed I(X;F) and its permutation-null mean, shuffling F within group_keys."""
    obs = mi(list(zip(xs, fs)))
    by = defaultdict(list)
    for i, k in enumerate(group_keys):
        by[k].append(i)
    null = []
    for _ in range(SHUF):
        nf = list(fs)
        for _k, idxs in by.items():
            picks = [fs[i] for i in idxs]
            rng.shuffle(picks)
            for i, pk in zip(idxs, picks):
                nf[i] = pk
        null.append(mi(list(zip(xs, nf))))
    m = sum(null) / len(null)
    sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
    ge = sum(1 for x in null if x >= obs)
    return obs, m, (round((obs - m) / sd, 2) if sd else None), (ge + 1) / (len(null) + 1)


def analyse(pages, name, lang):
    rng = random.Random(SEED)
    q = quads(pages, lang)
    ws = [a for (a, _b, _c, _d) in q]
    l2 = [b for (_a, b, _c, _d) in q]
    l1 = [c for (_a, _b, c, _d) in q]
    fs = [d for (_a, _b, _c, d) in q]

    i_l1 = mi(list(zip(l1, fs)))
    i_l2_obs, i_l2_null, z2, p2 = debias(l2, l1, fs, rng)   # 2nd-last sign, above last-sign null
    i_w_obs, i_w_null, z3, p3 = debias(ws, l2, fs, rng)      # rest of word, above last-two null
    return {
        "group": name, "pairs": len(q),
        "boundary_last_sign_bits": round(i_l1, 4),
        "second_last_adds_bits": round(i_l2_obs - i_l2_null, 4), "second_last_z": z2, "second_last_p": p2,
        "rest_of_word_adds_bits": round(i_w_obs - i_w_null, 4), "rest_z": z3, "rest_p": p3,
    }


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {
        "settings": {"shuffles": SHUF, "seed": SEED},
        "groups": [analyse(B, "Currier B", "B"), analyse(A, "Currier A", "A"),
                   analyse(pages, "all open pages", "*")],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "grid_twosign.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print("Grid test, two-sign split  (next word, same line; bits above the permutation null)\n")
    for g in out["groups"]:
        print(g["group"], f"(n={g['pairs']})")
        print(f"  last sign alone        : {g['boundary_last_sign_bits']:.3f} bits")
        print(f"  2nd-last sign adds     : {g['second_last_adds_bits']:.3f}  z {g['second_last_z']}  p {g['second_last_p']:.4f}")
        print(f"  rest of the word adds  : {g['rest_of_word_adds_bits']:.3f}  z {g['rest_z']}  p {g['rest_p']:.4f}\n")


if __name__ == "__main__":
    main()
