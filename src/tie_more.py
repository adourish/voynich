"""Follow-up 4, second file: choosing against changing, pair by pair, and a cipher of verse.

    python src/tie_more.py mix explore      # are the favoured words 'chosen' or 'changed'? (explore half)
    python src/tie_more.py mix check        # the same on the second half, after the claims are committed
    python src/tie_more.py inside explore   # does the tie follow the order of signs inside words?
    python src/tie_more.py verse            # a many-signs cipher of verse: own lines, arbitrary cuts, scrambled

The mixture test, for one favoured pair such as "ends in y, then starts with q":
  take the q-words that stand after a y-word. If q-words are simply CHOSEN more often there, they are the same
  mix of q-words as anywhere else. If other words are CHANGED into q-words there (a q put in front, a first
  sign swapped, a first sign dropped), part of them must look like changed copies of other words.
  We fit one number, the changed share: 0 means all chosen. Texts with a known cause show what each gives.
"""
import json
import random
import sys
from collections import Counter

import numpy as np

import controls
import tie
import tie_explore as te
from loader import ROOT
from tie import LINE_END, Tokens

RESULTS = ROOT / "results"
CELLS = {"B": [("y", "q"), ("r", "a"), ("n", "ch"), ("n", "o"), ("l", "k")],
         "A": [("r", "a"), ("y", "q"), ("l", "d"), ("y", "k")]}
WAYS = ("put in front", "put in front of its usual follower", "first sign swapped", "first sign dropped")


def usual_follower(words, first):
    """The sign that most often comes second in words that start with `first` (for q this is o)."""
    c = Counter(w[1] for w in words if len(w) >= 2 and w[0] == first)
    return c.most_common(1)[0][0] if c else None


# ---------- the mixture test ----------

def pair_lists(t):
    at = t.pairs()
    return at, [t.spell[w] for w in t.word[at]], [t.spell[w] for w in t.word[at + 1]], t.page[at]


def changed_share(prev, nxt, rows, last, first, way):
    """Best-fitting share of the first-sign words after a last-sign word that look like changed copies."""
    after, elsewhere, donors = Counter(), Counter(), Counter()
    follower = usual_follower(nxt, first) if way == "put in front of its usual follower" else None
    for r in rows:
        p, w = prev[r], nxt[r]
        if p[-1] == last:
            if w[0] == first:
                after[w] += 1
        else:
            if w[0] == first:
                elsewhere[w] += 1
            if way == "put in front":
                donors[(first,) + w] += 1                 # any word with the sign put in front
            elif way == "put in front of its usual follower" and w[0] == follower:
                donors[(first,) + w] += 1
            elif way == "first sign swapped" and w[0] != first and len(w) >= 1:
                donors[(first,) + w[1:]] += 1
            elif way == "first sign dropped" and len(w) >= 2 and w[1] == first:
                donors[w[1:]] += 1
    n = sum(after.values())
    if n < 20 or not elsewhere or not donors:
        return float("nan")
    types = list(after)
    counts = np.array([after[w] for w in types], dtype=float)
    floor = 0.02 / len(types)
    p0 = 0.98 * np.array([elsewhere[w] for w in types]) / sum(elsewhere.values()) + floor
    q = 0.98 * np.array([donors[w] for w in types]) / sum(donors.values()) + floor
    grid = np.linspace(0, 1, 101)
    like = [(counts * np.log((1 - g) * p0 + g * q)).sum() for g in grid]
    return float(grid[int(np.argmax(like))])


def share_with_range(t, last, first, way, boots=100, seed=0):
    at, prev, nxt, page = pair_lists(t)
    rng = np.random.default_rng(seed)
    value = changed_share(prev, nxt, range(len(at)), last, first, way)
    by_page = [np.flatnonzero(page == p) for p in np.unique(page)]
    draws = []
    for _ in range(boots):
        rows = np.concatenate([by_page[k] for k in rng.integers(0, len(by_page), len(by_page))])
        draws.append(changed_share(prev, nxt, rows, last, first, way))
    low, high = np.nanpercentile(draws, [2.5, 97.5])
    return [round(value, 2), round(float(low), 2), round(float(high), 2)]


