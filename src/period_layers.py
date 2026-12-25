"""Follow-up 10: periods counted in lines, pages and gatherings. New file.

    from period_layers import layers
    out = layers(text, signs, shuffles=200, seed=1)

`text` is a list of page records (period_common.book_text or made_text).

Lines. For two lines of one page that stand d lines apart (d = 1 to 10) five match rates are taken:
  signs anywhere         a sign drawn from one line and a sign drawn from the other are the same
  words anywhere         the same for whole words
  sign, same place       the signs at the same place counted from the line start are the same
  word start, same place the first signs of the words at the same word place are the same (the line-first
                         word is left out: that is follow-up 9's subject)
  word, same place       the whole words at the same word place are the same
A table that changes each line and comes round after N lines makes lines N apart more alike: a positive
comb at N. Shuffle: the lines of a page are dealt out again; paragraph-first lines stay.

Line as a unit (no period, a state): signs in the same line match more often than signs in different lines
of the same page. Shuffle: words dealt in the page among the same kind of place.

Pages. Two pages are compared by "signs anywhere" and "words anywhere". Distance is counted in pages of the
whole book (so leaves missing from this half leave gaps, they do not close up) and in leaves. A table that
changes each page and comes round after N pages gives a positive comb at N. Shuffle: leaves trade places
with leaves of the same section and the same number of pages, and a leaf's two sides may swap.

Gathering (described, with a leave-one-leaf-out range): are two pages of the same gathering more alike
than two pages of different gatherings about as many leaves apart (1 to 2, 3 to 4, 5 to 8), in one section?
"""
import numpy as np

from loader import glyphs
from period_common import comb, comb_masks, standardise, tail

D_LINE, N_LINE = 10, [2, 3, 4, 5]
D_PAGE, N_PAGE = 12, [2, 3, 4, 5, 6]
D_LEAF, N_LEAF = 8, [2, 3, 4]
LINE_STATS = ["signs anywhere", "words anywhere", "sign, same place", "word start, same place",
              "word, same place"]


def _pad(rows, fill):
    width = max((len(r) for r in rows), default=1) or 1
    out = np.full((len(rows), width), fill, dtype=np.int64)
    for i, r in enumerate(rows):
        out[i, :len(r)] = r
    return out


def _same_place(rows):
    a, b = _pad(rows, -1), _pad(rows, -2)
    num = (a[:, None, :] == b[None, :, :]).sum(2)
    n = np.array([len(r) for r in rows])
    return num.astype(np.float64), np.minimum(n[:, None], n[None, :]).astype(np.float64)


def _anywhere(rows):
    ids = {}
    coded = [[ids.setdefault(x, len(ids)) for x in r] for r in rows]
    counts = np.zeros((len(rows), max(len(ids), 1)))
    for i, r in enumerate(coded):
        np.add.at(counts[i], r, 1)
    n = counts.sum(1)
    return counts @ counts.T, np.outer(n, n)


def line_blocks(text, signs):
    """For each page: the five pair tables (top and bottom of each rate) and which lines may move."""
    sign_ids = {}
    blocks = []
    for page in text:
        ws = [[[sign_ids.setdefault(g, len(sign_ids)) for g in signs(w)] for w in words] for words, _ in page["lines"]]
        flat = [[g for w in line for g in w] for line in ws]
        starts = [[w[0] for w in line[1:]] for line in ws]
        ids = {}
        whole = [[ids.setdefault(w, len(ids)) for w in words] for words, _ in page["lines"]]
        tables = [_anywhere(flat), _anywhere(whole), _same_place(flat), _same_place(starts), _same_place(whole)]
        free = np.array([i for i, (_, flag) in enumerate(page["lines"]) if not flag])
        blocks.append((tables, free, len(ws)))
    return blocks


def _line_sums(blocks, orders):
    """[stats, pages, D] tops and bottoms for the given order of lines on each page."""
    top = np.zeros((len(LINE_STATS), len(blocks), D_LINE))
    bottom = np.zeros_like(top)
    for pi, ((tables, _, m), order) in enumerate(zip(blocks, orders)):
        for d in range(1, min(D_LINE, m - 1) + 1):
            a, b = order[:-d], order[d:]
            for si, (num, den) in enumerate(tables):
                top[si, pi, d - 1] = num[a, b].sum()
                bottom[si, pi, d - 1] = den[a, b].sum()
    return top, bottom


