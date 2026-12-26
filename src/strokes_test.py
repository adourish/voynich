"""Round 10, test 1, second step: is the page lean to -ain or -aiin in the ink?

Reads results/strokes_words.csv (made by strokes_run.py). An "ink class" is long when the ink count is above the cut
between the two commonest counts. Tests, Currier B and A apart, pages with 15 or more measured words:
  1. page lean typed against page lean from the ink (r), with page labels of the ink leans shuffled as the null
  2. spread of the ink page leans against a null that deals the ink classes at random among words of the same stem
  3. the lean of the ink with page darkness taken out (partial r)
  4. inside one typed class, does the ink count still follow the page's typed lean? (sign tells typist bias from typist noise)

    python -I src/strokes_test.py
"""
import csv
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT

SEED, N = 20261226, 2000


def run(rows, rng):
    mode = {n: Counter(int(round(r["run"])) for r in rows if r["typed"] == n).most_common(1)[0][0] for n in (1, 2)}
    cut = (mode[1] + mode[2]) / 2
    for r in rows:
        r["long"] = r["run"] > cut
    pages = defaultdict(list)
    for r in rows:
        pages[r["page"]].append(r)
    use = {p: v for p, v in pages.items() if len(v) >= 15}
    names = sorted(use)
    typed = np.array([np.mean([r["typed"] == 2 for r in use[p]]) for p in names])
    ink = np.array([np.mean([r["long"] for r in use[p]]) for p in names])
    dark = np.array([np.mean([r["dark"] for r in use[p]]) for p in names])
    r_obs = float(np.corrcoef(typed, ink)[0, 1])
    null = []
    for _ in range(N):
        sh = ink.copy()
        rng.shuffle(sh)
        null.append(np.corrcoef(typed, sh)[0, 1])
    p_r = (1 + sum(x >= r_obs for x in null)) / (N + 1)
    # 2. spread of ink lean against a within-stem deal
    kept = [r for p in names for r in use[p]]
    by_stem = defaultdict(list)
    for i, r in enumerate(kept):
        by_stem[r["stem"]].append(i)
    idx = {p: [i for i, r in enumerate(kept) if r["page"] == p] for p in names}
    vals = np.array([r["long"] for r in kept], dtype=float)
    obs_sd = float(np.std([vals[idx[p]].mean() for p in names]))
    sds = []
    for _ in range(N):
        v = vals.copy()
        for ids in by_stem.values():
            pick = v[ids]
            rng.shuffle(pick)
            v[ids] = pick
        sds.append(np.std([v[idx[p]].mean() for p in names]))
    z_sd = (obs_sd - np.mean(sds)) / np.std(sds)
    # 3. darkness taken out
    def resid(y, x):
        b = np.polyfit(x, y, 1)
        return y - np.polyval(b, x)
    r_part = float(np.corrcoef(resid(typed, dark), resid(ink, dark))[0, 1])
    # 4. inside one typed class
    inside = {}
    for n, label in ((1, "typed -ain"), (2, "typed -aiin")):
        xs, ys = [], []
        for k, p in enumerate(names):
            v = [r["run"] for r in use[p] if r["typed"] == n]
            if len(v) >= 5:
                xs.append(typed[k])
                ys.append(np.mean(v))
        inside[label] = {"pages": len(xs), "r": round(float(np.corrcoef(xs, ys)[0, 1]), 3) if len(xs) > 4 else None}
    agree = float(np.mean([r["long"] == (r["typed"] == 2) for r in rows]))
    return {"words": len(rows), "cut": cut, "word-by-word agreement": round(agree, 3), "pages": len(names),
            "page lean, typed against ink (r)": round(r_obs, 3), "p (pages shuffled)": round(p_r, 4),
            "spread of ink page lean (sd)": round(obs_sd, 3), "spread expected from stem mix and chance (sd)": round(float(np.mean(sds)), 3),
            "spread z": round(float(z_sd), 1), "ink lean against page darkness (r)": round(float(np.corrcoef(ink, dark)[0, 1]), 3),
            "typed against ink with darkness taken out (r)": round(r_part, 3),
            "inside one typed class: mean ink count against the page's typed lean": inside}


def main():
    rng = random.Random(SEED)
    np.random.seed(SEED)
    rows = []
    name = sys.argv[1] if len(sys.argv) > 1 else "strokes"
    with (ROOT / "results" / f"{name}_words.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["end run"] and r["typed i"] in ("1", "2"):
                rows.append({"page": r["page"], "lang": r["language"], "stem": r["stem"], "typed": int(r["typed i"]),
                             "run": float(r["end run"]), "dark": float(r["dark"])})
    class R:                                             # numpy shuffles in place with the seeded generator
        shuffle = staticmethod(np.random.shuffle)
    out = {L: run([r for r in rows if r["lang"] == L], R) for L in ("B", "A")}
    (ROOT / "results" / f"{name}_test.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
