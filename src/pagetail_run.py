"""Round 8, test 2: does a page pick its word-ending, the same for every word-start?

Blind readers claimed "-ain" against "-aiin" is chosen page by page and the chosen tail follows every
front part. If so the tail is a way of writing the page, not part of the word. We test four two-way
choices ("switches"): -ain / -aiin, one e / two e before -dy or -y, first gallows k / t, first bench ch / sh.

For each switch and Currier language:
  spread   : how much page rates vary, against a null that deals the two forms at random among tokens of
             the same stem within the language (keeps each stem's own rate, removes any page effect)
  stem mix : how much of the page-to-page variation is explained by which stems a page happens to use
  together : across pages, does one stem's rate move with the rate of all OTHER stems on the page
             (correlation of leftovers after taking out each stem's own overall rate)
  drift    : do pages next to each other in the book have closer rates than pages far apart (lag-1)
And between switches: across pages, are the four page rates linked or independent?

    python -I src/pagetail_run.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs

SEED = 20261225
SHUF = 1000
MIN_PAGE = 15


def sw_tail(g):
    if g[-3:] == ("a", "i", "n") and (len(g) < 4 or g[-4] != "i"):
        return "".join(g[:-3]), 0
    if g[-4:] == ("a", "i", "i", "n") and (len(g) < 5 or g[-5] != "i"):
        return "".join(g[:-4]), 1
    return None


def sw_e(g):
    for end in (("d", "y"), ("y",)):
        n = len(end)
        if g[-n:] == end:
            body = g[:-n]
            k = 0
            while k < len(body) and body[-1 - k] == "e":
                k += 1
            if k in (1, 2):
                return "".join(body[:len(body) - k]) + "|" + "".join(end), k - 1
            return None
    return None


def sw_first(pair):
    a, b = pair

    def f(g):
        for i, x in enumerate(g):
            if x in (a, b):
                return "".join(g[:i]) + "_" + "".join(g[i + 1:]), int(x == b)
        return None
    return f


SWITCHES = {"-ain / -aiin": sw_tail, "one e / two e": sw_e,
            "k / t": sw_first(("k", "t")), "ch / sh": sw_first(("ch", "sh"))}


def tokens(pages, lang, fn):
    out = []                                    # (page index, stem, value)
    for i, p in enumerate(pages):
        if p.language != lang:
            continue
        for line in p.lines:
            if line.kind[:1] != "P":
                continue
            for w in line.words:
                r = fn(tuple(glyphs(w)))
                if r:
                    out.append((i, r[0], r[1]))
    return out


def page_rates(toks):
    n, s = defaultdict(int), defaultdict(int)
    for p, _stem, v in toks:
        n[p] += 1
        s[p] += v
    return {p: s[p] / n[p] for p in n if n[p] >= MIN_PAGE}, n


def wvar(rates, n):
    tot = sum(n[p] for p in rates)
    m = sum(rates[p] * n[p] for p in rates) / tot
    return sum(n[p] * (rates[p] - m) ** 2 for p in rates) / tot


def corr(xs, ys, ws):
    tw = sum(ws)
    if tw == 0 or len(xs) < 5:
        return None
    mx = sum(x * w for x, w in zip(xs, ws)) / tw
    my = sum(y * w for y, w in zip(ys, ws)) / tw
    sxx = sum(w * (x - mx) ** 2 for x, w in zip(xs, ws))
    syy = sum(w * (y - my) ** 2 for y, w in zip(ys, ws))
    sxy = sum(w * (x - mx) * (y - my) for x, y, w in zip(xs, ys, ws))
    return sxy / (sxx * syy) ** 0.5 if sxx > 0 and syy > 0 else None


def together(toks):
    """Token-weighted correlation, over (page, stem) cells, of the stem's leftover rate with the leftover
    rate of all other stems on that page. Leftover = rate minus the stem's own overall rate."""
    stem_n, stem_s = defaultdict(int), defaultdict(int)
    cell = defaultdict(lambda: [0, 0.0])
    for p, stem, v in toks:
        stem_n[stem] += 1
        stem_s[stem] += v
        cell[(p, stem)][0] += 1
        cell[(p, stem)][1] += v
    base = {s: stem_s[s] / stem_n[s] for s in stem_n}
    page_n, page_r = defaultdict(int), defaultdict(float)
    for (p, s), (n, sm) in cell.items():
        page_n[p] += n
        page_r[p] += sm - n * base[s]
    xs, ys, ws = [], [], []
    for (p, s), (n, sm) in cell.items():
        rest = page_n[p] - n
        if n >= 3 and rest >= 8:
            xs.append(sm / n - base[s])
            ys.append((page_r[p] - (sm - n * base[s])) / rest)
            ws.append(n)
    return corr(xs, ys, ws), len(xs)


