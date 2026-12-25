"""Follow-up 9: what makes a line avoid the first sign of the line above? Shared tools. New file.

    from linestarts_common import Lines, pairs, expect_same, report

Only loader.load() is used for the words, so the held-back leaves are never loaded. One extra thing is read
from the typed file by program: the mark that says whether a line carries on from the line before it
("+"), starts a new unit ("@", "*") or carries on after a drawing ("="). Lines of held-back leaves are
skipped there before anything is kept.

Words used in this file
  pair       a line and the line `lag` below it in the same paragraph, the paragraph's first line left out
  seen       share of pairs where the two lines have the same value (for example the same first sign)
  expected   that share with no habit between the lines, worked out pair by pair (see expect_same)
  shortfall  expected less seen
  ratio      seen divided by expected
"""
import csv
import json

import numpy as np

from loader import IT, LOCUS, ROOT, ZL, glyphs, held_back_leaves, leaf_of, load

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
import os
from pathlib import Path as _P
MAP = _P(os.environ.get("VOYNICH_GAPS", _P(__file__).resolve().parent.parent.parent / "voynich-gaps" / "open"))
SHUFFLES = 2000
TALL = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
FAMILY = {"k": "tall", "t": "tall", "p": "tall", "f": "tall", "ch": "bench", "sh": "bench",
          "ckh": "tall bench", "cth": "tall bench", "cph": "tall bench", "cfh": "tall bench",
          "o": "round", "a": "round", "y": "round", "d": "d s", "s": "d s", "l": "l r", "r": "l r", "q": "q"}
SMALL = set("aoeci")


def half_of():
    """leaf -> "first" or "second" (the two halves of the open leaves)."""
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    held = held_back_leaves()
    assert not (set(split["explore"]) | set(split["check"])) & held
    out = {leaf: "first" for leaf in split["explore"]}
    out.update({leaf: "second" for leaf in split["check"]})
    return out


def line_marks(path=ZL):
    """(page, line number) -> the mark after the comma in the line's label. Held-back leaves are skipped."""
    held = held_back_leaves()
    out = {}
    for raw in path.read_text(encoding="latin-1").splitlines():
        m = LOCUS.match(raw)
        if m and leaf_of(m.group(1)) not in held:
            out[(m.group(1), m.group(2))] = m.group(3)
    return out


def codes(values):
    """Any list of labels -> whole numbers 0, 1, 2 ..."""
    ids = {}
    return np.array([ids.setdefault(v, len(ids)) for v in values], dtype=np.int64), list(ids)


