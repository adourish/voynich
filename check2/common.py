"""Shared code for the independent second check (check2).

A text is a list of pages; a page is a list of Line tuples:
    Line(words, brk, par)
words: list of tuples of sign ids; brk: list of bool, one per gap (True = drawing gap,
words either side are not neighbours); par: True if the line starts a paragraph.
"""
from pathlib import Path
import sys
from collections import Counter, namedtuple

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import load, glyphs  # noqa: E402

Line = namedtuple("Line", "words brk par")

SIGN_ID = {}
SIGN_NAME = []


def sid(g):
    if g not in SIGN_ID:
        SIGN_ID[g] = len(SIGN_NAME)
        SIGN_NAME.append(g)
    return SIGN_ID[g]


def word_tuple(w):
    return tuple(sid(g) for g in glyphs(w))


def manuscript(lang, commas="split"):
    """Open pages only (default load), paragraph lines, one Currier language."""
    pages = load(commas=commas) if commas != "split" else load()
    out = []
    for p in pages:
        if p.language != lang:
            continue
        lines, prev_end = [], True
        for l in p.lines:
            if not l.kind.startswith("P") or not l.words:
                continue
            par = l.starts_paragraph or prev_end
            lines.append(Line([word_tuple(w) for w in l.words], [g == "-" for g in l.gaps], bool(par)))
            prev_end = l.ends_paragraph
        if lines:
            lines[0] = lines[0]._replace(par=True)
            out.append(lines)
    return out


# ---------- measures ----------

def mi(a, b):
    """Plug-in mutual information in bits between two integer arrays."""
    if len(a) == 0:
        return float("nan")
    ka, kb = int(a.max()) + 1, int(b.max()) + 1
    joint = np.bincount(a * kb + b, minlength=ka * kb).reshape(ka, kb).astype(float)
    n = joint.sum()
    pa, pb = joint.sum(1) / n, joint.sum(0) / n
    p = joint / n
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / np.outer(pa, pb)[nz])).sum())


