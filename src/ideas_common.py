"""Follow-up 6: five new ideas. Shared tools. New file; measures.py and the older steps are not touched.

    from ideas_common import load_half, book_lines, profile, Yardstick

- load_half("explore") gives the first half of the OPEN leaves (data/tie_split.json). load_half("check")
  gives the second half, and only once the claims are committed in PLAN.md. The held-back leaves are never
  loaded: only loader.load() is used, which leaves them out.
- profile(text, signs) gives the ten frozen measures plus three small new ones (below).
- Yardstick sets a made-up text beside the book the way follow-up 5 did: each gap divided by the spread of
  that measure over the language texts, ciphers and nonsense on the same layout.

The three new numbers (all in bits, all on signs as given by `signs`):
- "ends":   how much "this is the last sign of its word" tells about which sign it is.
- "starts": the same for the first sign of a word.
- "place":  how much the place in the word (first, middle, last, or the only sign) tells about the sign.
"""
import csv
import datetime
import json
import subprocess

import numpy as np

import controls as c
import measures as m
from loader import ROOT, glyphs, held_back_leaves, load
from make_compare_texts import read

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
CHECK_LOG = ROOT / "logs/ideas_check_half_access.log"
MARKER = "Follow-up 6 claims, written before the second half was touched"
SEEDS = {"explore": (1, 2, 3), "check": (4, 5, 6)}
PENALTY, NEAR = 2.0, 0.5          # as in follow-up 5
LANGUAGES = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building",
             "hebrew_1204_philosophy", "finnish_1849_verse", "latin_1753_catalogue"]


# ---------- the two halves ----------

def load_half(which, reason=None, commas="split"):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 6 claims are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load(commas=commas) if p.leaf in keep]


def book_lines(pages, language):
    """The book as pages -> lines -> words: paragraph text of one Currier language."""
    out = [[l.words for l in p.lines if l.kind[0] == "P" and l.words] for p in pages if p.language == language]
    return [page for page in out if page]


def book_pages(pages, language):
    return [p for p in pages if p.language == language and any(l.kind[0] == "P" and l.words for l in p.lines)]


def explore_offset():
    """Words in the first half's Currier B paragraph text: where second-half comparison texts start reading."""
    return sum(map(sum, c.shape_of(book_lines(load_half("explore"), "B"))))


def source_words(book, stage, size, offset):
    """A stretch of a comparison book: from the start for the first half, from `offset` on for the second."""
    words = read(book)
    start = offset if stage == "check" else 0
    start = max(0, min(start, len(words) - size))           # a short book gives its last `size` words
    return words[start:start + size]


# ---------- small new measures ----------

def entropy(counts):
    x = np.asarray(counts, dtype=float)
    x = x[x > 0]
    if x.size == 0:
        return 0.0
    p = x / x.sum()
    return float(-(p * np.log2(p)).sum())


def mutual(table):
    """Mutual information in bits of a table of counts."""
    table = np.asarray(table, dtype=float)
    return entropy(table.sum(0)) + entropy(table.sum(1)) - entropy(table.ravel())


def place_numbers(text, signs=list):
    """ends, starts, place (see the top of this file). text: pages -> lines -> words."""
    ids, rows = {}, []
    for page in text:
        for line in page:
            for w in line:
                s = signs(w)
                for i, g in enumerate(s):
                    k = ids.setdefault(g, len(ids))
                    where = 3 if len(s) == 1 else 0 if i == 0 else 2 if i == len(s) - 1 else 1
                    rows.append((k, where))
    if not rows:
        return {"ends": float("nan"), "starts": float("nan"), "place": float("nan")}
    rows = np.array(rows)
    table = np.zeros((len(ids), 4))
    np.add.at(table, (rows[:, 0], rows[:, 1]), 1)
    last = np.stack([table[:, 2] + table[:, 3], table[:, 0] + table[:, 1]], axis=1)
    first = np.stack([table[:, 0] + table[:, 3], table[:, 1] + table[:, 2]], axis=1)
    return {"ends": mutual(last), "starts": mutual(first), "place": mutual(table)}


