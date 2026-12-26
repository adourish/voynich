"""Round 10, test 4: pen refills. Where along a line does the ink turn darker?

For each paragraph word, on Yale's photograph: ink strength = the parchment's shade beside the word (median of the
non-ink pixels of the word's box) minus the shade of the darkest third of its ink pixels. A pen that is running dry
writes paler; a fresh dip writes darker.

Per page the smooth trend of ink strength across and down the page (a flat plane fitted to x and y) is taken out,
to remove lighting and fading. Then for each step from one word to the next:
  jump = strength of the next word minus strength of this one
A "refill" is a jump above the page's 90th percentile of jumps. Questions fixed before the run:
  1. Are refills more common at a line start (last word of a line to first of the next) than inside a line?
  2. Does ink strength fall along a line (word place in line against strength)?
Null for 1: the same count with the words of each page dealt at random (500 times) is not needed, since the share
inside a line is the comparison; we add a check with jumps measured after flipping the order of words in each line.

    python -I src/ink_run.py
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves, leaf_of, load
from strokes_run import IMAGES, MAP, otsu


def strength(cut):
    t = otsu(cut)
    ink = cut[cut < t]
    if ink.size < 30 or ink.size > 0.7 * cut.size:
        return None
    dark = np.sort(ink)[:max(10, ink.size // 3)].mean()
    return float(np.median(cut[cut >= t]) - dark)


def main():
    held = held_back_leaves()
    index = {p["page"]: p["file"] for p in json.loads((IMAGES / "index.json").read_text(encoding="utf-8"))["pages"] if p["page"]}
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
            if got and got[1] == "P" and r["ink_x0"] and line.isdigit() and got[0] in ("A", "B") and r["page"] in index:
                pages[(r["page"], got[0])][int(line)].append(r)
    out = {}
    tally = {L: {"line start": [0, 0], "inside a line": [0, 0], "flipped: line start": [0, 0], "place": [], "res": [], "pages": 0} for L in "AB"}
    for (page, L), ls in sorted(pages.items()):
        im = np.asarray(Image.open(IMAGES / index[page]).convert("L"))
        rows = []
        for n in sorted(ls):
            ws = sorted(ls[n], key=lambda r: int(r["word"]))
            for k, r in enumerate(ws):
                x0, y0, x1, y1 = (int(r[c]) for c in ("ink_x0", "ink_y0", "ink_x1", "ink_y1"))
                s = strength(im[max(0, y0 - 3):y1 + 3, max(0, x0 - 3):x1 + 3]) if x1 > x0 and y1 > y0 else None
                rows.append([n, k, len(ws), (x0 + x1) / 2, (y0 + y1) / 2, s])
        ok = [r for r in rows if r[5] is not None]
        if len(ok) < 60:
            continue
        A = np.array([[r[3], r[4], 1.0] for r in ok])
        y = np.array([r[5] for r in ok])
        coef, *_ = np.linalg.lstsq(A, y, rcond=None)
        res = y - A @ coef
        for r, e in zip(ok, res):
            r.append(float(e))
        t = tally[L]
        t["pages"] += 1
        for flip in (False, True):
            seq = ok if not flip else sorted(ok, key=lambda r: (r[0], -r[1]))
            jumps = [(b[6] - a[6], b[0] != a[0]) for a, b in zip(seq, seq[1:]) if b[0] - a[0] in (0, 1)]
            cut = np.percentile([j for j, _ in jumps], 90)
            for j, new in jumps:
                if flip:
                    if new:
                        t["flipped: line start"][0] += j > cut
                        t["flipped: line start"][1] += 1
                else:
                    key = "line start" if new else "inside a line"
                    t[key][0] += j > cut
                    t[key][1] += 1
        for r in ok:
            if r[2] >= 5:
                t["place"].append(r[1] / (r[2] - 1))
                t["res"].append(r[6])
    for L, t in tally.items():
        place, res = np.array(t["place"]), np.array(t["res"])
        thirds = [round(float(res[(place >= a) & (place <= b)].mean()), 2) for a, b in ((0, 0.01), (0.01, 0.34), (0.34, 0.67), (0.67, 0.99), (0.99, 1))]
        a, b = t["line start"], t["inside a line"]
        p1, p2 = a[0] / a[1], b[0] / b[1]
        se = (p1 * (1 - p1) / a[1] + p2 * (1 - p2) / b[1]) ** 0.5
        out[L] = {"pages": t["pages"], "steps at a line start": a[1], "steps inside a line": b[1],
                  "share of line-start steps that are refills": round(p1, 4), "share of inside steps that are refills": round(p2, 4),
                  "z": round((p1 - p2) / se, 1),
                  "same with each line read backwards (line-start share)": round(t["flipped: line start"][0] / t["flipped: line start"][1], 4),
                  "ink strength by place in line (first word, early, middle, late, last word)": thirds,
                  "strength against place (r)": round(float(np.corrcoef(place, res)[0, 1]), 3)}
    (ROOT / "results" / "ink.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
