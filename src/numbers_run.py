"""Follow-up 5: could the text be numbers? Runs the measures and the direct tests on one half of the open leaves.

    python src/numbers_run.py explore measures     # the ten frozen measures on number texts and the rest
    python src/numbers_run.py explore direct       # slot grammar, ordering and curves
    python src/numbers_run.py explore closest      # which number text lands nearest the book
    python src/numbers_run.py check measures       # the same on the second half (needs the claims committed)
    python src/numbers_run.py check direct
    python src/numbers_run.py check closest

The held-back leaves are never loaded: only loader.load() is used, which leaves them out, and each half is
picked by leaf name from data/tie_split.json. measures.py is used as it is.
"""
import csv
import datetime
import json
import subprocess
import sys

import numpy as np

import controls as c
import measures as m
import numbers_make as nm
import numbers_tests as nt
from loader import ROOT, glyphs, held_back_leaves, load
from make_compare_texts import read

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
CHECK_LOG = ROOT / "logs/numbers_check_half_access.log"
MARKER = "Follow-up 5 claims, written before the second half was touched"
LANGUAGES = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building",
             "hebrew_1204_philosophy", "finnish_1849_verse", "latin_1753_catalogue"]
SEEDS = {"explore": (1, 2, 3), "check": (4, 5, 6)}
PENALTY = 2.0            # a measure a text cannot give (no tie, so no line-end share) counts as this many spreads
NEAR = 0.5               # "hit": within this many spreads of the book


# ---------- the two halves ----------

def load_half(which, reason=None):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 5 claims are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load() if p.leaf in keep]


def paragraph_lines(pages, language):
    """The book as pages -> lines -> words: paragraph text of one Currier language."""
    out = [[l.words for l in p.lines if l.kind[0] == "P" and l.words] for p in pages if p.language == language]
    return [page for page in out if page]


def manuscript_pages(pages, language):
    return [p for p in pages if p.language == language
            and any(l.kind[0] == "P" and l.words for l in p.lines)]


# ---------- the texts to set beside the book ----------

def sample_words():
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    return [w for l in text.splitlines() if l.strip() and not l.startswith("#") for w in l.split()]


def comparison(shape, stage, offset, few=False):
    """Yield (name, group, pages, signs). Language texts, ciphers of them, and nonsense, poured into the shape.

    stage "check" reads each book from `offset` words in, so the two halves do not share words.
    few: one cipher key and one nonsense seed (for the slower direct tests).
    """
    size = sum(map(sum, shape))
    start = offset if stage == "check" else 0
    seeds = SEEDS[stage][:1] if few else SEEDS[stage]
    for book in LANGUAGES:
        words = read(book)[start:start + size]
        yield book + ".plain", "language", c.pour(words, shape), list
        if book == "latin_1753_catalogue":
            continue
        for s in seeds:
            yield f"{book}.verbose.{s}", "cipher", c.pour(c.verbose(words, s)[0], shape), list
        if not few:
            yield f"{book}.homophonic.{seeds[0]}", "cipher", c.pour(c.homophonic(words, seeds[0])[0], shape), list
    for s in seeds:
        yield f"self_copy.{s}", "nonsense", c.self_copy(shape, s), glyphs
        yield f"table_grille.{s}", "nonsense", c.table_grille(shape, s), glyphs
    sample = sample_words()
    sample = sample[-size:] if stage == "check" else sample[:size]
    yield "published_copy_sample", "nonsense", c.pour(sample, shape), glyphs


def number_texts(shape, stage, offset, variants=nm.VARIANTS, few=False):
    """Yield (name, kind, variant, seed, pages)."""
    seeds = SEEDS[stage][:1] if few else SEEDS[stage]
    for kind in nm.KINDS:
        for variant in variants:
            if nm.same_as_plain(kind, variant):
                continue
            for s in seeds:
                yield (f"{kind}.{variant}.{s}", kind, variant, s,
                       nm.make(kind, variant, shape, s, offset if stage == "check" else 0))


def explore_offset():
    """Words in the first half's Currier B paragraph text: where second-half comparison texts start reading."""
    return sum(map(sum, c.shape_of(paragraph_lines(load_half("explore"), "B"))))


# ---------- part 2: the ten frozen measures ----------

def save_rows(path, rows):
    keys = list(rows[0])
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{v:.5f}" if isinstance(v, float) else v) for k, v in row.items()})


