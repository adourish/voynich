"""Follow-up 8: does the text behave like recipes? Runs one half of the open leaves.

    python src/recipes_run.py explore structure    # openings, closings, order, set phrases
    python src/recipes_run.py explore measures     # the ten frozen measures on recipes and the rest
    python src/recipes_run.py check structure      # the second half (needs the claims committed in PLAN.md)
    python src/recipes_run.py check measures

The held-back leaves are never loaded: only loader.load() is used, which leaves them out, and each half is
picked by leaf name from data/tie_split.json. measures.py is used as it is.
"""
import datetime
import json
import subprocess
import sys

import numpy as np

import controls as c
import ideas_common as ic
import measures as m
import recipes_tests as rt
from ideas_latin import shorten
from loader import ROOT, glyphs, held_back_leaves, load
from recipes_make import KIND, TEXTS, entries

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
CHECK_LOG = ROOT / "logs/recipes_check_half_access.log"
MARKER = "Follow-up 8 claims, written before the second half was touched"
SEEDS = {"explore": (1, 2, 3), "check": (4, 5, 6)}
MIN_WORDS = 5            # entries shorter than this are left out of the structure tests, in every text
MIN_ENTRIES = 140        # a comparison sample has at least this many entries ...
MIN_SAMPLE = 4000        # ... and at least this many words
B_WORDS = 8000           # Currier B pages are cut to this, so that the recipes can fill the layout in each half
GROUPS = 8               # page groups left out in turn for the range of a measure
SECTIONS = {"book, Currier A": lambda p: p.language == "A",
            "book, Currier B": lambda p: p.language == "B",
            "book, star section": lambda p: p.section == "stars",
            "book, plant section": lambda p: p.section == "herbal"}


# ---------- the two halves ----------

def load_half(which, reason=None):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 8 claims are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load() if p.leaf in keep]


def book_entries(pages, keep):
    """Paragraphs of the book as entries: a list of lines of words. A new page always starts a new entry."""
    out = []
    for p in pages:
        if not keep(p):
            continue
        current = None
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            if l.starts_paragraph or current is None:
                current = []
                out.append(current)
            current.append(list(l.words))
            if l.ends_paragraph:
                current = None
    return out


# ---------- comparison texts ----------

def recipe_stream():
    return entries("recipes_1390") + entries("recipes_1381")


