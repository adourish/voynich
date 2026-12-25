"""Follow-up 14: the near-copy test (the brainstorm's round-3 pick).

If the book was made by a scribe copying a word from the lines just above and changing it a
little, then many words should have a near-twin a line or three above: the closest earlier
word that differs by exactly one sign. Three things tell the ideas apart:

  - Self-copying: many one-sign near-twins above, and they fade as you look further up the
    page; the changed sign lands anywhere in the word.
  - A fixed slot-table (lit1337's slot-code model) with no copying: a word may still match
    another by one sign, but it need not fade with distance, and the change tends to sit at a
    slot edge (the front tag or the ending), not the middle.
  - A plain cipher with no copying: no excess of near-twins above, and no fade with distance.

What we do, for each open page on its own:

  - Take the paragraph lines in order. Each word is a list of signs (ch, sh, cth ... count as
    one sign each).
  - For every word, look back up to LINES_BACK lines above on the same page and find the
    closest earlier word that differs by exactly one sign (a swap, an added sign or a dropped
    sign). "Closest" means the fewest lines up, then the nearest across the line.
  - Record: did it have such a near-twin (the near-copy rate); how many lines up it sat (the
    fade); and where the changed sign fell -- front sign, last sign, or the middle.

Then the test. We shuffle the page's own words into the same line slots (a within-page
shuffle that keeps each line's word count and the page's word list), and count near-twins
again, many times. Real copying sits far above the shuffled counts.

Only loader.load() is used, so the held-back leaves are never read. Currier A and B are kept
apart, as everywhere in this project.

    python src/nearcopy_run.py          # writes results/nearcopy.json, prints a summary

Words used here
  near-twin   an earlier word, within LINES_BACK lines above, that differs by exactly one sign
  rate        share of words (that had any earlier word within reach) with at least one near-twin
  gap         how many lines above the nearest near-twin sits (1, 2 or 3)
  slot        where the one changed sign falls: front (first sign), end (last sign) or middle
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
LINES_BACK = 3            # how many lines above to look
SHUFFLES = 1000
SEED = 20261225
MIN_LEN = 2               # ignore one-sign words: every one-sign word is a near-twin of every other


def page_lines(page):
    """Paragraph lines of a page as lists of words, each word a list of signs."""
    out = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        words = [glyphs(w) for w in line.words]
        words = [g for g in words if g]
        if words:
            out.append(words)
    return out


def one_edit(a, b):
    """If a and b differ by exactly one sign, return ('sub'|'ins'|'del', index, length); else None.

    index is where the change sits in the longer word; length is that longer length.
    Distance 0 (identical) returns None -- that is an exact copy, not a near-copy.
    """
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return None
    if la == lb:
        diff = [i for i in range(la) if a[i] != b[i]]
        if len(diff) == 1:
            return ("sub", diff[0], la)
        return None
    # lengths differ by one: find the single insertion/deletion point
    long, short = (a, b) if la > lb else (b, a)
    i = 0
    while i < len(short) and long[i] == short[i]:
        i += 1
    # the rest must match after skipping one sign of long
    if long[i + 1:] == short[i:]:
        return ("ins" if la > lb else "del", i, len(long))
    return None


def slot_of(index, length):
    """front = first sign, end = last sign, middle = anything between."""
    if index <= 0:
        return "front"
    if index >= length - 1:
        return "end"
    return "middle"


def scan(lines):
    """Count near-twins for one page's lines.

    Returns (denominator, hits, gap tally, slot tally). The denominator is the number of
    words (>= MIN_LEN signs) that had at least one earlier word within LINES_BACK lines above.
    """
    den = hits = 0
    gaps = defaultdict(int)
    slots = defaultdict(int)
    for r, row in enumerate(lines):
        above = [(r - d, w) for d in range(1, LINES_BACK + 1) if r - d >= 0 for w in lines[r - d]]
        if not above:
            continue
        for word in row:
            if len(word) < MIN_LEN:
                continue
            den += 1
            best = None  # (gap, edit) for the nearest one-edit twin
            for (rr, other) in above:
                if len(other) < MIN_LEN:
                    continue
                e = one_edit(word, other)
                if e is None:
                    continue
                gap = r - rr
                if best is None or gap < best[0]:
                    best = (gap, e)
            if best is not None:
                hits += 1
                gaps[best[0]] += 1
                slots[slot_of(best[1][1], best[1][2])] += 1
    return den, hits, gaps, slots


def shuffled_hits(lines, rng):
    """Near-twin hits after the page's words are shuffled into the same line slots."""
    flat = [w for row in lines for w in row]
    rng.shuffle(flat)
    new, i = [], 0
    for row in lines:
        new.append(flat[i:i + len(row)])
        i += len(row)
    return scan(new)[1]


def analyse(pages, rng):
    den = hits = 0
    gaps = defaultdict(int)
    slots = defaultdict(int)
    page_lines_all = []
    for page in pages:
        lines = page_lines(page)
        if len(lines) < 2:
            continue
        d, h, g, s = scan(lines)
        den += d
        hits += h
        for k, v in g.items():
            gaps[k] += v
        for k, v in s.items():
            slots[k] += v
        page_lines_all.append(lines)
    null = []
    for _ in range(SHUFFLES):
        null.append(sum(shuffled_hits(lines, rng) for lines in page_lines_all))
    mean = sum(null) / len(null)
    var = sum((x - mean) ** 2 for x in null) / len(null)
    sd = var ** 0.5
    ge = sum(1 for x in null if x >= hits)
    return {
        "pages_used": len(page_lines_all),
        "words_with_reach": den,
        "near_twins": hits,
        "rate": round(hits / den, 4) if den else None,
        "shuffled_mean": round(mean, 2),
        "shuffled_sd": round(sd, 3),
        "shuffled_rate": round(mean / den, 4) if den else None,
        "z": round((hits - mean) / sd, 2) if sd else None,
        "ratio": round(hits / mean, 2) if mean else None,
        "p_value": (ge + 1) / (SHUFFLES + 1),
        "by_gap": {str(k): gaps[k] for k in sorted(gaps)},
        "by_slot": {k: slots.get(k, 0) for k in ("front", "middle", "end")},
    }


def group(pages, name):
    rng = random.Random(SEED)
    return {"group": name, "pages": len(pages), **analyse(pages, rng)}


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {
        "settings": {"lines_back": LINES_BACK, "shuffles": SHUFFLES, "seed": SEED, "min_len": MIN_LEN},
        "groups": [group(B, "Currier B"), group(A, "Currier A"), group(pages, "all open pages")],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "nearcopy.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print(f"Near-copy test  (one-sign twin within {LINES_BACK} lines above; {SHUFFLES} shuffles)\n")
    for g in out["groups"]:
        print(f"{g['group']}  ({g['pages']} pages, {g['words_with_reach']} words in reach)")
        print(f"  near-twin rate {g['rate']}  vs chance {g['shuffled_rate']}  "
              f"ratio {g['ratio']}  z {g['z']}  p {g['p_value']:.4f}")
        gp = g["by_gap"]
        print(f"  by lines up:  " + "  ".join(f"{k}:{v}" for k, v in gp.items()))
        sl = g["by_slot"]
        tot = sum(sl.values()) or 1
        print(f"  changed sign: front {sl['front']} ({sl['front']*100//tot}%)  "
              f"middle {sl['middle']} ({sl['middle']*100//tot}%)  end {sl['end']} ({sl['end']*100//tot}%)\n")


if __name__ == "__main__":
    main()
