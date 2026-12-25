"""Follow-up 7: what the measured gaps say. Reads work/gaps_<half>.csv made by src/gaps.py.

    python src/gaps_explore.py explore     # writes results/gaps_explore.json
    python src/gaps_explore.py check       # second half, same program; uses the cut-off found on the first half

Widths are in "small-letter heights": pixels divided by the middle height of the small letters (a o e c i)
of the line (of the page when the line has fewer than 8). Main width: g1, closest ink at the same height.
Ranges: the value give or take 1.96 standard errors, leaving out one page at a time (40 groups of pages
when there are more than 60). Paragraph text only, as in the earlier steps.
"""
import csv
import json
import sys
from collections import Counter, defaultdict

import numpy as np

from gaps import MAP, PERSON, WORK, half_leaves, map_words
from loader import ROOT, glyphs, leaf_of, load
from measures import Text
from tie import deal, mi

PAIRS = [("y", "q"), ("r", "a"), ("s", "a"), ("l", "k"), ("o", "l"), ("n", "ch"), ("n", "o")]
GROUP1 = [("y", "q")]
GROUP2 = [("r", "a"), ("s", "a"), ("l", "k"), ("o", "l")]
CUTS = [0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0]
WAYS = ["g1", "g2", "g4", "g3", "g1m", "g1s"]
LOW, HIGH = -0.5, 4.0


def num(s):
    try:
        return float(s)
    except ValueError:
        return float("nan")