def lines_family(text, signs, shuffles, rng):
    blocks = line_blocks(text, signs)
    base = [np.arange(m) for _, _, m in blocks]
    top, bottom = _line_sums(blocks, base)

    def deal():
        out = []
        for (_, free, m) in blocks:
            order = np.arange(m)
            if len(free) > 1:
                order[free] = rng.permutation(free)
            out.append(order)
        return out

    S = shuffles
    tops, bottoms = np.zeros((S,) + top.shape), np.zeros((S,) + top.shape)
    for i in range(S):
        tops[i], bottoms[i] = _line_sums(blocks, deal())
    masks = comb_masks(D_LINE, N_LINE)
    detail, parts, apart = {}, [], []
    for si, name in enumerate(LINE_STATS):
        t, b = top[si].sum(0), bottom[si].sum(0)
        ts, bs = tops[:, si].sum(1), bottoms[:, si].sum(1)
        rate, rate_s = t / np.maximum(b, 1), ts / np.maximum(bs, 1)
        z, z_i, mean, sd = standardise(rate, rate_s)
        # leave one page out: range of (rate - shuffle mean)
        tm, bm = tops[:, si].mean(0), bottoms[:, si].mean(0)
        n = top.shape[1]
        loo = np.array([(t - top[si, j]) / np.maximum(b - bottom[si, j], 1)
                        - (tm.sum(0) - tm[j]) / np.maximum(bm.sum(0) - bm[j], 1) for j in range(n)])
        se = np.sqrt((n - 1) / n * ((loo - loo.mean(0)) ** 2).sum(0))
        cz, cz_i, cmean, csd = standardise(comb(t, b, masks), np.array([comb(x, y, masks) for x, y in zip(ts, bs)]))
        detail[name] = {"rate by lines apart": rate.tolist(), "shuffle mean": mean.tolist(),
                        "shuffle spread": sd.tolist(), "z by lines apart": z.tolist(),
                        "se of rate less shuffle (leave one page out)": se.tolist(),
                        "comb periods": N_LINE, "comb": comb(t, b, masks).tolist(), "comb shuffle mean": cmean.tolist(),
                        "comb shuffle spread": csd.tolist(), "comb z": cz.tolist()}
        apart.append((f"{name} | lines apart", list(range(1, D_LINE + 1)), z, z_i))
        parts.append((f"{name} | round of lines", N_LINE, cz, cz_i))
    return detail, parts, apart


def unit_family(text, signs, shuffles, rng):
    """Do signs (and words) in the same line match more than those in different lines of the page?"""
    from period_common import Coded
    coded = Coded(text, signs)
    line_starts = np.array(coded.line_start)
    page_of_line = np.array(coded.line_page)

    def rates(counts_by_word, order):
        c = np.add.reduceat(counts_by_word[order], line_starts, axis=0)
        n = c.sum(1)
        within = (c * (c - 1)).sum() / max((n * (n - 1)).sum(), 1)
        pc = np.zeros((coded.n_pages, c.shape[1]))
        np.add.at(pc, page_of_line, c)
        pn = pc.sum(1)
        between = ((pc ** 2).sum() - (c ** 2).sum()) / max((pn ** 2).sum() - (n ** 2).sum(), 1)
        return within - between, within, between

    sign_counts = np.zeros((coded.n_words, coded.n_signs))
    for i, s in enumerate(coded.wsigns):
        np.add.at(sign_counts[i], s, 1)
    V = int(coded.wid.max()) + 1
    line_sizes = np.diff(np.r_[line_starts, coded.n_words]).astype(np.float64)
    page_sizes = np.bincount(coded.slot_page, minlength=coded.n_pages).astype(np.float64)

    def word_rates(order):
        """The same for whole words, worked out from counts of (line, word) and (page, word)."""
        w = coded.wid[order]
        c = np.unique(coded.slot_line * V + w, return_counts=True)[1].astype(np.float64)
        pc = np.unique(coded.slot_page * V + w, return_counts=True)[1].astype(np.float64)
        within = (c * (c - 1)).sum() / max((line_sizes * (line_sizes - 1)).sum(), 1)
        between = ((pc ** 2).sum() - (c ** 2).sum()) / max((page_sizes ** 2).sum() - (line_sizes ** 2).sum(), 1)
        return within - between, within, between

    detail, parts = {}, []
    for name, fn in (("signs", lambda o: rates(sign_counts, o)), ("whole words", word_rates)):
        d = fn(coded.order_base())
        s = np.array([fn(coded.order_in_page(rng))[0] for _ in range(shuffles)])
        z, z_i, mean, sd = standardise(np.array([d[0]]), s[:, None])
        detail[name] = {"same line less other lines": float(d[0]), "same line": float(d[1]),
                        "other lines of the page": float(d[2]), "shuffle mean": float(mean[0]),
                        "shuffle spread": float(sd[0]), "z": float(z[0])}
        parts.append((f"{name} | same line less other lines", [1], z, z_i))
    return detail, parts


