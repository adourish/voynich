"""Half 1: discriminating tests.
A) Comparison books: is their boundary tie edge-local (last char enough) or word-driven
   (whole word helps more)? Does their boundary PMI correlate with their within-word PMI?
B) Voynich: do adjacent word pairs concatenate into attested words (soft segmentation)?
C) Collocation/self-citation rival: does whole w1 predict whole w2 beyond the edge signs?
   And are adjacent words more similar in spelling than expected?
D) Same key numbers from the other transliteration (IT2a).
E) Tie strength by position in line.
"""
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

import loader
from common import load_half, lang_lines, split_halves
from mi import mi_bits, perm_null
from explore2 import pairs_with_meta, cv_logloss, Backoff
from explore3 import pmi_map, corr


def comp_books():
    print("=== A) comparison books: edge-local or word-driven? ===")
    comp = Path(loader.ROOT, "data/compare")
    rng = random.Random(11)
    for f in sorted(comp.glob("*.train.txt")) + [comp / "latin_1753_catalogue.txt"]:
        words = f.read_text(encoding="utf-8").split()
        # fake leaves: blocks of 400 words, for CV folds
        ex = [(i // 400, w1, w2, ".") for i, (w1, w2) in enumerate(zip(words, words[1:]))]
        if len(ex) > 12000:
            ex = rng.sample(ex, 12000)
        y_first = lambda w1, w2: w2[0]
        base = cv_logloss(ex, lambda w1, w2: "", y_first)
        lastc = cv_logloss(ex, lambda w1, w2: w1[-1], y_first)
        whole = cv_logloss(ex, lambda w1, w2: w1, y_first)
        ww = [(a, b) for w in words for a, b in zip(w, w[1:])]
        bd = [(w1[-1], w2[0]) for _, w1, w2, _ in ex]
        r, n = corr(pmi_map(ww, 8.0), pmi_map(bd, 8.0))
        print(f"  {f.name:35} gain last-char {base-lastc:+.4f}  gain whole-word {base-whole:+.4f}  bigram~boundary PMI r={r:+.3f} ({n})")


def concat_test(lines, vocab_counts, tag):
    """Do adjacent pairs join into attested words more than shuffled pairs do?"""
    rng = random.Random(13)
    vocab = {w for w, c in vocab_counts.items() if c >= 2}
    for gaps, name in ((".", "dot"), (",", "comma")):
        pairs = []
        for p, ln in lines:
            for k in range(len(ln.words) - 1):
                if ln.gaps[k] in gaps:
                    pairs.append((ln.words[k], ln.words[k + 1]))
        if len(pairs) < 50:
            continue
        hit = sum((w1 + w2) in vocab for w1, w2 in pairs) / len(pairs)
        w2s = [w2 for _, w2 in pairs]
        nulls = []
        for _ in range(50):
            rng.shuffle(w2s)
            nulls.append(sum((w1 + w2) in vocab for (w1, _), w2 in zip(pairs, w2s)) / len(pairs))
        nm = sum(nulls) / len(nulls)
        nsd = (sum((v - nm) ** 2 for v in nulls) / 49) ** 0.5
        print(f"  {tag} {name}: concat attested {hit:.3f} vs shuffled {nm:.3f}+-{nsd:.3f} (n={len(pairs)})")


def collocation_test(ex, tag):
    """Beyond edge signs, does w1 predict w2? Predict whole next word."""
    g = loader.glyphs
    y_word = lambda w1, w2: w2
    base = cv_logloss(ex, lambda w1, w2: "", y_word)
    edge = cv_logloss(ex, lambda w1, w2: g(w1)[-1], y_word)
    whole = cv_logloss(ex, lambda w1, w2: w1, y_word)
    print(f"  {tag} predict next WORD: none {base:.3f}; last-sign gain {base-edge:+.4f}; whole-word gain {base-whole:+.4f}")
    # similarity of adjacent words vs shuffled (within same line set)
    rng = random.Random(17)
    def sim(a, b):
        ga, gb = g(a), g(b)
        same = sum(x == y for x, y in zip(ga, gb))
        return same / max(len(ga), len(gb))
    obs = sum(sim(w1, w2) for _, w1, w2, _ in ex) / len(ex)
    w2s = [w2 for _, _, w2, _ in ex]
    nulls = []
    for _ in range(30):
        rng.shuffle(w2s)
        nulls.append(sum(sim(w1, w2) for (_, w1, _, _), w2 in zip(ex, w2s)) / len(ex))
    nm = sum(nulls) / 30
    nsd = (sum((v - nm) ** 2 for v in nulls) / 29) ** 0.5
    print(f"  {tag} adjacent-word positional similarity {obs:.4f} vs shuffled {nm:.4f}+-{nsd:.4f}")


def it_check():
    print("=== D) other transliteration (IT2a) ===")
    pages = loader.load(path=loader.IT)
    A, B = split_halves(pages)
    for lang in ("A", "B"):
        lines = lang_lines(A, lang)
        dot, comma, within = [], [], []
        g = loader.glyphs
        for p, ln in lines:
            gl = [g(w) for w in ln.words]
            for gs in gl:
                within.extend(zip(gs, gs[1:]))
            for k in range(len(ln.words) - 1):
                pair = (gl[k][-1], gl[k + 1][0])
                (dot if ln.gaps[k] == "." else comma if ln.gaps[k] == "," else []).append(pair)
        for name, pairs in (("dot", dot), ("comma", comma)):
            if len(pairs) < 40:
                print(f"  IT {lang} {name}: n={len(pairs)} too few")
                continue
            obs = mi_bits(pairs)
            nm, nsd = perm_null(pairs, reps=100)
            print(f"  IT {lang} {name}: n={len(pairs)} excess={obs-nm:.4f} (+-{nsd:.4f})")
        r, n = corr(pmi_map(within), pmi_map(dot))
        print(f"  IT {lang} withinword~dot PMI r={r:.3f} ({n} cells)")


def pos_in_line(lines, tag):
    g = loader.glyphs
    buckets = defaultdict(list)
    for p, ln in lines:
        n = len(ln.words)
        for k in range(n - 1):
            if ln.gaps[k] not in ".,":
                continue
            b = "first" if k == 0 else ("lastpair" if k == n - 2 else "mid")
            buckets[b].append((g(ln.words[k])[-1], g(ln.words[k + 1])[0]))
    for b in ("first", "mid", "lastpair"):
        pairs = buckets[b]
        obs = mi_bits(pairs)
        nm, nsd = perm_null(pairs, reps=100)
        print(f"  {tag} {b:8} n={len(pairs):5d} excess={obs-nm:.4f} (+-{nsd:.4f})")


def main():
    comp_books()
    pages = load_half(1)
    print("=== B) concatenation of adjacent pairs ===")
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        vocab = Counter(w for p, ln in lines for w in ln.words)
        concat_test(lines, vocab, f"Currier {lang}")
    print("=== C) collocation / self-citation rival ===")
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        ex = pairs_with_meta(lines)
        collocation_test(ex, f"Currier {lang}")
    it_check()
    print("=== E) tie by position in line ===")
    for lang in ("A", "B"):
        pos_in_line(lang_lines(pages, lang), f"Currier {lang}")


if __name__ == "__main__":
    main()
