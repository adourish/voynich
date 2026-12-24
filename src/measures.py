"""The ten measures of PLAN.md step 1. Built and tested on made-up texts only. Frozen after step 1.

    from measures import from_words, from_manuscript, measure_all
    t = from_words(pages)                 # pages -> lines -> words; one character is one sign
    t = from_words(pages, signs=glyphs)   # nonsense texts: ch, sh, ckh ... are one sign each
    t = from_manuscript(pages)            # loader pages, paragraph text only, drawing gaps kept
    numbers = measure_all(t)              # {"M1": ..., ..., "M10": ...}

Choices made here, before any manuscript number was seen:

- M1 counts written characters (EVA letters), because the published figure does. Every other
  measure counts signs as given by `signs`.
- "Linked" neighbours are two words next to each other in one line with no drawing between them.
- M2: words outside the 2,000 most common become one "other" word. The tie between linked
  neighbours is divided by the entropy of the words, after taking off the line-shuffle mean.
- M3: tie between the last sign of a word and the first sign of the next, linked neighbours.
- M4: the same tie between the last word of a line and the first word of the next line (same
  page, same paragraph), page-shuffle mean taken off, divided by M3. Not given if M3 < 0.005.
- M5: 1 - H(space | sign before, sign after) / H(space), over every place between two signs
  in a line.
- M6: share of words (counting every copy) whose spelling also stands somewhere as two linked
  neighbours, page-shuffle mean taken off. (Zhang and Sheng 2026, table 4, count copies too.)
- M7: as M3, for the last sign of a word and the last sign of the next.
- M8: share of different words seen once.
- M9: Zhang and Sheng 2026, section 5.1, as their page describes it: for the 300 most common
  words, how many lines hold each pair, against the mean of page shuffles that leave the first
  and last word of each line in place; divided by sqrt(expected + 0.5); near-same pairs left
  out; halves are alternating blocks of ten pages; each word's own level fitted and removed;
  rank correlation between the halves over pairs expected at least once in each half. Then, as
  the plan's table says, the mean of the same figure on the shuffled texts is taken off (without
  this, fully shuffled texts averaged +0.010, because rare pairs score alike in both halves).
- M10: share of words exactly one change (swap, add or drop one sign) away from one of the ten
  words before it in reading order, whole-text-shuffle mean taken off.

Shuffles move words between places; the shape (pages, lines, drawings) never changes.
"""
import numpy as np

NAMES = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10"]
TOP_WORDS = 2000
TOP_PAIRS = 300
BACK = 10


def entropy(counts):
    c = np.asarray(counts, dtype=float)
    c = c[c > 0]
    if c.size == 0:
        return 0.0
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def tie(a, b, ka, kb):
    """Mutual information in bits between two lists of small whole numbers."""
    if len(a) == 0:
        return float("nan")
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    codes = a * kb + b
    if ka * kb <= 200000:
        joint = np.bincount(codes, minlength=ka * kb)
    else:
        joint = np.unique(codes, return_counts=True)[1]
    return entropy(np.bincount(a, minlength=ka)) + entropy(np.bincount(b, minlength=kb)) - entropy(joint)