def sample(name, stage):
    """Entries of a comparison text for one half: the first half reads from the start, the second half reads on
    from where the first stopped. The recipes (both rolls, in order) are cut in two in the middle. The verse
    has few, long entries and is also cut in two."""
    if name == "recipes":
        e = [x for x in recipe_stream() if len(rt.flat(x)) >= MIN_WORDS]
        return e[:len(e) // 2] if stage == "explore" else e[len(e) // 2:]
    e = [x for x in entries(name) if len(rt.flat(x)) >= MIN_WORDS]
    if name == "finnish_1849_verse":
        return e[:len(e) // 2] if stage == "explore" else e[len(e) // 2:]

    def take(start):
        words, n = 0, start
        while n < len(e) and (n - start < MIN_ENTRIES or words < MIN_SAMPLE):
            words += len(rt.flat(e[n]))
            n += 1
        return n
    first = take(0)
    return e[:first] if stage == "explore" else e[first:take(first)]


def recode(entry_list, new_words):
    """The same entries and lines, filled with other words in order."""
    it = iter(new_words)
    return [[[next(it) for _ in line] for line in entry] for entry in entry_list]


def treatments(words, seeds):
    """Yield (name, seed, words): the many-signs cipher with one and with two code groups a letter, and the
    text shortened in the scribes' way (medium strength of follow-up 6) and then put in the cipher."""
    for s in seeds:
        yield "cipher, 1 group a letter", s, c.verbose(words, s)[0]
        yield "cipher, 2 groups a letter", s, c.verbose(words, s, variants=2)[0]
        yield "shortened, then cipher", s, c.verbose(shorten(words, "medium", s), s)[0]


STRUCTURE_TEXTS = ["recipes", "latin_1753_catalogue", "latin_1484_travel", "italian_1350s_chronicle",
                   "german_1464_building", "hebrew_1204_philosophy", "finnish_1849_verse"]


def run_structure(stage):
    pages = load_half(stage, "follow-up 8: structure tests on the second half, settings frozen")
    out, path = [], RESULTS / f"recipes_structure_{stage}.json"
    for name, keep in SECTIONS.items():
        e = [x for x in book_entries(pages, keep) if len(rt.flat(x)) >= MIN_WORDS]
        row = {"name": name, "kind": "book", "treatment": "plain"}
        row.update(rt.all_tests(e, glyphs, seed=1))
        out.append(row)
        ic.save_json(path, out)
        show(row)
    for name in STRUCTURE_TEXTS:
        e = sample(name, stage)
        kind = "recipes" if name == "recipes" else KIND.get(name, "verse" if "verse" in name else "prose")
        row = {"name": name, "kind": kind, "treatment": "plain"}
        row.update(rt.all_tests(e, list, seed=1))
        out.append(row)
        show(row)
        words = [w for x in e for w in rt.flat(x)]
        for treatment, s, coded in treatments(words, SEEDS[stage]):
            row = {"name": name, "kind": kind, "treatment": treatment, "seed": s}
            row.update(rt.all_tests(recode(e, coded), list, seed=s, ranges=False))
            out.append(row)
        ic.save_json(path, out)
    # the two rolls apart (plain only): a second recipe text of a sort
    rolls = {"recipes_1390": entries("recipes_1390"), "recipes_1381": entries("recipes_1381")}
    half = len([x for x in recipe_stream() if len(rt.flat(x)) >= MIN_WORDS]) // 2
    n1 = len([x for x in rolls["recipes_1390"] if len(rt.flat(x)) >= MIN_WORDS])
    for name, e in rolls.items():
        e = [x for x in e if len(rt.flat(x)) >= MIN_WORDS]
        if name == "recipes_1390":
            e = e[:half] if stage == "explore" else e[half:]
        elif stage == "explore":
            continue                                   # roll 2 lies wholly in the second half of the stream
        if len(e) < 20:
            continue
        row = {"name": name + ", this half's part", "kind": "recipes", "treatment": "plain"}
        row.update(rt.all_tests(e, list, seed=1))
        out.append(row)
        show(row)
    ic.save_json(path, out)


def show(row):
    def f(key):
        v = row[key]
        return f"{v[0]:+.3f} (se {v[1]:.3f})"
    print(f"{row['name']:28} n={row['entries']:4} words={row['words']:6} | open seen {row['open 1: seen'][0]:.3f} "
          f"held {f('open 1: above sign held')} line {f('open 1: above sign held, line')} "
          f"off {f('open 1: above sign off')} | close seen {row['close 1: seen'][0]:.3f} "
          f"held {f('close 1: above sign held')} | order word {f('order: word')} later {f('order, first fifth left out: word')} "
          f"last {f('order: last')} | runs3 {f('runs of 3 come back')}", flush=True)


# ---------- the ten frozen measures ----------

def cut_pages(pages, language, limit):
    out, total = [], 0
    for p in ic.book_pages(pages, language):
        n = sum(len(l.words) for l in p.lines if l.kind[0] == "P")
        if limit and total + n > limit:
            break
        out.append(p)
        total += n
    return out


def own_rows(entry_list, page_sizes, total, paragraphs=True):
    """Whole entries, each line its own line, put on pages about as full as the book's.
    paragraphs=False: every entry is one line and no paragraph ever starts (the plant list)."""
    rows, page, in_page, used = [], 0, 0, 0
    for e in entry_list:
        n = len(rt.flat(e))
        if used + n > total:
            break
        if paragraphs:
            rows += [(page, list(line), None, i == 0) for i, line in enumerate(e)]
        else:
            rows.append((page, rt.flat(e), None, False))
        used += n
        in_page += n
        if in_page >= page_sizes[page % len(page_sizes)]:
            page, in_page = page + 1, 0
    return rows


def refill(rows, words):
    """The same pages, lines and paragraph starts, filled with other words in order."""
    it = iter(words)
    return [(p, [next(it) for _ in line], g, para) for p, line, g, para in rows]


def poured_rows(words, shape):
    return [(p, line, None, False) for p, page in enumerate(c.pour(words, shape)) for line in page]


def measure_rows(rows, signs, seed):
    return m.measure_all(m.Text(rows, signs), seed=seed)


def with_range(rows, signs, seed):
    """The ten measures, and for each a standard error from leaving out one group of pages at a time."""
    value = measure_rows(rows, signs, seed)
    got = [measure_rows([r for r in rows if r[0] % GROUPS != g], signs, seed) for g in range(GROUPS)]
    se = {}
    for k in m.NAMES:
        v = np.array([x[k] for x in got], dtype=float)
        v = v[~np.isnan(v)]
        se[k] = float(np.sqrt((len(v) - 1) / len(v) * ((v - v.mean()) ** 2).sum())) if len(v) > 1 else float("nan")
    return value, se


def stream(name, stage, size, offset):
    """(entries, words) of a text for one half, at least `size` words where the text has them. Recipes: the
    first half reads the rolls from the start, the second half reads them from the end, so the two do not
    share a recipe. Other texts: from the start, or from `offset` words on."""
    if name == "recipes":
        e = recipe_stream()
        if stage == "check":
            keep, total = [], 0
            for x in reversed(e):
                keep.append(x)
                total += len(rt.flat(x))
                if total >= size:
                    break
            e = keep[::-1]
    else:
        e = entries(name)
        if stage == "check":
            total, n = 0, 0
            while n < len(e) and total < offset:
                total += len(rt.flat(e[n]))
                n += 1
            left = sum(len(rt.flat(x)) for x in e[n:])
            e = e[n:] if left >= size else e[-max(1, len(e) // 2):]
    return e, [w for x in e for w in rt.flat(x)]


MEASURE_TEXTS = ["recipes", "latin_1753_catalogue", "latin_1484_travel", "italian_1350s_chronicle",
                 "german_1464_building", "hebrew_1204_philosophy", "finnish_1849_verse"]


def run_measures(stage):
    pages = load_half(stage, "follow-up 8: the ten frozen measures on the second half, settings frozen")
    offset = ic.explore_offset()
    rows_out, path = [], RESULTS / f"recipes_measures_{stage}.csv"
    for language in ("A", "B"):
        book_pages = cut_pages(pages, language, B_WORDS if language == "B" else None)
        yard = ic.Yardstick(book_pages, language, stage, offset)
        size, shape = yard.size, yard.shape
        page_sizes = [sum(page) for page in shape]
        book_rows = [(p, l.words, l.gaps, l.starts_paragraph) for p, page in enumerate(book_pages)
                     for l in page.lines if l.kind[0] == "P"]
        value, se = with_range(book_rows, glyphs, 1)

        def add(source, kind, treatment, layout, seed, numbers, se=None, words=0):
            row = {"pages": language, "source": source, "kind": kind, "treatment": treatment, "layout": layout,
                   "seed": seed, "words": words}
            row.update({k: numbers[k] for k in m.NAMES})
            row.update({f"se {k}": (se[k] if se else float("nan")) for k in m.NAMES})
            row.update(yard.distance(numbers) if source != "the book" else {"distance": 0.0, "hits": 10, "missed": ""})
            rows_out.append(row)
            return row

        add("the book", "book", "plain", "its own", "", value, se, size)
        best = yard.best_before()
        add("nearest text we already had: " + best["name"], best["group"], "", "the book's lines", "", best, None, size)
        print(language, "book", size, "words; to beat:", best["name"], round(best["distance"], 2), best["hits"], flush=True)

        recipe_entries, _ = stream("recipes", stage, size, offset)
        recipe_rows = own_rows(recipe_entries, page_sizes, size)
        recipe_size = sum(len(r[1]) for r in recipe_rows)
        n = 0
        for name in MEASURE_TEXTS:
            kind = "recipes" if name == "recipes" else KIND.get(name, "verse" if "verse" in name else "prose")
            e, words = stream(name, stage, size, offset)
            layouts = {"the book's lines": poured_rows(words[:size], shape),
                       "the recipes' own lines": recipe_rows if name == "recipes" else refill(recipe_rows, words[:recipe_size])}
            if name == "latin_1753_catalogue":
                layouts["its own lines"] = own_rows(e, page_sizes, size, paragraphs=False)
            if name == "finnish_1849_verse":
                layouts["its own lines"] = own_rows([[line] for x in e for line in x], page_sizes, size, paragraphs=False)
            for layout, rows in layouts.items():
                n += 1
                flat_words = [w for r in rows for w in r[1]]
                value, se = with_range(rows, list, n)
                add(name, kind, "plain", layout, "", value, se, len(flat_words))
                for treatment, s, coded in treatments(flat_words, SEEDS[stage]):
                    n += 1
                    add(name, kind, treatment, layout, s, measure_rows(refill(rows, coded), list, n), None, len(flat_words))
            ic.save_rows(path, rows_out)
            print(language, name, "done", flush=True)
    ic.save_rows(path, rows_out)
    summary(stage)


def summary(stage):
    import csv
    with open(RESULTS / f"recipes_measures_{stage}.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for language in ("A", "B"):
        here = [r for r in rows if r["pages"] == language]
        print(f"--- Currier {language}")
        for r in here[:2]:
            print(f"{r['source'][:60]:60} distance {float(r['distance']):.2f} hits {r['hits']}  " +
                  " ".join(f"{k} {float(r[k]):.3f}" for k in m.NAMES))
        cells = {}
        for r in here[2:]:
            cells.setdefault((r["layout"], r["treatment"], r["source"]), []).append(r)
        for (layout, treatment, source), group in sorted(cells.items()):
            d = sorted(float(r["distance"]) for r in group)
            mid = group[[float(r["distance"]) for r in group].index(d[len(d) // 2])]
            print(f"{layout:24} {treatment:26} {source:24} distance {d[len(d) // 2]:.2f} ({d[0]:.2f} to {d[-1]:.2f}) "
                  f"hits {mid['hits']} " + " ".join(f"{float(mid[k]):.2f}" for k in m.NAMES))


if __name__ == "__main__":
    stage, what = sys.argv[1], sys.argv[2]
    {"structure": run_structure, "measures": run_measures, "summary": summary}[what](stage)