class Prepared:
    """Flat arrays for one text, so shuffles are fast."""

    def __init__(self, text):
        vocab, types = {}, []
        tok, page, inl_l, inl_r, le_l, le_r, le_page = [], [], [], [], [], [], []
        pos = 0
        for pi, pg in enumerate(text):
            prev_last = None
            for line in pg:
                ids = []
                for w in line.words:
                    if w not in vocab:
                        vocab[w] = len(types)
                        types.append(w)
                    ids.append(vocab[w])
                start = pos
                for i in range(len(ids) - 1):
                    if not line.brk[i]:
                        inl_l.append(start + i)
                        inl_r.append(start + i + 1)
                if prev_last is not None and not line.par:
                    le_l.append(prev_last)
                    le_r.append(start)
                    le_page.append(pi)
                tok += ids
                page += [pi] * len(ids)
                pos += len(ids)
                prev_last = pos - 1
        self.types, self.vocab = types, vocab
        self.tok = np.array(tok)
        self.page = np.array(page)
        self.first = np.array([t[0] for t in types])
        self.last = np.array([t[-1] for t in types])
        self.inl_l, self.inl_r = np.array(inl_l), np.array(inl_r)
        self.le_l, self.le_r, self.le_page = np.array(le_l), np.array(le_r), np.array(le_page)
        self.cache = {}

    def page_shuffle(self, rng):
        order = np.lexsort((rng.random(len(self.tok)), self.page))
        return self.tok[order]

    def join_raw(self, tok):
        return mi(self.last[tok[self.inl_l]], self.first[tok[self.inl_r]])

    def end_raw(self, tok):
        return mi(self.last[tok[self.inl_l]], self.last[tok[self.inl_r]])

    def line_raw(self, left, right):
        return mi(self.last[left], self.first[right])

    def split_raw(self, tok):
        a, b = tok[self.inl_l], tok[self.inl_r]
        V = len(self.types)
        codes = np.unique(a.astype(np.int64) * V + b)
        hit = set()
        for c in codes.tolist():
            r = self.cache.get(c)
            if r is None:
                r = self.vocab.get(self.types[c // V] + self.types[c % V], -1)
                self.cache[c] = r
            if r >= 0:
                hit.add(r)
        if not hit:
            return 0.0
        return float(np.isin(self.tok, np.fromiter(hit, int)).mean())

    def measure(self, nshuf=50, seed=0, want=("join", "line", "split", "end")):
        rng = np.random.default_rng(seed)
        real = {}
        if "join" in want:
            real["join"] = self.join_raw(self.tok)
        if "end" in want:
            real["end"] = self.end_raw(self.tok)
        if "split" in want:
            real["split"] = self.split_raw(self.tok)
        if "line" in want:
            real["line"] = self.line_raw(self.tok[self.le_l], self.tok[self.le_r])
        base = {k: [] for k in real}
        lt, rt = self.tok[self.le_l], self.tok[self.le_r]
        for _ in range(nshuf):
            if {"join", "end", "split"} & set(want):
                t = self.page_shuffle(rng)
                if "join" in want:
                    base["join"].append(self.join_raw(t))
                if "end" in want:
                    base["end"].append(self.end_raw(t))
                if "split" in want:
                    base["split"].append(self.split_raw(t))
            if "line" in want:
                o1 = np.lexsort((rng.random(len(lt)), self.le_page))
                o2 = np.lexsort((rng.random(len(rt)), self.le_page))
                # le_page is sorted, so o1/o2 permute only inside a page
                base["line"].append(self.line_raw(lt[o1], rt[o2]))
        out = {}
        for k in real:
            b = np.array(base[k])
            out[k] = real[k] - b.mean()
            out[k + "_raw"] = real[k]
            out[k + "_sd"] = float(b.std())
        if "line" in out and "join" in out:
            out["share"] = out["line"] / out["join"]
        return out


# ---------- fakes ----------

def layout(text):
    """Per page, per line: (number of signs, starts paragraph)."""
    return [[(sum(len(w) for w in l.words), l.par) for l in pg] for pg in text]


def space_table(text, smooth=2.0):
    """P(gap | sign a, sign b) over places between two signs inside a line (drawing gaps left out)."""
    gap, tot = Counter(), Counter()
    for pg in text:
        for l in pg:
            for i, w in enumerate(l.words):
                for a, b in zip(w, w[1:]):
                    tot[a, b] += 1
                if i + 1 < len(l.words) and not l.brk[i]:
                    tot[w[-1], l.words[i + 1][0]] += 1
                    gap[w[-1], l.words[i + 1][0]] += 1
    p0 = sum(gap.values()) / sum(tot.values())
    table = {k: (gap[k] + smooth * p0) / (tot[k] + smooth) for k in tot}
    return table, p0


def sign_freq(text):
    c = Counter(s for pg in text for l in pg for w in l.words for s in w)
    return c


def respace(signs, table, p0, rng, longest=15):
    words, cur = [], [signs[0]]
    r = rng.random(len(signs))
    for i in range(1, len(signs)):
        a, b = signs[i - 1], signs[i]
        if len(cur) >= longest or r[i] < table.get((a, b), p0):
            words.append(tuple(cur))
            cur = []
        cur.append(b)
    words.append(tuple(cur))
    return words


def pour_units(units, shape, table, p0, rng):
    """units: list of sign tuples (code groups or plain-word codes). Each line takes units until its
    sign count is nearest to the manuscript line in the same place; then spaces by table."""
    it = iter(units)
    pend = next(it)
    text = []
    for pg in shape:
        page = []
        for target, par in pg:
            line, n = [], 0
            while pend is not None:
                if n == 0 or abs(n + len(pend) - target) < abs(n - target):
                    line += pend
                    n += len(pend)
                    pend = next(it, None)
                else:
                    break
            if not line:
                raise RuntimeError("ran out of text")
            ws = respace(line, table, p0, rng)
            page.append(Line(ws, [False] * (len(ws) - 1), par))
        text.append(page)
    return text


def make_key(alphabet, signs, rng):
    """Each plain letter gets one group of 1-3 signs; no group is the start of another."""
    groups = [(s,) for s in signs]
    while len(groups) < len(alphabet):
        short = [g for g in groups if len(g) < 3]
        g = short[rng.integers(len(short))]
        groups.remove(g)
        kids = rng.choice(len(signs), size=5, replace=False)
        groups += [g + (signs[k],) for k in kids]
    order = rng.permutation(len(groups))
    return {c: groups[order[i]] for i, c in enumerate(alphabet)}


def cipher_fake(kind, plain_words, shape, table, p0, signs, rng):
    """kind a: real message, lines end after any letter; b: lines end at plain word ends;
    c: as a, letters shuffled first; d: as b, letters shuffled first, word lengths kept."""
    need = sum(t for pg in shape for t, _ in pg)
    alphabet = sorted(set("".join(plain_words)))
    key = make_key(alphabet, signs, rng)
    start = int(rng.integers(0, len(plain_words) // 3))
    words, n = [], 0
    i = start
    while n < need * 1.15:
        w = plain_words[i % len(plain_words)]
        words.append(w)
        n += sum(len(key[ch]) for ch in w)
        i += 1
    if kind in "cd":
        letters = list("".join(words))
        rng.shuffle(letters)
        s, out = "".join(letters), []
        k = 0
        for w in words:
            out.append(s[k:k + len(w)])
            k += len(w)
        words = out
    if kind in "ac":
        units = [key[ch] for w in words for ch in w]
    else:
        units = [tuple(s for ch in w for s in key[ch]) for w in words]
    return pour_units(units, shape, table, p0, rng)


def selfcopy_fake(shape, table, p0, freq, rng, new=0.05, change=0.7, reach=10):
    """Self-copying nonsense stream: each unit copies one of the last `reach` units, usually with
    one sign changed, added or dropped. Lines end at unit ends; spaces by the same table."""
    signs = np.array(list(freq.keys()))
    p = np.array(list(freq.values()), float)
    p /= p.sum()

    def rs():
        return int(signs[rng.choice(len(signs), p=p)])

    def invent():
        return tuple(rs() for _ in range(int(rng.integers(2, 7))))

    need = sum(t for pg in shape for t, _ in pg)
    units = [invent() for _ in range(reach)]
    n = 0
    while n < need * 1.15:
        if rng.random() < new:
            u = invent()
        else:
            u = list(units[-int(rng.integers(1, reach + 1))])
            if rng.random() < change:
                kind = rng.integers(3)
                at = int(rng.integers(len(u)))
                if kind == 0 or (kind == 2 and len(u) <= 2) or (kind == 1 and len(u) >= 9):
                    u[at] = rs()
                elif kind == 1:
                    u.insert(at, rs())
                else:
                    del u[at]
            u = tuple(u)
        units.append(u)
        n += len(u)
    return pour_units(units[reach:], shape, table, p0, rng)
