"""Follow-up 6: run the five ideas on one half of the open leaves.

    python src/ideas_run.py selftest             # made-up texts only: planted fillers, planted reading orders
    python src/ideas_run.py explore latin        # idea 1  shortened Latin
    python src/ideas_run.py explore words        # idea 2  each word one symbol (the made-up texts)
    python src/ideas_run.py explore pages        # idea 2  do look-alike words keep to the same pages?
    python src/ideas_run.py explore fillers      # idea 3
    python src/ideas_run.py explore strokes      # idea 4
    python src/ideas_run.py explore order        # idea 5
    python src/ideas_run.py check <part>         # the same on the second half (needs the claims committed)

The held-back leaves are never loaded. Every part saves its numbers in results/ideas_<part>_<stage>.json
(or .csv) as it goes.
"""
import json
import sys

import numpy as np

import controls as c
import ideas_fillers as fl
import ideas_latin as la
import ideas_order as od
import ideas_strokes as st
import ideas_words as wd
import measures as m
from ideas_common import (RESULTS, SEEDS, Yardstick, book_lines, book_pages, explore_offset, load_half,
                          place_numbers, profile, sample_words, save_json, save_rows, source_words)
from loader import glyphs
from make_compare_texts import read

LATIN = ["latin_1484_travel", "latin_1753_catalogue"]
REASON = "follow-up 6: the five ideas on the second half, settings frozen"


def halves(stage):
    return load_half(stage, REASON if stage == "check" else None)


def yard(pages, language, stage, offset):
    """The book and the comparison pool on one layout. Saved, so each part does not have to work it out again."""
    y = Yardstick(pages, language, stage, offset)
    path = RESULTS / f"ideas_yardstick_{stage}.csv"
    rows = []
    if path.exists():
        import csv
        with open(path, encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r["pages"] != language]
    mine = [dict({"pages": language, "name": "the book", "group": "book"}, **y.book)]
    mine += [dict({"pages": language}, **r) for r in y.pool]
    save_rows(path, rows + mine)
    return y


# ---------- idea 1 ----------

def run_latin(stage):
    pages, offset = halves(stage), explore_offset()
    rows, path = [], RESULTS / f"ideas_latin_{stage}.csv"
    n = 0
    for language in ("A", "B"):
        y = yard(pages, language, stage, offset)
        best = y.best_before()
        print(language, "book", {k: round(y.book[k], 3) for k in ("M1", "M3", "ends", "starts", "place")},
              "nearest so far", best["name"], round(best["distance"], 2), flush=True)
        for book in LATIN:
            plain = source_words(book, stage, y.size, offset)
            for strength in la.STRENGTHS:
                for cipher in ("none", "many signs, 1 group", "many signs, 2 groups"):
                    for seed in SEEDS[stage]:
                        n += 1
                        words = la.shorten(plain, strength, seed)
                        if cipher != "none":
                            words = c.verbose(words, seed, variants=1 if "1" in cipher else 2)[0]
                        got = profile(c.pour(words, y.shape), list, seed=n)
                        row = {"pages": language, "book": book, "strength": strength, "cipher": cipher, "seed": seed}
                        row.update(got)
                        row.update(y.distance(got))
                        rows.append(row)
                    save_rows(path, rows)
                    last = rows[-3:]
                    print(language, book[:10], strength, cipher,
                          "M1", round(np.median([r["M1"] for r in last]), 2),
                          "ends", round(np.median([r["ends"] for r in last]), 2),
                          "tie", round(np.median([r["M3"] for r in last]), 3),
                          "dist", round(np.median([r["distance"] for r in last]), 2), flush=True)


# ---------- idea 2 ----------