def lag1(rates):
    order = sorted(rates)
    xs = [rates[a] for a, b in zip(order, order[1:])]
    ys = [rates[b] for a, b in zip(order, order[1:])]
    return corr(xs, ys, [1] * len(xs))


def analyse(pages, lang, name, fn, rng):
    toks = tokens(pages, lang, fn)
    rates, n = page_rates(toks)
    if len(rates) < 8:
        return {"switch": name, "language": lang, "too few pages": len(rates)}, rates
    obs_var = wvar(rates, n)
    obs_tog, cells = together(toks)
    obs_lag = lag1(rates)
    by_stem = defaultdict(list)
    for i, (_p, stem, _v) in enumerate(toks):
        by_stem[stem].append(i)
    nv, nt, nl = [], [], []
    for _ in range(SHUF):
        vals = [v for _p, _s, v in toks]
        for idxs in by_stem.values():
            picks = [vals[i] for i in idxs]
            rng.shuffle(picks)
            for i, pk in zip(idxs, picks):
                vals[i] = pk
        sh = [(p, s, vals[i]) for i, (p, s, _v) in enumerate(toks)]
        r2, n2 = page_rates(sh)
        nv.append(wvar(r2, n2))
        t = together(sh)[0]
        if t is not None:
            nt.append(t)
        l = lag1(r2)
        if l is not None:
            nl.append(l)

    def z(obs, null):
        if obs is None or not null:
            return None
        m = sum(null) / len(null)
        sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
        return round((obs - m) / sd, 1) if sd else None
    mean_nv = sum(nv) / len(nv)
    overall = sum(v for _p, _s, v in toks) / len(toks)
    return {"switch": name, "language": lang, "tokens": len(toks), "pages used": len(rates),
            "overall share of the second form": round(overall, 3),
            "page rates, low to high": [round(min(rates.values()), 2), round(max(rates.values()), 2)],
            "spread of page rates (sd)": round(obs_var ** 0.5, 3),
            "spread expected from stem mix and chance (sd)": round(mean_nv ** 0.5, 3),
            "spread z": z(obs_var, nv),
            "share of page variation explained by stem mix and chance": round(mean_nv / obs_var, 3),
            "stems move together (r)": None if obs_tog is None else round(obs_tog, 3),
            "together z": z(obs_tog, nt), "cells": cells,
            "neighbouring pages alike (lag-1 r)": None if obs_lag is None else round(obs_lag, 3),
            "lag z": z(obs_lag, nl)}, rates


def main():
    pages = load()
    rng = random.Random(SEED)
    out = {"switches": [], "between switches": []}
    for lang in ("B", "A"):
        got = {}
        for name, fn in SWITCHES.items():
            res, rates = analyse(pages, lang, name, fn, rng)
            out["switches"].append(res)
            got[name] = rates
        names = list(SWITCHES)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                common = sorted(set(got[a]) & set(got[b]))
                r = corr([got[a][p] for p in common], [got[b][p] for p in common], [1] * len(common))
                out["between switches"].append({"language": lang, "a": a, "b": b, "pages": len(common),
                                                "r": None if r is None else round(r, 3)})
    (ROOT / "results/pagetail.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for r in out["switches"]:
        print(json.dumps(r))
    for r in out["between switches"]:
        print(json.dumps(r))


if __name__ == "__main__":
    main()