def read(which):
    rows = []
    with (WORK / f"gaps_{which}.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            h = num(r["h_line"]) if int(r["n_small"] or 0) >= 8 else num(r["h_page"])
            r["h"] = h
            for k in WAYS:
                r[k] = num(r[k]) / h
            r["w"] = float(np.clip(r["g1"], LOW, HIGH)) if r["g1"] == r["g1"] else float("nan")
            r["person"] = (r["trust_a"] in PERSON) + (r["trust_b"] in PERSON)
            r["para"] = r["line_kind"][:1] == "P"
            for k in ("word_index", "words_in_line", "len_a", "len_b", "cut", "seq"):
                r[k] = int(r[k] or 0)
            rows.append(r)
    return rows


# ---------- ranges ----------

def blocks_of(pages):
    ids = sorted(set(pages))
    if len(ids) > 60:
        block = np.random.default_rng(1).permutation(len(ids)) % 40
        look = dict(zip(ids, block))
    else:
        look = {p: i for i, p in enumerate(ids)}
    return np.array([look[p] for p in pages])


def ranged(stat, rows):
    """stat(list of rows) -> number. Returns [value, low, high], rounded."""
    if not rows:
        return [None, None, None]
    value = stat(rows)
    b = blocks_of([r["page"] for r in rows])
    outs = []
    for g in np.unique(b):
        keep = [r for r, x in zip(rows, b) if x != g]
        if keep:
            v = stat(keep)
            if v == v:
                outs.append(v)
    outs = np.array(outs)
    k = len(outs)
    se = float(np.sqrt((k - 1) / k * ((outs - outs.mean()) ** 2).sum())) if k > 1 else float("nan")
    return [round(float(value), 3), round(float(value - 1.96 * se), 3), round(float(value + 1.96 * se), 3)]


def med(key="w"):
    return lambda rows: float(np.nanmedian([r[key] for r in rows])) if rows else float("nan")


def pct(values, qs=(10, 25, 50, 75, 90)):
    v = np.array([x for x in values if x == x])
    return [round(float(x), 2) for x in np.percentile(v, qs)] if len(v) else None


# ---------- the tie over a set of gaps ----------

def tie_excess(rows, rng, n=20):
    if len(rows) < 30:
        return float("nan")
    ids, pg = {}, {}
    a = np.array([ids.setdefault(("L", r["left"]), len(ids)) for r in rows])
    b = np.array([ids.setdefault(("R", r["right"]), len(ids)) for r in rows])
    g = np.array([pg.setdefault(r["page"], len(pg)) for r in rows])
    return mi(a, b) - float(np.mean([mi(a, b[deal(g, rng)]) for _ in range(n)]))


# ---------- sign shapes held still ----------

def shape_model(rows, key="w", rounds=8):
    """Middle width for each left sign and each right sign (medians, taken in turn). Returns (mu, a, b)."""
    y = [r[key] for r in rows]
    mu = float(np.median(y))
    a, b = defaultdict(float), defaultdict(float)
    for _ in range(rounds):
        d = defaultdict(list)
        for r, v in zip(rows, y):
            d[r["left"]].append(v - mu - b[r["right"]])
        a = defaultdict(float, {k: float(np.median(v)) for k, v in d.items()})
        d = defaultdict(list)
        for r, v in zip(rows, y):
            d[r["right"]].append(v - mu - a[r["left"]])
        b = defaultdict(float, {k: float(np.median(v)) for k, v in d.items()})
    return mu, a, b


def add_resid(rows, key="w", name="res"):
    mu, a, b = shape_model(rows, key)
    for r in rows:
        r[name] = r[key] - mu - a[r["left"]] - b[r["right"]]
    return mu, a, b


# ---------- 1. the data ----------

def data_check(which, rows):
    out = {}
    kinds = Counter(r["kind"] for r in rows)
    out["boundaries by kind, all lines"] = dict(kinds)
    para = [r for r in rows if r["para"]]
    out["boundaries by kind, paragraph text"] = dict(Counter(r["kind"] for r in para))
    out["no width (no ink of both sides in the band), share by kind"] = {
        k: round(float(np.mean([r["g1"] != r["g1"] for r in para if r["kind"] == k])), 3) for k in "WDUI"}
    # person against machine
    cmp_ = {}
    for kind in "WUI":
        rs = [r for r in para if r["kind"] == kind and r["w"] == r["w"]]
        for label, sel in (("machine", lambda r: r["person"] == 0), ("one side by a person", lambda r: r["person"] == 1),
                           ("both sides by a person", lambda r: r["person"] == 2)):
            s = [r for r in rs if sel(r)]
            if s:
                cmp_[f"{kind} {label}"] = {"n": len(s), "pages": len({r['page'] for r in s}),
                                           "middle width": ranged(med(), s), "spread 25-75": pct([r["w"] for r in s], (25, 75)),
                                           "letter height px": pct([r["h"] for r in s], (50,))[0]}
    out["person against machine"] = cmp_
    # same two signs: person width less the machine's middle width for that pair of signs
    for kind in "WI":
        rs = [r for r in para if r["kind"] == kind and r["w"] == r["w"]]
        mach = defaultdict(list)
        for r in rs:
            if r["person"] == 0:
                mach[(r["left"], r["right"])].append(r["w"])
        mm = {p: float(np.median(v)) for p, v in mach.items() if len(v) >= 10}
        pers = [dict(r, d=r["w"] - mm[(r["left"], r["right"])]) for r in rs
                if r["person"] == (2 if kind == "I" else r["person"]) and r["person"] > 0 and (r["left"], r["right"]) in mm]
        ownm = [r["w"] - mm[(r["left"], r["right"])] for r in rs if r["person"] == 0 and (r["left"], r["right"]) in mm]
        if pers:
            d = np.array([r["d"] for r in pers])
            sd_p = 1.4826 * float(np.median(np.abs(d - np.median(d))))
            sd_m = 1.4826 * float(np.median(np.abs(np.array(ownm) - np.median(ownm))))
            out[f"{kind}: person less machine, same two signs"] = {
                "n": len(pers), "middle difference": ranged(med("d"), pers),
                "spread (robust sd) person": round(sd_p, 3), "spread machine": round(sd_m, 3),
                "extra machine noise": round(float(np.sqrt(max(sd_m ** 2 - sd_p ** 2, 0))), 3)}
    # oddities by trust level
    odd = {}
    for t in ("owner-traced", "owner-answered", "auto-placed", "auto-checked", "auto"):
        ins = [r for r in para if r["kind"] == "I" and r["trust_a"] == t]
        ws = [r for r in para if r["kind"] == "W" and r["trust_a"] == t and r["trust_b"] == t]
        if ins:
            odd[t] = {"inside gaps": len(ins),
                      "share with no width": round(float(np.mean([r["g1"] != r["g1"] for r in ins])), 3),
                      "share overlapping (under -0.2)": round(float(np.mean([r["g1"] < -0.2 for r in ins])), 3),
                      "share as wide as a word space (over 1.0)": round(float(np.mean([r["g1"] > 1.0 for r in ins])), 3),
                      "inside middle": round(float(np.nanmedian([r["g1"] for r in ins])), 3),
                      "word gaps": len(ws),
                      "word gap middle": round(float(np.nanmedian([r["g1"] for r in ws])), 3) if ws else None,
                      "word gaps under 0.3": round(float(np.mean([r["g1"] < 0.3 for r in ws])), 3) if ws else None}
    out["by trust level"] = odd
    # boxes: could a box edge make a gap?
    words = map_words(half_leaves("explore") if which == "explore" else half_leaves_quiet(which))
    past, at_edge, n = 0, 0, 0
    for r in words.values():
        if r["ink_x1"] and r["box_x1"]:
            n += 1
            d1, d0 = int(r["ink_x1"]) - int(r["box_x1"]), int(r["ink_x0"]) - int(r["box_x0"])
            past += (d1 > 0) + (d0 < 0)
            at_edge += (d1 == 0) + (d0 == 0)
    touch, strip_ink, m = 0, 0, 0
    for r in para:
        if r["kind"] != "W":
            continue
        a, b = words.get(r["word_a"]), words.get(r["word_b"])
        if not a or not b or not a["box_x1"] or not b["box_x0"] or not a["ink_x1"]:
            continue
        m += 1
        gap = int(b["box_x0"]) - int(a["box_x1"])
        touch += gap <= 0
        strip_ink += gap > 0 and (int(a["ink_x1"]) > int(a["box_x1"]) or int(b["ink_x0"]) < int(b["box_x0"]))
    out["boxes"] = {"word sides": 2 * n, "share of sides where ink goes past its box": round(past / (2 * n), 3),
                    "share of sides where ink stops exactly on the box edge": round(at_edge / (2 * n), 3),
                    "sure spaces": m, "share where the two boxes touch or overlap": round(touch / m, 3),
                    "share where boxes are apart and ink reaches into the strip between": round(strip_ink / m, 3)}
    ws = [r for r in para if r["kind"] == "W" and r["g1"] == r["g1"]]
    out["stray ink"] = {"sure space, middle width, letter ink only": round(float(np.median([r["g1"] for r in ws])), 3),
                        "with stray ink counted": round(float(np.nanmedian([r["g1s"] for r in ws])), 3),
                        "share narrowed by more than 0.3": round(float(np.mean([r["g1"] - r["g1s"] > 0.3 for r in ws])), 3)}
    return out


def half_leaves_quiet(which):
    """The leaves of a half, without writing the access log again (gaps.py already wrote it)."""
    return set(json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))[which])