class Lines:
    """One row per paragraph line of the open leaves (or of any text given as pages -> paragraphs -> lines).

    From the book:   Lines()                      the Zandbergen-Landini copy, paragraphs as follow-up 6 took them
                     Lines(strict=True)           only plain paragraph lines (P0 that carry on), paragraph broken
                                                  wherever another type of line stood
                     Lines(break_at=("p", "f"))   a paragraph is also broken at a line that starts with p or f
                     Lines(path=IT)               the second typed copy, with the first copy's paragraph starts
    From a text:     Lines(text=[[[line, ...], ...], ...])   pages -> paragraphs -> lines -> words
    """

    def __init__(self, path=ZL, strict=False, break_at=(), commas="split", text=None, signs=glyphs):
        self.signs = signs
        rows = []                      # page index, paragraph, place, words, drawing in the line
        meta = []                      # page name, language, hand, section, half, line number
        if text is not None:
            para = -1
            for pi, page in enumerate(text):
                for paragraph in page:
                    para += 1
                    place = 0
                    for words in paragraph:
                        if not words:
                            continue
                        rows.append((pi, para, place, list(words), False))
                        meta.append((str(pi), "", "", "", "", str(len(rows))))
                        place += 1
        else:
            half = half_of()
            marks = line_marks(path) if strict else {}
            starts = None
            if path != ZL:             # the second copy takes the first copy's paragraph starts where it can
                starts = {(l.page, l.number): l.starts_paragraph for p in load() for l in p.lines}
            self.unmatched = 0
            para = -1
            for pi, p in enumerate(load(path, commas=commas)):
                fresh = True           # the next kept line opens a paragraph
                for l in p.lines:
                    if not l.words:
                        continue
                    plain = l.kind[0] == "P"
                    if strict:
                        plain = l.kind == "P0" and marks.get((p.name, l.number)) in ("+", "@", "*")
                    if not plain:
                        if strict:
                            fresh = True
                        continue
                    new = l.starts_paragraph
                    if starts is not None:
                        if (p.name, l.number) in starts:
                            new = starts[(p.name, l.number)]
                        else:
                            self.unmatched += 1
                    if strict and marks.get((p.name, l.number)) in ("@", "*"):
                        new = True
                    if glyphs(l.words[0])[0] in break_at:
                        new = True
                    if new or fresh:
                        para += 1
                        place = 0
                    fresh = False
                    rows.append((pi, para, place, l.words, "-" in l.gaps))
                    meta.append((p.name, p.language, l.hand or p.hand, p.section, half[p.leaf], l.number))
                    place += 1
        self.n = len(rows)
        self.page = np.array([r[0] for r in rows], dtype=np.int64)
        self.para = np.array([r[1] for r in rows], dtype=np.int64)
        self.place = np.array([r[2] for r in rows], dtype=np.int64)
        self.size = np.bincount(self.para)[self.para] if self.n else np.array([], dtype=np.int64)
        self.words = [[tuple(signs(w)) for w in r[3]] for r in rows]
        self.raw = [r[3] for r in rows]
        self.drawing = np.array([r[4] for r in rows], dtype=bool)
        self.name = np.array([m[0] for m in meta], dtype=object)
        self.language = np.array([m[1] for m in meta], dtype=object)
        self.hand = np.array([m[2] for m in meta], dtype=object)
        self.section = np.array([m[3] for m in meta], dtype=object)
        self.half = np.array([m[4] for m in meta], dtype=object)
        self.number = np.array([m[5] for m in meta], dtype=object)
        # the place on the page, counted in lines, and the lines on the page
        first = np.r_[0, np.flatnonzero(np.diff(self.page)) + 1] if self.n else np.array([], dtype=np.int64)
        start = np.zeros(self.n, dtype=np.int64)
        start[first] = first
        start = np.maximum.accumulate(start)
        self.page_place = np.arange(self.n) - start
        self.page_lines = np.bincount(self.page)[self.page] if self.n else self.page_place
        self.last = self.place == self.size - 1

    # ----- things to compare between two lines -----
    def feature(self, what):
        w = self.words
        if what == "first sign":
            v = [x[0][0] for x in w]
        elif what == "first typed character":
            v = [r[0][0] for r in self.raw]
        elif what == "tall signs lumped":
            v = ["tall" if x[0][0] in TALL else x[0][0] for x in w]
        elif what == "ch and sh lumped":
            v = ["bench" if x[0][0] in ("ch", "sh") else x[0][0] for x in w]
        elif what == "family":
            v = [FAMILY.get(x[0][0], x[0][0]) for x in w]
        elif what == "first two signs":
            v = [x[0][:2] for x in w]
        elif what == "first word":
            v = [x[0] for x in w]
        elif what == "second sign":
            v = [x[0][1] if len(x[0]) > 1 else "(none)" for x in w]
        elif what == "last sign":
            v = [x[-1][-1] for x in w]
        elif what == "second word, first sign":
            v = [x[1][0] if len(x) > 1 else None for x in w]
        elif what == "last word, first sign":
            v = [x[-1][0] if len(x) > 1 else None for x in w]
        elif what == "first word less its first sign":
            v = [x[0][1:] if len(x[0]) > 1 else None for x in w]
        else:
            raise ValueError(what)
        out, names = codes(v)
        missing = np.array([x is None for x in v])
        return out, names, missing


def pairs(L, lag=1, keep=None, skip=1, pair_keep=None):
    """Lines a and b = a + lag of the same paragraph, both at place `skip` or lower down; keep: lines allowed;
    pair_keep(a, b) -> yes/no for each pair."""
    a = np.arange(L.n - lag)
    b = a + lag
    ok = (L.para[a] == L.para[b]) & (L.place[a] >= skip)
    if keep is not None:
        ok &= keep[a] & keep[b]
    a, b = a[ok], b[ok]
    if pair_keep is not None:
        ok = pair_keep(a, b)
        a, b = a[ok], b[ok]
    return a, b


