"""Follow-up 4, technique 6: the simplest change that gives a text maker the join, and stops it at line ends.

    python src/tie_makers.py search         # 300 settings for each maker on the exploring half, keep 10, 100 texts
    python src/tie_makers.py check          # the frozen 10 settings in the second half's shape (after the commit)

Two makers, the same change in both: the writer looks at the last sign just written and lets it sway what
comes next. At the start of a line there is no last sign, so each line starts fresh.

  C  copy-and-change. The word stock and its order are the text that Timm and Schinner publish as the output
     of their own program (it has the right letters). The change: instead of always writing the next word of
     that stream, the writer looks at the next few and picks one, swayed by how its first sign suits the last
     sign written. Words passed over wait their turn.
  V  many-signs cipher. Every plain letter has several code groups. The change: for the first letter of a
     word the writer picks among that letter's code groups, swayed by how the group's first sign suits the
     last sign written. The message can still be read back.

"Suits" is a table taken from the exploring half of the book: how much more often than chance each last sign
is followed by each first sign. So the size of the join is put in, not explained. What is tested is everything
else: numbers that were not used in the fitting.

Fitting uses only: how easy the letters are to guess (M1), the size of the join, and the mean word length.
"""
import csv
import json
import random
import sys
from collections import Counter

import numpy as np

import measures as m
import tie
import tie_explore as te
import tie_more as tm
from loader import ROOT, glyphs
from make_compare_texts import read
from tie import LINE_END, Tokens, tie_excess

RESULTS = ROOT / "results"
WORK = ROOT / "work"
SETTINGS, KEEP, SEEDS = 300, 10, 10
PLAIN = ["latin_1484_travel", "italian_1350s_chronicle"]
SCORED = ["M5 space rule", "M6 split words", "M7 endings", "M8 words seen once", "M10 near copies",
          "tie across line ends (bits)", "tie two words away", "first sign with first sign",
          "extra from the whole first word", "extra from the rest of the second word",
          "share of the tie in its biggest pair", "inside-word liking across spaces"]
FITTED = ["M1 letters", "join", "word length"]


# ---------- what is taken from the book ----------

