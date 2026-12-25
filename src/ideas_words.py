"""Follow-up 6, idea 2: each word is one symbol, written as its own group of signs.

Two ways of giving the groups out, each in two settings (fixed here before any score was seen):

  free a1    37 signs. The 37 commonest words get one sign, the next 1,369 get two, and so on up to four.
             Which group a word gets is chance.
  free a2    20 signs. Every word gets a group of two to five signs, length and signs by chance.
  parts b1   class sign + detail + ending, all from one set of 15 signs.
  parts b2   class sign + detail + ending, each place in the word with its own signs (12 class signs,
             three detail places with 6 signs each, 8 ending signs: 38 signs).

"Parts" in plain words. A Latin word is cut into a stem and an ending by a fixed list of endings. Stems that
turn up in the same stretches of the text are put in the same class (a stand-in for "plant", "body",
"star" ...), and the class gives the first sign. Inside a class the stems are numbered from the commonest
down, and the number is the detail (one sign for the commonest, more for the rest). The ending gives the
last sign: the seven commonest endings have a sign each, every other ending shares one, and "no ending"
has one too. So forms of one word differ only in the last sign, and words on one subject share the first.

Follow-up 5 already made the plain code book (each word a number, by chance or in ABC order, written in
Roman numerals, in base 20 or in several signs a digit). That is not repeated here; its result is quoted.

Also here: the look-alike test (do words that look alike keep to the same pages?). See lookalike().
"""
import random
from collections import Counter

import numpy as np

import controls as c

MAKERS = ["free a1", "free a2", "parts b1", "parts b2"]
ENDINGS = ["erunt", "antur", "entur", "untur", "ibus", "orum", "arum", "atur", "etur", "itur", "ntur",
           "mus", "tis", "unt", "ant", "ent", "int", "bant", "bat", "tur", "um", "us", "is", "am", "em",
           "as", "es", "os", "ae", "it", "at", "et", "re", "ri", "ur", "ia", "a", "e", "i", "o", "s", "m", "t"]
BLOCK = 150                      # words in a "stretch of text" when stems are put in classes


# ---------- free choice ----------

def _groups(rng, signs, length, used):
    while True:
        g = "".join(rng.choice(signs) for _ in range(length))
        if g not in used:
            used.add(g)
            return g


def free(words, setting, seed):
    rng = random.Random(f"free|{setting}|{seed}")
    ranked = [w for w, _ in Counter(words).most_common()]
    used, code = set(), {}
    if setting == "a1":
        signs = c.SYMBOLS[:37]
        for rank, w in enumerate(ranked):
            length = 1 if rank < 37 else 2 if rank < 37 + 37 ** 2 else 3 if rank < 37 + 37 ** 2 + 37 ** 3 else 4
            code[w] = _groups(rng, signs, length, used)
    elif setting == "a2":
        signs = c.SYMBOLS[:20]
        full = {n: 0 for n in range(2, 6)}
        for w in ranked:
            length = rng.randint(2, 5)
            while full[length] >= len(signs) ** length:          # every group of this length is taken
                length = rng.randint(2, 5)
            full[length] += 1
            code[w] = _groups(rng, signs, length, used)
    else:
        raise ValueError(setting)
    return [code[w] for w in words]


# ---------- built from parts ----------

def cut(word):
    """Stem and ending. The stem keeps at least two letters."""
    for e in ENDINGS:
        if word.endswith(e) and len(word) - len(e) >= 2:
            return word[:-len(e)], e
    return word, ""