def plant_change(t, last, first, way, target, seed):
    """Words shuffled inside pages, then one known change rule applied after every word ending in `last`,
    often enough to give `target` favoured pairs."""
    rng = np.random.default_rng(seed)
    starts = np.flatnonzero(np.r_[True, t.line[1:] != t.line[:-1]])
    ends = np.r_[starts[1:], t.n]
    order = t.word[np.argsort(t.page + rng.random(t.n), kind="stable")]
    lines = [[list(t.spell[w]) for w in order[s:e]] for s, e in zip(starts, ends)]

    follower = usual_follower(t.spell, first)

    def can(w):
        if way == "put in front":
            return w[0] != first
        if way == "put in front of its usual follower":
            return w[0] == follower
        if way == "first sign swapped":
            return w[0] != first
        return len(w) >= 2 and w[1] == first

    have = sum(1 for l in lines for a, b in zip(l, l[1:]) if a[-1] == last and b[0] == first)
    could = sum(1 for l in lines for a, b in zip(l, l[1:]) if a[-1] == last and can(b))
    chance = min(1.0, max(0.0, (target - have) / max(could, 1)))
    rows = []
    for (s, e), l in zip(zip(starts, ends), lines):
        out = [l[0]]
        for a, b in zip(l, l[1:]):                         # `a` is the word as first written, before any change
            if a[-1] == last and can(b) and rng.random() < chance:
                b = [first] + b if way.startswith("put in front") else ([first] + b[1:] if way == "first sign swapped" else b[1:])
            out.append(b)
        rows.append((int(t.page[s]), ["\t".join(w) for w in out], None, False, None))
    return Tokens(rows=rows, signs=lambda w: w.split("\t")), chance


def mixture(t, language, copies=8, seed=0):
    out = {}
    at, prev, nxt, page = pair_lists(t)
    strength = te.tune(t, "choose", te.plain_tie(t), seed)
    chosen = [te.planted(t, "choose", strength, seed + 200 + k) for k in range(copies)]
    for last, first in CELLS[language]:
        seen = sum(1 for p, w in zip(prev, nxt) if p[-1] == last and w[0] == first)
        cell = {"pairs seen": seen}
        for way in WAYS:
            row = {"book": share_with_range(t, last, first, way, seed=seed)}
            null = [changed_share(*pair_lists(c)[1:3], range(len(c.pairs())), last, first, way) for c in chosen]
            row["if chosen (8 made texts): mean, low, high"] = [round(float(np.nanmean(null)), 2),
                                                               round(float(np.nanmin(null)), 2),
                                                               round(float(np.nanmax(null)), 2)]
            alt, chances = [], []
            for k in range(copies):
                fake, chance = plant_change(t, last, first, way, seen, seed + 300 + k)
                chances.append(chance)
                alt.append(changed_share(*pair_lists(fake)[1:3], range(len(fake.pairs())), last, first, way))
            row["if changed this way (8 made texts): mean, low, high"] = [round(float(np.nanmean(alt)), 2),
                                                                         round(float(np.nanmin(alt)), 2),
                                                                         round(float(np.nanmax(alt)), 2)]
            row["share of fitting words that had to be changed"] = round(float(np.mean(chances)), 2)
            cell[way] = row
        out[f"{last} then {first}"] = cell
        print(language, last, first, json.dumps(cell), flush=True)
    return out


def mirrored(t):
    """The same text read backwards (words and signs), so that the first word of a pair can be tested the same way."""
    rows, start = [], 0
    starts = np.flatnonzero(np.r_[True, t.line[1:] != t.line[:-1]])
    ends = np.r_[starts[1:], t.n]
    for s, e in zip(starts, ends):
        words = ["\t".join(reversed(t.spell[w])) for w in t.word[s:e]][::-1]
        gaps = [".,-"[g] for g in t.gap[s:e - 1]][::-1]
        rows.append((int(t.page[s]), words, gaps, False, None))
    return Tokens(rows=rows, signs=lambda w: w.split("\t"))


