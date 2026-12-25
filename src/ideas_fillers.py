"""Follow-up 6, idea 3: are some signs fillers (signs put in that carry nothing)?

A "cut" takes one thing out of every word:
  ("any", x)    the sign x wherever it stands
  ("first", x)  the sign x when it is the first sign of a word
  ("last", x)   the sign x when it is the last sign of a word
  ("run", x)    a repeat of x straight after x (xx or xxx becomes x)
A word with nothing left is dropped.

The finder. If a sign was put in with no regard to the word it sits in, then knowing the rest of the word
tells you nothing about whether the sign is there. So for each cut we ask: how much does the word that is
left tell about "was something cut from it"? The score runs from 0 (tells nothing: filler-like) to 1 (tells
everything: a real part of the word). It is worked out on words whose cut form is seen FLOOR times or more,
with the value for a shuffled yes/no taken off, and needs at least NEED words on each side.

For ("run", x) only words that hold x are looked at.

Planted fillers (plant()): six rules, each put into ciphers of real text, so the truth is known.
  front    a new sign put in front of a word, chance 0.3
  back     a new sign put after a word, chance 0.3
  inside   a new sign put at a chance place inside a word, chance 0.3
  double   one of the text's own signs written twice, chance 0.3 each time it comes
  context  a new sign put in front of a word when the word before ends in one of its three commonest
           last signs (chance 0.8), never at the start of a line
  reused   one of the text's own common signs put in front of a word, chance 0.3
"""
import random
from collections import Counter

import numpy as np

FLOOR, NEED, CHANCE = 5, 30, 0.3
RULES = ["front", "back", "inside", "double", "context", "reused"]
KINDS = ["any", "first", "last", "run"]
NULL = "*"


def cut(spell, kind, x):
    """spell: tuple of signs. Returns the tuple with the thing taken out (the same tuple if nothing to take)."""
    if kind == "any":
        return tuple(g for g in spell if g != x)
    if kind == "first":
        return spell[1:] if spell and spell[0] == x else spell
    if kind == "last":
        return spell[:-1] if spell and spell[-1] == x else spell
    if kind == "run":
        return tuple(g for i, g in enumerate(spell) if not (g == x and i and spell[i - 1] == x))
    raise ValueError(kind)


def cut_text(text, kind, x, signs=list):
    """The whole text with the cut made. Words come back as joined strings; empty words are dropped."""
    done = {}
    out = []
    for page in text:
        new_page = []
        for line in page:
            new_line = []
            for w in line:
                if w not in done:
                    done[w] = "".join(cut(tuple(signs(w)), kind, x))
                if done[w]:
                    new_line.append(done[w])
            if new_line:
                new_page.append(new_line)
        if new_page:
            out.append(new_page)
    return out


def entropy(counts):
    x = np.asarray(counts, dtype=float)
    x = x[x > 0]
    p = x / x.sum()
    return float(-(p * np.log2(p)).sum())


def score(words, kind, x, rng, shuffles=20):
    """words: list of (spelling tuple, count). Returns (score, words with the thing, words without) or None."""
    left, flag, weight = [], [], []
    for spell, n in words:
        if kind == "run" and x not in spell:
            continue
        rest = cut(spell, kind, x)
        if not rest:
            continue
        left.append(rest)
        flag.append(rest != spell)
        weight.append(n)
    if not left:
        return None
    ids = {}
    rest_id = np.array([ids.setdefault(r, len(ids)) for r in left])
    flag, weight = np.array(flag), np.array(weight, dtype=float)
    total = np.bincount(rest_id, weights=weight)
    keep = total[rest_id] >= FLOOR
    rest_id, flag, weight = rest_id[keep], flag[keep], weight[keep]
    yes, no = weight[flag].sum(), weight[~flag].sum()
    if yes < NEED or no < NEED:
        return None
    with_it = np.bincount(rest_id[flag], weights=weight[flag], minlength=len(ids))
    without = np.bincount(rest_id[~flag], weights=weight[~flag], minlength=len(ids))
    both = with_it + without
    h_flag = entropy([yes, no])

    def tie(a, b):
        return h_flag + entropy(a + b) - entropy(np.concatenate([a, b]))

    seen = tie(with_it, without)
    base = 0.0
    share = yes / (yes + no)
    whole = both.astype(np.int64)
    for _ in range(shuffles):                       # deal the yes/no out again over the same words
        a = rng.binomial(whole, share).astype(float)
        base += tie(a, both - a) / shuffles
    return float((seen - base) / max(h_flag - base, 1e-9)), float(yes), float(no)


def all_scores(text, signs=list, seed=0, share=0.01):
    """Score every cut whose sign makes up at least `share` of the signs. Sorted, most filler-like first."""
    rng = np.random.default_rng(seed)
    counts = Counter(w for page in text for line in page for w in line)
    words = [(tuple(signs(w)), n) for w, n in counts.items()]
    sign_count = Counter()
    for spell, n in words:
        for g in spell:
            sign_count[g] += n
    total = sum(sign_count.values())
    out = []
    for x in sorted(sign_count):
        if sign_count[x] < share * total and x != NULL:
            continue
        for kind in KINDS:
            got = score(words, kind, x, rng)
            if got is not None:
                out.append({"kind": kind, "sign": x, "score": got[0], "with": got[1], "without": got[2]})
    out.sort(key=lambda r: r["score"])
    for rank, r in enumerate(out, 1):
        r["rank"] = rank
    return out


def plant(text, rule, seed):
    """Put a filler into a text (pages -> lines -> words, one character a sign). Returns (text, (kind, sign))."""
    rng = random.Random(f"plant|{rule}|{seed}")
    signs = Counter(g for page in text for line in page for w in line for g in w)
    common = [g for g, _ in signs.most_common(8)]
    last_three = {g for g, _ in Counter(w[-1] for page in text for line in page for w in line).most_common(3)}
    own = rng.choice(common)
    out = []
    for page in text:
        new_page = []
        for line in page:
            new_line = []
            for i, w in enumerate(line):
                if rule == "front":
                    w = (NULL if rng.random() < CHANCE else "") + w
                elif rule == "back":
                    w = w + (NULL if rng.random() < CHANCE else "")
                elif rule == "inside":
                    if len(w) > 1 and rng.random() < CHANCE:
                        at = rng.randint(1, len(w) - 1)
                        w = w[:at] + NULL + w[at:]
                elif rule == "double":
                    w = "".join(g + g if g == own and rng.random() < CHANCE else g for g in w)
                elif rule == "context":
                    if i and line[i - 1][-1] in last_three and rng.random() < 0.8:
                        w = NULL + w
                elif rule == "reused":
                    w = (own if rng.random() < CHANCE else "") + w
                else:
                    raise ValueError(rule)
                new_line.append(w)
            new_page.append(new_line)
        out.append(new_page)
    truth = {"front": ("first", NULL), "back": ("last", NULL), "inside": ("any", NULL),
             "double": ("run", own), "context": ("first", NULL), "reused": ("first", own)}[rule]
    return out, truth


def rank_of(scores, truth):
    """Where the true filler stands in the list (1 is best). "any" and the right place both count for a new sign."""
    kind, sign = truth
    for r in scores:
        if r["sign"] == sign and (r["kind"] == kind or (sign == NULL and r["kind"] in ("any", kind))):
            return r["rank"], r["score"]
    return None, None
