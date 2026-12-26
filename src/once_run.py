"""Round 11 test (proposed by Fable 5.2): do words used once come from changing a commoner word nearby?

For each word used once in the Currier B paragraph text, find its one-sign neighbours on the same page that are used
two or more times in the book. Two questions, fixed before the run:
  1. Order: does a commoner neighbour appear on the page BEFORE the once-only word? Compared with the same count
     after dealing the page's words into a random order (500 times).
  2. Place: do once-only words have a commoner one-sign neighbour on their own page more often than on another
     Currier B page picked at random (200 draws each)?
Prediction on record: over 60% follow a commoner neighbour, and clearly more same-page neighbours than other pages.

    python -I src/once_run.py
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line_make import page_rows
from line_make3 import one_away
from loader import ROOT, load

SEED = 20261227


def main():
    rng = random.Random(SEED)
    pages = [[w for _s, ws in pg for w in ws] for pg in page_rows([p for p in load() if p.language == "B"])]
    pages = [p for p in pages if len(p) >= 30]
    freq = Counter(w for p in pages for w in p)
    vocab = [{w for w in set(p) if freq[w] >= 2} for p in pages]
    cache = {}

    def nb(w, k):
        key = (w, k)
        if key not in cache:
            cache[key] = [x for x in vocab[k] if one_away(w, x)]
        return cache[key]
    cases, before, null_before, has, other = 0, 0, 0.0, 0, 0.0
    once = 0
    for k, p in enumerate(pages):
        for i, w in enumerate(p):
            if freq[w] != 1 or len(w) < 3:
                continue
            once += 1
            ns = nb(w, k)
            other += sum(bool(nb(w, rng.choice([j for j in range(len(pages)) if j != k]))) for _ in range(20)) / 20
            if not ns:
                continue
            has += 1
            first = min(p.index(x) for x in ns)
            cases += 1
            before += first < i
            # null: the once-only word at a random place among the page's words
            hits = 0
            for _ in range(200):
                order = p[:]
                rng.shuffle(order)
                hits += min(order.index(x) for x in ns) < order.index(w)
            null_before += hits / 200
    out = {"pages": len(pages), "once-only words (3 signs or more)": once,
           "with a commoner one-sign neighbour on their own page": round(has / once, 4),
           "with one on a random other page": round(other / once, 4),
           "of those with a same-page neighbour: share where it comes first": round(before / cases, 4),
           "same, with the page's word order dealt at random": round(null_before / cases, 4), "cases": cases}
    (ROOT / "results" / "once.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