def fake_pages(text):
    """A made-up text as (leaf, stratum, lines): two pages to a leaf, one stratum."""
    return [(i // 2, 0, page) for i, page in enumerate(text)]


def real_pages(pages, language=None):
    out = []
    for p in pages:
        if language is not None and p.language != language:
            continue
        lines = [l.words for l in p.lines if l.kind[0] == "P" and l.words]
        if lines:
            out.append((p.leaf, (p.section, p.language, p.hand), lines))
    return out


def run_words(stage):
    pages, offset = halves(stage), explore_offset()
    rows, path = [], RESULTS / f"ideas_words_{stage}.csv"
    look, look_path = [], RESULTS / f"ideas_words_lookalike_{stage}.json"
    n = 0
    for language in ("A", "B"):
        y = yard(pages, language, stage, offset)
        for book in LATIN:
            plain = source_words(book, stage, y.size, offset)
            for maker in wd.MAKERS:
                for seed in SEEDS[stage]:
                    n += 1
                    text = c.pour(wd.make(maker, plain, seed), y.shape)
                    got = profile(text, list, seed=n)
                    row = {"pages": language, "book": book, "maker": maker, "seed": seed}
                    row.update(got)
                    row.update(y.distance(got))
                    rows.append(row)
                    if language == "B" and seed == SEEDS[stage][0]:
                        res = wd.lookalike(fake_pages(text), list, seed=seed)
                        look.append({"text": f"{maker}, {book}", "result": res})
                        save_json(look_path, look)
                save_rows(path, rows)
                last = rows[-3:]
                print(language, book[:10], maker, "M1", round(np.median([r["M1"] for r in last]), 2),
                      "tie", round(np.median([r["M3"] for r in last]), 3),
                      "M10", round(np.median([r["M10"] for r in last]), 3),
                      "dist", round(np.median([r["distance"] for r in last]), 2), flush=True)
        if language == "B":
            # texts where we know the cause, for the look-alike test
            size = y.size
            sample = sample_words()
            sample = sample[-size:] if stage == "check" else sample[:size]
            known = [("published copy-and-change sample", c.pour(sample, y.shape), glyphs),
                     ("our copy-and-change stand-in", c.self_copy(y.shape, SEEDS[stage][0]), glyphs),
                     ("table and card nonsense", c.table_grille(y.shape, SEEDS[stage][0]), glyphs)]
            for book in LATIN + ["italian_1350s_chronicle"]:
                known.append((f"plain {book}", c.pour(source_words(book, stage, size, offset), y.shape), list))
            for name, text, signs in known:
                res = wd.lookalike(fake_pages(text), signs, seed=1)
                look.append({"text": name, "result": res})
                save_json(look_path, look)
                print(name, {k: round(v["quotient"], 2) for k, v in res["bins"].items()}, flush=True)


def run_pages(stage):
    pages = halves(stage)
    out, path = {}, RESULTS / f"ideas_pages_{stage}.json"
    for name, language in (("A", "A"), ("B", "B"), ("all pages", None)):
        res = wd.lookalike(real_pages(pages, language), glyphs, seed=1)
        out[name] = res
        save_json(path, out)
        print(name, res["words used"], res["look-alike pairs"], flush=True)
        for b, v in res["bins"].items():
            print("   ", b, "look", round(v["look-alike ratio"], 2), "partner", round(v["partner ratio"], 2),
                  "quotient", round(v["quotient"], 2), "range", round(v["low"], 2), round(v["high"], 2), flush=True)


# ---------- idea 3 ----------

NAMED = [("any", "q"), ("first", "o"), ("last", "y"), ("run", "e"), ("run", "i")]


def base_ciphers(shape, stage):
    """Six ciphers of real text on the layout: three books, each letter for letter and many signs."""
    size = sum(map(sum, shape))
    for i, book in enumerate(["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building"]):
        words = read(book)[:size]
        seed = SEEDS[stage][i]
        yield f"{book}, letter for letter", c.pour(c.substitution(words, seed)[0], shape)
        yield f"{book}, many signs", c.pour(c.verbose(words, seed)[0], shape)


def run_selftest(only=None):
    shape = c.shape_of(book_lines(load_half("explore"), "B"))          # the layout only
    out = {"fillers": [], "order": []}
    path = RESULTS / "ideas_selftest.json"
    if only == "order":                              # the reading orders again, fillers kept as they were
        out["fillers"] = json.loads(path.read_text(encoding="utf-8"))["fillers"]
        out["order, first version (a line could be paired with itself)"] =             json.loads(path.read_text(encoding="utf-8"))["order"]
    # planted fillers
    for rule in ([] if only == "order" else fl.RULES):
        for n, (name, text) in enumerate(base_ciphers(shape, "explore")):
            planted, truth = fl.plant(text, rule, n)
            scores = fl.all_scores(planted, list, seed=n)
            rank, value = fl.rank_of(scores, truth)
            others = [r["score"] for r in scores if r["sign"] != truth[1]]
            out["fillers"].append({"rule": rule, "text": name, "truth": list(truth), "rank": rank, "score": value,
                                   "cuts scored": len(scores), "lowest other sign": min(others)})
            print(rule, name, "rank", rank, "score", None if value is None else round(value, 3),
                  "lowest other", round(min(others), 3), flush=True)
        save_json(path, out)
    # planted reading orders
    for plant in od.PLANTS:
        for n, book in enumerate(["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building"]):
            words = read(book)
            lay = od.Layout(od.plant(words, shape, plant, n))
            got = lay.all_tests(deals=1000, seed=n)
            out["order"].append({"planted": plant, "text": book, "readings": got})
            flagged = [r for r in od.TESTS if got[r]["chance"] <= 0.05 / len(od.TESTS)]
            print(plant, book[:8], "flagged:", flagged, flush=True)
        save_json(path, out)


def nearest(y, numbers):
    """Distance from a set of numbers to the nearest text of each group, in spreads."""
    out = {}
    v = np.array([numbers[k] for k in m.NAMES])
    for group in ("language", "cipher", "nonsense"):
        best = None
        for r in y.pool:
            if r["group"] != group:
                continue
            gap = (v - np.array([r[k] for k in m.NAMES])) / y.spread
            gap = np.where(np.isnan(gap), 2.0, gap)
            d = float(np.sqrt((gap ** 2).mean()))
            if best is None or d < best[0]:
                best = (d, r["name"])
        out[group] = best[0]
        out[group + " text"] = best[1]
    return out


def run_fillers(stage):
    pages, offset = halves(stage), explore_offset()
    out, path = {}, RESULTS / f"ideas_fillers_{stage}.json"
    for language in ("A", "B"):
        y = yard(pages, language, stage, offset)
        text = y.lines
        here = {"scores": fl.all_scores(text, glyphs, seed=1)}
        # the same finder on texts where every sign is known to be real, and on nonsense
        size = y.size
        sample = sample_words()
        sample = sample[-size:] if stage == "check" else sample[:size]
        latin = source_words("latin_1484_travel", stage, size, offset)
        seed = SEEDS[stage][0]
        others = [("plain Latin", c.pour(latin, y.shape), list),
                  ("Latin, many-signs cipher", c.pour(c.verbose(latin, seed)[0], y.shape), list),
                  ("published copy-and-change sample", c.pour(sample, y.shape), glyphs),
                  ("table and card nonsense", c.table_grille(y.shape, seed), glyphs)]
        here["other texts"] = {name: fl.all_scores(t, signs, seed=1)[:8] for name, t, signs in others}
        # what is left after each cut
        whole = profile(text, glyphs, seed=1)
        base = nearest(y, whole)
        here["whole"] = dict(whole, **base)
        firsts, lasts, alls = {}, {}, {}
        for page in text:
            for line in page:
                for w in line:
                    g = glyphs(w)
                    firsts[g[0]] = firsts.get(g[0], 0) + 1
                    lasts[g[-1]] = lasts.get(g[-1], 0) + 1
                    for x in g:
                        alls[x] = alls.get(x, 0) + 1
        family = {"any": [x for x, n in alls.items() if n >= 0.03 * sum(alls.values())],
                  "first": [x for x, n in firsts.items() if n >= 0.03 * sum(firsts.values())],
                  "last": [x for x, n in lasts.items() if n >= 0.03 * sum(lasts.values())],
                  "run": ["e", "i", "o"]}
        for kind, x in NAMED:                         # a named cut is always made, however rare its sign
            if x not in family[kind]:
                family[kind].append(x)
        cuts = []
        for kind in fl.KINDS:
            for x in sorted(family[kind]):
                reduced = fl.cut_text(text, kind, x, glyphs)
                got = profile(reduced, glyphs, seed=1)
                row = {"kind": kind, "sign": x, "named": (kind, x) in NAMED}
                row.update({k: got[k] for k in m.NAMES + ["ends", "starts", "place", "words", "different words"]})
                near = nearest(y, got)
                row.update({f"to nearest {g}": near[g] - base[g] for g in ("language", "cipher", "nonsense")})
                cuts.append(row)
                if row["named"]:
                    print(language, kind, x, "M1", round(got["M1"], 2), "tie", round(got["M3"], 3),
                          {g: round(near[g] - base[g], 2) for g in ("language", "cipher", "nonsense")}, flush=True)
        here["cuts"] = cuts
        out[language] = here
        save_json(path, out)
        for r in here["scores"][:12]:
            print(language, "finder", r["rank"], r["kind"], r["sign"], round(r["score"], 3), flush=True)
        for kind, x in NAMED:
            hit = [r for r in here["scores"] if (r["kind"], r["sign"]) == (kind, x)]
            print(language, "named", kind, x, [(r["rank"], round(r["score"], 3)) for r in hit], flush=True)


# ---------- idea 4 ----------

def edge_pairs(text, signs):
    last, first = [], []
    for page in text:
        for line in page:
            s = [signs(w) for w in line]
            for a, b in zip(s, s[1:]):
                last.append(a[-1])
                first.append(b[0])
    return last, first


def run_strokes(stage):
    pages, offset = halves(stage), explore_offset()
    out, path = {}, RESULTS / f"ideas_strokes_{stage}.json"
    for language in ("A", "B"):
        text = book_lines(pages, language)
        size = sum(map(sum, c.shape_of(text)))
        whole = profile(text, glyphs, seed=1)
        here = {"signs": whole, "maps": {}}
        last, first = edge_pairs(text, glyphs)
        for name, table in st.MAPS.items():
            split = st.to_strokes(text, table, glyphs)
            got = profile(split, list, seed=1)
            got["grouping"] = st.grouping_test(last, first, table, seed=1)
            got["inside and across"] = st.inside_and_across(text, table, glyphs)
            here["maps"][name] = got
            print(language, name, "M1", round(got["M1"], 2), "tie", round(got["M3"], 3), "M5", round(got["M5"], 2),
                  "kept", round(got["grouping"]["share kept"], 2), "chance 95th",
                  round(got["grouping"]["chance 95th"], 2), "p", round(got["grouping"]["chance as good"], 4),
                  got["inside and across"], flush=True)
            save_json(path, dict(out, **{language: here}))
        # yardstick: the same done to plain Latin and Italian
        for book in ("latin_1484_travel", "italian_1350s_chronicle"):
            plain = c.pour(source_words(book, stage, size, offset), c.shape_of(text))
            before = profile(plain, list, seed=1)
            after = profile(st.to_strokes(plain, st.LATIN, list), list, seed=1)
            l2, f2 = edge_pairs(plain, list)
            after["grouping"] = st.grouping_test(l2, f2, st.LATIN, seed=1)
            here[book] = {"letters": before, "strokes": after}
            print(language, book[:8], "M1", round(before["M1"], 2), "->", round(after["M1"], 2),
                  "tie", round(before["M3"], 3), "->", round(after["M3"], 3),
                  "kept", round(after["grouping"]["share kept"], 2), flush=True)
        out[language] = here
        save_json(path, out)


# ---------- idea 5 ----------

def run_order(stage):
    pages = halves(stage)
    out, path = {}, RESULTS / f"ideas_order_{stage}.json"
    for language in ("A", "B"):
        rows = [[(l.words, l.starts_paragraph) for l in p.lines if l.kind[0] == "P" and l.words]
                for p in book_pages(pages, language)]
        lay = od.Layout(rows, glyphs)
        out[language] = {}
        for i, reading in enumerate(od.READINGS):
            got = lay.test(reading, seed=i)
            out[language][reading] = got
            save_json(path, out)
            print(language, reading, got["pairs"], "tie", round(got["tie"], 4), "above", round(got["above the deals"], 4),
                  "spreads", round(got["in spreads"], 1), "chance", round(got["chance"], 4), flush=True)


PARTS = {"latin": run_latin, "words": run_words, "pages": run_pages, "fillers": run_fillers,
         "strokes": run_strokes, "order": run_order}

if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        run_selftest(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        stage, part = sys.argv[1], sys.argv[2]
        if stage not in ("explore", "check"):
            raise SystemExit("first word must be selftest, explore or check")
        PARTS[part](stage)