def expect_same(feat, group, a, b, pool=None):
    """For each pair, the chance that the two lines have the same value when the values are shuffled inside
    each group. pool: lines that take part in the shuffle (default: every line that is in some pair).

    Same group, m lines, c of them with value s:   sum over s of c (c - 1) / (m (m - 1))
    Two groups:                                    sum over s of c1 c2 / (m1 m2)
    """
    if pool is None:
        pool = np.zeros(len(feat), dtype=bool)
        pool[a] = True
        pool[b] = True
    g = np.unique(group[pool], return_inverse=True)[1]
    gid = np.full(len(feat), -1, dtype=np.int64)
    gid[pool] = g
    k = int(feat.max()) + 1
    table = np.zeros((g.max() + 1, k))
    np.add.at(table, (g, feat[pool]), 1)
    m = table.sum(1)
    within = (table * (table - 1)).sum(1) / np.maximum(m * (m - 1), 1)
    ga, gb = gid[a], gid[b]
    out = np.where(ga == gb, within[ga], 0.0)
    cross = ga != gb
    if cross.any():
        out[cross] = (table[ga[cross]] * table[gb[cross]]).sum(1) / (m[ga[cross]] * m[gb[cross]])
    return out


def shuffle_inside(feat, group, pool, rng):
    """The values of the pooled lines, shuffled inside each group."""
    idx = np.flatnonzero(pool)
    g = group[idx]
    slots = idx[np.argsort(g, kind="stable")]
    order = idx[np.lexsort((rng.random(len(idx)), g))]
    out = feat.copy()
    out[slots] = feat[order]
    return out


def jack(seen, expected, page):
    """Shortfall and ratio with ranges, leaving out one page at a time. seen, expected: one number a pair."""
    n = len(seen)
    if n == 0:
        nan = float("nan")
        return {"pairs": 0, "seen": nan, "expected": nan, "shortfall": nan, "shortfall range": [nan, nan],
                "ratio": nan, "ratio range": [nan, nan]}
    ids = np.unique(page, return_inverse=True)[1]
    s = np.bincount(ids, weights=seen.astype(float))
    e = np.bincount(ids, weights=expected)
    c = np.bincount(ids).astype(float)
    S, E, N, G = s.sum(), e.sum(), float(n), len(c)
    short = (E - S) / N
    ratio = S / E if E > 0 else float("nan")
    out = {"pairs": int(n), "seen": S / N, "expected": E / N, "shortfall": short, "ratio": ratio}
    if G > 1:
        left = N - c
        ok = left > 0
        sh = (E - e)[ok] / left[ok] - (S - s)[ok] / left[ok]
        with np.errstate(divide="ignore", invalid="ignore"):
            ra = np.where((E - e)[ok] > 0, (S - s)[ok] / (E - e)[ok], np.nan)
        se_s = np.sqrt((G - 1) / G * ((sh - sh.mean()) ** 2).sum())
        se_r = np.sqrt((G - 1) / G * np.nansum((ra - np.nanmean(ra)) ** 2))
        out["shortfall range"] = [short - 1.96 * se_s, short + 1.96 * se_s]
        out["ratio range"] = [ratio - 1.96 * se_r, ratio + 1.96 * se_r]
        seen_rate = (S - s)[ok] / left[ok]
        se_seen = np.sqrt((G - 1) / G * ((seen_rate - seen_rate.mean()) ** 2).sum())
        out["seen range"] = [S / N - 1.96 * se_seen, S / N + 1.96 * se_seen]
    else:
        out["shortfall range"] = out["ratio range"] = out["seen range"] = [float("nan")] * 2
    return out