# ---------- 2 and 3. sizes ----------

def sizes(para, cut=None):
    out = {}
    for lang in ("all", "B", "A"):
        rs = [r for r in para if lang == "all" or r["language"] == lang]
        t = {}
        for kind, name in (("I", "inside a word"), ("U", "unsure space"), ("W", "sure space"), ("D", "drawing")):
            s = [r for r in rs if r["kind"] == kind]
            t[name] = {"n": len(s)}
            for way in ("g1", "g2", "g4", "g3"):
                t[name][way] = ranged(med(way), [r for r in s if r[way] == r[way]])
            t[name]["g1 spread 10-25-50-75-90"] = pct([r["g1"] for r in s])
        out[lang] = t
    allr = [r for r in para if r["kind"] in "IUW" and r["w"] == r["w"]]
    ins = np.array([r["w"] for r in allr if r["kind"] == "I"])
    sure = np.array([r["w"] for r in allr if r["kind"] == "W"])
    uns = np.array([r["w"] for r in allr if r["kind"] == "U"])
    if cut is None:                                   # the cut-off that best tells inside gaps from sure spaces
        grid = np.arange(0.2, 1.6, 0.01)
        err = [(ins >= t).mean() + (sure < t).mean() for t in grid]
        cut = round(float(grid[int(np.argmin(err))]), 2)
    hist = np.histogram(np.concatenate([ins, sure, uns]), bins=np.arange(LOW, HIGH + 0.01, 0.1))
    out["cut-off between the two sizes"] = cut
    out["inside gaps at or over the cut-off"] = ranged(lambda rs: float(np.mean([r["w"] >= cut for r in rs])),
                                                        [r for r in allr if r["kind"] == "I"])
    out["sure spaces under the cut-off"] = ranged(lambda rs: float(np.mean([r["w"] < cut for r in rs])),
                                                  [r for r in allr if r["kind"] == "W"])
    out["unsure spaces at or over the cut-off"] = ranged(lambda rs: float(np.mean([r["w"] >= cut for r in rs])),
                                                         [r for r in allr if r["kind"] == "U"])
    lo_peak = np.median(ins)
    hi_peak = np.median(sure)
    out["unsure spaces: place between the two sizes (0 = inside, 1 = sure)"] = ranged(
        lambda rs: (np.median([r["w"] for r in rs if r["kind"] == "U"]) - np.median([r["w"] for r in rs if r["kind"] == "I"]))
        / (np.median([r["w"] for r in rs if r["kind"] == "W"]) - np.median([r["w"] for r in rs if r["kind"] == "I"])), allr)
    out["unsure spaces wider than the middle sure space"] = round(float((uns > hi_peak).mean()), 3)
    out["unsure spaces narrower than the middle inside gap"] = round(float((uns < lo_peak).mean()), 3)
    out["histogram"] = {"edges": [round(float(x), 1) for x in hist[1]], "all": hist[0].tolist(),
                        "inside": np.histogram(ins, hist[1])[0].tolist(), "unsure": np.histogram(uns, hist[1])[0].tolist(),
                        "sure": np.histogram(sure, hist[1])[0].tolist()}
    return out, cut


