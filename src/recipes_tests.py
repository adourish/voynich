"""Follow-up 8: structure tests for the recipe idea. New file; the frozen measures are not touched.

A text here is a list of entries (a recipe, a paragraph of the book, a plant-list entry). An entry is a list
of lines, a line is a list of words. `signs` cuts a word into signs (list for letter texts, glyphs for the book).

    edge_test(entries, signs, "open")     do entries open with the same few words?
    edge_test(entries, signs, "close")    do they close with the same few words?
    position_tie(entries, signs, "word")  does the place in the entry tell which word (or kind of word) stands there?
    runs_back(entries, 3)                 do runs of three words come back (set phrases)?
    jack(entries, stat)                   the range: leave out a tenth of the entries at a time

Settings fixed here before any score on the book was seen.
"""
import math
from collections import Counter, defaultdict

import numpy as np

BLOCKS = 10          # the range is found by leaving out one of this many runs of entries
TOP = 50             # words that count as themselves in the position test; the rest are one "other" word
BINS = 5             # an entry is cut into this many parts by place
WINDOW = 1500        # a run "comes back" if it is seen again within this many words further on
SHUFFLES = 50


def flat(entry):
    return [w for line in entry for w in line]


def repeat_rate(items):
    """The chance that two of the items, picked at random, are the same."""
    n = len(items)
    if n < 2:
        return float("nan")
    return sum(v * (v - 1) for v in Counter(items).values()) / (n * (n - 1))


# ---------- openings and closings ----------

def edge_items(entries, signs, end, k):
    """(the edge item of each entry, its edge sign), and the same for every other place and every other line edge."""
    own, anywhere, line_edges = [], [], []
    for entry in entries:
        words = flat(entry)
        if len(words) < k + 1:
            continue
        starts = set(np.cumsum([0] + [len(l) for l in entry[:-1]]).tolist())
        ends = set((np.cumsum([len(l) for l in entry]) - 1).tolist())
        for i in range(len(words)):
            if end == "open":
                if i + k > len(words):
                    continue
                item, sign = tuple(words[i:i + k]), signs(words[i])[0]
                mine, edge = i == 0, i in starts
            else:
                if i - k + 1 < 0:
                    continue
                item, sign = tuple(words[i - k + 1:i + 1]), signs(words[i])[-1]
                mine, edge = i == len(words) - 1, i in ends
            if mine:
                own.append((item, sign))
            else:
                anywhere.append((item, sign))
                if edge:
                    line_edges.append((item, sign))
    return own, anywhere, line_edges


def held(own, pool):
    """The repeat rate to expect if only the edge sign mattered: each entry's item drawn from the pool's items
    with the same edge sign. Signs the pool has fewer than two of count as never repeating."""
    n = len(own)
    by_sign = defaultdict(list)
    for item, sign in pool:
        by_sign[sign].append(item)
    total = 0.0
    for sign, count in Counter(s for _, s in own).items():
        items = by_sign.get(sign, [])
        if len(items) >= 2 and count >= 2:
            total += count * (count - 1) * repeat_rate(items)
    return total / (n * (n - 1)) if n > 1 else float("nan")


def strip(word, signs, end):
    s = signs(word)
    return tuple(s[1:]) if end == "open" else tuple(s[:-1])


def edge_test(entries, signs, end="open", k=1):
    """Repeat rate of the entries' first (or last) k words, and what to expect by chance in four ways.

    seen             chance that two entries open (close) with the same k words
    any word         the same chance for k words taken from anywhere in the text
    sign held        chance if only the first (last) sign of the edge word mattered, words from any other place
    sign held, line  the same, words from the other line starts (line ends) only; needs entries of several lines
    sign off         k = 1 only: the edge words with their edge sign taken off, less the same for all other words
    """
    own, anywhere, line_edges = edge_items(entries, signs, end, k)
    out = {"entries": len(own), "seen": repeat_rate([i for i, _ in own]),
           "any word": repeat_rate([i for i, _ in anywhere]),
           "sign held": held(own, anywhere),
           "sign held, line": held(own, line_edges) if len(line_edges) >= 2 * len(own) else float("nan")}
    out["above sign held"] = out["seen"] - out["sign held"]
    out["above sign held, line"] = out["seen"] - out["sign held, line"]
    if k == 1:
        a = repeat_rate([strip(i[0], signs, end) for i, _ in own])
        b = repeat_rate([strip(i[0], signs, end) for i, _ in anywhere])
        out["sign off, seen"], out["sign off, any word"], out["above sign off"] = a, b, a - b
    top = Counter(i for i, _ in own).most_common(3)
    out["share of the top 3"] = sum(v for _, v in top) / len(own) if own else float("nan")
    return out


# ---------- a fixed order of kinds of word ----------

def entropy(counts):
    x = np.asarray(counts, dtype=float)
    x = x[x > 0]
    p = x / x.sum()
    return float(-(p * np.log2(p)).sum())