def entropy(counts):
    c = counts[counts > 0].astype(float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def mi(a, b):
    if len(a) == 0:
        return float("nan")
    kb = int(b.max()) + 1
    joint = np.unique(a * kb + b, return_counts=True)[1]
    return entropy(np.bincount(a)) + entropy(np.bincount(b)) - entropy(joint)


def test(L, feat, lag=1, keep=None, group=None, skip=1, shuffles=SHUFFLES, seed=0, missing=None, select=None,
         tie=False, pair_keep=None):
    """The main test. Values are shuffled inside `group` (default: the paragraph) among the lines that are in
    some pair. select: a yes/no for each line; only pairs whose lower line has yes are counted (the shuffle
    still uses every pair's lines). Returns numbers with ranges, plus how the seen rate stands among shuffles.
    """
    if missing is not None:
        keep = ~missing if keep is None else keep & ~missing
    a, b = pairs(L, lag, keep, skip, pair_keep)
    group = L.para if group is None else group
    pool = np.zeros(L.n, dtype=bool)
    pool[a] = True
    pool[b] = True
    if len(a) == 0:
        return jack(np.array([]), np.array([]), np.array([]))
    exp = expect_same(feat, group, a, b, pool)
    use = np.ones(len(a), dtype=bool) if select is None else select[b]
    seen = feat[a] == feat[b]
    out = jack(seen[use], exp[use], L.page[a][use])
    if shuffles and use.any():
        rng = np.random.default_rng(seed)
        got, ties = np.empty(shuffles), []
        for i in range(shuffles):
            f = shuffle_inside(feat, group, pool, rng)
            same = f[a] == f[b]
            got[i] = same[use].mean()
            if tie:
                d = ~same & use
                ties.append(mi(f[a][d], f[b][d]))
        s = seen[use].mean()
        out["shuffled, middle 95 of 100"] = [float(np.percentile(got, 2.5)), float(np.percentile(got, 97.5))]
        out["shuffled mean"] = float(got.mean())
        out["in spreads"] = float((s - got.mean()) / got.std()) if got.std() > 0 else float("nan")
        out["chance of so few"] = float((1 + (got <= s).sum()) / (shuffles + 1))
        out["chance of so many"] = float((1 + (got >= s).sum()) / (shuffles + 1))
        if tie:
            d = ~seen & use
            ties = np.array(ties)
            t = mi(feat[a][d], feat[b][d])
            out["tie among different-sign pairs, above shuffles"] = float(t - ties.mean())
            out["that tie, shuffled spread"] = float(ties.std())
            out["that tie, chance"] = float((1 + (ties >= t).sum()) / (shuffles + 1))
            full = mi(feat[a][use], feat[b][use])
            out["tie, bits"] = float(full)
    return out


def by_language(L, fn, languages=("A", "B")):
    """Run fn(keep) with the lines of one Currier language at a time; fn gets a yes/no array."""
    return {lang: fn(L.language == lang) for lang in languages}


def short(r):
    """One line of text for a result of test()."""
    if not r or not r.get("pairs"):
        return "no pairs"
    s = "%4d pairs  seen %4.1f%%  expected %4.1f%%  shortfall %+5.1f (%+5.1f to %+5.1f)  ratio %.2f (%.2f to %.2f)" % (
        r["pairs"], 100 * r["seen"], 100 * r["expected"], 100 * r["shortfall"], 100 * r["shortfall range"][0],
        100 * r["shortfall range"][1], r["ratio"], r["ratio range"][0], r["ratio range"][1])
    if "in spreads" in r:
        s += "  %.1f spreads, chance %.4f" % (r["in spreads"], r["chance of so few"])
    return s


def save(name, thing):
    path = RESULTS / name
    path.write_text(json.dumps(thing, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


# ---------- the glyph map: where each line starts on the page ----------

def map_geometry(L_join):
    """For the lines of a Lines(commas="join"): x of the first word's left edge, y of the line start, and the
    page's small-letter height. Also every word's left and right edge. Missing words give nan.

    Uses words.tsv and letters.tsv of the map folder, which holds open leaves only; a held-back leaf there
    stops the program.
    """
    held = held_back_leaves()
    pages = set(L_join.name)
    box, small_y, heights = {}, {}, {}
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("a held-back leaf is in the map folder")
            if r["page"] in pages and r["ink_x0"] not in ("", None):
                try:
                    box[r["word_id"]] = (float(r["ink_x0"]), float(r["ink_x1"]), float(r["ink_y0"]), float(r["ink_y1"]))
                except ValueError:
                    pass
    with (MAP / "letters.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["eva"] in SMALL and r["word_id"] in box:
                page = r["word_id"].split(".")[0]
                try:
                    small_y.setdefault(r["word_id"], []).append(float(r["cy"]))
                    heights.setdefault(page, []).append(float(r["y1"]) - float(r["y0"]))
                except ValueError:
                    pass
    unit = {p: float(np.median(h)) for p, h in heights.items() if len(h) >= 20}
    x0 = np.full(L_join.n, np.nan)
    y = np.full(L_join.n, np.nan)
    u = np.full(L_join.n, np.nan)
    spans = []
    for i in range(L_join.n):
        page, number = L_join.name[i], L_join.number[i]
        row = []
        for k in range(len(L_join.words[i])):
            row.append(box.get(f"{page}.{number}.w{k + 1}"))
        spans.append(row)
        first = f"{page}.{number}.w1"
        if first in box and page in unit:
            x0[i] = box[first][0]
            ys = small_y.get(first) or small_y.get(f"{page}.{number}.w2")
            y[i] = float(np.median(ys)) if ys else (box[first][2] + box[first][3]) / 2
            u[i] = unit[page]
    return x0, y, u, spans
