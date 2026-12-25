"""Independent re-measurement of text statistics (checker's own code).

A text is a flat token array plus fixed index arrays that say which tokens are
neighbours.  Shuffles permute the token array inside groups (line, page, whole
text); the neighbour structure never moves, so drawing gaps, line ends and
paragraph starts stay where they were.
"""
from pathlib import Path
import math
import re
import sys
from collections import Counter

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import load, glyphs, IT  # noqa: E402

LN2 = math.log(2)

GROUP2 = re.compile(r"cth|ckh|cph|cfh|ch|sh|iiin|iin|in|iiir|iir|ir|eee|ee|.", re.S)


def unit_fn(name):
    if name == "glyph":
        return glyphs
    if name in ("eva", "char"):
        return list
    if name == "group2":
        return GROUP2.findall
    raise ValueError(name)


# ---------------------------------------------------------------- loading

def ms_lines(path=None, commas="split"):
    """All open pages with paragraph text, layout order.
    Returns list of pages: dict(name, language, section, hand, lines=[(words, gaps, newpara)])."""
    kw = {"commas": commas}
    if path is not None:
        kw["path"] = path
    out = []
    for p in load(**kw):                       # which="open" (default)
        lines, pending_np = [], False
        for l in p.lines:
            if not l.kind.startswith("P"):
                continue
            if not l.words:
                pending_np = pending_np or l.starts_paragraph
                continue
            lines.append((list(l.words), list(l.gaps), bool(l.starts_paragraph or pending_np)))
            pending_np = False
        if lines:
            if not lines[0][2]:
                lines[0] = (lines[0][0], lines[0][1], True)
            out.append(dict(name=p.name, language=p.language, section=p.section, hand=p.hand, lines=lines))
    return out


def control_lines(name, ms_all):
    """Control text with the manuscript's drawing gaps and paragraph starts laid on it."""
    from make_controls import read_control
    pages = read_control(name)
    assert len(pages) == len(ms_all), (len(pages), len(ms_all))
    out = []
    for cp, mp in zip(pages, ms_all):
        assert len(cp) == len(mp["lines"])
        lines = []
        for cl, (mw, mg, np_) in zip(cp, mp["lines"]):
            assert len(cl) == len(mw)
            lines.append((list(cl), list(mg), np_))
        out.append(dict(mp, lines=lines))
    return out


def plain_gaps(pages):
    """Same pages with every drawing gap turned into an ordinary space (no gaps info)."""
    return [dict(p, lines=[(w, ["."] * len(g), np_) for (w, g, np_) in p["lines"]]) for p in pages]


# ---------------------------------------------------------------- the text object

class Text:
    def __init__(self, pages, unit="glyph"):
        split = unit_fn(unit)
        self.vocab, self.signs_of = {}, []
        tok, line_id, page_id, pos = [], [], [], []
        self.pairs_a, self.pairs_b = [], []          # in-line neighbours (no drawing gap)
        self.le_a, self.le_b = [], []                # line end -> next line start, same paragraph
        self.line_strings = []                       # for letter entropy: chars with ' ' between words
        self.places = []                             # (left sign, right sign, space?) inside lines
        li = 0
        for pi, p in enumerate(pages):
            prev_last = None
            for (words, gaps, newpara) in p["lines"]:
                start = len(tok)
                n = len(words)
                for k, w in enumerate(words):
                    if w not in self.vocab:
                        self.vocab[w] = len(self.signs_of)
                        self.signs_of.append(tuple(split(w)))
                    tok.append(self.vocab[w])
                    line_id.append(li)
                    page_id.append(pi)
                    pos.append(3 if n == 1 else 0 if k == 0 else 2 if k == n - 1 else 1)
                for k in range(n - 1):
                    if gaps[k] != "-":
                        self.pairs_a.append(start + k)
                        self.pairs_b.append(start + k + 1)
                if prev_last is not None and not newpara:
                    self.le_a.append(prev_last)
                    self.le_b.append(start)
                prev_last = len(tok) - 1
                self.line_strings.append(" ".join(words))
                # places between signs (inside words, and across ordinary spaces)
                for k, w in enumerate(words):
                    s = self.signs_of[self.vocab[w]]
                    for x in range(len(s) - 1):
                        self.places.append((s[x], s[x + 1], 0))
                    if k < n - 1 and gaps[k] != "-":
                        nxt = self.signs_of[self.vocab[words[k + 1]]]
                        self.places.append((s[-1], nxt[0], 1))
                li += 1
        self.tok = np.array(tok, dtype=np.int64)
        self.line_id = np.array(line_id)
        self.page_id = np.array(page_id)
        self.pos = np.array(pos)
        for a in ("pairs_a", "pairs_b", "le_a", "le_b"):
            setattr(self, a, np.array(getattr(self, a), dtype=np.int64))
        sign_ids = {}
        self.first = np.array([sign_ids.setdefault(s[0], len(sign_ids)) for s in self.signs_of])
        self.last = np.array([sign_ids.setdefault(s[-1], len(sign_ids)) for s in self.signs_of])
        self.n_signs = len(sign_ids)
        self.keys = [".".join(s) for s in self.signs_of]
        self._nbr = None

    # ---------- shuffles
    def shuffled(self, group, rng):
        g = group
        a = np.argsort(g, kind="stable")
        b = np.lexsort((rng.random(len(g)), g))
        new = self.tok.copy()
        new[a] = self.tok[b]
        return new

    def group(self, kind):
        if kind == "line":
            return self.line_id
        if kind == "page":
            return self.page_id
        if kind == "all":
            return np.zeros(len(self.tok), dtype=np.int64)
        if kind == "page_pos":                      # keep first / middle / last / lone
            return self.page_id * 4 + self.pos
        if kind == "le_first":                      # only next-line-first words move, among themselves
            g = np.arange(len(self.tok)) + 10 ** 7
            g[self.le_b] = self.page_id[self.le_b]
            return g
        raise ValueError(kind)