def told_by_signs(para):
    """How much of the width of a sure space the two signs explain; and what else does."""
    ws = [r for r in para if r["kind"] == "W" and r["w"] == r["w"]]
    pages = sorted({r["page"] for r in ws})
    fold = {p: i % 2 for i, p in enumerate(pages)}
    out = {}

    def held_out_share(keyf, min_n=1):
        """Share of the spread explained by group means learned on the other half of the pages."""
        tot, left = 0.0, 0.0
        for f in (0, 1):
            train = [r for r in ws if fold[r["page"]] != f]
            test = [r for r in ws if fold[r["page"]] == f]
            mu = float(np.mean([r["w"] for r in train]))
            g = defaultdict(list)
            for r in train:
                g[keyf(r)].append(r["w"])
            m = {k: (np.sum(v) + 5 * mu) / (len(v) + 5) for k, v in g.items()}     # pulled a little to the mean
            for r in test:
                tot += (r["w"] - mu) ** 2
                left += (r["w"] - m.get(keyf(r), mu)) ** 2
        return round(1 - left / tot, 3)

    out["share of the spread of sure-space widths explained, learned on other pages"] = {
        "left sign": held_out_share(lambda r: r["left"]), "right sign": held_out_share(lambda r: r["right"]),
        "the two signs together": held_out_share(lambda r: (r["left"], r["right"]))}
    # within the same data (not held out): page, line
    add_resid(ws)
    res = np.array([r["res"] for r in ws])
    tot = float(((res - res.mean()) ** 2).sum())

    def within(keyf):
        g = defaultdict(list)
        for r in ws:
            g[keyf(r)].append(r["res"])
        k = len(g)
        left = sum(((np.array(v) - np.mean(v)) ** 2).sum() for v in g.values())
        n = len(ws)
        return round(1 - (left / (n - k)) / (tot / (n - 1)), 3)                      # adjusted for group count

    out["after the two signs: share explained by the page (adjusted)"] = within(lambda r: r["page"])
    out["after the two signs: share explained by the line (adjusted)"] = within(lambda r: (r["page"], r["line"]))
    by = {(r["page"], r["line"], r["word_index"]): r for r in ws}
    pairs = [(r["res"], by[(r["page"], r["line"], r["word_index"] + 1)]["res"]) for r in ws
             if (r["page"], r["line"], r["word_index"] + 1) in by]
    x = np.array(pairs)
    out["after the two signs: likeness of one gap to the next in the line (correlation)"] = round(float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]), 3)
    out["left sign effects (n over 30)"] = sign_effects(ws, "left")
    out["right sign effects (n over 30)"] = sign_effects(ws, "right")
    # a space or not, from the two signs alone (all boundaries): share guessed right, learned on other pages
    allb = [r for r in para if r["kind"] in "IUW"]
    good, n = 0, 0
    pg = sorted({r["page"] for r in allb})
    fo = {p: i % 2 for i, p in enumerate(pg)}
    for f in (0, 1):
        c = defaultdict(lambda: [0, 0])
        for r in allb:
            if fo[r["page"]] != f:
                c[(r["left"], r["right"])][r["kind"] != "I"] += 1
        for r in allb:
            if fo[r["page"]] == f:
                v = c.get((r["left"], r["right"]), [1, 0])
                good += (v[1] > v[0]) == (r["kind"] != "I")
                n += 1
    out["space or no space, guessed from the two signs alone: share right"] = round(good / n, 3)
    return out


def sign_effects(ws, side):
    mu, a, b = shape_model(ws)
    eff = a if side == "left" else b
    n = Counter(r[side] for r in ws)
    return {k: [round(v, 2), n[k]] for k, v in sorted(eff.items(), key=lambda t: t[1]) if n[k] > 30}


# ---------- 4. where the two groups sit ----------

