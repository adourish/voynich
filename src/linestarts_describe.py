"""Follow-up 9, part 2: describe the habit. Which signs, how much of the line start, where on the page, and how
it sits beside the near copies of words from the line above.

    python src/linestarts_describe.py

Writes results/linestarts_describe.json. All open leaves, Currier A and B apart. Plan: PLAN.md, "Follow-up 9".
"""
import numpy as np

import linestarts_common as lc
from linestarts_common import Lines, expect_same, jack, mi, pairs, save, short, shuffle_inside, test
from linestarts_kill import prefix_feature

N = 2000


def one_change(s, t):
    """True if the two words are the same or one swap, add or drop of a sign apart."""
    if s == t:
        return True
    if abs(len(s) - len(t)) > 1:
        return False
    if len(s) == len(t):
        return sum(x != y for x, y in zip(s, t)) == 1
    if len(s) > len(t):
        s, t = t, s
    return any(t[:k] + t[k + 1:] == s for k in range(len(t)))


def band(x):
    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]


def one_way(fa, fb, k):
    """Of pairs with two different signs, the share that go in the commoner direction of their two signs."""
    d = fa != fb
    m = np.zeros((k, k))
    np.add.at(m, (fa[d], fb[d]), 1)
    total = m.sum()
    return float(np.maximum(m, m.T).sum() / 2 / total) if total else float("nan")


def signs_and_pairs(L, feat, names, keep, seed=0):
    a, b = pairs(L, 1, keep)
    pool = np.zeros(L.n, dtype=bool)
    pool[a] = pool[b] = True
    k = len(names)
    rng = np.random.default_rng(seed)
    halves = {"first": L.half[a] == "first", "second": L.half[a] == "second"}

    def table(f, mask=None):
        m = np.zeros((k, k))
        if mask is None:
            np.add.at(m, (f[a], f[b]), 1)
        else:
            np.add.at(m, (f[a][mask], f[b][mask]), 1)
        return m
    seen = table(feat)
    seen_h = {h: table(feat, m) for h, m in halves.items()}
    got = np.zeros((N, k, k))
    got_h = {h: np.zeros((k, k)) for h in halves}
    ways = np.empty(N)
    fam = np.array([hash(lc.FAMILY.get(n, n)) for n in names])
    fam_seen = None
    fams = np.empty(N)

    def family_share(f):
        d = f[a] != f[b]
        return float((fam[f[a][d]] == fam[f[b][d]]).mean())
    for i in range(N):
        f = shuffle_inside(feat, L.para, pool, rng)
        got[i] = table(f)
        for h, m in halves.items():
            got_h[h] += table(f, m) / N
        ways[i] = one_way(f[a], f[b], k)
        fams[i] = family_share(f)
    mean = got.mean(0)
    out = {"pairs": int(len(a)), "each sign under itself": [], "pairs of signs": []}
    count = np.bincount(feat[pool], minlength=k)
    for s in np.argsort(-count):
        if mean[s, s] < 2:
            continue
        diag = got[:, s, s]
        out["each sign under itself"].append({
            "sign": names[s], "lines starting with it": int(count[s]), "seen": int(seen[s, s]),
            "expected": float(mean[s, s]), "shuffled, middle 95 of 100": band(diag),
            "ratio": float(seen[s, s] / mean[s, s]),
            "chance of so few": float((1 + (diag <= seen[s, s]).sum()) / (N + 1)),
            "first half: seen, expected": [int(seen_h["first"][s, s]), float(got_h["first"][s, s])],
            "second half: seen, expected": [int(seen_h["second"][s, s]), float(got_h["second"][s, s])]})
    rows = []
    for x in range(k):
        for y in range(k):
            if x != y and mean[x, y] >= 5:
                cell = got[:, x, y]
                rows.append({"line above starts": names[x], "line starts": names[y], "seen": int(seen[x, y]),
                             "expected": float(mean[x, y]), "shuffled, middle 95 of 100": band(cell),
                             "pull": float((seen[x, y] - mean[x, y]) / cell.std()),
                             "the other way round: seen, expected": [int(seen[y, x]), float(mean[y, x])],
                             "first half: seen less expected": float(seen_h["first"][x, y] - got_h["first"][x, y]),
                             "second half: seen less expected": float(seen_h["second"][x, y] - got_h["second"][x, y])})
    rows.sort(key=lambda r: -abs(r["pull"]))
    out["pairs of signs"] = rows[:24]
    out["pairs of different signs with 5 or more expected"] = len(rows)
    out["of those, outside the shuffled band"] = int(sum(not (r["shuffled, middle 95 of 100"][0] <= r["seen"] <= r["shuffled, middle 95 of 100"][1]) for r in rows))
    w = one_way(feat[a], feat[b], k)
    out["one-way share"] = {"seen": w, "shuffled mean": float(ways.mean()), "above shuffles": float(w - ways.mean()),
                            "shuffled, middle 95 of 100": band(ways),
                            "chance of so much": float((1 + (ways >= w).sum()) / (N + 1))}
    fs = family_share(feat)
    out["different signs of one family, share of different-sign pairs"] = {
        "seen": fs, "shuffled mean": float(fams.mean()), "shuffled, middle 95 of 100": band(fams),
        "chance of so few": float((1 + (fams <= fs).sum()) / (N + 1))}
    return out


