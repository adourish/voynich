"""Round 9: build the materials for two blind-reading tests, with a sealed key.

Every passage is re-lettered: each sign is swapped for a letter by a secret key drawn fresh for each item,
so a reader cannot recognise a text from memory of its spelling. Held-back leaves are never loaded.

Sources ("classes"):
  VB      Currier B paragraph lines, as written          VA     Currier A paragraph lines, as written
  VBshuf  a Currier B page with its words dealt at random into the same lines
  VBslot  a Currier B page with every word rebuilt from the slot model (same word lengths)
  LAT     Latin prose (1484), wrapped into lines of Currier B length     LATshuf  the same with words shuffled in each chunk
  ITA     Italian prose (1350s), wrapped the same way                    ITAshuf  likewise

Test Q (qualifying round, "odd one out"): three passages of 8 lines from three different pages, two of one
class and one of another. Chance is 1 in 3.
Test N ("pick the next line"): 6 lines in a row, then four candidates for the 7th: the true one and three
other lines of the same page, close to it in word count. Chance is 1 in 4.
Test M (memory check): five single passages; the reader is asked what the text is.

    python -I src/blind_make.py
"""
import json
import random
import string
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs
import geometry_run as geo
import linebreak_run as lb

SEED = 20261226
OUT = ROOT / "results" / "blind"
Q_LINES, N_STEM, PER_Q, PER_N = 8, 6, 8, 16
LETTERS = string.ascii_lowercase + string.ascii_uppercase


def voynich_pages(pages, lang, least):
    out = []
    for p in pages:
        if p.language != lang:
            continue
        lines = [(bool(l.starts_paragraph), [tuple(glyphs(w)) for w in l.words if glyphs(w)])
                 for l in p.lines if l.kind[:1] == "P"]
        lines = [(s, ws) for s, ws in lines if ws]
        if len(lines) >= least:
            out.append(lines)
    return out


def shuffled(page, rng):
    pool = [w for _s, ws in page for w in ws]
    rng.shuffle(pool)
    it = iter(pool)
    return [(s, [next(it) for _ in ws]) for s, ws in page]


def slotted(page, model, rng):
    return [(s, [tuple(geo.make_word(len(w), model, rng)) for w in ws]) for s, ws in page]


def prose_pages(name, lengths, rng, chunk=30, shuffle=False):
    words = [w.lower() for w in (ROOT / "data/compare" / name).read_text(encoding="utf-8").split()]
    lines = lb.wrap(words, lengths)
    pages = [lines[i:i + chunk] for i in range(0, len(lines) - chunk + 1, chunk)]
    out = []
    for pg in pages:
        pg = [(False, list(ws)) for ws in pg]
        out.append(shuffled(pg, rng) if shuffle else pg)
    return out


def reletter(passages, rng):
    """One secret key for the whole item. passages: list of lists of lines (lists of sign-tuples)."""
    signs = sorted({s for ps in passages for line in ps for w in line for s in w})
    pool = list(LETTERS[:26]) if len(signs) <= 26 else list(LETTERS)
    rng.shuffle(pool)
    key = dict(zip(signs, pool))
    return [[" ".join("".join(key[s] for s in w) for w in line) for line in ps] for ps in passages]


def window(page, n, rng):
    i = rng.randrange(0, len(page) - n + 1)
    return [ws for _s, ws in page[i:i + n]]


def main():
    rng = random.Random(SEED)
    pages = load()
    B, A = voynich_pages(pages, "B", 14), voynich_pages(pages, "A", 10)
    model = geo.positional_model(pages, "B")
    lengths = [len(ws) for pg in B for _s, ws in pg]
    src = {"VB": B, "VA": A,
           "VBshuf": [shuffled(pg, rng) for pg in B], "VBslot": [slotted(pg, model, rng) for pg in B],
           "LAT": prose_pages("latin_1484_travel.txt", lengths, rng),
           "LATshuf": prose_pages("latin_1484_travel.txt", lengths, rng, shuffle=True),
           "ITA": prose_pages("italian_1350s_chronicle.txt", lengths, rng),
           "ITAshuf": prose_pages("italian_1350s_chronicle.txt", lengths, rng, shuffle=True)}
    items, key = [], {}

    # Test Q: odd one out
    for x, y in (("LAT", "ITA"), ("LAT", "LATshuf"), ("ITA", "ITAshuf"), ("VB", "VBshuf"), ("VB", "VBslot"), ("VB", "VA")):
        for n in range(PER_Q):
            two, one = (x, y) if n % 2 == 0 else (y, x)
            # three different page numbers, so a shuffled passage never sits beside its own original
            idx = rng.sample(range(min(len(src[two]), len(src[one]))), 3)
            ps = [window(src[two][idx[0]], Q_LINES, rng), window(src[two][idx[1]], Q_LINES, rng),
                  window(src[one][idx[2]], Q_LINES, rng)]
            order = [0, 1, 2]
            rng.shuffle(order)
            texts = reletter([ps[i] for i in order], rng)
            items.append({"test": "Q", "passages": dict(zip("ABC", texts))})
            key[len(items) - 1] = {"test": "Q", "pair": f"{x} / {y}", "majority": two, "odd": one,
                                   "answer": "ABC"[order.index(2)]}

    # Test N: pick the next line
    for name in ("VB", "VA", "VBshuf", "VBslot", "LAT", "ITA"):
        made = 0
        while made < PER_N:
            pg = rng.choice(src[name])
            i = rng.randrange(0, len(pg) - N_STEM)
            true_at = i + N_STEM
            if pg[true_at][0]:
                continue                                   # the true line must not start a paragraph
            others = [j for j in range(len(pg)) if not (i <= j <= true_at) and not pg[j][0]]
            if len(others) < 3:
                continue
            n_true = len(pg[true_at][1])
            rng.shuffle(others)
            others = sorted(others, key=lambda j: abs(len(pg[j][1]) - n_true))[:3]
            cands = [pg[true_at][1]] + [pg[j][1] for j in others]
            order = [0, 1, 2, 3]
            rng.shuffle(order)
            stem = [ws for _s, ws in pg[i:true_at]]
            texts = reletter([stem] + [[cands[k]] for k in order], rng)
            items.append({"test": "N", "stem": texts[0], "candidates": dict(zip("ABCD", [t[0] for t in texts[1:]]))})
            key[len(items) - 1] = {"test": "N", "source": name, "answer": "ABCD"[order.index(0)],
                                   "word counts": [len(c) for c in cands]}
            made += 1

    # Test M: memory check
    for name in ("VB", "LAT", "VA", "ITA", "VB"):
        texts = reletter([window(rng.choice(src[name]), 12, rng)], rng)
        items.append({"test": "M", "passage": texts[0]})
        key[len(items) - 1] = {"test": "M", "source": name}

    # neutral ids in a shuffled order, so nothing about an item's place gives its class away
    order = list(range(len(items)))
    rng.shuffle(order)
    public, sealed = [], {}
    for new, old in enumerate(order):
        iid = f"{items[old]['test']}{new:03d}"
        public.append({"id": iid, **items[old]})
        sealed[iid] = key[old]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "items.json").write_text(json.dumps(public, indent=1), encoding="utf-8")
    (OUT / "key.json").write_text(json.dumps(sealed, indent=1), encoding="utf-8")
    from collections import Counter
    print(Counter(i["test"] for i in public), "pages:", {k: len(v) for k, v in src.items()})
    print(json.dumps(public[0], indent=1)[:900])


if __name__ == "__main__":
    main()