def run_mix(half):
    reason = "follow-up 4: the frozen mixture test of PLAN.md on the second half" if half == "check" else None
    pages = tie.load_half(half, reason=reason)
    path = RESULTS / f"tie_mixture_{half}.json"
    out = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for language in ("B", "A"):
        t = Tokens(pages, language)
        if language not in out:
            out[language] = mixture(t, language)
            path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
        key = language + " first word changed (text read backwards)"
        if key not in out:
            back = mirrored(t)
            global CELLS
            keep = CELLS
            CELLS = {language: [(b, a) for a, b in keep[language]]}
            out[key] = mixture(back, language)
            CELLS = keep
            path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


# ---------- is the tie the same thing as the order of signs inside a word? ----------

def inside_word_table(t):
    """log2( share of inside-word neighbours that are "a then b" / (how common a is * how common b is) ).

    How common a sign is counts every place in a word. So a pair of common signs that hardly ever stand
    together inside a word (such as y then q) gets a low value. Lightly smoothed; ids as last1 / first1.
    """
    last_ids = {v: i for i, v in t.names("last1").items()}
    first_ids = {v: i for i, v in t.names("first1").items()}
    ka, kb = len(last_ids), len(first_ids)
    counts = np.full((ka, kb), 0.1)
    pa, pb = np.full(ka, 0.1), np.full(kb, 0.1)
    freq = np.bincount(t.word, minlength=len(t.vocab))
    for s, f in zip(t.spell, freq):
        for a, b in zip(s, s[1:]):
            if (a,) in last_ids and (b,) in first_ids:
                counts[last_ids[(a,)], first_ids[(b,)]] += f
        for a in s:
            if (a,) in last_ids:
                pa[last_ids[(a,)]] += f
            if (a,) in first_ids:
                pb[first_ids[(a,)]] += f
    return np.log2((counts / counts.sum()) / np.outer(pa / pa.sum(), pb / pb.sum()))


def inside_word_score(t, seed=0, boots=300):
    """Mean inside-word liking of the sign pairs that meet across each kind of gap, less the same for re-dealt pairs."""
    rng = np.random.default_rng(seed)
    table = inside_word_table(t)
    last, first = t.feature("last1"), t.feature("first1")
    out = {}
    for kind, name in tie.KIND_NAMES.items():
        at = t.pairs((kind,))
        if len(at) < 30:
            continue
        a, b, pg = last[t.word[at]], first[t.word[at + 1]], t.page[at]
        pa = np.bincount(a, minlength=table.shape[0]) / len(a)
        pb = np.bincount(b, minlength=table.shape[1]) / len(b)
        gain = table[a, b] - float(pa @ table @ pb)
        pages = [np.flatnonzero(pg == p) for p in np.unique(pg)]
        draws = [gain[np.concatenate([pages[k] for k in rng.integers(0, len(pages), len(pages))])].mean()
                 for _ in range(boots)]
        out[name] = [round(float(gain.mean()), 3)] + [round(float(x), 3) for x in np.percentile(draws, [2.5, 97.5])]
    # the same for sure spaces without the pair "y then q", and the inside-word liking of the top pairs
    at = t.pairs((tie.SURE,))
    a, b = last[t.word[at]], first[t.word[at + 1]]
    names_a, names_b = t.names("last1"), t.names("first1")
    cells = {}
    for x, y in (("y", "q"), ("r", "a"), ("n", "ch"), ("n", "o"), ("l", "k"), ("s", "a"), ("o", "l"), ("l", "d"), ("y", "k")):
        ia = [i for i, v in names_a.items() if v == (x,)]
        ib = [i for i, v in names_b.items() if v == (y,)]
        if ia and ib:
            cells[f"{x} then {y}"] = round(float(table[ia[0], ib[0]]), 2)
    out["inside-word liking of the main pairs (log2; above 0 = liked inside words)"] = cells
    return out


