"""Shared helpers: load paragraph text, split leaves into two halves with a fixed seed."""
import random
from collections import Counter

import loader


def para_lines(pages):
    """(page, line) pairs for paragraph lines that have words."""
    out = []
    for p in pages:
        for ln in p.lines:
            if ln.kind.startswith("P") and ln.words:
                out.append((p, ln))
    return out


def split_halves(pages, seed=20251224):
    """Split open leaves into two halves, stratified by (section, language) like the holdout was."""
    leaves = {}
    for p in pages:
        leaves.setdefault(p.leaf, []).append(p)
    groups = {}
    for leaf, ps in leaves.items():
        key = (ps[0].section, ps[0].language)
        groups.setdefault(key, []).append(leaf)
    rng = random.Random(seed)
    half1, half2 = set(), set()
    for key in sorted(groups):
        ls = sorted(groups[key])
        rng.shuffle(ls)
        k = len(ls) // 2
        # odd leftover alternates by group order
        half1.update(ls[:k + (len(half1) <= len(half2) and len(ls) % 2)])
        half2.update(ls[k + (len(half1) <= len(half2) and len(ls) % 2):])
    A = [p for p in pages if p.leaf in half1]
    B = [p for p in pages if p.leaf in half2]
    return A, B


def load_half(which=1, commas="split", seed=20251224):
    pages = loader.load(commas=commas)
    A, B = split_halves(pages, seed)
    return A if which == 1 else B


def lang_lines(pages, lang):
    """Paragraph lines for one Currier language."""
    return [(p, ln) for p, ln in para_lines(pages) if p.language == lang]


def word_stream(lines):
    """List of lines; each line a list of (word, gap_after) with gap None for last word."""
    out = []
    for p, ln in lines:
        gaps = list(ln.gaps) + [None]
        out.append([(w, g) for w, g in zip(ln.words, gaps)])
    return out


if __name__ == "__main__":
    pages = loader.load()
    A, B = split_halves(pages)
    for name, half in (("half1", A), ("half2", B)):
        lines = para_lines(half)
        nw = sum(len(l.words) for _, l in lines)
        langs = Counter(p.language for p, l in lines for _ in l.words)
        print(name, len({p.leaf for p in half}), "leaves,", len(lines), "para lines,", nw, "words,", dict(langs))
