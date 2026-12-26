"""Round 10, test 1: count the strokes from the ink. Are the page leanings to -ain or -aiin in the book or in the typist?

The typed files say a word ends "-ain" or "-aiin". On the page the difference is one short upright stroke. Here the
strokes are counted from Yale's photographs, with no use of the typed ending while counting.

For each paragraph word that the glyph map reads as ending in a-i-n, a-i-i-n or a-i-i-i-n:
  - cut the word's box out of the page photograph (the box comes from the Voynichese project, via the glyph map)
  - ink = pixels clearly darker than the parchment around the word (Otsu threshold on the cut-out)
  - the band = the rows where the small letters sit (rows holding at least half the ink of the fullest row)
  - profile = ink in each pixel column inside the band, lightly smoothed
  - strokes = peaks of the profile at least 40% of the band's height
  - the end run = peaks counted from the right while each step is no wider than 1.6 times the step before it
    (the bowl of the "a" breaks the run)
The settings above were fixed before any comparison with the typed endings. Typed "-ain" should give an end run
one shorter than typed "-aiin".

    python -I src/strokes_run.py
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

MAP = Path("C:/projects/voynich-gaps/open")
IMAGES = ROOT / "data" / "images"
ENDS = {("a", "i", "n"): 1, ("a", "i", "i", "n"): 2, ("a", "i", "i", "i", "n"): 3}     # typed count of i


def otsu(g):
    hist = np.bincount(g.ravel(), minlength=256).astype(float)
    w = np.cumsum(hist)
    m = np.cumsum(hist * np.arange(256))
    tot, mt = w[-1], m[-1]
    best, at = -1, 128
    for t in range(1, 255):
        if w[t] == 0 or w[t] == tot:
            continue
        b = (mt * w[t] / tot - m[t]) ** 2 / (w[t] * (tot - w[t]))
        if b > best:
            best, at = b, t
    return at


def measure(gray, top, bot):
    """gray: cut-out from the final "a" to the end of the word. top, bot: rows of the small-letter band.
    Returns (crossings, width in band heights). Crossings = how many separate runs of ink a level line meets,
    taken as the middle value over the lines in the middle third of the band. Slant does not matter."""
    h = bot - top
    if h < 6 or gray.shape[1] < 6:
        return None
    ink = gray < otsu(gray)
    counts = []
    for y in range(top + h // 3, bot - h // 3 + 1):
        if 0 <= y < ink.shape[0]:
            row = ink[y]
            runs, x = 0, 0
            while x < len(row):
                if row[x]:
                    x2 = x
                    while x2 < len(row) and row[x2]:
                        x2 += 1
                    if x2 - x >= 2:
                        runs += 1
                    x = x2
                else:
                    x += 1
            counts.append(runs)
    if not counts:
        return None
    return float(np.median(counts)), round(gray.shape[1] / h, 3)


def main():
    held = held_back_leaves()
    index = {p["page"]: p["file"] for p in json.loads((IMAGES / "index.json").read_text(encoding="utf-8"))["pages"] if p["page"]}
    lang = {p.name: p.language for p in load()}
    kinds = {}
    for p in load():
        for l in p.lines:
            kinds[(p.name, str(l.number))] = l.kind[:1]
    words = defaultdict(list)
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("a held-back leaf is in the map folder")
            g = tuple(r["reading"].split())
            for end, n in ENDS.items():
                if g[-len(end):] == end and (len(g) == len(end) or g[-len(end) - 1] != "i"):
                    words[r["page"]].append((r, n, "".join(g[:-len(end)])))
    letters = defaultdict(list)
    with (MAP / "letters.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="	"):
            letters[r["word_id"]].append(r)
    rows = []
    for page, items in sorted(words.items()):
        if page not in index or lang.get(page) not in ("A", "B"):
            continue
        im = np.asarray(Image.open(IMAGES / index[page]).convert("L"))
        for r, n, stem in items:
            ls = letters.get(r["word_id"], [])
            small = [l for l in ls if l["eva"] in ("a", "o", "e", "i")]
            last_a = [l for l in ls if l["eva"] == "a"]
            if not small or not last_a:
                continue
            top = int(np.median([int(l["y0"]) for l in small]))
            bot = int(np.median([int(l["y1"]) for l in small]))
            xa, x1 = int(last_a[-1]["x0"]), int(r["ink_x1"])
            cut = im[max(0, top - 6):bot + 6, max(0, xa - 2):x1 + 2]
            if cut.size == 0:
                continue
            got = measure(cut, min(6, top), min(6, top) + bot - top)
            rows.append({"word": r["word_id"], "page": page, "language": lang[page], "stem": stem, "typed i": n,
                         "trust": r["trust"], "end run": got[0] if got else None,
                         "width": got[1] if got else None, "dark": round(float(cut.mean()), 1)})
    out = ROOT / "results" / "strokes_words.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    summary = {}
    for L in ("B", "A"):
        mine = [r for r in rows if r["language"] == L and r["end run"] is not None and r["typed i"] in (1, 2)]
        table = Counter((r["typed i"], min(int(round(r["end run"])), 7)) for r in mine)
        mean = {n: round(float(np.mean([r["end run"] for r in mine if r["typed i"] == n])), 3) for n in (1, 2)}
        # the cut between the two classes: half-way between the two commonest run lengths
        mode = {n: Counter(int(round(r["end run"])) for r in mine if r["typed i"] == n).most_common(1)[0][0] for n in (1, 2)}
        cut = (mode[1] + mode[2]) / 2
        agree = sum((r["end run"] > cut) == (r["typed i"] == 2) for r in mine) / len(mine)
        pages = defaultdict(list)
        for r in mine:
            pages[r["page"]].append((r["typed i"] == 2, r["end run"] > cut, r["end run"]))
        use = {p: v for p, v in pages.items() if len(v) >= 15}
        typed = np.array([np.mean([a for a, _b, _c in v]) for v in use.values()])
        inked = np.array([np.mean([b for _a, b, _c in v]) for v in use.values()])
        runs = np.array([np.mean([c for _a, _b, c in v]) for v in use.values()])
        summary[L] = {"words measured": len(mine),
                      "end run by typed ending (run length: words)": {f"typed {'-ain' if n == 1 else '-aiin'}":
                                                                       {k: table[(n, k)] for k in range(1, 8)} for n in (1, 2)},
                      "mean end run": {"typed -ain": mean[1], "typed -aiin": mean[2]},
                      "mean width (band heights)": {f"typed i={n}": round(float(np.mean([r["width"] for r in mine if r["typed i"] == n])), 3) for n in (1, 2)},
                      "checked by a person: mean end run": {f"typed i={n}": [round(float(np.mean(v)), 3), len(v)] if (v := [r["end run"] for r in mine if r["typed i"] == n and r["trust"].startswith("owner")]) else None for n in (1, 2)},
                      "commonest end run": {"typed -ain": mode[1], "typed -aiin": mode[2]}, "cut": cut,
                      "word-by-word agreement of ink with typed": round(agree, 3),
                      "pages with 15 or more": len(use),
                      "page lean, typed against ink (r)": round(float(np.corrcoef(typed, inked)[0, 1]), 3) if len(use) > 3 else None,
                      "page lean, typed against mean end run (r)": round(float(np.corrcoef(typed, runs)[0, 1]), 3) if len(use) > 3 else None,
                      "spread of page lean: typed, ink (sd)": [round(float(typed.std()), 3), round(float(inked.std()), 3)]}
    (ROOT / "results" / "strokes.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))
    print("not measured:", sum(r["end run"] is None for r in rows), "of", len(rows))


if __name__ == "__main__":
    main()