def page_tables(text, signs):
    sign_ids, word_ids = {}, {}
    rows_s, rows_w = [], []
    for page in text:
        rows_s.append([sign_ids.setdefault(g, len(sign_ids)) for words, _ in page["lines"] for w in words for g in signs(w)])
        rows_w.append([word_ids.setdefault(w, len(word_ids)) for words, _ in page["lines"] for w in words])
    out = {}
    for name, rows, size in (("signs anywhere", rows_s, len(sign_ids)), ("words anywhere", rows_w, len(word_ids))):
        counts = np.zeros((len(rows), size))
        for i, r in enumerate(rows):
            np.add.at(counts[i], r, 1)
        n = counts.sum(1)
        out[name] = (counts @ counts.T, np.outer(n, n))
    return out


def pages_family(text, signs, shuffles, rng):
    tables = page_tables(text, signs)
    P = len(text)
    ordn = np.array([p["ordinal"] for p in text])
    leaf_no = ordn // 2
    upper = np.triu(np.ones((P, P), dtype=bool), 1)
    dist = np.abs(ordn[:, None] - ordn[None, :])
    ldist = np.abs(leaf_no[:, None] - leaf_no[None, :])
    page_masks = np.array([(dist == d) & upper for d in range(1, D_PAGE + 1)], dtype=np.float64)
    leaf_masks = np.array([(ldist == d) & upper for d in range(1, D_LEAF + 1)], dtype=np.float64)
    # leaves that may trade places: same section, same number of pages
    leaves = {}
    for i, p in enumerate(text):
        leaves.setdefault(p["leaf"], []).append(i)
    groups = {}
    for leaf, idx in leaves.items():
        groups.setdefault((text[idx[0]]["section"], len(idx)), []).append(idx)

    def deal():
        perm = np.arange(P)
        for (_, size), members in groups.items():
            order = rng.permutation(len(members))
            for slot, src in zip(members, order):
                source = list(members[src])
                if size == 2 and rng.random() < 0.5:
                    source = source[::-1]
                perm[slot] = source
        return perm

    def sums(perm):
        out = {}
        for name, (num, den) in tables.items():
            a, b = num[np.ix_(perm, perm)], den[np.ix_(perm, perm)]
            out[name] = ((page_masks * a).sum((1, 2)), (page_masks * b).sum((1, 2)),
                         (leaf_masks * a).sum((1, 2)), (leaf_masks * b).sum((1, 2)))
        return out

    data = sums(np.arange(P))
    shuf = [sums(deal()) for _ in range(shuffles)]
    detail, parts = {}, []
    for name in tables:
        for unit, at, D, periods in (("pages", 0, D_PAGE, N_PAGE), ("leaves", 2, D_LEAF, N_LEAF)):
            t, b = data[name][at], data[name][at + 1]
            ts = np.array([s[name][at] for s in shuf])
            bs = np.array([s[name][at + 1] for s in shuf])
            ok = b > 0
            rate = t / np.where(ok, b, 1)
            rate_s = ts / np.where(bs > 0, bs, 1)
            z, z_i, mean, sd = standardise(rate, rate_s)
            masks = comb_masks(D, periods)
            cd = comb(t, b, masks)
            cs = np.array([comb(x, y, masks) for x, y in zip(ts, bs)])
            cz, cz_i, cmean, csd = standardise(cd, cs)
            detail[f"{name} | {unit}"] = {"pairs of pages by distance": (page_masks if at == 0 else leaf_masks).sum((1, 2)).tolist(),
                                          "rate by distance": rate.tolist(), "shuffle mean": mean.tolist(),
                                          "shuffle spread": sd.tolist(), "z by distance": z.tolist(),
                                          "comb periods": periods, "comb": cd.tolist(), "comb shuffle mean": cmean.tolist(),
                                          "comb shuffle spread": csd.tolist(), "comb z": cz.tolist()}
            parts.append((f"{name} | round of {unit}", periods, cz, cz_i))
    return detail, parts


