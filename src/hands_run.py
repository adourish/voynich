"""Do the page spelling settings follow the scribe's hand?

PAGETAIL.md found that a Currier B page leans one way on four two-way choices. STROKES.md found the lean is in the
ink, and that pages with narrower letters use more of the long forms. That points to a scribe's habit. The
transliteration carries the hand of each page (five hands, from published palaeographic work). For each switch, on
Currier B pages with 15 or more cases:
  1. how much of the page-to-page variation is between hands (weighted share), against hands dealt at random among
     the pages (2,000 times)
  2. inside one hand, is there still more page-to-page spread than the stem mix and chance give? (the PAGETAIL null,
     run inside each hand)

    python -I src/hands_run.py
"""
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load

SEED, N = 20261227, 2000


def between(rates, n, hand):
    tot = sum(n[p] for p in rates)
    mean = sum(rates[p] * n[p] for p in rates) / tot
    all_var = sum(n[p] * (rates[p] - mean) ** 2 for p in rates)
    hs = defaultdict(list)
    for p in rates:
        hs[hand[p]].append(p)
    b = 0
    for ps in hs.values():
        w = sum(n[p] for p in ps)
        hm = sum(rates[p] * n[p] for p in ps) / w
        b += w * (hm - mean) ** 2
    return b / all_var if all_var else 0.0


def main():
    pages = load()
    rng = random.Random(SEED)
    hand = {i: p.hand for i, p in enumerate(pages)}
    out = {"pages by hand (Currier B)": dict(Counter(p.hand for p in pages if p.language == "B"))}
    for name, fn in pt.SWITCHES.items():
        toks = pt.tokens(pages, "B", fn)
        rates, n = pt.page_rates(toks)
        rates = {p: r for p, r in rates.items() if hand[p]}
        obs = between(rates, n, hand)
        ps = list(rates)
        null = []
        for _ in range(N):
            hs = [hand[p] for p in ps]
            rng.shuffle(hs)
            null.append(between(rates, n, dict(zip(ps, hs))))
        res = {"pages": len(ps), "share of page variation that is between hands": round(obs, 3),
               "same with hands dealt at random (mean)": round(sum(null) / N, 3),
               "p": round((1 + sum(x >= obs for x in null)) / (N + 1), 4), "by hand": {}}
        for h in sorted(set(hand[p] for p in ps)):
            mine = [p for p in ps if hand[p] == h]
            tk = [t for t in toks if t[0] in mine]
            if len(mine) < 5:
                res["by hand"][h] = {"pages": len(mine), "rate": round(sum(v for _p, _s, v in tk) / max(1, len(tk)), 3)}
                continue
            r2, n2 = pt.page_rates(tk)
            obs_var = pt.wvar(r2, n2)
            by_stem = defaultdict(list)
            for i, (_p, stem, _v) in enumerate(tk):
                by_stem[stem].append(i)
            nv = []
            for _ in range(500):
                vals = [v for _p, _s, v in tk]
                for idxs in by_stem.values():
                    pick = [vals[i] for i in idxs]
                    rng.shuffle(pick)
                    for i, pk in zip(idxs, pick):
                        vals[i] = pk
                r3, n3 = pt.page_rates([(p, s, vals[i]) for i, (p, s, _v) in enumerate(tk)])
                nv.append(pt.wvar(r3, n3))
            m = sum(nv) / len(nv)
            sd = (sum((x - m) ** 2 for x in nv) / len(nv)) ** 0.5
            res["by hand"][h] = {"pages": len(mine), "rate": round(sum(v for _p, _s, v in tk) / len(tk), 3),
                                 "spread of page rates (sd)": round(obs_var ** 0.5, 3),
                                 "expected from stem mix and chance (sd)": round(m ** 0.5, 3),
                                 "z": round((obs_var - m) / sd, 1) if sd else None}
        out[name] = res
    (ROOT / "results" / "hands.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
