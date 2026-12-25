"""Follow-up 9, part 1: try to kill "a line avoids the first sign of the line above".

    python src/linestarts_kill.py fakes      # made-up first signs on the book's layout: does the program fool us?
    python src/linestarts_kill.py book       # the four ways of working out the expected rate, and the dull causes

Writes results/linestarts_fakes.json and results/linestarts_kill.json. The checks and the kill marks are in
PLAN.md, "Follow-up 9", written and committed before this was run.
"""
import sys

import numpy as np

import linestarts_common as lc
from linestarts_common import Lines, expect_same, jack, pairs, save, short, test
from loader import IT

BUCKETS = [1, 2, 3, 4, 6, 10]              # place in the paragraph: 1, 2, 3, 4-5, 6-9, 10 or more


def bucket(place):
    return np.searchsorted(BUCKETS, place, side="right")


def strata(L):
    """Section, place bucket and "last line of its paragraph", as one number a line."""
    sec = lc.codes(list(L.section))[0]
    return (sec * 10 + bucket(L.place)) * 2 + L.last


def way2(L, feat, keep):
    """Expected rate when the lower line is swapped for a line at the same place anywhere in the language."""
    a, b = pairs(L, 1, keep)
    st = strata(L)
    is_b = np.zeros(L.n, dtype=bool)
    is_b[b] = True
    k = int(feat.max()) + 1
    s_ids = np.unique(st[b], return_inverse=True)[1]
    table = np.zeros((s_ids.max() + 1, k))
    np.add.at(table, (s_ids, feat[b]), 1)
    sid_of = dict(zip(st[b].tolist(), s_ids.tolist()))
    exp = np.empty(len(a))
    for i, (x, y) in enumerate(zip(a, b)):
        s = sid_of[int(st[y])]
        same, total = table[s, feat[x]], table[s].sum()
        if is_b[x] and st[x] == st[y]:           # the upper line is itself in the pool: it cannot be dealt to itself
            same, total = same - 1, total - 1
        exp[i] = same / total if total > 0 else np.nan
    ok = ~np.isnan(exp)
    return jack((feat[a] == feat[b])[ok], exp[ok], L.page[a][ok])


def blocks(L):
    return L.para * 1000 + (np.maximum(L.place, 1) - 1) // 4


def four_ways(L, feat, keep, shuffles=lc.SHUFFLES, seed=0):
    out = {"way 1, shuffle inside the paragraph": test(L, feat, keep=keep, shuffles=shuffles, seed=seed, tie=True),
           "way 2, other paragraphs at the same place": way2(L, feat, keep),
           "way 4, shuffle inside blocks of four lines": test(L, feat, keep=keep, group=blocks(L), shuffles=shuffles,
                                                              seed=seed + 1)}
    for lag in (2, 3, 4):
        out[f"way 3, {lag} lines apart"] = test(L, feat, lag=lag, keep=keep, shuffles=shuffles, seed=seed + lag)
    return out


# ---------- made-up first signs ----------

def fake_signs(L, feat, lang, kind, rng, mid=None):
    """First signs for the lines of one language with no habit between lines (kinds a, b, c) or a planted one (d)."""
    idx = np.flatnonzero(L.language == lang)
    st = strata(L)[idx]
    out = feat.copy()
    by = {}
    for i, s in zip(idx, st):
        by.setdefault(int(s), []).append(feat[i])
    draw = np.array([rng.choice(by[int(s)]) for s in st])
    if kind == "b":                              # half the time from the paragraph's own lines, with replacement
        para = L.para[idx]
        own = {}
        for i, p in zip(idx, para):
            if L.place[i] >= 1:
                own.setdefault(int(p), []).append(feat[i])
        for j, (i, p) in enumerate(zip(idx, para)):
            if L.place[i] >= 1 and rng.random() < 0.5:
                draw[j] = rng.choice(own[int(p)])
    if kind == "c":                              # every other line starts like a mid-line word
        for j, i in enumerate(idx):
            if L.place[i] % 2 == 0:
                draw[j] = rng.choice(mid)
    if kind == "d":                              # planted: a start like the line above is drawn again half the time
        for j, i in enumerate(idx):
            if L.place[i] >= 2 and draw[j] == draw[j - 1] and rng.random() < 0.5:
                draw[j] = rng.choice(by[int(st[j])])
    out[idx] = draw
    return out