def run_measures(stage):
    pages = load_half(stage, "follow-up 5: the ten frozen measures on the second half, settings frozen")
    offset = explore_offset()
    rows, path = [], RESULTS / f"numbers_measures_{stage}.csv"
    for language in ("A", "B"):
        book = paragraph_lines(pages, language)
        shape = c.shape_of(book)
        t = m.from_manuscript(manuscript_pages(pages, language), glyphs)
        row = {"pages": language, "name": "the book", "group": "book", "kind": "", "variant": "", "seed": "",
               "words": t.n}
        row.update(m.measure_all(t, seed=1))
        rows.append(row)
        print(language, "book", {k: round(row[k], 3) for k in m.NAMES}, flush=True)
        n = 0
        for name, group, text, signs in comparison(shape, stage, offset):
            n += 1
            t = m.from_words(text, signs)
            row = {"pages": language, "name": name, "group": group, "kind": "", "variant": "", "seed": "",
                   "words": t.n}
            row.update(m.measure_all(t, seed=n))
            rows.append(row)
        save_rows(path, rows)
        print(language, "comparison texts done", n, flush=True)
        for name, kind, variant, s, text in number_texts(shape, stage, offset):
            n += 1
            t = m.from_words(text)
            row = {"pages": language, "name": name, "group": "numbers", "kind": kind, "variant": variant,
                   "seed": s, "words": t.n}
            row.update(m.measure_all(t, seed=n))
            rows.append(row)
            if s == SEEDS[stage][-1]:
                save_rows(path, rows)
        save_rows(path, rows)
        print(language, "number texts done", n, flush=True)


def load_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in m.NAMES:
            row[key] = float(row[key]) if row[key] not in ("", "nan") else float("nan")
    return rows


def run_closest(stage):
    """How far each text is from the book over the ten measures, in spreads of the comparison texts.

    Spread: the standard deviation of a measure over the language texts, ciphers and nonsense on that layout
    (not the number texts, not the book). Distance: root mean square of the ten gaps, each in spreads; a
    measure a text cannot give counts as PENALTY spreads. Hits: measures within NEAR spreads of the book.
    """
    rows = load_rows(RESULTS / f"numbers_measures_{stage}.csv")
    out = []
    for language in ("A", "B"):
        here = [r for r in rows if r["pages"] == language]
        book = np.array([next(r for r in here if r["group"] == "book")[k] for k in m.NAMES])
        pool = np.array([[r[k] for k in m.NAMES] for r in here if r["group"] in ("language", "cipher", "nonsense")])
        spread = np.nanstd(pool, axis=0)
        for r in here:
            if r["group"] == "book":
                continue
            gap = (np.array([r[k] for k in m.NAMES]) - book) / spread
            gap = np.where(np.isnan(gap), PENALTY, gap)
            out.append({"pages": language, "name": r["name"], "group": r["group"], "kind": r["kind"],
                        "variant": r["variant"], "seed": r["seed"],
                        "distance": float(np.sqrt((gap ** 2).mean())),
                        "hits": int((np.abs(gap) <= NEAR).sum()),
                        "missed": " ".join(k for k, g in zip(m.NAMES, gap) if abs(g) > NEAR)})
    save_rows(RESULTS / f"numbers_closest_{stage}.csv", out)
    # one line per kind and variant: the middle of its seeds, A and B together
    table = {}
    for r in out:
        key = (r["group"], r["kind"] or r["name"].rsplit(".", 1)[0], r["variant"])
        table.setdefault(key, {"A": [], "B": [], "hits": []})
        table[key][r["pages"]].append(r["distance"])
        table[key]["hits"].append(r["hits"])
    summary = []
    for (group, kind, variant), v in table.items():
        a, b = float(np.median(v["A"])), float(np.median(v["B"]))
        summary.append({"group": group, "kind": kind, "variant": variant, "distance A": a, "distance B": b,
                        "distance": (a + b) / 2, "lowest": float(min(v["A"] + v["B"])),
                        "highest": float(max(v["A"] + v["B"])), "hits (mean of 10)": float(np.mean(v["hits"])),
                        "texts": len(v["A"]) + len(v["B"])})
    summary.sort(key=lambda r: r["distance"])
    save_rows(RESULTS / f"numbers_closest_summary_{stage}.csv", summary)
    for r in summary[:25]:
        print(f"{r['group']:9} {r['kind']:32} {r['variant']:11} {r['distance']:.2f}  A {r['distance A']:.2f}  "
              f"B {r['distance B']:.2f}  hits {r['hits (mean of 10)']:.1f}")
    return summary


# ---------- part 3: the direct tests ----------

