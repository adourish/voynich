"""Follow-up 4: tools for taking the join between words apart. New file; measures.py is not touched.

    from tie import load_half, Tokens
    pages = load_half("explore")            # one half of the OPEN leaves; held-back leaves are never loaded
    t = Tokens(pages, "B")                  # paragraph text of one Currier language, as arrays

Words used here
- "tie": mutual information in bits between two things, with the mean of a shuffle taken off.
- "pair": two neighbouring words. Its kind is the gap between them: sure space ".", unsure space ",",
  drawing "-", or a line end inside a paragraph.
- A shuffle here re-pairs: the second words of the pairs are dealt out again among pairs of the same
  group (for example the same page). First words stay first words and second words stay second words,
  so special line-start and line-end words never leak into the baseline.
"""
import datetime
import json
import random
import subprocess
from collections import Counter, defaultdict

import numpy as np

from loader import ROOT, glyphs, held_back_leaves, load

SPLIT = ROOT / "data/tie_split.json"
CHECK_LOG = ROOT / "logs/tie_check_half_access.log"
SPLIT_SEED = 20261224
MARKER = "Follow-up 4 claims, written before the second half was touched"
GROUPS = {"astronomical": "sky", "cosmological": "sky", "zodiac": "sky"}
SURE, UNSURE, DRAWING, LINE_END, BREAK = 0, 1, 2, 3, 4
KIND_NAMES = {SURE: "sure space", UNSURE: "unsure space", DRAWING: "drawing", LINE_END: "line end"}


# ---------- the two halves ----------

def make_split():
    """Split the open leaves in two, by page labels only (section and Currier language), fixed seed."""
    if SPLIT.exists():
        raise SystemExit("data/tie_split.json already exists. It must not be chosen again.")
    pages = load()
    by_leaf = defaultdict(list)
    for p in pages:
        by_leaf[p.leaf].append((GROUPS.get(p.section, p.section), p.language or "none"))
    groups = defaultdict(list)
    for leaf, labels in by_leaf.items():
        groups[Counter(labels).most_common(1)[0][0]].append(leaf)
    rng = random.Random(SPLIT_SEED)
    explore, table = [], []
    odd = 0                                   # groups with an odd count take turns giving the spare leaf
    for key in sorted(groups):
        leaves = groups[key]
        k = len(leaves) // 2
        if len(leaves) % 2:
            k += odd
            odd = 1 - odd
        chosen = rng.sample(leaves, k)
        explore += chosen
        table.append({"section": key[0], "language": key[1], "leaves": len(leaves), "explore": k})
    order = {leaf: i for i, leaf in enumerate(by_leaf)}
    explore = sorted(explore, key=order.get)
    check = [leaf for leaf in by_leaf if leaf not in explore]
    SPLIT.write_text(json.dumps({"seed": SPLIT_SEED, "unit": "leaf", "explore": explore, "check": check,
                                 "groups": table}, indent=1) + "\n", encoding="utf-8", newline="\n")
    return table


def load_half(which, commas="split", reason=None):
    """which: "explore" or "check". The check half needs the claims to be committed in PLAN.md first."""
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The claims for the second half are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{commas}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load(commas=commas) if p.leaf in keep]


# ---------- a text as arrays ----------

