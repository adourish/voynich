"""Step 2: can the ten measures tell our fakes apart? No manuscript is read here.

    python src/step2.py measure      # measure every control text (slow), save results/step2_measures.csv
    python src/step2.py label        # leave-one-out labelling, save results/step2_labels.csv, print tables
"""
import json
import sys

import numpy as np

import controls as c
import label as lb
import measures as m
from loader import ROOT, glyphs
from make_compare_texts import read
from make_controls import OUT, read_control

RESULTS = ROOT / "results"
CATALOGUE = "latin_1753_catalogue"


def describe(name, kind):
    """source (what is left out together), maker (the sub-kind), class."""
    parts = name.split(".")
    if kind == "nonsense":
        return name, parts[0], kind
    return parts[0], parts[1], kind


def cut(pages, words):
    """The first `words` words of a text, shape kept."""
    return c.pour(c.flat(pages)[:words], c.shape_of(pages))


def measure_controls(pages_of=lambda pages: pages, tag="full"):
    """Measure each control text after `pages_of` has picked or cut its pages."""
    index = json.loads((OUT / "index.json").read_text(encoding="utf-8"))
    rows = []
    for n, entry in enumerate(index):
        source, maker, kind = describe(entry["name"], entry["kind"])
        pages = pages_of(read_control(entry["name"]))
        t = m.from_words(pages, glyphs if kind == "nonsense" else list)
        row = {"name": entry["name"], "class": kind, "maker": maker, "source": source, "shape": tag, "words": t.n}
        row.update(m.measure_all(t, seed=n))
        rows.append(row)
        print(tag, entry["name"], {k: round(row[k], 3) for k in m.NAMES}, flush=True)
    return rows


def run_measure():
    shape = c.shape_of(read_control("latin_1484_travel.plain"))
    words = read(CATALOGUE)
    catalogue = c.pour(words, shape)
    size = len(c.flat(catalogue))
    rows = measure_controls()
    row = {"name": CATALOGUE + ".plain", "class": "language", "maker": "plain list", "source": CATALOGUE,
           "shape": "short", "words": size}
    row.update(m.measure_all(m.from_words(catalogue), seed=999))
    rows.append(row)
    rows += measure_controls(lambda pages: cut(pages, size), "short")
    lb.save_table(RESULTS / "step2_measures.csv", rows)


def leave_out(rows, same_group, names=m.NAMES, k=5):
    """Label every text from the others, leaving out all texts for which same_group(a, b) is true."""
    x = lb.matrix(rows, names)
    kinds = [r["class"] for r in rows]
    out = []
    for i, row in enumerate(rows):
        keep = [j for j, other in enumerate(rows) if j != i and not same_group(row, other)]
        pool = x[keep]
        got, order, dist = lb.label(x[i], pool, [kinds[j] for j in keep], lb.spread_of(pool), k)
        out.append((row, got, [rows[keep[j]]["name"] for j in order]))
    return out


def score(labelled):
    """{class: (right, total)} and the table of true class against given label."""
    table = {}
    for row, got, _ in labelled:
        table.setdefault(row["class"], {}).setdefault(got, 0)
        table[row["class"]][got] += 1
    return table


def show(title, table):
    print(f"\n{title}")
    labels = ["language", "cipher", "nonsense", "shuffle"]
    print(f"{'true kind':10}" + "".join(f"{l:>10}" for l in labels) + "     right")
    for kind in labels:
        if kind in table:
            total = sum(table[kind].values())
            right = table[kind].get(kind, 0)
            print(f"{kind:10}" + "".join(f"{table[kind].get(l, 0):>10}" for l in labels) +
                  f"   {right}/{total} = {100 * right / total:.0f}%")


def run_label():
    every = lb.load_table(RESULTS / "step2_measures.csv")
    full = [r for r in every if r["shape"] == "full"]
    short = [r for r in every if r["shape"] == "short"]
    rules = {
        "one source out": lambda a, b: a["source"] == b["source"],
        "whole nonsense maker out": lambda a, b: a["source"] == b["source"] or
            (a["class"] == "nonsense" and a["maker"] == b["maker"]),
        "whole maker out (also each cipher kind)": lambda a, b: a["source"] == b["source"] or
            (a["class"] in ("nonsense", "cipher") and a["maker"] == b["maker"]),
    }
    saved = []
    for title, rule in rules.items():
        labelled = leave_out(full, rule)
        # the catalogue is labelled against the texts cut to its own length
        cat = [x for x in leave_out(short, rule) if x[0]["source"] == CATALOGUE]
        labelled += cat
        show(title, score(labelled))
        by_maker = {}
        for row, got, near in labelled:
            key = (row["class"], row["maker"])
            by_maker.setdefault(key, {}).setdefault(got, 0)
            by_maker[key][got] += 1
            saved.append({"rule": title, "name": row["name"], "class": row["class"], "maker": row["maker"],
                          "label": got, "right": "yes" if got == row["class"] else "no",
                          "nearest": " | ".join(near)})
        for key, got in by_maker.items():
            print(f"    {key[0]:9} {key[1]:13} -> {got}")
    lb.save_table(RESULTS / "step2_labels.csv", saved)

    print("\nOne measure dropped at a time (one source out). Share right per kind:")
    rule = rules["one source out"]
    for dropped in [None] + m.NAMES:
        names = [n for n in m.NAMES if n != dropped]
        labelled = leave_out(full, rule, names) + [x for x in leave_out(short, rule, names)
                                                    if x[0]["source"] == CATALOGUE]
        table = score(labelled)
        line = "  ".join(f"{kind} {table[kind].get(kind, 0)}/{sum(table[kind].values())}"
                         for kind in ("language", "cipher", "nonsense", "shuffle"))
        print(f"  without {dropped or 'nothing':8} {line}")


if __name__ == "__main__":
    {"measure": run_measure, "label": run_label}[sys.argv[1]]()
