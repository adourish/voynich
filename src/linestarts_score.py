"""Follow-up 9: the seven numbers that sum up the line-start habit, for the book or for any text.

    from linestarts_score import scores, book_text

  s1, s2, s3  ratio (seen / expected) of "same first sign" for lines 1, 2 and 3 apart
  s4          the tie in bits between the two first signs among pairs with different signs, above shuffles
  s5          first words the same or one change apart: seen less expected, in points of a percent
  s6          ratio for the first sign of the second words of the two lines
  s7          one-way share above shuffles (see linestarts_describe.one_way)
"""
import numpy as np

import linestarts_common as lc
from linestarts_common import Lines, jack, mi, pairs, shuffle_inside, test
from linestarts_describe import one_change, one_way

NAMES = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]


def first_words_alike(L, keep):
    a, b = pairs(L, 1, keep)
    by_para = {}
    for i in np.flatnonzero(keep & (L.place >= 1)):
        by_para.setdefault(int(L.para[i]), []).append(i)
    seen, exp = [], []
    for i, j in zip(a, b):
        w = L.words[j][0]
        seen.append(one_change(w, L.words[i][0]))
        exp.append(np.mean([one_change(w, L.words[x][0]) for x in by_para[int(L.para[j])] if x != j]))
    return jack(np.array(seen), np.array(exp), L.page[a])


def scores(L, keep=None, shuffles=200, seed=0, ranges=False, s5=True):
    keep = np.ones(L.n, dtype=bool) if keep is None else keep
    first, names, _ = L.feature("first sign")
    out, rng_out = {}, {}
    r1 = test(L, first, keep=keep, shuffles=0)
    for lag, name in ((1, "s1"), (2, "s2"), (3, "s3")):
        r = r1 if lag == 1 else test(L, first, lag=lag, keep=keep, shuffles=0)
        out[name] = r["ratio"]
        rng_out[name] = r["ratio range"]
    a, b = pairs(L, 1, keep)
    pool = np.zeros(L.n, dtype=bool)
    pool[a] = pool[b] = True
    k = len(names)
    rng = np.random.default_rng(seed)
    ties, ways = [], []
    for _ in range(shuffles):
        f = shuffle_inside(first, L.para, pool, rng)
        d = f[a] != f[b]
        ties.append(mi(f[a][d], f[b][d]))
        ways.append(one_way(f[a], f[b], k))
    d = first[a] != first[b]
    t_mean, w_mean = float(np.mean(ties)), float(np.mean(ways))
    out["s4"] = mi(first[a][d], first[b][d]) - t_mean
    out["s7"] = one_way(first[a], first[b], k) - w_mean
    if s5:
        r = first_words_alike(L, keep)
        out["s5"] = -100 * r["shortfall"]
        rng_out["s5"] = [-100 * r["shortfall range"][1], -100 * r["shortfall range"][0]]
    else:
        out["s5"] = float("nan")
    f2, _, missing = L.feature("second word, first sign")
    r = test(L, f2, keep=keep, missing=missing, shuffles=0)
    out["s6"] = r["ratio"]
    rng_out["s6"] = r["ratio range"]
    out["pairs"] = int(len(a))
    out["seen"] = r1["seen"]
    out["expected"] = r1["expected"]
    if ranges:                                   # s4 and s7: leave one page out, the shuffled mean kept
        pg = L.page[a]
        t4, t7 = [], []
        for p in np.unique(pg):
            m = pg != p
            dd = d & m
            t4.append(mi(first[a][dd], first[b][dd]) - t_mean)
            t7.append(one_way(first[a][m], first[b][m], k) - w_mean)
        for name, v in (("s4", np.array(t4)), ("s7", np.array(t7))):
            g = len(v)
            se = float(np.sqrt((g - 1) / g * ((v - v.mean()) ** 2).sum()))
            rng_out[name] = [out[name] - 1.96 * se, out[name] + 1.96 * se]
        out["ranges"] = rng_out
    return {k_: (float(v) if not isinstance(v, (dict, int)) else v) for k_, v in out.items()}


def book_text(L, language):
    """The book's paragraph text of one Currier language as pages -> paragraphs -> lines of typed words."""
    pages, last_page, last_para = [], None, None
    for i in np.flatnonzero(L.language == language):
        if L.page[i] != last_page:
            pages.append([])
            last_page, last_para = L.page[i], None
        if L.para[i] != last_para:
            pages[-1].append([])
            last_para = L.para[i]
        pages[-1][-1].append(list(L.raw[i]))
    return pages


def refill(text, lines):
    """The same pages and paragraphs, filled with `lines` (a flat list of lines) in order."""
    it = iter(lines)
    return [[[next(it) for _ in para] for para in page] for page in text]


def show(s):
    return "  ".join(f"{k} {s[k]:+.2f}" if k in ("s4", "s5", "s7") else f"{k} {s[k]:.2f}" for k in NAMES)