class Tokens:
    """Paragraph words of some pages as arrays, with the kind of gap after each word.

    rows: list of (page id, words, gaps or None, starts a paragraph, label), one per line.
    """

    def __init__(self, pages=None, language=None, rows=None, signs=glyphs):
        if rows is None:
            rows = [(p.name, l.words, l.gaps, l.starts_paragraph, (p.section, l.hand))
                    for p in pages if language in (None, p.language)
                    for l in p.lines if l.kind[0] == "P" and l.words]
        ids, vocab = {}, []
        word, page, line, pos, length, gap, label = [], [], [], [], [], [], []
        page_ids = {}
        for n, (p, words, gaps, new_para, lab) in enumerate(rows):
            page_ids.setdefault(p, len(page_ids))
            for i, w in enumerate(words):
                if w not in ids:
                    ids[w] = len(vocab)
                    vocab.append(w)
                word.append(ids[w])
                page.append(page_ids[p])
                line.append(n)
                pos.append(i)
                length.append(len(words))
                label.append(lab)
                if i + 1 < len(words):
                    g = "." if gaps is None else gaps[i]
                    gap.append({".": SURE, ",": UNSURE, "-": DRAWING}[g])
                else:
                    nxt = rows[n + 1] if n + 1 < len(rows) else None
                    inside = nxt is not None and nxt[0] == p and not nxt[3]
                    gap.append(LINE_END if inside else BREAK)
        self.vocab, self.page_names = vocab, list(page_ids)
        self.word = np.array(word, dtype=np.int64)
        self.page = np.array(page, dtype=np.int64)
        self.line = np.array(line, dtype=np.int64)
        self.pos = np.array(pos, dtype=np.int64)
        self.length = np.array(length, dtype=np.int64)
        self.gap = np.array(gap, dtype=np.int64)
        self.label = label
        self.n = len(word)
        self.spell = [tuple(signs(w)) for w in vocab]
        self._features = {}

    # ----- things read off a word -----

    def feature(self, name):
        """A whole number for every different word. Names: last1 last2 last3 first1 first2 first3 word
        rest_first (all but the first sign) rest_last (all but the last sign) tail2 head2 len."""
        if name not in self._features:
            def value(s):
                if name.startswith("last"):
                    return s[-int(name[4:]):]
                if name.startswith("first"):
                    return s[:int(name[5:])]
                if name == "word":
                    return s
                if name == "rest_first":
                    return s[1:]
                if name == "rest_last":
                    return s[:-1]
                if name == "tail2":                 # the far end of the second word; short words get one bin
                    return s[-2:] if len(s) >= 4 else ("short",)
                if name == "head2":                 # the far end of the first word
                    return s[:2] if len(s) >= 4 else ("short",)
                if name == "pen":                   # the sign before the last one
                    return s[-2:-1]
                if name == "second":                # the sign after the first one
                    return s[1:2]
                if name == "len":
                    return (min(len(s), 9),)
                raise ValueError(name)
            ids = {}
            self._features[name] = np.array([ids.setdefault(value(s), len(ids)) for s in self.spell],
                                            dtype=np.int64)
            self._features[name + "#"] = {i: v for v, i in ids.items()}
        return self._features[name]

    def names(self, name):
        self.feature(name)
        return self._features[name + "#"]

    def pairs(self, kinds=(SURE, UNSURE), lag=1):
        """Places i so that word i and word i+lag are joined by gaps of these kinds only."""
        ok = np.isin(self.gap, kinds)
        good = ok.copy()
        for k in range(1, lag):
            good[:-k] &= ok[k:]
        good[self.n - lag:] = False
        return np.flatnonzero(good)


# ---------- ties ----------