def run_fakes(n=200):
    L = Lines()
    words = [w[0] for ws in L.words for w in ws]
    ids = {}
    first = np.array([ids.setdefault(x[0][0], len(ids)) for x in L.words])
    out = {}
    for lang in ("A", "B"):
        keep = L.language == lang
        mid = np.array([ids.setdefault(w[0], len(ids)) for i in np.flatnonzero(keep) for w in L.words[i][1:-1]])
        for kind, name in (("a", "a: signs by place only"), ("b", "b: each paragraph has favourites"),
                           ("c", "c: two kinds of line take turns"), ("d", "d: a planted habit")):
            rng = np.random.default_rng([ord(kind), ord(lang)])
            rows = []
            for t in range(n):
                f = fake_signs(L, first, lang, kind, rng, mid)
                r1 = test(L, f, keep=keep, shuffles=200, seed=t)
                r2 = way2(L, f, keep)
                r4 = test(L, f, keep=keep, group=blocks(L), shuffles=0)
                l2 = test(L, f, lag=2, keep=keep, shuffles=0)
                l3 = test(L, f, lag=3, keep=keep, shuffles=0)
                rows.append([r1["shortfall"], r1["chance of so few"] <= 0.05, r2["shortfall"], r4["shortfall"],
                             r1["ratio"], l2["ratio"], l3["ratio"],
                             r2["shortfall range"][0] > 0, r4["shortfall range"][0] > 0])
            rows = np.array(rows, dtype=float)
            res = {"texts": n,
                   "way 1 shortfall, mean": float(rows[:, 0].mean()),
                   "way 1 shortfall, middle 95 of 100": [float(np.percentile(rows[:, 0], 2.5)), float(np.percentile(rows[:, 0], 97.5))],
                   "way 1 flags a habit at the 1-in-20 mark, share of texts": float(rows[:, 1].mean()),
                   "way 2 shortfall, mean": float(rows[:, 2].mean()),
                   "way 2 range clear of zero, share of texts": float(rows[:, 7].mean()),
                   "way 4 shortfall, mean": float(rows[:, 3].mean()),
                   "way 4 range clear of zero, share of texts": float(rows[:, 8].mean()),
                   "ratio 1 line apart, mean": float(rows[:, 4].mean()),
                   "ratio 2 lines apart, mean": float(rows[:, 5].mean()),
                   "ratio 3 lines apart, mean": float(rows[:, 6].mean())}
            out[f"{lang}, {name}"] = res
            print(lang, name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in res.items()}, flush=True)
            save("linestarts_fakes.json", out)
    return out


# ---------- the dull causes on the book ----------

def prefix_feature(L):
    """First sign, but where the first word less its first sign is a word seen in the same Currier language,
    the second sign is taken. Also returns which lines that is."""
    seen = {}
    for i in range(L.n):
        s = seen.setdefault(L.language[i], {})
        for w in L.words[i]:
            s[w] = s.get(w, 0) + 1
    labels, has = [], np.zeros(L.n, dtype=bool)
    for i in range(L.n):
        w = L.words[i][0]
        rest = w[1:]
        if len(rest) >= 2 and seen[L.language[i]].get(rest, 0) >= 1:
            has[i] = True
            labels.append(rest[0])
        else:
            labels.append(w[0])
    return lc.codes(labels)[0], has


def short_lines(L):
    """The last line of each paragraph, and any line with under half the middle word count of its paragraph."""
    count = np.array([len(w) for w in L.words])
    out = L.last.copy()
    for p in np.unique(L.para):
        idx = np.flatnonzero(L.para == p)
        out[idx] |= count[idx] < 0.5 * np.median(count[idx])
    return out


