"""Round 10, test 3a: does a near copy sit under its source?

A "near copy" is a word one sign away (one sign changed, added or dropped) from a word in a line above on the same
page. The book has about 50% more of them than our line maker makes. If the writer glanced up and altered what was
there, a near copy should sit close below its source, left to right. A typed file cannot hold that; word places can.

Word places: the middle of each word's box in the glyph map (pixels of Yale's photographs). Paragraph lines only.
For every pair (word, a word one sign away in a line above) we take the sideways distance between their middles.
  near  : source 1 to 3 lines above          far : source 6 to 10 lines above (same page: same habits of place)
  null  : word places dealt at random among the words of each line (keeps the lines, breaks the places), 500 times
Same again for exact repeats. "Close" = within 150 pixels, about one word's width; fixed before the run.

    python -I src/under_run.py
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves, leaf_of, load
from strokes_run import MAP

SEED, N, CLOSE = 20261226, 500, 150


def one_away(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]:
        i += 1
    return a[i:] == b[i + 1:]


def pairs_of(lines, lo, hi, same):
    """index pairs (line i, word a, line j, word b): word a in line i, source b in a line lo..hi above."""
    out = []
    for i, line in enumerate(lines):
        for j in range(max(0, i - hi), i - lo + 1):
            for a, (wa, _xa) in enumerate(line):
                if len(wa) < 3:
                    continue
                for b, (wb, _xb) in enumerate(lines[j]):
                    if (wa == wb) if same else one_away(wa, wb):
                        out.append((i, a, j, b))
    return out


def share(pairs, xs):
    if not pairs:
        return None, None
    d = np.array([abs(xs[i][a] - xs[j][b]) for i, a, j, b in pairs])
    return float((d < CLOSE).mean()), float(np.median(d))


def main():
    held = held_back_leaves()
    info = {}
    for p in load():
        for l in p.lines:
            info[(p.name, str(l.number))] = (p.language, l.kind[:1])
    pages = defaultdict(lambda: defaultdict(list))
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("a held-back leaf is in the map folder")
            line = r["locus"].split(".", 1)[1]
            got = info.get((r["page"], line))
            if got and got[1] == "P" and r["box_x0"] and r["box_x1"]:
                pages[(r["page"], got[0])][int(line) if line.isdigit() else line].append(
                    (int(r["word"]), tuple(r["reading"].split()), (int(r["box_x0"]) + int(r["box_x1"])) / 2))
    rng = random.Random(SEED)
    out = {}
    for L in ("B", "A"):
        res = {}
        for kind, same in (("one sign away", False), ("exact repeat", True)):
            for band, lo, hi in (("1 to 3 lines above", 1, 3), ("6 to 10 lines above", 6, 10)):
                obs_close = obs_n = 0
                dists, null = [], np.zeros(N)
                for (page, lang), ls in pages.items():
                    if lang != L:
                        continue
                    lines = [[(w, x) for _n, w, x in sorted(ls[k])] for k in sorted(ls, key=lambda k: (isinstance(k, str), k))]
                    pr = pairs_of(lines, lo, hi, same)
                    if not pr:
                        continue
                    xs = [[x for _w, x in line] for line in lines]
                    d = np.array([abs(xs[i][a] - xs[j][b]) for i, a, j, b in pr])
                    obs_close += int((d < CLOSE).sum())
                    obs_n += len(pr)
                    dists.extend(d.tolist())
                    for t in range(N):
                        sh = [rng.sample(x, len(x)) for x in xs]
                        null[t] += sum(abs(sh[i][a] - sh[j][b]) < CLOSE for i, a, j, b in pr)
                null /= max(obs_n, 1)
                o = obs_close / max(obs_n, 1)
                res[f"{kind}, {band}"] = {"pairs": obs_n, "share close": round(o, 4), "share close if places dealt at random": round(float(null.mean()), 4),
                                          "z": round(float((o - null.mean()) / null.std()), 1) if null.std() else None,
                                          "middle distance (pixels)": round(float(np.median(dists)), 0) if dists else None}
        out[L] = res
    (ROOT / "results" / "under.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for L, res in out.items():
        for k, v in res.items():
            print(L, k, v)


if __name__ == "__main__":
    main()
