"""Question 1: line-end link of a many-signs-per-letter cipher, lines ending anywhere vs at word ends."""
from pathlib import Path
import json, sys, time
import numpy as np
from common import *
from make_compare_texts import read

commas = sys.argv[1] if len(sys.argv) > 1 else "split"
out = {"commas": commas}
B = manuscript("B", commas)
P = Prepared(B)
m = P.measure(200, 11)
out["ms_B"] = m
# page bootstrap of LINE-END LINK (raw minus a 20-shuffle baseline on the same resample)
rng = np.random.default_rng(5)
boot = []
for _ in range(100):
    pick = rng.integers(0, len(B), len(B))
    Q = Prepared([B[i] for i in pick])
    boot.append(Q.measure(20, int(rng.integers(1e9)), want=("line",))["line"])
out["ms_B_line_boot"] = [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5)), float(np.std(boot))]
A = manuscript("A", commas)
out["ms_A"] = Prepared(A).measure(200, 12)
print("B", {k: round(float(v), 4) for k, v in m.items()}, out["ms_B_line_boot"])
print("A", {k: round(float(v), 4) for k, v in out["ms_A"].items()})

tab, p0 = space_table(B)
fr = sign_freq(B)
signs = [s for s, _ in fr.most_common(20)]
shape = layout(B)
res = {}
for book in ["latin_1484_travel", "italian_1350s_chronicle"]:
    plain = read(book)
    for kind in "abcd":
        rows = []
        for i in range(20):
            rng = np.random.default_rng(1000 * "abcd".index(kind) + i + (0 if book.startswith("latin") else 50000))
            F = cipher_fake(kind, plain, shape, tab, p0, signs, rng)
            r = Prepared(F).measure(50, i)
            rows.append({k: float(r[k]) for k in ("join", "line", "share", "split", "end", "line_sd")})
        res[f"{book}:{kind}"] = rows
        L = [r["line"] for r in rows]; S = [r["share"] for r in rows]
        print(book, kind, "line %.4f..%.4f mean %.4f | share %.3f..%.3f | join mean %.3f" % (
            min(L), max(L), np.mean(L), min(S), max(S), np.mean([r["join"] for r in rows])), flush=True)
out["fakes"] = res
ROOT = Path(__file__).resolve().parent.parent
json.dump(out, open(ROOT / f"check2/q1_{commas}.json", "w"), indent=1, default=float)
