"""Round 10, test 1b: one e or two, counted from the ink.

Same idea as strokes_run.py. For each paragraph word the glyph map reads as ending e-d-y, e-e-d-y, e-y or e-e-y,
cut the photograph between the letter before the run of e and the letter after it, and count the runs of ink that
level lines through the middle of the small letters cross. Writes results/strokes_e_words.csv in the same columns,
so strokes_test.py can read it.

    python -I src/strokes_e.py
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves, leaf_of, load
from strokes_run import IMAGES, MAP, measure


def main():
    held = held_back_leaves()
    index = {p["page"]: p["file"] for p in json.loads((IMAGES / "index.json").read_text(encoding="utf-8"))["pages"] if p["page"]}
    lang = {p.name: p.language for p in load()}
    letters = defaultdict(list)
    with (MAP / "letters.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            letters[r["word_id"]].append(r)
    words = defaultdict(list)
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("a held-back leaf is in the map folder")
            g = r["reading"].split()
            for end in (["d", "y"], ["y"]):
                if g[-len(end):] == end:
                    body = g[:-len(end)]
                    k = 0
                    while k < len(body) and body[-1 - k] == "e":
                        k += 1
                    if k in (1, 2) and len(letters[r["word_id"]]) == len(g):
                        words[r["page"]].append((r, k, "".join(body[:len(body) - k]) + "|" + "".join(end), len(body) - k))
                    break
    rows = []
    for page, items in sorted(words.items()):
        if page not in index or lang.get(page) not in ("A", "B"):
            continue
        im = np.asarray(Image.open(IMAGES / index[page]).convert("L"))
        for r, k, stem, at in items:
            ls = letters[r["word_id"]]
            small = [l for l in ls if l["eva"] in ("a", "o", "e", "i")]
            top = int(np.median([int(l["y0"]) for l in small]))
            bot = int(np.median([int(l["y1"]) for l in small]))
            xa = int(ls[at - 1]["x1"]) if at > 0 else int(r["ink_x0"])
            xb = int(ls[at + k]["x0"])
            if xb - xa < 4:
                continue
            cut = im[max(0, top - 6):bot + 6, max(0, xa):xb]
            got = measure(cut, min(6, top), min(6, top) + bot - top)
            if got:
                rows.append({"word": r["word_id"], "page": page, "language": lang[page], "stem": stem, "typed i": k,
                             "trust": r["trust"], "end run": got[0], "width": got[1], "dark": round(float(cut.mean()), 1)})
    with (ROOT / "results" / "strokes_e_words.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for L in ("B", "A"):
        for k in (1, 2):
            v = [r for r in rows if r["language"] == L and r["typed i"] == k]
            print(L, "typed e x", k, len(v), "mean count", round(float(np.mean([r["end run"] for r in v])), 2),
                  "mean width", round(float(np.mean([r["width"] for r in v])), 2),
                  dict(sorted(Counter(int(round(r["end run"])) for r in v).items())))


if __name__ == "__main__":
    main()
