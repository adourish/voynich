"""Are a page's spelling settings shared by the two sides of its leaf?

HANDS.md showed the page settings are mostly not the scribe's identity. What sets them? If a setting is fixed while
one leaf is being written, the front and back of a leaf should agree more than two pages that only sit next to each
other in the bound book (the back of one leaf and the front of the next). Currier B, pages with 15 or more cases.
For each switch: correlation of page rates over same-leaf pairs, over next-leaf pairs, and over pairs two pages
apart; null: page rates dealt at random among the pages (2,000 times).

    python -I src/leaf_run.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load

SEED, N = 20261227, 2000


def main():
    pages = load()
    rng = random.Random(SEED)
    out = {}
    for name, fn in pt.SWITCHES.items():
        rates, _n = pt.page_rates(pt.tokens(pages, "B", fn))
        order = sorted(rates)                               # page indexes, in book order
        same = [(a, b) for a, b in zip(order, order[1:]) if b == a + 1 and pages[a].leaf == pages[b].leaf]
        nxt = [(a, b) for a, b in zip(order, order[1:]) if b == a + 1 and pages[a].leaf != pages[b].leaf]
        two = [(a, b) for a in order for b in order if b == a + 2]

        def r(pairs, rt):
            return pt.corr([rt[a] for a, _b in pairs], [rt[b] for _a, b in pairs], [1] * len(pairs))
        res = {}
        vals = [rates[p] for p in order]
        for label, pairs in (("two sides of one leaf", same), ("back of one leaf and front of the next", nxt), ("two pages apart", two)):
            obs = r(pairs, rates)
            if obs is None:
                res[label] = {"pairs": len(pairs)}
                continue
            null = []
            for _ in range(N):
                sh = vals[:]
                rng.shuffle(sh)
                x = r(pairs, dict(zip(order, sh)))
                if x is not None:
                    null.append(x)
            res[label] = {"pairs": len(pairs), "r": round(obs, 3), "p": round((1 + sum(x >= obs for x in null)) / (len(null) + 1), 4)}
        out[name] = res
    (ROOT / "results" / "leaf.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        print(k, json.dumps(v))


if __name__ == "__main__":
    main()
