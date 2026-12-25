"""Half 1: size of the last-sign -> first-sign tie, within line vs across line break,
with chance floors and a position-preserving null."""
import random
from collections import defaultdict

import loader
from common import load_half, lang_lines
from mi import mi_bits, perm_null, boot_leaf


def collect(lines):
    """Per language returns:
    within: (leaf, last_glyph, first_glyph, gap, pos) for adjacent words in a line
    across: (leaf, last_glyph, first_glyph) for line-final -> next-line-initial in same paragraph
    """
    within, across = [], []
    for i, (p, ln) in enumerate(lines):
        g = [loader.glyphs(w) for w in ln.words]
        for k in range(len(ln.words) - 1):
            within.append((p.leaf, g[k][-1], g[k + 1][0], ln.gaps[k], k))
        if i + 1 < len(lines):
            p2, ln2 = lines[i + 1]
            if p2.name == ln.page and not ln.ends_paragraph and ln2.words and ln.words:
                across.append((p.leaf, g[-1][-1], loader.glyphs(ln2.words[0])[0]))
    return within, across


def report(tag, pairs, leaves=None, reps=200):
    obs = mi_bits(pairs)
    nm, nsd = perm_null(pairs, reps=reps)
    line = f"{tag}: n={len(pairs)} MI={obs:.4f} chance={nm:.4f}+-{nsd:.4f} excess={obs-nm:.4f}"
    if leaves:
        lo, hi = boot_leaf(leaves, mi_bits, reps=100)
        line += f" boot95=[{lo:.4f},{hi:.4f}]"
    print(line)
    return obs - nm


def position_null(lines, reps=50, seed=1):
    """Keep every line's shape and each word's position-in-line class, but swap words
    across lines at the same position class. Position classes: 0,1,...,>=5 counted from
    start, plus 'last'. Returns mean,sd of within-line MI under this null."""
    rng = random.Random(seed)
    # bucket: position class -> list of (line_index, slot) and word list
    slots = defaultdict(list)
    grid = []
    for li, (p, ln) in enumerate(lines):
        grid.append(list(ln.words))
        n = len(ln.words)
        for k in range(n):
            cls = "last" if k == n - 1 and n > 1 else min(k, 5)
            slots[cls].append((li, k))
    vals = []
    for _ in range(reps):
        newgrid = [row[:] for row in grid]
        for cls, locs in slots.items():
            words = [grid[li][k] for li, k in locs]
            rng.shuffle(words)
            for (li, k), w in zip(locs, words):
                newgrid[li][k] = w
        pairs = []
        for row in newgrid:
            g = [loader.glyphs(w) for w in row]
            for k in range(len(row) - 1):
                pairs.append((g[k][-1], g[k + 1][0]))
        vals.append(mi_bits(pairs))
    m = sum(vals) / reps
    sd = (sum((v - m) ** 2 for v in vals) / (reps - 1)) ** 0.5
    return m, sd


def main():
    pages = load_half(1)
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        within, across = collect(lines)
        print(f"--- Currier {lang}: {len(lines)} lines ---")
        wpairs = [(a, b) for _, a, b, g, _ in within]
        by_leaf = defaultdict(list)
        for lf, a, b, g, _ in within:
            by_leaf[lf].append((a, b))
        report("within-line all gaps", wpairs, by_leaf)
        for gap in ".,-":
            gp = [(a, b) for _, a, b, g, _ in within if g == gap]
            if len(gp) > 30:
                report(f"  gap '{gap}'", gp)
        apairs = [(a, b) for _, a, b in across]
        aleaf = defaultdict(list)
        for lf, a, b in across:
            aleaf[lf].append((a, b))
        report("across line break", apairs, aleaf)
        pm, psd = position_null(lines)
        print(f"position-preserving null (within): {pm:.4f}+-{psd:.4f}")
        # matched-size subsample of within pairs for fair comparison with across
        rng = random.Random(7)
        sub = rng.sample(wpairs, len(apairs))
        report("within, subsampled to across size", sub)


if __name__ == "__main__":
    main()