def groups(para, lang, rng):
    ws = [r for r in para if r["kind"] == "W" and r["w"] == r["w"] and (lang == "all" or r["language"] == lang)]
    if len(ws) < 200:
        return {}
    add_resid(ws)
    out = {"sure spaces": len(ws), "middle width of all sure spaces": ranged(med(), ws)}
    table = {}
    for p in PAIRS:
        s = [r for r in ws if (r["left"], r["right"]) == p]
        same_right = [r for r in ws if r["right"] == p[1]]
        same_left = [r for r in ws if r["left"] == p[0]]

        def less_right(rows):
            a = [r["w"] for r in rows if r["left"] == p[0]]
            b = [r["w"] for r in rows if r["left"] != p[0]]
            return float(np.median(a) - np.median(b)) if a and b else float("nan")

        def less_left(rows):
            a = [r["w"] for r in rows if r["right"] == p[1]]
            b = [r["w"] for r in rows if r["right"] != p[1]]
            return float(np.median(a) - np.median(b)) if a and b else float("nan")

        ins = [r["w"] for r in para if r["kind"] == "I" and (r["left"], r["right"]) == p and r["w"] == r["w"]
               and (lang == "all" or r["language"] == lang)]
        uns = [r["w"] for r in para if r["kind"] == "U" and (r["left"], r["right"]) == p and r["w"] == r["w"]
               and (lang == "all" or r["language"] == lang)]
        table[" ".join(p)] = {
            "n at sure spaces": len(s), "middle width": ranged(med(), s),
            "less all sure spaces": ranged(lambda rows: float(np.median([r["w"] for r in rows if (r["left"], r["right"]) == p])
                                                              - np.median([r["w"] for r in rows])), ws),
            "less the same second sign after other signs": ranged(less_right, same_right),
            "less the same first sign before other signs": ranged(less_left, same_left),
            "shapes held still (both)": ranged(med("res"), s),
            "share under 0.8": round(float(np.mean([r["w"] < 0.8 for r in s])), 3) if s else None,
            "same pair inside words": {"n": len(ins), "25-50-75": pct(ins, (25, 50, 75))},
            "same pair at unsure spaces": {"n": len(uns), "25-50-75": pct(uns, (25, 50, 75))},
            "at sure spaces 25-50-75": pct([r["w"] for r in s], (25, 50, 75))}
    out["pairs"] = table
    for name, grp in (("group 1 (y then q)", GROUP1), ("group 2 (r-a, s-a, l-k, o-l)", GROUP2)):
        out[name + ": shapes held still"] = ranged(
            lambda rows: float(np.median([r["res"] for r in rows if (r["left"], r["right"]) in grp])), ws)
        out[name + ": less all sure spaces"] = ranged(
            lambda rows: float(np.median([r["w"] for r in rows if (r["left"], r["right"]) in grp]) - np.median([r["w"] for r in rows])), ws)
    # the tie by width
    pm = defaultdict(list)
    for r in ws:
        pm[r["page"]].append(r["res"])
    pm = {k: float(np.median(v)) for k, v in pm.items()}
    for r in ws:
        r["resp"] = r["res"] - pm[r["page"]]
    for key, label in (("w", "raw width"), ("res", "shapes held still"), ("resp", "shapes and page held still")):
        v = np.array([r[key] for r in ws])
        q = np.quantile(v, [0, .2, .4, .6, .8, 1])
        fifths = []
        for i in range(5):
            s = [r for r, x in zip(ws, v) if q[i] <= x <= q[i + 1]]
            c = Counter((r["left"], r["right"]) for r in s)
            cl, cr = Counter(r["left"] for r in s), Counter(r["right"] for r in s)
            fifths.append({"from": round(float(q[i]), 2), "to": round(float(q[i + 1]), 2), "n": len(s),
                           "tie": round(tie_excess(s, rng), 3),
                           "seen against chance": {" ".join(p): [c[p], round(cl[p[0]] * cr[p[1]] / len(s), 1)] for p in PAIRS}})
        out[f"tie by fifths of width, {label}"] = fifths

        def drop(rows, key=key):
            x = np.array([r[key] for r in rows])
            m = np.median(x)
            r2 = np.random.default_rng(5)
            return tie_excess([r for r, t in zip(rows, x) if t <= m], r2, 10) - tie_excess([r for r, t in zip(rows, x) if t > m], r2, 10)
        out[f"tie in the narrower half less the wider half, {label}"] = ranged(drop, ws)

    def ratio_drop(rows, p):
        x = np.array([r["res"] for r in rows])
        m = np.median(x)
        vals = []
        for s in ([r for r, t in zip(rows, x) if t <= m], [r for r, t in zip(rows, x) if t > m]):
            c = sum((r["left"], r["right"]) == p for r in s)
            e = sum(r["left"] == p[0] for r in s) * sum(r["right"] == p[1] for r in s) / len(s)
            vals.append(c / e if e else float("nan"))
        return vals[0] - vals[1]
    out["seen-over-chance, narrower half less wider half (shapes held still)"] = {
        " ".join(p): ranged(lambda rows, p=p: ratio_drop(rows, p), ws) for p in PAIRS}
    return out


# ---------- 5. word breaks by measured width ----------

def word_strings(which):
    """word id -> (joined word, its pieces at unsure spaces), from the typed text."""
    leaves = half_leaves_quiet(which)
    out = {}
    j = {p.name: p for p in load(commas="join") if p.leaf in leaves}
    s = {p.name: p for p in load(commas="split") if p.leaf in leaves}
    for name, page in j.items():
        for lj, ls in zip(page.lines, s[name].lines):
            k = 0
            for i, w in enumerate(lj.words):
                parts, got = [], ""
                while got != w:
                    parts.append(ls.words[k])
                    got += ls.words[k]
                    k += 1
                out[f"{name}.{lj.number}.w{i + 1}"] = (w, parts)
    return out


def runs_of(para):
    """Stretches of a line where every boundary is known: list of (page, [first sign, (row, sign), ...])."""
    lines = defaultdict(list)
    for r in para:
        lines[(r["page"], r["line"])].append(r)
    runs = []
    for (page, _), rs in lines.items():
        rs.sort(key=lambda r: r["seq"])
        cur = None
        for r in rs:
            if cur is None:
                cur = [page, r["language"], [r["left"]], []]
            if r["kind"] in ("M", "MD"):
                if len(cur[3]):
                    runs.append(cur)
                cur = None
                continue
            cur[2].append(r["right"])
            cur[3].append(r)
        if cur is not None and len(cur[3]):
            runs.append(cur)
    return runs


