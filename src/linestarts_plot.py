"""Follow-up 9: one simple picture, results/linestarts.png.

Left: how often two lines of a paragraph start with the same sign, against what is expected with no habit,
for lines 1 to 4 apart. Right: the same figure one line apart for the book, for texts whose own lines we
hold, and for the made-up causes at their best setting.

Colours are cyan, yellow and magenta only, and every group has its own shape as well.

    python src/linestarts_plot.py
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from linestarts_common import RESULTS

CYAN, YELLOW, MAGENTA, DARK = "#00a6c8", "#e0b000", "#c8008c", "#222222"


def load(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def main():
    kill, texts, makers, extras = (load(f"linestarts_{n}.json") for n in ("kill", "texts", "makers", "extras"))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw={"width_ratios": [1, 1.35]})

    for lang, colour, shape, shift in (("A", CYAN, "o", -0.06), ("B", MAGENTA, "s", 0.06)):
        w = kill["ways"][lang]
        rs = [w["way 1, shuffle inside the paragraph"]] + [w[f"way 3, {k} lines apart"] for k in (2, 3, 4)]
        x = np.arange(1, 5) + shift
        y = [r["ratio"] for r in rs]
        lo = [r["ratio"] - r["ratio range"][0] for r in rs]
        hi = [r["ratio range"][1] - r["ratio"] for r in rs]
        ax.errorbar(x, y, yerr=[lo, hi], color=colour, marker=shape, markersize=9, linewidth=1.5, capsize=4,
                    markeredgecolor=DARK, label=f"Currier {lang}")
    ax.axhline(1, color=DARK, linewidth=1, linestyle="--")
    ax.text(0.75, 1.02, "no habit", ha="left", va="bottom", fontsize=9, color=DARK)
    ax.set_xlim(0.7, 4.4)
    ax.set_xticks([1, 2, 3, 4])
    ax.set_xticklabels(["the line\nright above", "two lines\nup", "three lines\nup", "four lines\nup"])
    ax.set_ylabel("starts with the same sign: seen, divided by expected")
    ax.set_ylim(0, 1.7)
    ax.set_title("The book: only the line right above is avoided", fontsize=11)
    ax.legend(loc="lower right", frameon=False)

    rows = []

    def add(label, ratio, lo, hi, colour, shape):
        rows.append((label, ratio, lo, hi, colour, shape))
    for lang, colour, shape in (("A", CYAN, "o"), ("B", MAGENTA, "s")):
        r = kill["ways"][lang]["way 1, shuffle inside the paragraph"]
        add(f"The book, Currier {lang}", r["ratio"], *r["ratio range"], colour, shape)
    for key, label in (("published copy-and-change sample, paragraphs", "Published copy-and-change sample"),
                       ("Finnish verse, verse lines", "Finnish verse, its own lines"),
                       ("recipes about 1390, one step a line", "Recipes, one step a line"),
                       ("plant list, one entry a line, ten a paragraph", "Plant list, one entry a line"),
                       ("latin_1484_travel poured into the book's lines (B)", "Latin prose poured into the book's lines")):
        r = texts[key]["way 1"]
        add(label, r["ratio"], *r["ratio range"], YELLOW, "^")
    copy = [texts[f"step-2 copy maker, seed {s}"]["way 1"]["ratio"] for s in (1, 2, 3)]
    add("Our copy maker (copies the word above)", float(np.median(copy)), min(copy), max(copy), YELLOW, "^")
    for m, src, label in (("W", makers, "Cause W: writer avoids a repeat"), ("R", makers, "Cause R: starts follow a round"),
                          ("K", makers, "Cause K: a new key for each line"), ("C", makers, "Cause C: copy from the line above"),
                          ("WR", extras, "W and R together (added later)")):
        s = src["makers"][m]["settings"]
        best = min(s, key=lambda r: r["distance on seven"])
        vals = [best[lang]["scores"]["s1"] for lang in "AB"]
        add(label + ", best setting", float(np.mean(vals)), min(vals), max(vals), "white", "D")
    for i, (label, ratio, lo, hi, colour, shape) in enumerate(rows):
        y = len(rows) - i
        bx.plot([lo, hi], [y, y], color=DARK, linewidth=1.5)
        bx.plot(ratio, y, marker=shape, color=colour, markeredgecolor=DARK, markersize=10, linestyle="none")
    bx.set_yticks(range(len(rows), 0, -1))
    bx.set_yticklabels([r[0] for r in rows], fontsize=9)
    bx.axvline(1, color=DARK, linewidth=1, linestyle="--")
    bx.set_xlim(0.2, 1.8)
    bx.set_xlabel("line right above: seen divided by expected (under 1 avoided, over 1 repeated)", fontsize=9)
    bx.set_title("Who else does it? No text we hold; two made-up causes can", fontsize=11)
    for shape, colour, label in (("o", CYAN, "book, Currier A"), ("s", MAGENTA, "book, Currier B"),
                                 ("^", YELLOW, "texts and makers we hold"), ("D", "white", "made-up causes (A and B layouts)")):
        bx.plot([], [], marker=shape, color=colour, markeredgecolor=DARK, markersize=9, linestyle="none", label=label)
    bx.legend(loc="upper right", frameon=False, fontsize=8)
    fig.text(0.01, 0.01, "Lines show the range (leave one page out) or, for makers, lowest to highest. "
             "All open leaves; both halves were already used, so this is a description, not a fresh test.",
             fontsize=8, color=DARK)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(RESULTS / "linestarts.png", dpi=130)


if __name__ == "__main__":
    main()
