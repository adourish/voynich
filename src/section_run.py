"""Do the page spelling settings follow the section of the book? And does the leaf link survive that?

For each switch, Currier B pages with 15 or more cases:
  1. share of page-to-page variation between sections (herbal, balneological, stars, ...), against sections dealt
     at random among the pages (2,000 times); the same for hands, for comparison
  2. with each section's mean taken out, do the two sides of a leaf still agree? (same pairs as leaf_run.py)

    python -I src/section_run.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load

SEED, N = 20261227, 2000


def share(rates, group):
    ps = list(rates)
    m = sum(rates[p] for p in ps) / len(ps)
    tot = sum((rates[p] - m) ** 2 for p in ps)
    by = defaultdict(list)
    for p in ps:
        by[group[p]].append(rates[p])
    return sum(len(v) * (sum(v) / len(v) - m) ** 2 for v in by.values()) / tot


def main():
    pages = load()
    rng = random.Random(SEED)
    sec = {i: p.section for i, p in enumerate(pages)}
    hand = {i: p.hand for i, p in enumerate(pages)}
    both = {i: (p.section, p.hand) for i, p in enumerate(pages)}
    out = {}
    for name, fn in pt.SWITCHES.items():
        rates, _n = pt.page_rates(pt.tokens(pages, "B", fn))
        ps = sorted(rates)
        res = {"pages": len(ps)}
        for label, g in (("sections", sec), ("hands", hand), ("section and hand together", both)):
            obs = share(rates, g)
            null = []
            for _ in range(N):
                gs = [g[p] for p in ps]
                rng.shuffle(gs)
                null.append(share(rates, dict(zip(ps, gs))))
            res[f"share of page variation between {label}"] = {"share": round(obs, 3), "if dealt at random": round(sum(null) / N, 3),
                                                              "p": round((1 + sum(x >= obs for x in null)) / (N + 1), 4)}
        means = defaultdict(list)
        for p in ps:
            means[sec[p]].append(rates[p])
        left = {p: rates[p] - sum(means[sec[p]]) / len(means[sec[p]]) for p in ps}
        for label, pairs in (("two sides of one leaf", [(a, b) for a, b in zip(ps, ps[1:]) if b == a + 1 and pages[a].leaf == pages[b].leaf]),
                             ("back of one leaf and front of the next", [(a, b) for a, b in zip(ps, ps[1:]) if b == a + 1 and pages[a].leaf != pages[b].leaf and sec[a] == sec[b]])):
            f = lambda rt: pt.corr([rt[a] for a, _b in pairs], [rt[b] for _a, b in pairs], [1] * len(pairs))
            obs = f(left)
            vals = [left[p] for p in ps]
            null = []
            for _ in range(N):
                sh = vals[:]
                rng.shuffle(sh)
                x = f(dict(zip(ps, sh)))
                if x is not None:
                    null.append(x)
            res[f"section taken out: {label}"] = {"pairs": len(pairs), "r": round(obs, 3), "p": round((1 + sum(x >= obs for x in null)) / (len(null) + 1), 4)}
        res["section means"] = {k: [len(v), round(sum(v) / len(v), 2)] for k, v in means.items()}
        out[name] = res
    (ROOT / "results" / "section.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        print(k)
        for a, b in v.items():
            print("   ", a, json.dumps(b))


if __name__ == "__main__":
    main()