def classes(stems, k, seed):
    """Put every stem in one of k classes by where it turns up in the text (k-means on stretches of BLOCK words)."""
    rng = np.random.default_rng(seed)
    counts = Counter(stems)
    common = [s for s, n in counts.items() if n >= 3]
    index = {s: i for i, s in enumerate(common)}
    blocks = (len(stems) + BLOCK - 1) // BLOCK
    table = np.zeros((len(common), blocks))
    for at, s in enumerate(stems):
        if s in index:
            table[index[s], at // BLOCK] += 1
    table /= np.linalg.norm(table, axis=1, keepdims=True)
    centre = table[rng.choice(len(common), k, replace=len(common) < k)]
    label = np.zeros(len(common), dtype=int)
    for _ in range(25):
        label = (table @ centre.T).argmax(axis=1)
        for j in range(k):
            members = table[label == j]
            centre[j] = members.mean(axis=0) if len(members) else table[rng.integers(len(common))]
        centre /= np.linalg.norm(centre, axis=1, keepdims=True) + 1e-12
    out = {s: int(label[i]) for s, i in index.items()}
    # a rare stem takes the class that is commonest in the stretch where it first turns up
    in_block = np.zeros((blocks, k))
    for at, s in enumerate(stems):
        if s in index:
            in_block[at // BLOCK, out[s]] += 1
    for at, s in enumerate(stems):
        if s not in out:
            out[s] = int(in_block[at // BLOCK].argmax())
    return out


def _detail(rank, slots):
    """The rank-th shortest row of signs: one sign from slots[0], then one from slots[1], ... (last slot repeats)."""
    length, room = 1, len(slots[0])
    while rank >= room:
        rank -= room
        length += 1
        room = 1
        for i in range(length):
            room *= len(slots[min(i, len(slots) - 1)])
    out = []
    for i in reversed(range(length)):
        s = slots[min(i, len(slots) - 1)]
        rank, digit = divmod(rank, len(s))
        out.append(s[digit])
    return "".join(reversed(out))


def parts(words, setting, seed):
    rng = random.Random(f"parts|{setting}|{seed}")
    pieces = [cut(w) for w in words]
    stems = [s for s, _ in pieces]
    if setting == "b1":
        signs = list(c.SIGNS)
        rng.shuffle(signs)
        class_signs, slots, end_signs = signs, [signs], rng.sample(signs, 9)
    elif setting == "b2":
        signs = list(c.SYMBOLS[:39])
        rng.shuffle(signs)
        class_signs, slots, end_signs = signs[:12], [signs[12:18], signs[18:24], signs[24:30]], signs[30:39]
    else:
        raise ValueError(setting)
    group = classes(stems, len(class_signs), seed)
    endings = [e for e, _ in Counter(e for _, e in pieces if e).most_common()]
    end_code = {"": end_signs[0]}
    for i, e in enumerate(endings):
        end_code[e] = end_signs[1 + min(i, 7)]
    stem_code, seen = {}, Counter()
    for s, _ in Counter(stems).most_common():
        k = group[s]
        stem_code[s] = class_signs[k] + _detail(seen[k], slots)
        seen[k] += 1
    return [stem_code[s] + end_code[e] for s, e in pieces]


def make(maker, words, seed):
    kind, setting = maker.split()
    return free(words, setting, seed) if kind == "free" else parts(words, setting, seed)


# ---------- the look-alike test ----------

BINS = ["same line", "1 or 2 lines apart", "3 to 5 lines apart", "6 or more lines apart",
        "other side of the leaf"]
MIN_COUNT = 3


def _distance_at_least_3(a, b):
    """True if it takes three or more changes (swap, add or drop one sign) to turn a into b."""
    if abs(len(a) - len(b)) >= 3:
        return True
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1] >= 3


def lookalike(pages, signs=list, shuffles=200, seed=0, groups=20):
    """Do words that look alike keep to the same pages more than equally common words that do not?

    pages: list of (leaf, stratum, lines) in book order; lines is a list of lists of words. The stratum is
    what the shuffle holds still (section, Currier language and scribe together).
    Look-alike: two different words one change apart (swap, add or drop one sign), both seen MIN_COUNT times
    or more. For each such pair (u, v) one partner pair (u, w) is drawn: w is about as common as v (the nearest
    counts), and three or more changes away from u.
    For every two words on the same page (by how many lines apart) or on the two sides of one leaf, we count
    how often they are a look-alike pair, and how often a partner pair. The same counts are taken after dealing
    the words out again inside each stratum. "Ratio" is count / mean count after dealing out.
    Returns, per bin: ratio for look-alikes, ratio for partners, their quotient with a leave-out range.
    """
    rng = random.Random(seed)
    counts = Counter(w for _, _, lines in pages for line in lines for w in line)
    vocab = sorted(w for w, n in counts.items() if n >= MIN_COUNT)
    ids = {w: i for i, w in enumerate(vocab)}
    v = len(vocab)
    spell = [tuple(signs(w)) for w in vocab]
    by_spell = {s: i for i, s in enumerate(spell)}
    look = set()
    holes = {}
    for i, s in enumerate(spell):
        for k in range(len(s)):
            shorter = s[:k] + s[k + 1:]
            holes.setdefault((k, shorter), []).append(i)
            j = by_spell.get(shorter)
            if j is not None and j != i:
                look.add((min(i, j), max(i, j)))
    for members in holes.values():
        for a in range(len(members)):
            for b in range(a + 1, len(members)):
                look.add((members[a], members[b]))
    look = sorted(look)
    by_count = sorted(range(v), key=lambda i: counts[vocab[i]])
    place = {i: n for n, i in enumerate(by_count)}
    partner = set()
    for u, w in look:
        near = by_count[max(0, place[w] - 12):place[w] + 13]
        near.sort(key=lambda i: abs(counts[vocab[i]] - counts[vocab[w]]))
        choices = [i for i in near if i not in (u, w) and (min(u, i), max(u, i)) not in look
                   and _distance_at_least_3(spell[u], spell[i])]
        if choices:
            pick = rng.choice(choices[:8])
            partner.add((min(u, pick), max(u, pick)))
    tables = []
    for pairs in (look, sorted(partner)):
        t = np.zeros((v + 1) * (v + 1), dtype=bool)
        for a, b in pairs:
            t[a * (v + 1) + b] = t[b * (v + 1) + a] = True
        tables.append(t)
    # tokens
    word, page_of, line_of, leaf_of, stratum_of = [], [], [], [], []
    strata, leaves = {}, {}
    for p, (leaf, stratum, lines) in enumerate(pages):
        for n, line in enumerate(lines):
            for w in line:
                word.append(ids.get(w, v))
                page_of.append(p)
                line_of.append(n)
                leaf_of.append(leaves.setdefault(leaf, len(leaves)))
                stratum_of.append(strata.setdefault(stratum, len(strata)))
    word, page_of, line_of = np.array(word), np.array(page_of), np.array(line_of)
    leaf_of, stratum_of = np.array(leaf_of), np.array(stratum_of)
    # every two tokens on one page, and every two on the two sides of one leaf
    left, right, kind = [], [], []
    for leaf in range(len(leaves)):
        at = np.flatnonzero(leaf_of == leaf)
        if len(at) < 2:
            continue
        a, b = np.triu_indices(len(at), 1)
        a, b = at[a], at[b]
        same = page_of[a] == page_of[b]
        gap = np.abs(line_of[a] - line_of[b])
        k = np.where(~same, 4, np.where(gap == 0, 0, np.where(gap <= 2, 1, np.where(gap <= 5, 2, 3))))
        left.append(a.astype(np.int32))
        right.append(b.astype(np.int32))
        kind.append(k.astype(np.int8))
    left, right, kind = np.concatenate(left), np.concatenate(right), np.concatenate(kind)
    block = np.random.default_rng(seed).permutation(len(pages)) % groups          # leave-out groups of pages
    cell = kind.astype(np.int64) * groups + block[page_of[left]]

    def count(w):
        codes = w[left].astype(np.int64) * (v + 1) + w[right]
        return [np.bincount(cell[t[codes]], minlength=len(BINS) * groups).reshape(len(BINS), groups).astype(float)
                for t in tables]

    seen = count(word)
    dealt = [np.zeros_like(seen[0]), np.zeros_like(seen[1])]
    nrng = np.random.default_rng(seed + 1)
    for _ in range(shuffles):
        order = np.argsort(stratum_of + nrng.random(len(word)), kind="stable")
        new = np.empty_like(word)
        new[np.argsort(stratum_of, kind="stable")] = word[order]
        got = count(new)
        dealt[0] += got[0] / shuffles
        dealt[1] += got[1] / shuffles

    def ratios(keep):
        out = []
        for b in range(len(BINS)):
            look_ratio = seen[0][b, keep].sum() / max(dealt[0][b, keep].sum(), 1e-9)
            part_ratio = seen[1][b, keep].sum() / max(dealt[1][b, keep].sum(), 1e-9)
            out.append((look_ratio, part_ratio, look_ratio / part_ratio if part_ratio > 0 else float("nan")))
        return np.array(out)

    everything = np.ones(groups, dtype=bool)
    value = ratios(everything)
    left_out = np.array([ratios(everything & (np.arange(groups) != g)) for g in range(groups)])
    se = np.sqrt((groups - 1) / groups * ((left_out - left_out.mean(axis=0)) ** 2).sum(axis=0))
    out = {"words used": v, "look-alike pairs": len(look), "partner pairs": len(partner), "bins": {}}
    for b, name in enumerate(BINS):
        out["bins"][name] = {
            "look-alike pairs seen": float(seen[0][b].sum()), "after dealing out": float(dealt[0][b].sum()),
            "partner pairs seen": float(seen[1][b].sum()), "partners after dealing out": float(dealt[1][b].sum()),
            "look-alike ratio": float(value[b, 0]), "partner ratio": float(value[b, 1]),
            "quotient": float(value[b, 2]), "low": float(value[b, 2] - 1.96 * se[b, 2]),
            "high": float(value[b, 2] + 1.96 * se[b, 2])}
    return out