def entropy(counts):
    c = counts[counts > 0].astype(float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def mi(a, b):
    """Mutual information in bits between two arrays of whole numbers (no correction)."""
    if len(a) == 0:
        return float("nan")
    ka, kb = int(a.max()) + 1, int(b.max()) + 1
    joint = np.unique(a * kb + b, return_counts=True)[1]
    return entropy(np.bincount(a)) + entropy(np.bincount(b)) - entropy(joint)


def deal(group, rng):
    """A random re-dealing inside groups: returns an order so that x[order] stays inside its group."""
    order = np.argsort(group + rng.random(len(group)), kind="stable")
    out = np.empty_like(order)
    out[np.argsort(group, kind="stable")] = order
    return out


def excess(a, b, group, rng, n=50):
    """Tie between a and b less the mean tie when b is re-dealt inside groups. Returns (excess, raw, sd of shuffles)."""
    raw = mi(a, b)
    base = np.array([mi(a, b[deal(group, rng)]) for _ in range(n)])
    return raw - float(base.mean()), raw, float(base.std())


def with_range(stat, pages, seed=0, boots=None):
    """stat(rows, page numbers, rng) -> number. Returns (value, low, high).

    The range is the value give or take 1.96 jackknife standard errors, leaving out one page at a time
    (or one of 40 groups of pages when there are more than 60). Drawing pages again with replacement is
    NOT used: it doubles up pairs, which pushes every tie upward by more than the shuffle takes off.
    """
    rng = np.random.default_rng(seed)
    everything = np.arange(len(pages))
    value = stat(everything, pages, rng)
    ids = np.unique(pages)
    if len(ids) > 60:
        block = np.random.default_rng(seed + 1).permutation(len(ids)) % 40
        lookup = dict(zip(ids, block))
        blocks = np.array([lookup[p] for p in pages])
    else:
        blocks = pages
    left_out = []
    for g in np.unique(blocks):
        rows = np.flatnonzero(blocks != g)
        left_out.append(stat(rows, pages[rows], rng))
    left_out = np.array(left_out)
    k = len(left_out)
    se = float(np.sqrt((k - 1) / k * ((left_out - left_out.mean()) ** 2).sum())) if k > 1 else float("nan")
    return float(value), float(value - 1.96 * se), float(value + 1.96 * se)


def group_key(*parts):
    """One group number from several arrays of whole numbers."""
    key = np.zeros(len(parts[0]), dtype=np.int64)
    for p in parts:
        key = key * (int(p.max()) + 1) + p
    return np.unique(key, return_inverse=True)[1]


def tie_excess(t, at, f_first, f_second, hold="page", lag=1, n=30, boots=200, seed=0, extra=None, side="second"):
    """Tie between a feature of the first word and a feature of the second, for pairs at `at`.

    hold: what the shuffle keeps still. "page", "all" (nothing), "line", "page+pos" (place of the pair
    counted from the line start), "page+end" (counted from the line end), or the name of a feature of the
    second word ("=first1": second words are re-dealt only among pairs on the same page with the same first
    sign), or of the first word ("~last1": first words are re-dealt among pairs with the same last sign).
    extra: instead of a name, an array with one whole number per pair to hold still (with the page).
    Returns (value, low, high).
    """
    a = t.feature(f_first)[t.word[at]]
    b_ids = t.word[at + lag]
    page = t.page[at]
    page_part = True
    if extra is not None:
        pass
    elif hold == "all":
        extra = np.zeros(len(at), dtype=np.int64)
        page_part = False
    elif hold == "line":
        extra = t.line[at]
    elif hold == "page+pos":
        extra = np.minimum(t.pos[at], 8)
    elif hold == "page+end":
        extra = np.minimum(t.length[at] - t.pos[at], 8)
    elif hold.startswith("="):
        extra = t.feature(hold[1:])[b_ids]
    elif hold.startswith("~"):
        extra = t.feature(hold[1:])[t.word[at]]
        side = "first"
    elif hold != "page":
        raise ValueError(hold)
    b = t.feature(f_second)[b_ids]

    def stat(rows, new_page, rng):
        parts = [new_page] if page_part else []
        if extra is not None:
            parts.append(extra[rows])
        g = group_key(*parts)
        if side == "second":
            return excess(a[rows], b[rows], g, rng, n)[0]
        return excess(b[rows], a[rows], g, rng, n)[0]

    return with_range(stat, page, seed, boots)


# ---------- which sign pairs carry it ----------

def cell_table(t, at, rng, n=200, min_count=20):
    """Each (last sign, first sign) cell's share of the tie, shuffle mean taken off cell by cell."""
    last, first = t.feature("last1"), t.feature("first1")
    a, b = last[t.word[at]], first[t.word[at + 1]]
    ka, kb = int(last.max()) + 1, int(first.max()) + 1
    page = t.page[at]

    def cells(x, y):
        joint = np.bincount(x * kb + y, minlength=ka * kb).reshape(ka, kb) / len(x)
        outer = joint.sum(1, keepdims=True) * joint.sum(0, keepdims=True)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(joint > 0, joint * np.log2(joint / outer), 0.0), joint, outer

    real, joint, outer = cells(a, b)
    base = np.zeros_like(real)
    for _ in range(n):
        base += cells(a, b[deal(page, rng)])[0] / n
    return real - base, joint, outer, t.names("last1"), t.names("first1")


def spectrum(a, b, min_count=20):
    """Squared singular values of the standardised table (each one is a separate 'habit' axis).

    Signs seen fewer than min_count times on their side are pooled into one 'other' sign.
    """
    def pool(x):
        counts = np.bincount(x)
        keep = np.flatnonzero(counts >= min_count)
        new = np.full(len(counts), len(keep), dtype=np.int64)
        new[keep] = np.arange(len(keep))
        return new[x], len(keep) + 1
    a, ka = pool(a)
    b, kb = pool(b)
    joint = np.bincount(a * kb + b, minlength=ka * kb).reshape(ka, kb) / len(a)
    r, c = joint.sum(1), joint.sum(0)
    ok_r, ok_c = r > 0, c > 0
    s = (joint - np.outer(r, c))[ok_r][:, ok_c] / np.sqrt(np.outer(r[ok_r], c[ok_c]))
    u, sv, vt = np.linalg.svd(s, full_matrices=False)
    return sv ** 2, u, vt, np.flatnonzero(ok_r), np.flatnonzero(ok_c), (a, b, ka, kb)


# ---------- does the tie cross a kind of gap? ----------

def crossing_score(t, kinds, train_kinds=(SURE,), boots=300, perms=300, seed=0, where=None, train_where=None):
    """How much of the sure-space habit shows across another kind of gap.

    The habit is a table of log2( p(last, first) / (p(last) p(first)) ) learned from `train_kinds` pairs on
    the OTHER pages. The score of a set of pairs is the mean table value over the true pairs, less the mean
    over the same pairs re-dealt (which keeps any special first and last signs in place). A full habit
    gives about the size of the tie; no habit gives about zero.
    Returns dict with value, low, high (page bootstrap), pairs, and the same for the training kind held out.
    """
    rng = np.random.default_rng(seed)
    last, first = t.feature("last1"), t.feature("first1")
    ka, kb = int(last.max()) + 1, int(first.max()) + 1
    tr = t.pairs(train_kinds)
    if train_where is not None:
        tr = tr[train_where(tr)]
    te = t.pairs(kinds)
    if where is not None:
        te = te[where(te)]
    n_pages = int(t.page.max()) + 1
    counts = np.zeros((n_pages, ka * kb))
    np.add.at(counts, (t.page[tr], last[t.word[tr]] * kb + first[t.word[tr + 1]]), 1)
    total = counts.sum(0)

    def table_without(p):
        c = (total - counts[p]).reshape(ka, kb) + 0.5
        c /= c.sum()
        return np.log2(c / (c.sum(1, keepdims=True) * c.sum(0, keepdims=True)))

    tables = [table_without(p) for p in range(n_pages)]

    def per_page(at):
        """For every page: sum of true-pair values, sum of expected re-dealt values, count."""
        out = np.zeros((n_pages, 3))
        a, b, pg = last[t.word[at]], first[t.word[at + 1]], t.page[at]
        # re-dealt mean: every first word of the set with every second word of the set (whole language)
        pa = np.bincount(a, minlength=ka) / len(a)
        pb = np.bincount(b, minlength=kb) / len(b)
        for p in np.unique(pg):
            rows = pg == p
            tab = tables[p]
            out[p, 0] = tab[a[rows], b[rows]].sum()
            out[p, 1] = rows.sum() * float(pa @ tab @ pb)
            out[p, 2] = rows.sum()
        return out

    def summarise(at):
        if len(at) == 0:
            return {"value": float("nan"), "low": float("nan"), "high": float("nan"), "pairs": 0}
        pp = per_page(at)
        pp = pp[pp[:, 2] > 0]
        value = (pp[:, 0].sum() - pp[:, 1].sum()) / pp[:, 2].sum()
        draws = []
        for _ in range(boots):
            d = pp[rng.integers(0, len(pp), len(pp))]
            draws.append((d[:, 0].sum() - d[:, 1].sum()) / d[:, 2].sum())
        low, high = np.percentile(draws, [2.5, 97.5])
        return {"value": float(value), "low": float(low), "high": float(high), "pairs": int(len(at)),
                "pages": int(len(pp))}

    return {"test": summarise(te), "train_kind_held_out": summarise(tr)}


def edge_likeness(t):
    """Do words next to a drawing look like line-end and line-start words? Mean log2 odds, by last / first sign."""
    last, first = t.feature("last1")[t.word], t.feature("first1")[t.word]
    is_last = np.isin(t.gap, (LINE_END, BREAK))
    is_first = t.pos == 0
    before_drawing = t.gap == DRAWING
    after_drawing = np.r_[False, before_drawing[:-1]]
    middle = ~is_last & ~is_first & ~before_drawing & ~after_drawing

    def odds(values, special, plain):
        k = int(values.max()) + 1
        ps = (np.bincount(values[special], minlength=k) + 0.5) / (special.sum() + 0.5 * k)
        pp = (np.bincount(values[plain], minlength=k) + 0.5) / (plain.sum() + 0.5 * k)
        return np.log2(ps / pp)

    end_odds = odds(last, is_last, middle)
    start_odds = odds(first, is_first, middle)
    out = {}
    for name, score, sets in (("end", end_odds[last], {"line-last words": is_last, "words before a drawing": before_drawing,
                                                       "middle words": middle}),
                              ("start", start_odds[first], {"line-first words": is_first, "words after a drawing": after_drawing,
                                                           "middle words": middle})):
        for label, rows in sets.items():
            x = score[rows]
            out[f"{name}: {label}"] = (float(x.mean()), float(x.std() / np.sqrt(max(len(x), 1))), int(len(x)))
    return out