def run_book():
    L = Lines()
    first, names, _ = L.feature("first sign")
    out = {"lines": int(L.n), "ways": {}, "dull causes": {}, "one at a time": {}}
    langs = ("A", "B")
    for lang in langs:
        keep = L.language == lang
        out["ways"][lang] = four_ways(L, first, keep)
        for k, v in out["ways"][lang].items():
            print(lang, k, short(v), flush=True)
        for half in ("first", "second"):
            r = test(L, first, keep=keep & (L.half == half), seed=3)
            out["ways"][f"{lang}, {half} half, way 1"] = r
            print(lang, half, "half", short(r), flush=True)
    save("linestarts_kill.json", out)

    D = out["dull causes"]

    def both(name, fn):
        D[name] = {}
        for lang in langs:
            D[name][lang] = fn(lang)
            print(f"{name:58} {lang} {short(D[name][lang])}", flush=True)
        save("linestarts_kill.json", out)

    lang_keep = {lang: L.language == lang for lang in langs}
    tall = np.array([w[0][0] in lc.TALL for w in L.words])
    is_q = np.array([w[0][0] == "q" for w in L.words])
    is_o = np.array([w[0][0] == "o" for w in L.words])
    both("plain (for comparison)", lambda g: test(L, first, keep=lang_keep[g]))
    both("second line of the paragraph left out too", lambda g: test(L, first, keep=lang_keep[g], skip=2))
    both("no line that starts with a tall sign", lambda g: test(L, first, keep=lang_keep[g] & ~tall))
    Lb = Lines(break_at=("p", "f"))
    fb = Lb.feature("first sign")[0]
    both("paragraph broken at each line starting p or f", lambda g: test(Lb, fb, keep=Lb.language == g))
    both("last line of each paragraph left out", lambda g: test(L, first, keep=lang_keep[g] & ~L.last))
    sh = short_lines(L)
    both("short lines left out (last lines, and under half the usual words)", lambda g: test(L, first, keep=lang_keep[g] & ~sh))
    both("no line with a drawing in it", lambda g: test(L, first, keep=lang_keep[g] & ~L.drawing))
    page_draw = np.bincount(L.page, weights=L.drawing)[L.page] > 0
    both("only pages with no drawing inside any line", lambda g: test(L, first, keep=lang_keep[g] & ~page_draw))
    Ls = Lines(strict=True)
    fs = Ls.feature("first sign")[0]
    both("only plain paragraph lines; other line types break the paragraph", lambda g: test(Ls, fs, keep=Ls.language == g))
    for lo, hi, label in ((3, 5, "3 to 5"), (6, 9, "6 to 9"), (10, 999, "10 or more")):
        both(f"paragraphs of {label} lines", lambda g: test(L, first, keep=lang_keep[g] & (L.size >= lo) & (L.size <= hi)))
    third = np.minimum(3 * L.page_place // np.maximum(L.page_lines, 1), 2)
    for k, label in enumerate(("top", "middle", "bottom")):
        both(f"{label} third of the page", lambda g: test(L, first, keep=lang_keep[g], select=third == k, shuffles=0))
    for what in ("first typed character", "tall signs lumped", "ch and sh lumped"):
        f = L.feature(what)[0]
        both(f"signs cut another way: {what}", lambda g: test(L, f, keep=lang_keep[g]))
    Lt = Lines(path=IT)
    ft = Lt.feature("first sign")[0]
    out["second typed copy: lines with no match in the first copy"] = int(Lt.unmatched)
    both("the second typed copy (Takahashi)", lambda g: test(Lt, ft, keep=Lt.language == g))
    both("no pair with a line starting q", lambda g: test(L, first, keep=lang_keep[g] & ~is_q))
    both("no pair with a line starting o", lambda g: test(L, first, keep=lang_keep[g] & ~is_o))
    both("no pair with a line starting o or q", lambda g: test(L, first, keep=lang_keep[g] & ~is_o & ~is_q))
    fp, has = prefix_feature(L)
    out["share of lines whose first word less its first sign is a known word"] = {
        g: float(has[lang_keep[g] & (L.place >= 1)].mean()) for g in langs}
    both("first sign taken off where the rest is a known word", lambda g: test(L, fp, keep=lang_keep[g]))

    # scribes and sections
    O = out["one at a time"]
    for what, arr in (("scribe", L.hand), ("section", L.section)):
        for lang in langs:
            for v in sorted(set(arr[lang_keep[lang]])):
                r = test(L, first, keep=lang_keep[lang] & (arr == v), seed=5)
                if r["pairs"] >= 30:
                    O[f"{lang}, {what} {v or '(none given)'}"] = r
                    print(f"{lang} {what} {v:16} {short(r)}", flush=True)
    # pages: who carries it
    for lang in langs:
        a, b = pairs(L, 1, lang_keep[lang])
        exp = expect_same(first, L.para, a, b)
        seen = (first[a] == first[b]).astype(float)
        pg = L.page[a]
        ids, inv = np.unique(pg, return_inverse=True)
        gap = np.bincount(inv, weights=exp - seen)
        n = np.bincount(inv)
        big = ids[np.argsort(-gap)[:5]]
        r = test(L, first, keep=lang_keep[lang] & ~np.isin(L.page, big), seed=6)
        O[f"{lang}, the five pages that add most taken out"] = r
        O[f"{lang}, pages"] = {"pages with pairs": int(len(ids)), "pages with a shortfall": int((gap > 0).sum()),
                               "pages with more same starts than expected": int((gap < 0).sum()),
                               "share of the whole shortfall in the five biggest pages": float(np.sort(gap)[-5:].sum() / gap.sum()),
                               "pairs on those five pages": int(n[np.argsort(-gap)[:5]].sum())}
        print(lang, "five biggest pages out:", short(r), O[f"{lang}, pages"], flush=True)
    save("linestarts_kill.json", out)

    # the map: only pairs whose starts stand under each other
    Lj = Lines(commas="join")
    fj = Lj.feature("first sign")[0]
    x0, y, u, _ = lc.map_geometry(Lj)
    G = out["under each other, from the glyph map"] = {}
    for lang in langs:
        keep = Lj.language == lang
        a, b = pairs(Lj, 1, keep)
        known = ~np.isnan(x0[a]) & ~np.isnan(x0[b])
        dy = (y[b] - y[a]) / u[a]
        dx = np.abs(x0[b] - x0[a]) / u[a]
        med = np.nanmedian(dy[known])

        def under(a_, b_, med=med):
            dy_ = (y[b_] - y[a_]) / u[a_]
            dx_ = np.abs(x0[b_] - x0[a_]) / u[a_]
            with np.errstate(invalid="ignore"):
                return (dx_ <= 2) & (dy_ > 0) & (dy_ <= 2 * med)
        G[lang] = {"pairs with both starts in the map": int(known.sum()), "all pairs": int(len(a)),
                   "middle distance down, in small-letter heights": float(med),
                   "middle shift sideways": float(np.nanmedian(dx[known])),
                   "only pairs in the map": test(Lj, fj, keep=keep, pair_keep=lambda a_, b_: ~np.isnan(x0[a_]) & ~np.isnan(x0[b_])),
                   "only pairs whose starts stand under each other": test(Lj, fj, keep=keep, pair_keep=under)}
        print(lang, "map:", G[lang]["pairs with both starts in the map"], "of", len(a), "med dy %.2f dx %.2f" % (med, G[lang]["middle shift sideways"]))
        print("   in the map:        ", short(G[lang]["only pairs in the map"]))
        print("   under each other:  ", short(G[lang]["only pairs whose starts stand under each other"]), flush=True)
    save("linestarts_kill.json", out)


if __name__ == "__main__":
    if sys.argv[1] == "fakes":
        run_fakes()
    else:
        run_book()