def segment(runs, rule):
    """rule(row) -> "" (no break), "." (space) or "-" (drawing). Returns rows for measures.Text."""
    page_ids, rows = {}, []
    for page, lang, signs, bounds in runs:
        words, gaps, cur = [], [], signs[0]
        for sign, r in zip(signs[1:], bounds):
            b = rule(r)
            if b:
                words.append(cur)
                gaps.append(b)
                cur = sign
            else:
                cur += sign
        words.append(cur)
        rows.append((page_ids.setdefault(page, len(page_ids)), words, gaps, False))
    return rows


def text_numbers(rows, seed=0, n=20):
    t = Text(rows, glyphs)
    rng = np.random.default_rng(seed)
    w = t.word
    m3 = t.raw_m3(w) - float(np.mean([t.raw_m3(t.shuffle_page(rng)) for _ in range(n)]))
    m6 = t.raw_m6(w) - float(np.mean([t.raw_m6(t.shuffle_page(rng)) for _ in range(n)]))
    length = float(sum(len(s) * f for s, f in zip(t.spell, t.freq)) / t.n)
    return {"words": int(t.n), "different words": len(t.vocab), "signs in a word": round(length, 2),
            "tie (M3)": round(float(m3), 3), "split words (M6)": round(float(m6), 3),
            "split words, before taking chance off": round(float(t.raw_m6(w)), 3),
            "words seen once (M8)": round(t.m8(), 3),
            "one-sign words": round(float(np.mean([len(t.spell[i]) == 1 for i in w])), 3)}


def seen_again(rows):
    c = Counter(w for _, words, _, _ in rows for w in words)
    n = sum(c.values())
    return round(sum(v for v in c.values() if v > 1) / n, 3)


def text_ranges(runs, rule, seed=0):
    """Ranges for the tie and split words, leaving out groups of pages."""
    pages = [r[0] for r in runs]
    b = blocks_of(pages)
    outs = defaultdict(list)
    for g in np.unique(b):
        rows = segment([r for r, x in zip(runs, b) if x != g], rule)
        t = Text(rows, glyphs)
        rng = np.random.default_rng(seed)
        outs["tie (M3)"].append(t.raw_m3(t.word) - np.mean([t.raw_m3(t.shuffle_page(rng)) for _ in range(8)]))
        outs["split words (M6)"].append(t.raw_m6(t.word) - np.mean([t.raw_m6(t.shuffle_page(rng)) for _ in range(8)]))
    out = {}
    for k, v in outs.items():
        v = np.array(v)
        n = len(v)
        out[k + " standard error"] = round(float(np.sqrt((n - 1) / n * ((v - v.mean()) ** 2).sum())), 4)
    return out


def rules():
    def typist_split(r):
        return "-" if r["kind"] == "D" else "." if r["kind"] in ("W", "U", "XU") else ""

    def typist_join(r):
        return "-" if r["kind"] == "D" else "." if r["kind"] == "W" else ""

    def by_width(cut, way="w"):
        def rule(r):
            if r["kind"] == "D":
                return "-"
            if r["kind"] in ("X", "XU"):
                return ""
            v = r[way]
            if v != v:
                return "." if r["kind"] == "W" else ""
            return "." if v >= cut else ""
        return rule

    def join_narrow(cut):
        """The typist's breaks, but a space narrower than the cut-off is joined. Inside-word places stay unbroken."""
        def rule(r):
            if r["kind"] == "D":
                return "-"
            if r["kind"] == "XU":
                return "."
            if r["kind"] in ("W", "U"):
                return "" if r["w"] < cut else "."        # no width counts as wide
            return ""
        return rule

    def join_random(share, seed=3):
        """The typist's breaks, with this share of the spaces joined at random: the fair comparison."""
        rng = np.random.default_rng(seed)
        memo = {}

        def rule(r):
            if r["kind"] == "D":
                return "-"
            if r["kind"] == "XU":
                return "."
            if r["kind"] in ("W", "U"):
                k = (r["page"], r["line"], r["seq"])
                if k not in memo:
                    memo[k] = rng.random() < share
                return "" if memo[k] else "."
            return ""
        return rule
    return typist_split, typist_join, by_width, join_narrow, join_random