# ---------------------------------------------------------------- estimators

def entropy_counts(c):
    c = c[c > 0]
    n = c.sum()
    p = c / n
    return float(-(p * np.log2(p)).sum())


def mi(x, y, correct=False):
    """Plug-in mutual information in bits of two int arrays; Miller-Madow if correct."""
    if len(x) == 0:
        return float("nan")
    _, cx = np.unique(x, return_counts=True)
    _, cy = np.unique(y, return_counts=True)
    j = x.astype(np.int64) * (int(y.max()) + 1) + y
    _, cj = np.unique(j, return_counts=True)
    v = entropy_counts(cx) + entropy_counts(cy) - entropy_counts(cj)
    if correct:
        v -= (len(cj) - len(cx) - len(cy) + 1) / (2 * len(x) * LN2)
    return v


def H_of(x, correct=False):
    _, c = np.unique(x, return_counts=True)
    h = entropy_counts(c)
    if correct:
        h += (len(c) - 1) / (2 * len(x) * LN2)
    return h


# ---------------------------------------------------------------- measures on one token array

def m_word_mi(T, tok, correct=False):
    a, b = tok[T.pairs_a], tok[T.pairs_b]
    return mi(a, b, correct)


def m_join(T, tok, correct=False):
    return mi(T.last[tok[T.pairs_a]], T.first[tok[T.pairs_b]], correct)


def m_endings(T, tok, correct=False):
    return mi(T.last[tok[T.pairs_a]], T.last[tok[T.pairs_b]], correct)


def m_le(T, tok, correct=False):
    return mi(T.last[tok[T.le_a]], T.first[tok[T.le_b]], correct)


def m_le_word(T, tok, correct=False):
    return mi(tok[T.le_a], tok[T.le_b], correct)


def m_split(T, tok):
    keys = T.keys
    joined = {keys[a] + "." + keys[b] for a, b in zip(tok[T.pairs_a].tolist(), tok[T.pairs_b].tolist())}
    hit = np.array([k in joined for k in keys])
    return float(hit[tok].mean())


def neighbours(T):
    """int64 codes a*V+b for word types a,b at exactly one sign change apart."""
    if T._nbr is not None:
        return T._nbr
    by_sig = {s: i for i, s in enumerate(T.signs_of)}
    alphabet = sorted({x for s in T.signs_of for x in s})
    V = len(T.signs_of)
    codes = []
    for i, s in enumerate(T.signs_of):
        cand = set()
        L = len(s)
        for k in range(L):
            cand.add(s[:k] + s[k + 1:])
            for c in alphabet:
                if c != s[k]:
                    cand.add(s[:k] + (c,) + s[k + 1:])
        for k in range(L + 1):
            for c in alphabet:
                cand.add(s[:k] + (c,) + s[k:])
        for c in cand:
            j = by_sig.get(c)
            if j is not None and j != i:
                codes.append(i * V + j)
    T._nbr = np.unique(np.array(codes, dtype=np.int64))
    return T._nbr


