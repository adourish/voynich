"""Follow-up 13: do repeated runs of signs sit stacked on top of each other?

The brainstorm's top pick. If the book was made by copying a bit of the line above and
changing it a little, then the same run of signs should turn up directly above or below
itself far more often than chance. No language and no ordinary cipher does that.

What we do, for each open page on its own:

  - Take the paragraph lines in the order they are written. Each line becomes one row of
    signs (ch, sh, cth ... count as one sign each). A sign's place in its row is its
    "column" (sign number from the start of the line). This is a stand-in for where it
    sits across the page; we have no pixel positions, and the paragraphs are written from
    the left, so the sign number is the best guide we have.
  - Find every run of signs of length L that appears two or more times on the page.
  - For each pair of places the same run appears, measure how many rows apart they are and
    how many columns apart they are.
  - A pair is "stacked" when it is within ROWS rows and COLS columns of straight above or
    below.

Then the test. We keep the rows exactly as they are, but slide each run to a random column
in its own row (a within-page shuffle), and count the stacked pairs again, many times. If
copying by eye is real, the true count sits far above the shuffled counts.

Only loader.load() is used, so the held-back leaves are never read. Currier A and B are kept
apart, as everywhere in this project.

    python src/stacking_run.py          # writes results/stacking.json, prints a summary

Words used here
  run        a stretch of L signs
  place      one appearance of a run: (row number, first column)
  stacked    a pair of places within ROWS rows and COLS columns of straight above/below
  shuffled   the same count after each run is slid to a random column in its own row
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
LENGTHS = [5, 6, 7]       # run lengths to report; 6 is the headline
ROWS = 1                  # "directly" above/below: one row apart
COLS = 1                  # within one column of straight above/below
SHUFFLES = 2000
SEED = 20261225


def page_rows(page):
    """Paragraph lines of a page as rows of signs. Returns a list of lists of signs."""
    rows = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        signs = [g for word in line.words for g in glyphs(word)]
        if signs:
            rows.append(signs)
    return rows


def places(rows, length):
    """run -> list of (row index, first column), for runs seen two or more times on the page."""
    seen = defaultdict(list)
    for r, signs in enumerate(rows):
        for c in range(len(signs) - length + 1):
            run = "".join(signs[c:c + length])
            seen[run].append((r, c))
    return {run: locs for run, locs in seen.items() if len(locs) >= 2}


def stacked_count(by_run):
    """Pairs of the same run within ROWS rows and COLS columns of straight above/below."""
    n = 0
    for locs in by_run.values():
        for i in range(len(locs)):
            r1, c1 = locs[i]
            for j in range(i + 1, len(locs)):
                r2, c2 = locs[j]
                if 1 <= abs(r1 - r2) <= ROWS and abs(c1 - c2) <= COLS:
                    n += 1
    return n


def shuffled_count(by_run, rows, rng):
    """Same count after each place is slid to a random column in its own row."""
    widths = [len(s) for s in rows]
    n = 0
    for run, locs in by_run.items():
        length = len(run_signs(run, locs, rows))
        moved = []
        for (r, _c) in locs:
            top = widths[r] - length
            moved.append((r, rng.randint(0, top) if top > 0 else 0))
        for i in range(len(moved)):
            r1, c1 = moved[i]
            for j in range(i + 1, len(moved)):
                r2, c2 = moved[j]
                if 1 <= abs(r1 - r2) <= ROWS and abs(c1 - c2) <= COLS:
                    n += 1
    return n


def run_signs(run, locs, rows):
    """Recover the sign list of a run (so a sign like 'ch' counts as one column)."""
    r, c = locs[0]
    # length in signs: walk the row until the joined string matches
    signs = rows[r]
    out = []
    joined = ""
    i = c
    while joined != run and i < len(signs):
        out.append(signs[i])
        joined += signs[i]
        i += 1
    return out


def analyse(pages, length, rng):
    obs = 0
    page_data = []
    for page in pages:
        rows = page_rows(page)
        if len(rows) < 2:
            continue
        by_run = places(rows, length)
        if not by_run:
            continue
        obs += stacked_count(by_run)
        page_data.append((by_run, rows))
    null = []
    for _ in range(SHUFFLES):
        s = sum(shuffled_count(by_run, rows, rng) for by_run, rows in page_data)
        null.append(s)
    mean = sum(null) / len(null)
    var = sum((x - mean) ** 2 for x in null) / len(null)
    sd = var ** 0.5
    ge = sum(1 for x in null if x >= obs)
    runs = sum(len(by_run) for by_run, _ in page_data)
    occ = sum(len(locs) for by_run, _ in page_data for locs in by_run.values())
    return {
        "length": length,
        "pages_used": len(page_data),
        "repeated_runs": runs,
        "run_places": occ,
        "stacked": obs,
        "shuffled_mean": round(mean, 2),
        "shuffled_sd": round(sd, 3),
        "z": round((obs - mean) / sd, 2) if sd else None,
        "ratio": round(obs / mean, 2) if mean else None,
        "p_value": (ge + 1) / (SHUFFLES + 1),
    }


def group(pages, name):
    rng = random.Random(SEED)
    rows = []
    for length in LENGTHS:
        rows.append(analyse(pages, length, rng))
    return {"group": name, "pages": len(pages), "by_length": rows}


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {
        "settings": {"rows": ROWS, "cols": COLS, "shuffles": SHUFFLES, "seed": SEED},
        "groups": [group(B, "Currier B"), group(A, "Currier A"), group(pages, "all open pages")],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "stacking.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print(f"Stacked repeats  (within {ROWS} row, {COLS} column of straight above/below; "
          f"{SHUFFLES} shuffles)\n")
    for g in out["groups"]:
        print(f"{g['group']}  ({g['pages']} pages)")
        print(f"  {'run':>4} {'places':>7} {'stacked':>8} {'shuffled':>9} {'ratio':>6} {'z':>7} {'p':>8}")
        for r in g["by_length"]:
            print(f"  {r['length']:>4} {r['run_places']:>7} {r['stacked']:>8} "
                  f"{r['shuffled_mean']:>9} {str(r['ratio']):>6} {str(r['z']):>7} {r['p_value']:>8.4f}")
        print()


if __name__ == "__main__":
    main()