def breaks(para, which, lang, with_ranges=True):
    runs = [r for r in runs_of(para) if lang == "all" or r[1] == lang]
    typist_split, typist_join, by_width, join_narrow, join_random = rules()
    out = {"stretches of line used": len(runs)}
    spaces = [r for run in runs for r in run[3] if r["kind"] in "UW"]
    todo = [("typist, unsure spaces as spaces", typist_split), ("typist, unsure spaces joined", typist_join)]
    todo += [(f"measured width, cut-off {c}", by_width(c)) for c in CUTS]
    todo += [(f"measured edge-to-edge width (g2), cut-off {c}", by_width(c, "g2")) for c in (0.5, 0.8)]
    for c in (0.6, 0.8, 1.0, 1.2, 1.5):
        share = float(np.mean([r["w"] < c for r in spaces]))
        todo.append((f"typist's spaces, joined where narrower than {c}", join_narrow(c)))
        todo.append((f"typist's spaces, the same share ({share:.3f}) joined at random", join_random(share)))
    for name, rule in todo:
        rows = segment(runs, rule)
        d = text_numbers(rows)
        if with_ranges:
            d.update(text_ranges(runs, rule))
        # how the measured breaks agree with the typist
        b = [r for run in runs for r in run[3] if r["kind"] in "IUW"]
        d["share of words (copies counted) seen more than once"] = seen_again(rows)
        d["inside-word places made a break"] = round(float(np.mean([rule(r) != "" for r in b if r["kind"] == "I"])), 3)
        d["sure spaces kept as a break"] = round(float(np.mean([rule(r) != "" for r in b if r["kind"] == "W"])), 3)
        d["unsure spaces made a break"] = round(float(np.mean([rule(r) != "" for r in b if r["kind"] == "U"])), 3)
        out[name] = d
    return out


def split_words_and_width(para, which, lang):
    """Do neighbours whose joined spelling is also a word sit at narrower gaps?"""
    names = word_strings(which)
    vocab = set()
    for w, parts in names.values():
        vocab.update(parts)
    ws = [r for r in para if r["kind"] == "W" and r["w"] == r["w"] and (lang == "all" or r["language"] == lang)]
    add_resid(ws)
    for r in ws:
        a, b = names[r["word_a"]][1][-1], names[r["word_b"]][1][0]
        r["splitlike"] = (a + b) in vocab
    us = [r for r in para if r["kind"] == "U" and r["w"] == r["w"] and (lang == "all" or r["language"] == lang)]
    out = {"sure spaces": len(ws), "of them, the two words joined are also a word": int(sum(r["splitlike"] for r in ws)),
           "middle width, joined is a word": ranged(med(), [r for r in ws if r["splitlike"]]),
           "middle width, joined is not a word": ranged(med(), [r for r in ws if not r["splitlike"]]),
           "difference": ranged(lambda rows: float(np.median([r["w"] for r in rows if r["splitlike"]])
                                                    - np.median([r["w"] for r in rows if not r["splitlike"]])), ws),
           "difference, shapes held still": ranged(lambda rows: float(np.median([r["res"] for r in rows if r["splitlike"]])
                                                                      - np.median([r["res"] for r in rows if not r["splitlike"]])), ws)}
    v = np.array([r["w"] for r in ws])
    q = np.quantile(v, [0, .2, .4, .6, .8, 1])
    out["share where joined is a word, by fifths of width (narrow to wide)"] = [
        round(float(np.mean([r["splitlike"] for r, x in zip(ws, v) if q[i] <= x <= q[i + 1]])), 3) for i in range(5)]
    v = np.array([r["res"] for r in ws])
    q = np.quantile(v, [0, .2, .4, .6, .8, 1])
    out["the same, shapes held still"] = [
        round(float(np.mean([r["splitlike"] for r, x in zip(ws, v) if q[i] <= x <= q[i + 1]])), 3) for i in range(5)]
    out["share under 0.8 wide: joined is a word / is not"] = [
        round(float(np.mean([r["w"] < 0.8 for r in ws if r["splitlike"]])), 3),
        round(float(np.mean([r["w"] < 0.8 for r in ws if not r["splitlike"]])), 3)]
    out["unsure spaces"] = len(us)
    hit = 0
    for r in us:
        parts = names[r["word_a"]][1]
        sizes_, pos, at = [len(glyphs(x)) for x in parts], 0, None
        for i, k in enumerate(sizes_[:-1]):
            pos += k
            if pos == r["cut"]:
                at = i
        if at is not None:
            hit += (parts[at] + parts[at + 1]) in vocab
    out["unsure spaces where the two pieces joined are also a word"] = round(hit / max(len(us), 1), 3)
    out["sure spaces where the two words joined are also a word"] = round(float(np.mean([r["splitlike"] for r in ws])), 3)
    return out


# ---------- 6. squeezing ----------