def position_tie(entries, signs, scheme="word", skip_first_part=False, seed=0, shuffles=SHUFFLES):
    """How much the place in the entry tells about the word standing there, in bits, shuffle taken off.

    The first and the last word of every entry are left out, so openings and closings do not count here.
    scheme: "word" (the TOP commonest words as themselves, the rest as one), "last" (the word's last sign),
    "first" (its first sign). skip_first_part: also leave out the first fifth of every entry.
    The shuffle moves words inside their own entry.
    """
    bins = BINS - 1 if skip_first_part else BINS
    seqs = []
    for entry in entries:
        words = flat(entry)
        start = max(1, math.ceil(len(words) / BINS)) if skip_first_part else 1
        seq = words[start:len(words) - 1]
        if len(seq) >= bins:
            seqs.append(seq)
    if len(seqs) < 2:
        return float("nan")
    tokens = [w for s in seqs for w in s]
    if scheme == "word":
        keep = {w: i for i, (w, _) in enumerate(Counter(tokens).most_common(TOP))}
        kind = np.array([keep.get(w, len(keep)) for w in tokens])
    else:
        ids = {}
        kind = np.array([ids.setdefault(signs(w)[-1 if scheme == "last" else 0], len(ids)) for w in tokens])
    k = int(kind.max()) + 1
    place = np.concatenate([np.arange(len(s)) * bins // len(s) for s in seqs])
    group = np.concatenate([np.full(len(s), i) for i, s in enumerate(seqs)])

    def tie(kinds):
        table = np.bincount(kinds * bins + place, minlength=k * bins)
        return entropy(np.bincount(kinds, minlength=k)) + entropy(np.bincount(place, minlength=bins)) - entropy(table)

    rng = np.random.default_rng(seed)
    base = np.mean([tie(kind[np.argsort(group + rng.random(len(kind)), kind="stable")]) for _ in range(shuffles)])
    return float(tie(kind) - base)


# ---------- set phrases ----------

def runs_back(entries, k=3, seed=0, shuffles=20, window=WINDOW):
    """Share of runs of k words (inside one entry) seen again within the next `window` words, less the same
    share when all the words of the text are shuffled. Returns (seen, shuffled, seen less shuffled)."""
    lengths = [len(flat(e)) for e in entries]
    words = [w for e in entries for w in flat(e)]
    ids = {}
    code = np.array([ids.setdefault(w, len(ids)) for w in words], dtype=np.int64)
    n = len(code)
    if n <= window + k:
        return float("nan"), float("nan"), float("nan")
    ok = np.ones(n, dtype=bool)                       # places where a run of k fits inside its entry
    pos = 0
    for length in lengths:
        ok[max(pos, pos + length - k + 1):pos + length] = False
        pos += length

    def share(c):
        where = np.flatnonzero(ok)
        last, hit, counted = {}, 0, 0
        for i in where[::-1]:                         # from the end, so `last` holds the next place of each run
            key = tuple(c[i:i + k].tolist())
            if i + window < n:
                counted += 1
                nxt = last.get(key)
                hit += nxt is not None and nxt - i <= window
            last[key] = i
        return hit / counted if counted else float("nan")

    rng = np.random.default_rng(seed)
    seen = share(code)
    mixed = float(np.mean([share(rng.permutation(code)) for _ in range(shuffles)]))
    return seen, mixed, seen - mixed


# ---------- ranges ----------

def jack(entries, stat, blocks=BLOCKS):
    """Value on all entries, and its standard error from leaving out one run of entries at a time."""
    value = stat(entries)
    cut = np.linspace(0, len(entries), blocks + 1).astype(int)
    got = np.array([stat(entries[:cut[b]] + entries[cut[b + 1]:]) for b in range(blocks)], dtype=float)
    got = got[~np.isnan(got)]
    if len(got) < 2 or value != value:
        return value, float("nan")
    return value, float(np.sqrt((len(got) - 1) / len(got) * ((got - got.mean()) ** 2).sum()))


def all_tests(entries, signs, seed=0, ranges=True):
    """Every structure number for one text, each as [value, standard error]."""
    stats = {}
    for end in ("open", "close"):
        for k in (1, 2):
            for key in ("seen", "above sign held", "above sign held, line") + (("above sign off",) if k == 1 else ()):
                stats[f"{end} {k}: {key}"] = lambda e, end=end, k=k, key=key: edge_test(e, signs, end, k)[key]
    for scheme in ("word", "last", "first"):
        stats[f"order: {scheme}"] = lambda e, s=scheme: position_tie(e, signs, s, False, seed)
        stats[f"order, first fifth left out: {scheme}"] = lambda e, s=scheme: position_tie(e, signs, s, True, seed)
    for k in (2, 3):
        stats[f"runs of {k} come back"] = lambda e, k=k: runs_back(e, k, seed, shuffles=10)[2]
    out = {}
    for name, stat in stats.items():
        out[name] = list(jack(entries, stat)) if ranges else [stat(entries), float("nan")]
    sizes = [len(flat(e)) for e in entries]
    out["entries"] = len(entries)
    out["words"] = int(sum(sizes))
    out["middle entry, words"] = float(np.median(sizes))
    out["lines an entry"] = float(np.mean([len(e) for e in entries]))
    for end in ("open", "close"):
        got = edge_test(entries, signs, end, 1)
        out[f"{end} 1: share of the top 3"] = got["share of the top 3"]
        out[f"{end} 1: any word"] = got["any word"]
        out[f"{end} 1: sign held"] = got["sign held"]
    out["runs of 3 come back, seen"] = runs_back(entries, 3, seed, shuffles=10)[0]
    return out
