"""Follow-up 15: the geometry test (the brainstorm's round-4 pick).

The near-copy test used a weak yardstick: shuffling a page's own words only holds the word
list fixed, so it cannot tell real copying from a fixed "slot grammar" that mints look-alike
words on its own. Round 4 agreed the fix: score any copying signal against a slot-grammar
null, and look at where a word's twin sits, not just whether one exists.

A word's "twin" here is an earlier word, in the lines above on the same page, that is the same
or differs by one sign, AND sits within COL signs of straight above (aligned in its column).
Real copying by eye has a shape nothing else fakes: aligned twins pile up one line up and fade
as you look further up. A slot grammar gives aligned twins at any distance, by chance.

We count aligned twins at each line-gap d, for each open page, then compare with two nulls:

  - Slot grammar: regenerate every word from a position-by-position model of its own hand
    (the sign in slot i of an n-sign word is drawn from the signs seen in slot i of n-sign
    words in that hand). Word lengths, line lengths and columns are kept, so only the content
    is slot-made, with no copying.
  - Position+length shuffle: move each word only to another slot of the same line-position
    third (start/middle/end) and the same length. Keeps the layout habit and the word list;
    removes vertical adjacency.

Copying is real only if the aligned-twin count one line up beats BOTH nulls and fades to the
far lines. Currier A and B are kept apart; held-back leaves are never read.

    python src/geometry_run.py          # writes results/geometry.json, prints a summary
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load
from nearcopy_run import one_edit

RESULTS = ROOT / "results"
COL = 2                  # how many signs off straight-above still counts as "aligned"
D = 8                    # look this many lines up
NEAR = 1                 # "one line up"
FAR = range(5, 9)        # "far" lines, for the fade check
DRAWS = 300              # draws for each null
SEED = 20261225
MIN_LEN = 2


def page_lines(page):
    """Lines of a page as [(signs, start_column)], paragraph lines only."""
    out = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        row, col = [], 0
        for w in line.words:
            g = glyphs(w)
            if g:
                row.append((g, col))
                col += len(g)
        if row:
            out.append(row)
    return out


def aligned_by_gap(lines):
    """For each gap d (1..D): number of words with an aligned same-or-one-sign twin d lines up."""
    tally = defaultdict(int)
    for r, row in enumerate(lines):
        for (word, c) in row:
            if len(word) < MIN_LEN:
                continue
            for d in range(1, D + 1):
                if r - d < 0:
                    break
                hit = False
                for (other, oc) in lines[r - d]:
                    if len(other) < MIN_LEN or abs(oc - c) > COL:
                        continue
                    if other == word or one_edit(word, other) is not None:
                        hit = True
                        break
                if hit:
                    tally[d] += 1
    return tally


def positional_model_from_words(words):
    """Core: build (length, slot) -> signs, (slot) -> signs, and a global pool from sign-lists."""
    bylen = defaultdict(lambda: defaultdict(list))
    byslot = defaultdict(list)
    allsigns = []
    for g in words:
        for i, s in enumerate(g):
            bylen[len(g)][i].append(s)
            byslot[i].append(s)
            allsigns.append(s)
    return bylen, byslot, allsigns


def positional_model_from_rows(lines):
    """Build the model from lines in [(signs, column)] form (used by tests)."""
    return positional_model_from_words(w for row in lines for (w, _c) in row)


def positional_model(pages, lang):
    """Per hand (lang 'A'/'B', or '*' for all): the slot model over paragraph words."""
    def gen():
        for p in pages:
            if lang != "*" and p.language != lang:
                continue
            for line in p.lines:
                if not line.kind or line.kind[0] != "P":
                    continue
                for w in line.words:
                    g = glyphs(w)
                    if g:
                        yield g
    return positional_model_from_words(gen())


def freq_model(pages, lang):
    """Per hand: length -> (words, weights), each word a tuple of signs, weight = how often it occurs.
    This null keeps the real word-stock and its frequencies, so the level of repetition matches the book."""
    from collections import Counter
    bylen = defaultdict(Counter)
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        for line in p.lines:
            if not line.kind or line.kind[0] != "P":
                continue
            for w in line.words:
                g = glyphs(w)
                if g:
                    bylen[len(g)][tuple(g)] += 1
    out = {}
    for n, c in bylen.items():
        out[n] = (list(c.keys()), list(c.values()))
    return out


def make_freq_word(n, fmodel, rng):
    words, weights = fmodel.get(n, (None, None))
    if not words:
        # nearest available length
        for d in range(1, max(fmodel) + 1 if fmodel else 1):
            for nn in (n - d, n + d):
                if nn in fmodel:
                    words, weights = fmodel[nn]
                    break
            if words:
                break
    return list(rng.choices(words, weights)[0])


def freq_null_lines(lines, fmodel, rng):
    """Same layout; every word replaced by a real word of the same length, drawn by frequency."""
    new = []
    for row in lines:
        nr, col = [], 0
        for (word, _c) in row:
            g = make_freq_word(len(word), fmodel, rng)
            nr.append((g, col))
            col += len(g)
        new.append(nr)
    return new


def make_word(n, model, rng):
    bylen, byslot, allsigns = model
    out = []
    for i in range(n):
        pool = bylen[n].get(i) or byslot.get(i) or allsigns
        out.append(rng.choice(pool))
    return out


def slot_null_lines(lines, model, rng):
    """Same layout, every word regenerated from the slot model (same length, so same columns)."""
    new = []
    for row in lines:
        nr, col = [], 0
        for (word, _c) in row:
            g = make_word(len(word), model, rng)
            nr.append((g, col))
            col += len(g)
        new.append(nr)
    return new


def third(r, n):
    return 0 if r < n / 3 else (2 if r >= 2 * n / 3 else 1)


def shuffle_null_lines(lines, rng):
    """Move each word only to another slot of the same (line-third, length). Columns kept."""
    n = len(lines)
    buckets = defaultdict(list)
    slots = []
    for r, row in enumerate(lines):
        for k, (word, c) in enumerate(row):
            key = (third(r, n), len(word))
            buckets[key].append(word)
            slots.append((r, k, c, key))
    for key in buckets:
        rng.shuffle(buckets[key])
    idx = defaultdict(int)
    new = [[None] * len(row) for row in lines]
    for (r, k, c, key) in slots:
        w = buckets[key][idx[key]]
        idx[key] += 1
        new[r][k] = (w, c)
    return new


def summarise(by_gap):
    near = by_gap.get(NEAR, 0)
    far = sum(by_gap.get(d, 0) for d in FAR)
    far_lines = len(FAR)
    return near, far / far_lines


def analyse(pages, name, model, fmodel):
    rng = random.Random(SEED)
    page_lines_all = [pl for p in pages if len(pl := page_lines(p)) >= 2]

    obs = defaultdict(int)
    for lines in page_lines_all:
        for d, v in aligned_by_gap(lines).items():
            obs[d] += v
    obs_near, obs_far = summarise(obs)

    slot_near, shuf_near, freq_near = [], [], []
    for _ in range(DRAWS):
        s = defaultdict(int)
        for lines in page_lines_all:
            for d, v in aligned_by_gap(slot_null_lines(lines, model, rng)).items():
                s[d] += v
        slot_near.append(s.get(NEAR, 0))
    for _ in range(DRAWS):
        s = defaultdict(int)
        for lines in page_lines_all:
            for d, v in aligned_by_gap(shuffle_null_lines(lines, rng)).items():
                s[d] += v
        shuf_near.append(s.get(NEAR, 0))
    for _ in range(DRAWS):
        s = defaultdict(int)
        for lines in page_lines_all:
            for d, v in aligned_by_gap(freq_null_lines(lines, fmodel, rng)).items():
                s[d] += v
        freq_near.append(s.get(NEAR, 0))

    def z(obsv, null):
        m = sum(null) / len(null)
        sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
        ge = sum(1 for x in null if x >= obsv)
        return {"mean": round(m, 1), "sd": round(sd, 2),
                "z": round((obsv - m) / sd, 2) if sd else None,
                "ratio": round(obsv / m, 3) if m else None,
                "p": (ge + 1) / (len(null) + 1)}

    return {
        "group": name, "pages": len(page_lines_all),
        "aligned_near": obs_near, "aligned_far_per_line": round(obs_far, 1),
        "near_over_far": round(obs_near / obs_far, 2) if obs_far else None,
        "vs_slot_null": z(obs_near, slot_near),
        "vs_shuffle_null": z(obs_near, shuf_near),
        "vs_freq_null": z(obs_near, freq_near),
        "by_gap": {str(d): obs.get(d, 0) for d in range(1, D + 1)},
    }


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    mA = positional_model(pages, "A")
    mB = positional_model(pages, "B")
    mAll = positional_model(pages, "*")
    fA = freq_model(pages, "A")
    fB = freq_model(pages, "B")
    fAll = freq_model(pages, "*")
    out = {
        "settings": {"col": COL, "lines_up": D, "near": NEAR, "far": list(FAR), "draws": DRAWS, "seed": SEED},
        "groups": [analyse(B, "Currier B", mB, fB), analyse(A, "Currier A", mA, fA),
                   analyse(pages, "all open pages", mAll, fAll)],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "geometry.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print(f"Geometry test  (aligned within {COL} signs; one line up vs two nulls; {DRAWS} draws)\n")
    for g in out["groups"]:
        print(f"{g['group']}  ({g['pages']} pages)")
        print(f"  aligned twins one line up: {g['aligned_near']}   far-line average: {g['aligned_far_per_line']}   "
              f"near/far: {g['near_over_far']}")
        s, h, fq = g["vs_slot_null"], g["vs_shuffle_null"], g["vs_freq_null"]
        print(f"  vs slot-grammar null (independent slots): x{s['ratio']}  z {s['z']}  p {s['p']:.4f}")
        print(f"  vs position+length shuffle (clean)      : x{h['ratio']}  z {h['z']}  p {h['p']:.4f}")
        print(f"  vs frequency-matched null (lexicon kept): x{fq['ratio']}  z {fq['z']}  p {fq['p']:.4f}")
        print(f"  by lines up: " + "  ".join(f"{d}:{g['by_gap'][d]}" for d in map(str, range(1, D + 1))) + "\n")


if __name__ == "__main__":
    main()