def squeeze(para, lang, rng):
    ws = [r for r in para if r["kind"] == "W" and r["w"] == r["w"] and (lang == "all" or r["language"] == lang)]
    if len(ws) < 200:
        return {}
    add_resid(ws)
    out = {}
    for r in ws:
        r["from_end"] = r["words_in_line"] - 1 - r["word_index"]          # 1 = the last gap of the line
        x0, x1 = num(r["line_x0"]), num(r["line_x1"])
        r["frac"] = (num(r["x"]) - x0) / (x1 - x0) if x1 > x0 else float("nan")
    long_ = [r for r in ws if r["words_in_line"] >= 6]
    out["by gaps from the line end (1 = last), raw and shapes held still"] = {
        str(k) if k < 5 else "5 or more": [ranged(med(), [r for r in long_ if (r["from_end"] == k if k < 5 else r["from_end"] >= 5)]),
                                           ranged(med("res"), [r for r in long_ if (r["from_end"] == k if k < 5 else r["from_end"] >= 5)])]
        for k in (1, 2, 3, 4, 5)}
    out["by gaps from the line start (1 = first)"] = {
        str(k) if k < 4 else "4 or more": ranged(med("res"), [r for r in long_ if (r["word_index"] + 1 == k if k < 4 else r["word_index"] + 1 >= 4)])
        for k in (1, 2, 3, 4)}
    out["last gap less the middle gaps (shapes held still)"] = ranged(
        lambda rows: float(np.median([r["res"] for r in rows if r["from_end"] == 1])
                           - np.median([r["res"] for r in rows if r["from_end"] >= 3 and r["word_index"] >= 2])), long_)
    out["last tenth of the line's width less the rest (shapes held still)"] = ranged(
        lambda rows: float(np.median([r["res"] for r in rows if r["frac"] > 0.9]) - np.median([r["res"] for r in rows if r["frac"] <= 0.9])), long_)
    # letter size near the line end
    out["small-letter height: no test (one height is used for a whole line)"] = True
    # next to a drawing
    draw = {(r["page"], r["line"], r["word_index"]) for r in para if r["kind"] in ("D", "MD")}
    for r in ws:
        k = (r["page"], r["line"])
        r["by_drawing"] = (k + (r["word_index"] + 1,) in draw) or (k + (r["word_index"] - 1,) in draw)
        r["drawing_line"] = bool(int(r["next_drawing"] or 0) or int(r["prev_drawing"] or 0))
    nxt = [r for r in ws if r["by_drawing"]]
    out["sure spaces next to a drawing"] = len(nxt)
    out["next to a drawing less all others (shapes held still)"] = ranged(
        lambda rows: float(np.median([r["res"] for r in rows if r["by_drawing"]]) - np.median([r["res"] for r in rows if not r["by_drawing"]]))
        if any(r["by_drawing"] for r in rows) else float("nan"), ws)
    out["in a line with a drawing less other lines (shapes held still)"] = ranged(
        lambda rows: float(np.median([r["res"] for r in rows if r["drawing_line"]]) - np.median([r["res"] for r in rows if not r["drawing_line"]]))
        if any(r["drawing_line"] for r in rows) else float("nan"), ws)
    # inside-word gaps near the line end
    ins = [r for r in para if r["kind"] == "I" and r["w"] == r["w"] and (lang == "all" or r["language"] == lang) and r["words_in_line"] >= 6]
    out["inside-word gaps: last word of the line less other words"] = ranged(
        lambda rows: float(np.median([r["w"] for r in rows if r["word_index"] == r["words_in_line"] - 1])
                           - np.median([r["w"] for r in rows if r["word_index"] < r["words_in_line"] - 1])), ins)
    # does it change the main result? leave out the last two gaps of each line and lines with drawings
    calm = [r for r in ws if r["from_end"] >= 3 and not r["drawing_line"]]
    add_resid(calm, name="res2")

    def drop(rows):
        x = np.array([r["res2"] for r in rows])
        m = np.median(x)
        r2 = np.random.default_rng(5)
        return tie_excess([r for r, t in zip(rows, x) if t <= m], r2, 10) - tie_excess([r for r, t in zip(rows, x) if t > m], r2, 10)
    out["away from line ends and drawings: gaps used"] = len(calm)
    out["away from line ends and drawings: tie in the narrower half less the wider half"] = ranged(drop, calm)
    out["away from line ends and drawings: y then q, shapes held still"] = ranged(
        med("res2"), [r for r in calm if (r["left"], r["right"]) == ("y", "q")])
    out["away from line ends and drawings: group 2, shapes held still"] = ranged(
        med("res2"), [r for r in calm if (r["left"], r["right"]) in GROUP2])
    return out


def run(which):
    rows = read(which)
    para = [r for r in rows if r["para"]]
    rng = np.random.default_rng(0)
    out = {"half": which, "credit": "Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0)",
           "pages": len({r["page"] for r in para}), "data": data_check(which, rows)}
    cut = None
    if which == "check":
        cut = json.loads((ROOT / "results/gaps_explore.json").read_text(encoding="utf-8"))["sizes"]["cut-off between the two sizes"]
    out["sizes"], cut = sizes(para, cut)
    out["told by the signs"] = told_by_signs(para)
    out["groups"] = {lang: groups(para, lang, rng) for lang in ("B", "A")}
    out["breaks"] = {lang: breaks(para, which, lang) for lang in ("B", "A")}
    out["split words and width"] = {lang: split_words_and_width(para, which, lang) for lang in ("B", "A")}
    out["squeeze"] = {lang: squeeze(para, lang, rng) for lang in ("B", "A", "all")}
    path = ROOT / f"results/gaps_{which}.json"
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("written", path)


if __name__ == "__main__":
    run(sys.argv[1])