def gathering(text, signs):
    """Same gathering against another gathering, the same number of leaves apart, inside one section."""
    tables = page_tables(text, signs)
    P = len(text)
    leaf_no = np.array([p["ordinal"] // 2 for p in text])
    quire = np.array([p["quire"] for p in text])
    section = np.array([p["section"] for p in text])
    upper = np.triu(np.ones((P, P), dtype=bool), 1)
    ldist = np.abs(leaf_no[:, None] - leaf_no[None, :])
    ok = upper & (section[:, None] == section[None, :]) & (ldist >= 1)
    same = quire[:, None] == quire[None, :]
    out = {}
    for name, (num, den) in tables.items():
        def value(keep):
            total, weight = 0.0, 0.0
            k = keep[:, None] & keep[None, :] & ok
            for lo, hi in ((1, 2), (3, 4), (5, 8)):
                band = (ldist >= lo) & (ldist <= hi)
                a, b = k & band & same, k & band & ~same
                if a.sum() and b.sum():
                    w = min(a.sum(), b.sum())
                    total += w * (num[a].sum() / den[a].sum() - num[b].sum() / den[b].sum())
                    weight += w
            return total / weight if weight else float("nan"), weight
        full, weight = value(np.ones(P, dtype=bool))
        leaves = sorted(set(leaf_no))
        loo = np.array([value(leaf_no != leaf)[0] for leaf in leaves])
        loo = loo[~np.isnan(loo)]
        n = len(loo)
        se = float(np.sqrt((n - 1) / n * ((loo - loo.mean()) ** 2).sum())) if n > 1 else float("nan")
        base = float(num[ok].sum() / den[ok].sum()) if ok.sum() else float("nan")
        out[name] = {"same gathering less other gathering": full, "se (leave one leaf out)": se,
                     "low": full - 1.96 * se, "high": full + 1.96 * se, "matched pairs": float(weight),
                     "usual match rate between pages of a section": base}
    return out


def _family(parts):
    d = max(float(z.max()) for _, _, z, _ in parts)
    s = np.max(np.stack([z_i.max(1) for _, _, _, z_i in parts]), axis=0)
    best = max(parts, key=lambda p: p[2].max())
    low = min(parts, key=lambda p: p[2].min())
    return {"tested": sum(len(p[1]) for p in parts), "best": f"{best[0]} = {best[1][int(np.argmax(best[2]))]}",
            "best z": d, "shuffle 95% mark": float(np.quantile(s, 0.95)), "chance": tail(d, s),
            "lowest": f"{low[0]} = {low[1][int(np.argmin(low[2]))]}", "lowest z": float(low[2].min()),
            "chance of the lowest": tail(max(float((-z).max()) for _, _, z, _ in parts),
                                         np.max(np.stack([(-z_i).max(1) for _, _, _, z_i in parts]), axis=0))}


def layers(text, signs=glyphs, shuffles=200, seed=1):
    """Families that can show a period: "round of lines", "round of pages". Described only (a text with no
    period shows them too): "lines apart" and "line as a unit"."""
    rng = np.random.default_rng(1000 + seed)
    out = {"families": {}, "detail": {}}
    detail, parts, apart = lines_family(text, signs, shuffles, rng)
    out["families"]["round of lines"] = _family(parts)
    out["families"]["lines apart (described)"] = _family(apart)
    out["detail"]["lines"] = detail
    detail, parts = unit_family(text, signs, shuffles, rng)
    out["families"]["line as a unit (described)"] = _family(parts)
    out["detail"]["line as a unit"] = detail
    detail, parts = pages_family(text, signs, shuffles, rng)
    out["families"]["round of pages"] = _family(parts)
    out["detail"]["pages"] = detail
    out["gathering"] = gathering(text, signs)
    return out