def bit_table(codes, size):
    """A packed yes/no table: is this code in the list?"""
    table = np.zeros(size // 8 + 1, dtype=np.uint8)
    np.bitwise_or.at(table, codes >> 3, (1 << (codes & 7)).astype(np.uint8))
    return table


def in_table(table, codes):
    return (table[codes >> 3] >> (codes & 7).astype(np.uint8)) & 1 == 1


def one_drop(signs):
    """All spellings with one sign taken out."""
    return {signs[:k] + signs[k + 1:] for k in range(len(signs))}


class Text:
    """A text as arrays. rows: (page number, words, gaps or None, starts a paragraph)."""

    def __init__(self, rows, signs=list):
        ids, vocab = {}, []
        word, page, line, link, first_in_line, last_in_line, para = [], [], [], [], [], [], []
        for n, (p, words, gaps, new_para) in enumerate(r for r in rows if r[1]):
            for i, w in enumerate(words):
                if w not in ids:
                    ids[w] = len(vocab)
                    vocab.append(w)
                word.append(ids[w])
                page.append(p)
                line.append(n)
                last = i + 1 == len(words)
                link.append(not last and (gaps is None or gaps[i] != "-"))
                first_in_line.append(i == 0)
                last_in_line.append(last)
                para.append(bool(new_para))
        self.vocab = vocab
        self.word = np.array(word, dtype=np.int64)
        self.n = len(word)
        page = np.array(page, dtype=np.int64)
        self.page = np.unique(page, return_inverse=True)[1] if self.n else page
        self.line = np.array(line, dtype=np.int64)
        self.link = np.array(link, dtype=bool)
        first_in_line = np.array(first_in_line, dtype=bool)
        last_in_line = np.array(last_in_line, dtype=bool)
        para = np.array(para, dtype=bool)
        self.fixed = first_in_line | last_in_line
        # line end inside a paragraph: last word of a line, next word on the same page, no new paragraph
        eol = np.zeros(self.n, dtype=bool)
        if self.n > 1:
            eol[:-1] = last_in_line[:-1] & (self.page[1:] == self.page[:-1]) & ~para[1:]
        self.eol = eol
        # signs
        sign_ids = {}
        self.spell = [tuple(signs(w)) for w in vocab]
        for s in self.spell:
            for g in s:
                sign_ids.setdefault(g, len(sign_ids))
        self.k = max(len(sign_ids), 1)
        self.first = np.array([sign_ids[s[0]] for s in self.spell], dtype=np.int64)
        self.last = np.array([sign_ids[s[-1]] for s in self.spell], dtype=np.int64)
        self.sign_ids = sign_ids
        self.freq = np.bincount(self.word, minlength=len(vocab))
        self._cache = {}

    # ----- shuffles: each returns a new word array -----

    def shuffle_all(self, rng):
        return rng.permutation(self.word)

    def shuffle_in(self, group, rng):
        return self.word[np.argsort(group + rng.random(self.n), kind="stable")]

    def shuffle_page(self, rng):
        return self.shuffle_in(self.page, rng)

    def shuffle_line(self, rng):
        return self.shuffle_in(self.line, rng)

    def shuffle_page_keep_ends(self, rng):
        """Inside pages, but the first and last word of every line stay where they are."""
        free = np.flatnonzero(~self.fixed)
        out = self.word.copy()
        out[free] = self.word[free[np.argsort(self.page[free] + rng.random(free.size), kind="stable")]]
        return out

    # ----- raw measures (no shuffle taken off) -----

    def m1(self):
        text = " ".join(self.vocab[i] for i in self.word)
        codes = np.unique(np.frombuffer(text.encode("utf-32-le"), dtype=np.uint32), return_inverse=True)[1]
        k = int(codes.max()) + 1
        pairs = np.bincount(codes[:-1] * k + codes[1:], minlength=k * k)
        return entropy(pairs) - entropy(np.bincount(codes[:-1], minlength=k))

    def raw_m2(self, word):
        if "top" not in self._cache:
            order = np.argsort(-self.freq, kind="stable")
            top = np.full(len(self.vocab), min(TOP_WORDS, len(self.vocab)), dtype=np.int64)
            top[order[:TOP_WORDS]] = np.arange(min(TOP_WORDS, len(self.vocab)))
            self._cache["top"] = top
            self._cache["h_word"] = entropy(np.bincount(top[self.word]))
        top = self._cache["top"]
        k = int(top.max()) + 1
        at = np.flatnonzero(self.link)
        return tie(top[word[at]], top[word[at + 1]], k, k) / self._cache["h_word"]

    def raw_m3(self, word):
        at = np.flatnonzero(self.link)
        return tie(self.last[word[at]], self.first[word[at + 1]], self.k, self.k)

    def raw_m4(self, word):
        at = np.flatnonzero(self.eol)
        return tie(self.last[word[at]], self.first[word[at + 1]], self.k, self.k)

    def raw_m7(self, word):
        at = np.flatnonzero(self.link)
        return tie(self.last[word[at]], self.last[word[at + 1]], self.k, self.k)

    def m5(self):
        k = self.k
        inside = np.zeros(k * k)
        for s, f in zip(self.spell, self.freq):
            for a, b in zip(s, s[1:]):
                inside[self.sign_ids[a] * k + self.sign_ids[b]] += f
        at = np.flatnonzero(self.link)
        between = np.bincount(self.last[self.word[at]] * k + self.first[self.word[at + 1]],
                              minlength=k * k).astype(float)
        h_space = entropy([inside.sum(), between.sum()])
        if h_space == 0:
            return float("nan")
        both = inside + between
        h_given = entropy(np.concatenate([inside, between])) - entropy(both)
        return 1 - h_given / h_space

    def raw_m6(self, word):
        if "split" not in self._cache:
            ids = {w: i for i, w in enumerate(self.vocab)}
            v = len(self.vocab)
            codes, whole = [], []
            for i, w in enumerate(self.vocab):
                for cut in range(1, len(w)):
                    a, b = ids.get(w[:cut]), ids.get(w[cut:])
                    if a is not None and b is not None:
                        codes.append(a * v + b)
                        whole.append(i)
            codes, whole = np.array(codes, dtype=np.int64), np.array(whole, dtype=np.int64)
            order = np.argsort(codes, kind="stable")
            codes, whole = codes[order], whole[order]
            self._cache["split"] = (codes, whole, bit_table(codes, v * v))
        codes, whole, table = self._cache["split"]
        if codes.size == 0:
            return 0.0
        at = np.flatnonzero(self.link)
        pairs = word[at] * len(self.vocab) + word[at + 1]
        found = np.unique(pairs[in_table(table, pairs)])
        # one pair of neighbours can be the two halves of one word only, so codes are all different
        hit = np.unique(whole[np.searchsorted(codes, found)])
        return float(self.freq[hit].sum() / self.n)

    def m8(self):
        return float((self.freq == 1).sum() / len(self.vocab))

    def near_pairs(self):
        """Codes a * V + b for every two different words exactly one change apart, and a yes/no table."""
        if "near" not in self._cache:
            ids = {s: i for i, s in enumerate(self.spell)}
            v = len(self.spell)
            groups, codes = {}, []
            for i, s in enumerate(self.spell):
                for cut in range(len(s)):
                    shorter = s[:cut] + s[cut + 1:]
                    groups.setdefault((cut, shorter), []).append(i)      # swap one sign
                    j = ids.get(shorter)
                    if j is not None and j != i:                            # add or drop one sign
                        codes += [i * v + j, j * v + i]
            for members in groups.values():
                if len(members) > 1:
                    m = np.array(members, dtype=np.int64)
                    c = (m[:, None] * v + m[None, :])[m[:, None] != m[None, :]]
                    codes.append(c)
            flat = [np.atleast_1d(np.asarray(c, dtype=np.int64)) for c in codes]
            near = np.unique(np.concatenate(flat)) if flat else np.zeros(0, dtype=np.int64)
            self._cache["near"] = (near, bit_table(near, v * v))
        return self._cache["near"]

    def raw_m10(self, word):
        near, table = self.near_pairs()
        if near.size == 0 or self.n < 2:
            return 0.0
        v = len(self.spell)
        hit = np.zeros(self.n, dtype=bool)
        for back in range(1, min(BACK, self.n - 1) + 1):
            hit[back:] |= in_table(table, word[back:] * v + word[:-back])
        return float(hit.mean())

    # ----- M9 -----

    def _m9_setup(self):
        if "m9" in self._cache:
            return self._cache["m9"]
        order = np.argsort(-self.freq, kind="stable")[:TOP_PAIRS]
        k = len(order)
        small = np.full(len(self.vocab), -1, dtype=np.int64)
        small[order] = np.arange(k)
        # every two places in one line
        starts = np.flatnonzero(np.r_[True, self.line[1:] != self.line[:-1]])
        lengths = np.diff(np.r_[starts, self.n])
        left, right = [], []
        for length in np.unique(lengths):
            if length < 2:
                continue
            a, b = np.triu_indices(length, 1)
            s = starts[lengths == length]
            left.append((s[:, None] + a[None, :]).ravel())
            right.append((s[:, None] + b[None, :]).ravel())
        left = np.concatenate(left) if left else np.zeros(0, dtype=np.int64)
        right = np.concatenate(right) if right else np.zeros(0, dtype=np.int64)
        half = (self.page // 10) % 2
        # pairs that are the same word, or become the same when one sign is dropped from each
        drops = [one_drop(self.spell[i]) for i in order]
        alike = np.eye(k, dtype=bool)
        for i in range(k):
            for j in range(i + 1, k):
                if drops[i] & drops[j]:
                    alike[i, j] = alike[j, i] = True
        self._cache["m9"] = (k, small, left, right, half)
        self._cache["alike"] = alike
        return self._cache["m9"]

    def _m9_counts(self, word):
        """Lines holding each pair of top words, for each half: array (2, k*k), a < b only."""
        k, small, left, right, half = self._m9_setup()
        a, b = small[word[left]], small[word[right]]
        ok = (a >= 0) & (b >= 0) & (a != b)
        a, b, where = a[ok], b[ok], left[ok]
        pair = np.minimum(a, b) * k + np.maximum(a, b)
        once = np.unique(self.line[where] * (k * k) + pair)          # a line counts once per pair
        # the half of a line is the half of its page; find it through any word of the line
        line_half = np.zeros(int(self.line.max()) + 1 if self.n else 1, dtype=np.int64)
        line_half[self.line] = half
        return np.bincount(line_half[once // (k * k)] * (k * k) + once % (k * k),
                           minlength=2 * k * k).reshape(2, k * k).astype(float)

    def m9(self, rng, n=100):
        """The split-half figure, less the mean of the same figure on the shuffled texts."""
        if self.n < 2:
            return float("nan")
        k = self._m9_setup()[0]
        seen = self._m9_counts(self.word)
        shuffled = np.zeros((n,) + seen.shape, dtype=np.uint16)
        for i in range(n):
            shuffled[i] = self._m9_counts(self.shuffle_page_keep_ends(rng))
        expected = shuffled.mean(axis=0)
        return m9_from_counts(seen, expected, self._cache["alike"], k, shuffled)

    # ----- the lot -----

    def fit_numbers(self, rng, n=10):
        """The four numbers step 5 may fit on: M1, M8, M10 and mean word length in signs."""
        base = np.mean([self.raw_m10(self.shuffle_all(rng)) for _ in range(n)])
        length = float(sum(len(s) * f for s, f in zip(self.spell, self.freq)) / self.n)
        return {"M1": self.m1(), "M8": self.m8(), "M10": self.raw_m10(self.word) - float(base),
                "length": length}


def m9_from_counts(seen, expected, alike, k, shuffled=None):
    """seen, expected: (2, k*k) line counts per half. Rank correlation between the halves.

    shuffled: (n, 2, k*k) counts of shuffled texts; the mean of their figure is taken off.
    """
    a, b = np.triu_indices(k, 1)
    codes = a * k + b
    use = (expected[0, codes] >= 1) & (expected[1, codes] >= 1) & ~alike[a, b]
    if use.sum() < 30:
        return float("nan")
    a, b, codes = a[use], b[use], codes[use]
    # least squares, one level per word: excess(a, b) = level(a) + level(b)
    normal = np.zeros((k, k))
    np.add.at(normal, (a, a), 1)
    np.add.at(normal, (b, b), 1)
    np.add.at(normal, (a, b), 1)
    np.add.at(normal, (b, a), 1)
    solve = np.linalg.pinv(normal)
    spread = np.sqrt(expected[:, codes] + 0.5)

    def figure(counts):
        left_over = []
        for h in (0, 1):
            excess = (counts[h, codes] - expected[h, codes]) / spread[h]
            level = solve @ (np.bincount(a, weights=excess, minlength=k) +
                             np.bincount(b, weights=excess, minlength=k))
            left_over.append(excess - level[a] - level[b])
        return rank_correlation(left_over[0], left_over[1])

    value = figure(seen)
    if shuffled is not None and len(shuffled):
        value -= float(np.nanmean([figure(s.astype(float)) for s in shuffled]))
    return value


def ranks(x):
    """Ranks from 0, ties share their mean rank."""
    order = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[order] = np.arange(len(x))
    values, inverse = np.unique(x, return_inverse=True)
    return (np.bincount(inverse, weights=r) / np.bincount(inverse))[inverse]


def rank_correlation(x, y):
    rx, ry = ranks(x), ranks(y)
    if rx.std() == 0 or ry.std() == 0:
        return float("nan")
    return float(np.corrcoef(rx, ry)[0, 1])


def from_words(pages, signs=list):
    """pages -> lines -> words. Every line end inside a page counts as inside a paragraph."""
    return Text([(p, line, None, False) for p, page in enumerate(pages) for line in page], signs)


def from_manuscript(pages, signs, kinds="P"):
    """Loader pages. Keeps lines whose kind starts with a letter in `kinds`."""
    return Text([(p, l.words, l.gaps, l.starts_paragraph)
                 for p, page in enumerate(pages) for l in page.lines if l.kind[0] in kinds], signs)


def measure_all(t, n=100, seed=0, parts=False):
    """All ten numbers. n: shuffles for each baseline. parts=True also gives the raw pieces."""
    rng = np.random.default_rng(seed)
    w = t.word
    raw = {"M2": t.raw_m2(w), "M3": t.raw_m3(w), "M4": t.raw_m4(w), "M6": t.raw_m6(w),
           "M7": t.raw_m7(w), "M10": t.raw_m10(w)}
    base = {key: 0.0 for key in raw}
    for _ in range(n):
        s = t.shuffle_page(rng)
        base["M3"] += t.raw_m3(s) / n
        base["M4"] += t.raw_m4(s) / n
        base["M6"] += t.raw_m6(s) / n
        base["M7"] += t.raw_m7(s) / n
        base["M2"] += t.raw_m2(t.shuffle_line(rng)) / n
        base["M10"] += t.raw_m10(t.shuffle_all(rng)) / n
    out = {"M1": t.m1(), "M5": t.m5(), "M8": t.m8()}
    for key in ("M2", "M3", "M6", "M7", "M10"):
        out[key] = raw[key] - base[key]
    line_end = raw["M4"] - base["M4"]
    out["M4"] = line_end / out["M3"] if out["M3"] >= 0.005 else float("nan")
    out["M9"] = t.m9(rng, n)
    out = {key: float(out[key]) for key in NAMES}
    if parts:
        out.update({"M4 line-end tie": float(line_end), "words": t.n, "different words": len(t.vocab),
                    "line ends": int(t.eol.sum())})
        out.update({f"raw {key}": float(raw[key]) for key in raw})
    return out