def profile(text, signs=list, seed=0, manuscript_pages=None):
    """The ten frozen measures and the three place numbers. For the book pass manuscript_pages too."""
    if manuscript_pages is not None:
        t = m.from_manuscript(manuscript_pages, signs)
    else:
        t = m.from_words(text, signs)
    out = m.measure_all(t, seed=seed, parts=True)
    out = {k: out[k] for k in m.NAMES + ["M4 line-end tie", "words", "different words"]}
    out.update(place_numbers(text, signs))
    out["signs a word"] = float(np.mean([len(signs(w)) for page in text for line in page for w in line]))
    return out


# ---------- the yardstick of follow-up 5, worked out here on the same texts ----------

def sample_words():
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    return [w for l in text.splitlines() if l.strip() and not l.startswith("#") for w in l.split()]


def comparison(shape, stage, offset):
    """The same language texts, ciphers and nonsense as follow-up 5 used (its seeds and its order)."""
    size = sum(map(sum, shape))
    start = offset if stage == "check" else 0
    seeds = SEEDS[stage]
    for book in LANGUAGES:
        words = read(book)[start:start + size]
        yield book + ".plain", "language", c.pour(words, shape), list
        if book == "latin_1753_catalogue":
            continue
        for s in seeds:
            yield f"{book}.verbose.{s}", "cipher", c.pour(c.verbose(words, s)[0], shape), list
        yield f"{book}.homophonic.{seeds[0]}", "cipher", c.pour(c.homophonic(words, seeds[0])[0], shape), list
    for s in seeds:
        yield f"self_copy.{s}", "nonsense", c.self_copy(shape, s), glyphs
        yield f"table_grille.{s}", "nonsense", c.table_grille(shape, s), glyphs
    sample = sample_words()
    sample = sample[-size:] if stage == "check" else sample[:size]
    yield "published_copy_sample", "nonsense", c.pour(sample, shape), glyphs


class Yardstick:
    """The book's numbers on one layout, the pool of comparison texts, and the distance of anything to the book."""

    def __init__(self, pages, language, stage, offset):
        self.language, self.stage = language, stage
        self.lines = book_lines(pages, language)
        self.shape = c.shape_of(self.lines)
        self.size = sum(map(sum, self.shape))
        self.book = profile(self.lines, glyphs, seed=1, manuscript_pages=book_pages(pages, language))
        self.pool = []
        for n, (name, group, text, signs) in enumerate(comparison(self.shape, stage, offset), 1):
            row = {"name": name, "group": group}
            row.update(profile(text, signs, seed=n))
            self.pool.append(row)
        values = np.array([[r[k] for k in m.NAMES] for r in self.pool])
        self.spread = np.nanstd(values, axis=0)
        for r in self.pool:
            r.update(self.distance(r))

    def distance(self, numbers):
        gap = (np.array([numbers[k] for k in m.NAMES]) - np.array([self.book[k] for k in m.NAMES])) / self.spread
        gap = np.where(np.isnan(gap), PENALTY, gap)
        return {"distance": float(np.sqrt((gap ** 2).mean())), "hits": int((np.abs(gap) <= NEAR).sum()),
                "missed": " ".join(k for k, g in zip(m.NAMES, gap) if abs(g) > NEAR)}

    def best_before(self):
        """The nearest comparison text: the thing to beat."""
        return min(self.pool, key=lambda r: r["distance"])

    def ranges(self):
        """For each group, the lowest and highest value of each number."""
        out = {}
        for group in ("language", "cipher", "nonsense"):
            rows = [r for r in self.pool if r["group"] == group]
            out[group] = {k: (float(np.nanmin([r[k] for r in rows])), float(np.nanmax([r[k] for r in rows])))
                          for k in m.NAMES + ["ends", "starts", "place"]}
        return out


# ---------- saving ----------

def save_rows(path, rows):
    keys = []
    for row in rows:
        keys += [k for k in row if k not in keys]
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{v:.5f}" if isinstance(v, float) else v) for k, v in row.items()})


def save_json(path, thing):
    path.write_text(json.dumps(thing, indent=1) + "\n", encoding="utf-8", newline="\n")


def spread_of(values):
    """(middle, lowest, highest) of a list of numbers, ignoring those that could not be given."""
    v = np.array([x for x in values if x == x], dtype=float)
    if v.size == 0:
        return float("nan"), float("nan"), float("nan")
    return float(np.median(v)), float(v.min()), float(v.max())