def run_inside(half):
    reason = "follow-up 4: the frozen inside-word check of PLAN.md on the second half" if half == "check" else None
    pages = tie.load_half(half, reason=reason)
    out = {language: inside_word_score(Tokens(pages, language)) for language in ("B", "A")}
    (RESULTS / f"tie_inside_{half}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


# ---------- a cipher of verse ----------

def verse_versions(seed, limit=40000):
    rows, n = [], 0
    for r in te.verse_rows():
        if n >= limit:
            break
        rows.append(r)
        n += len(r)
    flat = [w for r in rows for w in r]
    lengths = [len(r) for r in rows]
    rng = random.Random(seed)

    def cut(words, sizes):
        out, at = [], 0
        for k in sizes:
            out.append(words[at:at + k])
            at += k
        return out
    cipher = controls.verbose(flat, seed, variants=2)[0]
    mixed = lengths[:]
    rng.shuffle(mixed)
    letters = list("".join(flat))
    rng.shuffle(letters)
    scrambled, at = [], 0
    for w in flat:
        scrambled.append("".join(letters[at:at + len(w)]))
        at += len(w)
    twin = controls.verbose(scrambled, seed, variants=2)[0]
    return {"own lines": cut(cipher, lengths), "arbitrary cuts": cut(cipher, mixed), "scrambled": cut(twin, lengths)}


def line_ties(rows, block=40, seed=0):
    t = Tokens(rows=[(i // block, words, None, False, None) for i, words in enumerate(rows)], signs=list)
    rng = np.random.default_rng(seed)
    last, first = t.feature("last1"), t.feature("first1")
    out = {}
    for name, at in (("inside", t.pairs()), ("across", t.pairs((LINE_END,)))):
        out[name] = tie.excess(last[t.word[at]], first[t.word[at + 1]], t.page[at], rng, 30)[0]
    return out


def run_verse():
    path = RESULTS / "tie_verse_cipher.json"
    out = {"keys": []}
    for seed in range(1, 21):
        row = {"seed": seed}
        for name, rows in verse_versions(seed).items():
            ties = line_ties(rows)
            row[name] = {k: round(v, 4) for k, v in ties.items()}
        out["keys"].append(row)
        path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(row, flush=True)
    own = np.array([[r["own lines"]["inside"], r["own lines"]["across"]] for r in out["keys"]])
    cut = np.array([[r["arbitrary cuts"]["inside"], r["arbitrary cuts"]["across"]] for r in out["keys"]])
    scr = np.array([[r["scrambled"]["inside"], r["scrambled"]["across"]] for r in out["keys"]])
    share_own, share_cut = own[:, 1] / own[:, 0], cut[:, 1] / cut[:, 0]
    out["summary"] = {
        "tie inside lines, own lines: middle, lowest, highest": [round(float(x), 4) for x in (np.median(own[:, 0]), own[:, 0].min(), own[:, 0].max())],
        "leak share, own lines: middle, lowest, highest": [round(float(x), 3) for x in (np.median(share_own), share_own.min(), share_own.max())],
        "leak share, arbitrary cuts: middle, lowest, highest": [round(float(x), 3) for x in (np.median(share_cut), share_cut.min(), share_cut.max())],
        "keys where own lines leak less than arbitrary cuts": int((share_own < share_cut).sum()),
        "scrambled: tie inside lines, middle and highest": [round(float(np.median(scr[:, 0])), 4), round(float(scr[:, 0].max()), 4)],
        "scrambled: tie across line ends, middle and highest": [round(float(np.median(scr[:, 1])), 4), round(float(scr[:, 1].max()), 4)]}
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "mix":
        run_mix(sys.argv[2])
    elif sys.argv[1] == "inside":
        run_inside(sys.argv[2])
    else:
        run_verse()
