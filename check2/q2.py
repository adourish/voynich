"""Question 2: with unsure spaces ignored, which fake kinds match on LINE-END share, SPLIT WORDS and ENDINGS."""
from pathlib import Path
import json, sys
import numpy as np
from common import *
from make_compare_texts import read

lang = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
out = {}
for commas in ("split", "join"):
    T = manuscript(lang, commas)
    out["ms_" + commas] = Prepared(T).measure(200, 21)
    print(lang, commas, {k: round(float(v), 4) for k, v in out["ms_" + commas].items()}, flush=True)
T = manuscript(lang, "join")
tab, p0 = space_table(T)
fr = sign_freq(T)
signs = [s for s, _ in fr.most_common(20)]
shape = layout(T)
keys = ("join", "line", "share", "split", "end")
res = {}
for kind in "abcde":
    rows = []
    for bi, book in enumerate(["latin_1484_travel", "italian_1350s_chronicle"]):
        plain = read(book)
        for i in range(N):
            rng = np.random.default_rng(7000 + 1000 * "abcde".index(kind) + 100 * bi + i)
            if kind == "e":
                F = selfcopy_fake(shape, tab, p0, fr, rng)
            else:
                F = cipher_fake(kind, plain, shape, tab, p0, signs, rng)
            r = Prepared(F).measure(50, i)
            rows.append({k: float(r[k]) for k in keys})
    res[kind] = rows
    msg = []
    for k in ("share", "split", "end"):
        v = np.array([r[k] for r in rows])
        msg.append("%s %.3f..%.3f (95%% %.3f..%.3f)" % (k, v.min(), v.max(), *np.percentile(v, [2.5, 97.5])))
    print(kind, " | ".join(msg), flush=True)
out["fakes"] = res
ROOT = Path(__file__).resolve().parent.parent
json.dump(out, open(ROOT / f"check2/q2_{lang}.json", "w"), indent=1, default=float)