class Half:
    def __init__(self, which, language="B"):
        reason = "follow-up 4: makers scored against the second half, settings frozen" if which == "check" else None
        pages = [p for p in tie.load_half(which, reason=reason) if p.language == language]
        self.pages = pages
        self.tokens = Tokens(pages, language)
        self.shape = [[len(l.words) for l in p.lines if l.kind[0] == "P" and l.words] for p in pages]
        self.shape = [p for p in self.shape if p]

    def habit(self):
        """(last sign, first sign) -> log2 of how much more often than chance; and each pair's share of the tie."""
        t = self.tokens
        at = t.pairs()
        pmi, p = te.habit_table(t, at)
        ln, fn = t.names("last1"), t.names("first1")
        cells = p * pmi
        order = np.argsort(-cells, axis=None)
        ranked = [(ln[int(f) // p.shape[1]][0], fn[int(f) % p.shape[1]][0]) for f in order]
        table = {(ln[i][0], fn[j][0]): float(pmi[i, j]) for i in range(p.shape[0]) for j in range(p.shape[1])
                 if p[i, j] * len(at) >= 3}
        return table, ranked

    def pool(self):
        counts = Counter()
        t = self.tokens
        freq = np.bincount(t.word, minlength=len(t.vocab))
        for s, f in zip(t.spell, freq):
            for n in (1, 2, 3):
                for i in range(len(s) - n + 1):
                    counts[s[i:i + n]] += int(f)
        clean = {k: v for k, v in counts.items() if all(x.isascii() and x.isalpha() for x in k)}
        singles = sorted((k for k in clean if len(k) == 1 and clean[k] >= 50), key=lambda k: -clean[k])
        ok = {s[0] for s in singles}
        longer = [sorted((k for k in clean if len(k) == n and set(k) <= ok), key=lambda k: -clean[k])[:50] for n in (2, 3)]
        pool = singles + longer[0] + longer[1]
        return pool, [clean[k] for k in pool]


# ---------- measuring a text ----------

def numbers(pages=None, half=None, n=30, seed=0):
    """pages: pages -> lines -> words (EVA strings). Or half: a Half of the book."""
    if half is not None:
        frozen = m.from_manuscript(half.pages, glyphs)
        t = half.tokens
    else:
        frozen = m.from_words(pages, signs=glyphs)
        t = Tokens(rows=[(p, line, None, False, None) for p, page in enumerate(pages) for line in page])
    rng = np.random.default_rng(seed)
    f = m.measure_all(frozen, n=n, seed=seed)
    at = t.pairs()
    last, first = t.feature("last1"), t.feature("first1")

    def ex(a, b, g):
        return tie.excess(a, b, g, rng, n)[0]
    a, b, pg = last[t.word[at]], first[t.word[at + 1]], t.page[at]
    out = {"M1 letters": f["M1"], "join": ex(a, b, pg),
           "word length": float(np.mean([len(t.spell[w]) for w in t.word])),
           "M5 space rule": f["M5"], "M6 split words": f["M6"], "M7 endings": f["M7"],
           "M8 words seen once": f["M8"], "M10 near copies": f["M10"]}
    ends = t.pairs((LINE_END,))
    out["tie across line ends (bits)"] = ex(last[t.word[ends]], first[t.word[ends + 1]], t.page[ends])
    far = t.pairs(lag=2)
    out["tie two words away"] = ex(last[t.word[far]], first[t.word[far + 2]], t.page[far])
    out["first sign with first sign"] = ex(first[t.word[at]], b, pg)
    whole = t.feature("word")[t.word[at]]
    out["extra from the whole first word"] = tie.excess(b, whole, tie.group_key(pg, a), rng, n)[0]
    rest = t.feature("rest_first")[t.word[at + 1]]
    out["extra from the rest of the second word"] = ex(a, rest, tie.group_key(pg, b))
    ka, kb = int(last.max()) + 1, int(first.max()) + 1
    joint = np.bincount(a * kb + b, minlength=ka * kb).reshape(ka, kb) / len(a)
    outer = joint.sum(1, keepdims=True) * joint.sum(0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        cells = np.where(joint > 0, joint * np.log2(joint / outer), 0.0)
    out["share of the tie in its biggest pair"] = float(cells.max() / cells.sum()) if cells.sum() > 0 else float("nan")
    table = tm.inside_word_table(t)
    pa, pb = np.bincount(a, minlength=ka) / len(a), np.bincount(b, minlength=kb) / len(b)
    out["inside-word liking across spaces"] = float(table[a, b].mean() - pa @ table @ pb)
    return {k: float(v) for k, v in out.items()}


# ---------- the makers ----------

_sample = []


def sample_words():
    if not _sample:
        for line in (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                _sample.extend(line.split())
    return _sample


def sway(table, ranked, cells):
    """The table cut down to its `cells` biggest pairs (0 = all of it)."""
    if not cells:
        return table
    keep = set(ranked[:cells])
    return {k: v for k, v in table.items() if k in keep}


def make_copy(setting, shape, table, ranked, seed):
    """Maker C. setting: look (how many coming words the writer looks at), pull (how strongly the last sign
    sways the pick), cells (how many sign pairs the writer cares about; 0 = all)."""
    rng = random.Random(seed)
    words = sample_words()
    start = rng.randrange(len(words))
    stream = iter(words[start:] + words[:start] + words[start:])
    tab = sway(table, ranked, setting["cells"])
    waiting, pages = [], []
    for page in shape:
        out = []
        for count in page:
            line = []
            for i in range(count):
                while len(waiting) < setting["look"]:
                    waiting.append(next(stream))
                if i == 0:
                    pick = 0                                   # a new line: nothing to suit, take the oldest
                else:
                    last = glyphs(line[-1])[-1]
                    weights = [2.0 ** (setting["pull"] * tab.get((last, glyphs(w)[0]), 0.0)) for w in waiting]
                    pick = rng.choices(range(len(waiting)), weights)[0]
                line.append(waiting.pop(pick))
            out.append(line)
        pages.append(out)
    return pages


def make_key(letters, pool, pool_count, rng, variants, length_weight, by_count):
    """Each letter gets up to `variants` code groups from the pool; no group is the start of another."""
    left = list(range(len(pool)))
    key = {x: [] for x in letters}
    for _ in range(variants):
        for letter in letters:
            if not left:
                break
            weights = [length_weight[len(pool[i]) - 1] * (pool_count[i] if by_count else 1) for i in left]
            if sum(weights) <= 0:
                break
            g = pool[rng.choices(left, weights)[0]]
            key[letter].append(g)
            left = [i for i in left if pool[i][:len(g)] != g and g[:len(pool[i])] != pool[i]]
    return key if all(key.values()) else None


_plain = {}


def make_cipher(setting, shape, table, ranked, pool, seed):
    """Maker V. setting: book, variants, length weights, by_count, key seed, unit ("words": a written word is a
    plain word; "chunks": a written word is one or two plain letters, `single` = share of ones), pull, cells."""
    if setting["book"] not in _plain:
        _plain[setting["book"]] = read(setting["book"])
    plain = _plain[setting["book"]]
    letters = [x for x, _ in Counter("".join(plain)).most_common()]
    key = make_key(letters, pool[0], pool[1], random.Random(setting["key"]), setting["variants"],
                   setting["weights"], setting["by_count"])
    if key is None:
        return None
    rng = random.Random(seed)
    tab = sway(table, ranked, setting["cells"])
    need = sum(map(sum, shape))
    start = rng.randrange(len(plain))
    text = plain[start:] + plain[:start]
    if setting["unit"] == "words":
        units = (text * (need // len(text) + 1))[:need]
    else:
        stream = "".join(text)
        units, at = [], 0
        while len(units) < need:
            if at + 2 > len(stream):
                at = 0
            k = 1 if rng.random() < setting["single"] else 2
            units.append(stream[at:at + k])
            at += k
    pages, n = [], 0
    for page in shape:
        out = []
        for count in page:
            line, last = [], None
            for u in units[n:n + count]:
                groups = []
                for j, letter in enumerate(u):
                    options = key[letter]
                    if j == 0 and last is not None and len(options) > 1:
                        weights = [2.0 ** (setting["pull"] * tab.get((last, g[0]), 0.0)) for g in options]
                        groups.append(rng.choices(options, weights)[0])
                    else:
                        groups.append(rng.choice(options))
                word = [s for g in groups for s in g]
                last = word[-1]
                line.append("".join(word))
            n += count
            out.append(line)
        pages.append(out)
    return pages


def draw(maker, index):
    rng = random.Random(f"tie-{maker}-{index}")
    s = {"maker": maker, "index": index, "pull": round(rng.uniform(0.2, 3.0), 2), "cells": rng.choice([1, 2, 3, 5, 8, 0, 0, 0])}
    if maker == "C":
        s["look"] = rng.randint(2, 15)
    else:
        s.update({"book": rng.choice(PLAIN), "variants": rng.randint(2, 6),
                  "weights": [round(rng.random(), 2), round(rng.random(), 2), round(rng.random() * 0.6, 2)],
                  "by_count": rng.random() < 0.5, "key": rng.randrange(10 ** 6),
                  "unit": rng.choice(["words", "chunks"]), "single": round(rng.uniform(0.2, 0.9), 2)})
    return s


def make(setting, half_stuff, seed):
    shape, table, ranked, pool = half_stuff
    if setting["maker"] == "C":
        return make_copy(setting, shape, table, ranked, seed)
    return make_cipher(setting, shape, table, ranked, pool, seed)


def quick(pages):
    """The three fitted numbers only."""
    frozen = m.from_words(pages, signs=glyphs)
    rng = np.random.default_rng(0)
    base = np.mean([frozen.raw_m3(frozen.shuffle_page(rng)) for _ in range(5)])
    length = float(sum(len(s) * f for s, f in zip(frozen.spell, frozen.freq)) / frozen.n)
    return {"M1 letters": frozen.m1(), "join": frozen.raw_m3(frozen.word) - float(base), "word length": length}


def loss(got, target):
    return float(sum(((got[k] - target[k]) / (0.1 * target[k])) ** 2 for k in FITTED))


def spread(rows, book):
    out = {}
    for k in FITTED + SCORED:
        values = np.array([r[k] for r in rows], dtype=float)
        low, high = np.nanpercentile(values, [2.5, 97.5])
        out[k] = {"book": round(book[k], 4), "low": round(float(low), 4), "middle": round(float(np.nanmedian(values)), 4),
                  "high": round(float(high), 4), "in range": bool(low <= book[k] <= high)}
    return out


def run(which):
    explore = Half("explore")
    table, ranked = explore.habit()
    pool = explore.pool()
    out_path = RESULTS / f"tie_makers_{which}.json"
    out = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    if which == "search":
        target_half = explore
    else:
        target_half = Half("check")
        frozen_settings = json.loads((RESULTS / "tie_makers_search.json").read_text(encoding="utf-8"))
    shape = target_half.shape
    stuff = (shape, table, ranked, pool)
    if "book" not in out:
        out["book"] = numbers(half=target_half)
        out["words"] = int(sum(map(sum, shape)))
    target = out["book"]
    for maker in ("C", "V"):
        if maker in out:
            continue
        if which == "search":
            tries, failed = [], 0
            for i in range(SETTINGS):
                s = draw(maker, i)
                pages = make(s, stuff, seed=1000 + i)
                if pages is None:
                    failed += 1
                    continue
                got = quick(pages)
                tries.append((loss(got, target), s, got))
                if i % 50 == 0:
                    print(maker, i, round(tries[-1][0], 2), flush=True)
            tries.sort(key=lambda x: x[0])
            best = [{"setting": s, "loss": round(l, 3), "fit": {k: round(v, 4) for k, v in g.items()}}
                    for l, s, g in tries[:KEEP]]
            all_losses = [round(l, 2) for l, _, _ in tries]
        else:
            best = frozen_settings[maker]["best"]
            failed, all_losses = 0, []
        rows = []
        for b_i, b in enumerate(best):
            for seed in range(SEEDS):
                pages = make(b["setting"], stuff, seed=50000 + 100 * b_i + seed)
                row = numbers(pages=pages, seed=seed)
                row.update({"setting": b_i, "seed": seed})
                rows.append(row)
            print(maker, "setting", b_i, "done", flush=True)
        out[maker] = {"best": best, "settings tried": SETTINGS if which == "search" else 0,
                      "could not make a text": failed, "losses": all_losses, "ranges": spread(rows, target),
                      "texts": rows}
        out_path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


def show(out):
    for maker in ("C", "V"):
        print("==", maker, "best settings:")
        for b in out[maker]["best"][:3]:
            print("   ", b)
        for k, r in out[maker]["ranges"].items():
            print("   %-42s book %8.4f   maker %8.4f to %8.4f (middle %8.4f)  %s" % (
                k, r["book"], r["low"], r["high"], r["middle"], "in" if r["in range"] else "OUT"))


if __name__ == "__main__":
    show(run(sys.argv[1]))