def columns(L, keep, by_map=None):
    """Words above each other in mid-line: same first sign, against the lower line's middle words dealt out again.

    by_map: None pairs word k with word k (counted from the left); else the spans of map_geometry, and the
    word above is the one with the most overlap sideways.
    """
    a, b = pairs(L, 1, keep)
    seen, exp, page, near, near_exp = [], [], [], [], []
    for i, j in zip(a, b):
        up, low = L.words[i], L.words[j]
        mid = list(range(1, len(low) - 1))
        if len(mid) < 2:
            continue
        firsts = [low[k][0] for k in mid]
        for k in mid:
            if by_map is None:
                if k >= len(up) - 1:
                    continue
                u = k
            else:
                box = by_map[j][k]
                if box is None:
                    continue
                best, u = 0.0, None
                for q in range(1, len(up) - 1):
                    bq = by_map[i][q]
                    if bq is None:
                        continue
                    over = min(box[1], bq[1]) - max(box[0], bq[0])
                    if over > best:
                        best, u = over, q
                if u is None:
                    continue
            s = up[u][0]
            seen.append(low[k][0] == s)
            exp.append(sum(f == s for f in firsts) / len(firsts))
            near.append(one_change(low[k], up[u]))
            near_exp.append(sum(one_change(low[q], up[u]) for q in mid) / len(mid))
            page.append(L.page[i])
    seen, exp, page = np.array(seen), np.array(exp), np.array(page)
    return {"same first sign": jack(seen, exp, page),
            "same word or one change apart": jack(np.array(near), np.array(near_exp), page)}


def near_copies(L, keep):
    """Is the first (or second) word of a line a near copy of a word in the line above? Against the same
    question for every other line of the paragraph taken as "the line above" (the exact shuffle answer)."""
    a, b = pairs(L, 1, keep)
    out = {}
    for which, k in (("first word of the line", 0), ("second word of the line", 1)):
        rows = {"same spot above": [[], []], "another spot above": [[], []]}
        pages = []
        by_para = {}
        for i in np.flatnonzero(keep & (L.place >= 1)):
            by_para.setdefault(int(L.para[i]), []).append(i)
        for i, j in zip(a, b):
            if len(L.words[j]) <= k:
                continue
            w = L.words[j][k]

            def look(line):
                ws = L.words[line]
                spot = len(ws) > k and one_change(w, ws[k])
                other = any(one_change(w, x) for q, x in enumerate(ws) if q != k)
                return spot, other
            s, o = look(i)
            others = [look(x) for x in by_para[int(L.para[j])] if x != j]
            rows["same spot above"][0].append(s)
            rows["another spot above"][0].append(o)
            rows["same spot above"][1].append(np.mean([x[0] for x in others]))
            rows["another spot above"][1].append(np.mean([x[1] for x in others]))
            pages.append(L.page[i])
        out[which] = {name: jack(np.array(v[0]), np.array(v[1]), np.array(pages)) for name, v in rows.items()}
    return out


def start_and_rest(L, feat, keep, seed=0, n=500):
    """How much the first sign of a line tells about the first signs of the other words of that line, above a
    shuffle of line starts among the lines of the paragraph (its first line left out)."""
    idx = np.flatnonzero(keep & (L.place >= 1))
    ids = {}
    line, other = [], []
    for i in idx:
        for w in L.words[i][1:]:
            line.append(i)
            other.append(ids.setdefault(w[0], len(ids)))
    line, other = np.array(line), np.array(other)
    pool = np.zeros(L.n, dtype=bool)
    pool[idx] = True
    rng = np.random.default_rng(seed)
    seen = mi(feat[line], other)
    got = np.array([mi(shuffle_inside(feat, L.para, pool, rng)[line], other) for _ in range(n)])
    return {"words": int(len(line)), "bits above shuffles": float(seen - got.mean()), "shuffled spread": float(got.std()),
            "in spreads": float((seen - got.mean()) / got.std()), "chance": float((1 + (got >= seen).sum()) / (n + 1))}