def m_near(T, tok, window=10):
    nb = neighbours(T)
    V = len(T.signs_of)
    n = len(tok)
    hit = np.zeros(n, dtype=bool)
    for k in range(1, window + 1):
        codes = tok[k:] * V + tok[:-k]
        hit[k:] |= np.isin(codes, nb)
    return float(hit[1:].mean())


def m_hapax(tok):
    _, c = np.unique(tok, return_counts=True)
    return float((c == 1).mean())


def h2_of_lines(lines, correct=False):
    a, b = [], []
    for s in lines:
        a.extend(s[:-1])
        b.extend(s[1:])
    if not a:
        return float("nan")
    ids = {}
    x = np.array([ids.setdefault(c, len(ids)) for c in a])
    y = np.array([ids.setdefault(c, len(ids)) for c in b])
    j = x * len(ids) + y
    hj, hx = H_of(j, correct), H_of(x, correct)
    return hj - hx


def m_space(places, rng=None, correct=False):
    """Share of H(space?) removed by knowing the two signs around the place."""
    ids = {}
    l = np.array([ids.setdefault(p[0], len(ids)) for p in places])
    r = np.array([ids.setdefault(p[1], len(ids)) for p in places])
    s = np.array([p[2] for p in places])
    if rng is not None:
        s = rng.permutation(s)
    ctx = l * len(ids) + r
    hs = H_of(s)
    return mi(ctx, s, correct) / hs


# ---------------------------------------------------------------- all numbers for one text

def measure(pages, unit="glyph", nshuf=50, seed=0, which=None, correct=False):
    T = Text(pages, unit)
    rng = np.random.default_rng(seed)
    which = which or ["h2", "wordmi", "join", "le", "space", "split", "endings", "hapax", "near"]
    res = {"tokens": len(T.tok), "pairs": len(T.pairs_a), "le_pairs": len(T.le_a)}

    def base(fn, kind, n=nshuf):
        g = T.group(kind)
        vals = [fn(T, T.shuffled(g, rng)) for _ in range(n)]
        return float(np.mean(vals)), float(np.std(vals))

    if "h2" in which:
        h = h2_of_lines(T.line_strings, correct)
        sh = []
        for _ in range(nshuf):
            sh.append(h2_of_lines(["".join(rng.permutation(list(s))) for s in T.line_strings], correct))
        res["h2"] = (h, float(np.mean(sh)), float(np.std(sh)))
    if "wordmi" in which:
        Hw = H_of(T.tok)
        v = m_word_mi(T, T.tok, correct)
        b, sd = base(lambda T_, t: m_word_mi(T_, t, correct), "line")
        res["wordmi"] = (v / Hw, b / Hw, sd / Hw)
        res["Hword"] = Hw
    if "join" in which:
        v = m_join(T, T.tok, correct)
        b, sd = base(lambda T_, t: m_join(T_, t, correct), "page")
        res["join"] = (v, b, sd)
    if "le" in which:
        v = m_le(T, T.tok, correct)
        b, sd = base(lambda T_, t: m_le(T_, t, correct), "page")
        res["le"] = (v, b, sd)
    if "space" in which:
        v = m_space(T.places, None, correct)
        sh = [m_space(T.places, rng, correct) for _ in range(min(nshuf, 20))]
        res["space"] = (v, float(np.mean(sh)), float(np.std(sh)))
    if "split" in which:
        v = m_split(T, T.tok)
        b, sd = base(m_split, "page", min(nshuf, 20))
        res["split"] = (v, b, sd)
    if "endings" in which:
        v = m_endings(T, T.tok, correct)
        b, sd = base(lambda T_, t: m_endings(T_, t, correct), "page")
        res["endings"] = (v, b, sd)
    if "hapax" in which:
        res["hapax"] = (m_hapax(T.tok), float("nan"), 0.0)
    if "near" in which:
        v = m_near(T, T.tok)
        b, sd = base(m_near, "all", min(nshuf, 20))
        res["near"] = (v, b, sd)
    return res, T


def fmt(res, keys=("h2", "wordmi", "join", "le", "space", "split", "endings", "hapax", "near")):
    out = []
    for k in keys:
        if k in res:
            v, b, sd = res[k]
            out.append(f"{k}={v:.4f} (base {b:.4f}, ex {v - b:+.4f}, z {((v - b) / sd) if sd else float('nan'):.1f})")
    if "join" in res and "le" in res:
        j = res["join"][0] - res["join"][1]
        l = res["le"][0] - res["le"][1]
        out.append(f"le/join raw={res['le'][0] / res['join'][0]:.3f} excess={l / j if j else float('nan'):.3f}")
    return "  ".join(out)


def subset(pages, key, value):
    return [p for p in pages if p[key] == value]