def scramble_inside(pages, seed):
    """The book with the signs of each different word put in a random order (the same order every time it comes)."""
    rng, done, letter = np.random.default_rng(seed), {}, {}
    out = []
    for page in pages:
        new_page = []
        for line in page:
            new_line = []
            for w in line:
                if w not in done:
                    g = [letter.setdefault(x, chr(0x4E00 + len(letter))) for x in glyphs(w)]   # one character a sign
                    done[w] = "".join(g[i] for i in rng.permutation(len(g)))
                new_line.append(done[w])
            new_page.append(new_line)
        out.append(new_page)
    return out


def jackknife(t_pages, signs, stat, groups=8):
    """Leave out one group of pages at a time. Returns the standard error for each number stat() gives."""
    got = []
    for g in range(groups):
        got.append(stat(nt.Arrays([p for i, p in enumerate(t_pages) if i % groups != g], signs)))
    out = {}
    for key in got[0]:
        v = np.array([x[key] for x in got], dtype=float)
        out[key] = float(np.sqrt((groups - 1) / groups * ((v - v.mean()) ** 2).sum()))
    return out


def order_numbers(t):
    got = nt.order_folds(t)
    got.pop("folds")
    return got


def direct_for(name, group, text, signs, full=True):
    t = nt.Arrays(text, signs)
    out = {"name": name, "group": group, "words": t.n, "different words": len(t.vocab)}
    out["order"] = order_numbers(t)
    if full:
        slots = nt.slot_test(t.spell, t.freq)
        fit = slots.pop("_fit")
        out["slots"] = slots
        out["curves"] = nt.curves(t)
        return out, t, fit
    return out, t, None


def run_direct(stage):
    pages = load_half(stage, "follow-up 5: the direct tests on the second half, settings frozen")
    offset = explore_offset()
    first = load_half("explore") if stage == "check" else None
    path = RESULTS / f"numbers_direct_{stage}.json"
    done = []

    def save():
        path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")

    def carry_over(out, old_text, new_text, signs, t_new):
        """Second half only: rows and weights fitted on the first-half text, scored on the second-half text."""
        t_old = nt.Arrays(old_text, signs)
        old_slots = nt.slot_test(t_old.spell, t_old.freq, splits=0)
        out["slots, fitted on the first half"] = nt.transfer(old_slots["_fit"], t_new.spell, t_old.spell)
        both = nt.Arrays(old_text + new_text, signs)
        flag = both.page < len(old_text)
        got = nt.order_test(both, flag, ~flag)
        out["order, fitted on the first half"] = got

    for language in ("A", "B"):
        book = paragraph_lines(pages, language)
        shape = c.shape_of(book)
        out, t, _ = direct_for("the book", "book", book, glyphs)
        out["pages"] = language
        out["order, standard error"] = jackknife(book, glyphs, order_numbers)
        out["curves, standard error"] = jackknife(book, glyphs, nt.curves)
        if stage == "check":
            carry_over(out, paragraph_lines(first, language), book, glyphs, t)
        done.append(out)
        save()
        print(language, "book", json.dumps({k: out[k] for k in ("order",)}), flush=True)
        scrambled = scramble_inside(book, 1)
        out, _, _ = direct_for("the book, signs scrambled inside each word", "scrambled", scrambled, list)
        out["pages"] = language
        done.append(out)
        save()
        if stage == "check":
            old_shape = c.shape_of(paragraph_lines(first, language))
            old = {name: (text, signs) for name, _, text, signs in comparison(old_shape, "explore", offset, few=True)}
        for name, group, text, signs in comparison(shape, stage, offset, few=True):
            out, t, _ = direct_for(name, group, text, signs)
            out["pages"] = language
            if stage == "check":
                key = name.rsplit(".", 1)[0] + ".1" if name[-1].isdigit() else name
                carry_over(out, old[key][0], text, signs, t)
            done.append(out)
            save()
            print(language, name, "gain", round(out["slots"]["plain"]["gain, same lengths"], 3), flush=True)
        for name, kind, variant, s, text in number_texts(shape, stage, offset, few=True):
            out, t, _ = direct_for(name, "numbers", text, list, full=(variant == "plain"))
            out.update({"pages": language, "kind": kind, "variant": variant})
            if stage == "check" and variant == "plain":
                carry_over(out, nm.make(kind, variant, old_shape, 1), text, list, t)
            done.append(out)
            if variant == "plain":
                save()
                print(language, name, "gain", round(out["slots"]["plain"]["gain, same lengths"], 3), flush=True)
        save()


if __name__ == "__main__":
    stage, what = sys.argv[1], sys.argv[2]
    {"measures": run_measures, "direct": run_direct, "closest": run_closest}[what](stage)