def run():
    L = Lines()
    first, names, _ = L.feature("first sign")
    out = {}
    for lang in ("A", "B"):
        keep = L.language == lang
        o = out[lang] = {}
        o["signs"] = signs_and_pairs(L, first, names, keep)
        print(lang, "each sign under itself")
        for r in o["signs"]["each sign under itself"]:
            print("   %-4s lines %4d  seen %3d expected %5.1f (%.0f to %.0f) ratio %.2f chance %.4f   halves %s %s" % (
                r["sign"], r["lines starting with it"], r["seen"], r["expected"], *r["shuffled, middle 95 of 100"],
                r["ratio"], r["chance of so few"], r["first half: seen, expected"], r["second half: seen, expected"]))
        print(lang, "pairs of signs:", o["signs"]["of those, outside the shuffled band"], "of",
              o["signs"]["pairs of different signs with 5 or more expected"], "outside the band")
        for r in o["signs"]["pairs of signs"][:14]:
            print("   %-3s above %-3s seen %3d expected %5.1f pull %+.1f  other way %s  halves %+.1f %+.1f" % (
                r["line above starts"], r["line starts"], r["seen"], r["expected"], r["pull"],
                r["the other way round: seen, expected"], r["first half: seen less expected"],
                r["second half: seen less expected"]))
        print(lang, "one-way", o["signs"]["one-way share"])
        print(lang, "family", o["signs"]["different signs of one family, share of different-sign pairs"], flush=True)
        save("linestarts_describe.json", out)

        o["how much of the line start"] = {}
        for what in ("first sign", "first two signs", "first word", "second sign", "family",
                     "first word less its first sign", "last sign", "second word, first sign", "last word, first sign"):
            f, _, missing = L.feature(what)
            r = test(L, f, keep=keep, missing=missing, tie=(what == "first sign"))
            o["how much of the line start"][what] = r
            print(f"{lang} {what:32} {short(r)}", flush=True)
        r = o["how much of the line start"]["first sign"]
        print(lang, "tie among different-sign pairs above shuffles %.3f (spread %.3f, chance %.4f)" % (
            r["tie among different-sign pairs, above shuffles"], r["that tie, shuffled spread"], r["that tie, chance"]))

        fp, has = prefix_feature(L)
        o["extra sign in front"] = {
            "share of lines whose first word less its first sign is a known word": float(has[keep & (L.place >= 1)].mean()),
            "lower line has one": test(L, first, keep=keep, select=has, shuffles=0),
            "lower line has none": test(L, first, keep=keep, select=~has, shuffles=0),
            "both lines have one": test(L, first, keep=keep & has),
            "neither line has one": test(L, first, keep=keep & ~has)}
        for k, v in o["extra sign in front"].items():
            print(lang, k, v if isinstance(v, float) else short(v))
        o["first sign and the rest of its line"] = start_and_rest(L, first, keep)
        print(lang, "first sign and rest of line", o["first sign and the rest of its line"], flush=True)
        o["words above each other, by count from the left"] = columns(L, keep)
        for k, v in o["words above each other, by count from the left"].items():
            print(lang, "columns by count:", k, short(v))
        o["near copies from the line above"] = near_copies(L, keep)
        for k, v in o["near copies from the line above"].items():
            for k2, v2 in v.items():
                print(lang, k, "|", k2, short(v2))
        save("linestarts_describe.json", out)

    # the map
    Lj = Lines(commas="join")
    fj = Lj.feature("first sign")[0]
    x0, y, u, spans = lc.map_geometry(Lj)
    dy = np.full(Lj.n, np.nan)
    dx = np.full(Lj.n, np.nan)
    same = np.r_[False, Lj.para[1:] == Lj.para[:-1]]
    dy[1:] = (y[1:] - y[:-1]) / u[1:]
    dx[1:] = np.abs(x0[1:] - x0[:-1]) / u[1:]
    dy[~same] = np.nan
    dx[~same] = np.nan
    for lang in ("A", "B"):
        keep = Lj.language == lang
        a, b = pairs(Lj, 1, keep)
        ok = ~np.isnan(dy[b]) & (dy[b] > 0)
        m_dy, m_dx = float(np.median(dy[b][ok])), float(np.median(dx[b][ok]))
        known = ~np.isnan(dy) & (dy > 0)
        g = out[lang]["closeness and lining up"] = {
            "pairs measured": int(ok.sum()), "middle distance down (small-letter heights)": m_dy,
            "middle shift sideways": m_dx,
            "lines close": test(Lj, fj, keep=keep, select=known & (dy <= m_dy), shuffles=0),
            "lines far apart": test(Lj, fj, keep=keep, select=known & (dy > m_dy), shuffles=0),
            "starts lined up": test(Lj, fj, keep=keep, select=known & (dx <= m_dx), shuffles=0),
            "starts shifted": test(Lj, fj, keep=keep, select=known & (dx > m_dx), shuffles=0),
            "starts shifted by more than one small-letter height": test(Lj, fj, keep=keep, select=known & (dx > 1), shuffles=0)}
        for k, v in g.items():
            print(lang, k, v if not isinstance(v, dict) else short(v))
        out[lang]["words above each other, by the map"] = columns(Lj, keep, by_map=spans)
        for k, v in out[lang]["words above each other, by the map"].items():
            print(lang, "columns by map:", k, short(v), flush=True)
    save("linestarts_describe.json", out)


if __name__ == "__main__":
    run()
