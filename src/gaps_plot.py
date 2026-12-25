"""Follow-up 7: the picture results/gaps.png, the small table results/gaps_table.csv and a list of places
for a person to check by eye. Cyan, yellow and magenta; every series has its own shape and line style too.

    python src/gaps_plot.py
"""
import csv
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from gaps_explore import read, word_strings
from loader import ROOT

RESULTS = ROOT / "results"
CYAN, MAGENTA, YELLOW, INK = "#00a6c8", "#c2187a", "#f2c200", "#222222"
CREDIT = "Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0), snapshot of 22 November 2026"


def picture():
    halves = {h: json.loads((RESULTS / f"gaps_{h}.json").read_text(encoding="utf-8")) for h in ("explore", "check")}
    fig, (left, right) = plt.subplots(1, 2, figsize=(13.5, 5.8), gridspec_kw={"width_ratios": [1.25, 1]})

    # left: how wide the gaps are, by what the typist called them (second half; first half as hollow marks)
    hist = halves["check"]["sizes"]["histogram"]
    edges = np.array(hist["edges"])
    mids = (edges[:-1] + edges[1:]) / 2
    kinds = [("inside", "inside a word", "between two signs inside a word", CYAN, "o", "-"),
             ("unsure", "unsure space", "space the typist was unsure of", YELLOW, "^", "--"),
             ("sure", "sure space", "space the typist was sure of", MAGENTA, "s", ":")]
    for key, name, label, colour, marker, style in kinds:
        counts = np.array(hist[key], dtype=float)
        share = 100 * counts / counts.sum()
        left.plot(mids, share, style, color=INK, linewidth=3.2)
        left.plot(mids, share, style, color=colour, linewidth=2.2, marker=marker, markevery=3, markersize=7,
                  markeredgecolor=INK, label=label)
        for h, filled in (("check", True), ("explore", False)):
            m = halves[h]["sizes"]["all"][name]["g1"][0]
            left.plot([m], [-1.6 if filled else -3.0], marker, color=colour if filled else "white",
                      markeredgecolor=INK, markersize=10, clip_on=False)
    left.text(3.05, -1.6, "middle width, second half", va="center", fontsize=9)
    left.text(3.05, -3.0, "middle width, first half", va="center", fontsize=9)
    left.axhline(0, color=INK, linewidth=0.8)
    left.set_xlim(-0.3, 3.0)
    left.set_ylim(-4, 30)
    left.set_yticks([0, 10, 20, 30])
    left.set_xlabel("clear space between the ink, counted in small-letter heights\n(closest ink at the same height; tails and tall signs do not count)")
    left.set_ylabel("share of gaps of that kind, in percent")
    left.set_title("Three sizes of gap (second half of the open leaves)")
    left.legend(loc="upper right", frameon=False)

    # right: the tie in each fifth of the sure spaces, narrowest to widest, Currier B
    series = [("explore", "raw width", CYAN, "o", "-", "first half"),
              ("check", "raw width", MAGENTA, "s", "-", "second half"),
              ("explore", "shapes and page held still", CYAN, "o", "--", "first half, each sign's and page's usual width taken off"),
              ("check", "shapes and page held still", MAGENTA, "s", "--", "second half, the same")]
    for h, key, colour, marker, style, label in series:
        ys = [f["tie"] for f in halves[h]["groups"]["B"][f"tie by fifths of width, {key}"]]
        right.plot(range(1, 6), ys, style, color=colour, marker=marker, markersize=9, markeredgecolor=INK,
                   markerfacecolor=colour if style == "-" else "white", linewidth=2, label=label)
    right.axhline(0, color=INK, linewidth=1)
    right.set_xticks(range(1, 6))
    right.set_xticklabels(["narrowest\nfifth", "2", "3", "4", "widest\nfifth"])
    right.set_ylim(0, 0.5)
    right.set_xlabel("sure spaces, sorted by measured width")
    right.set_ylabel("the tie between the two words, in bits")
    right.set_title("The closer the words, the stronger the tie (Currier B)")
    right.legend(loc="upper right", frameon=False, fontsize=9)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.005, "Gap widths measured from: " + CREDIT, fontsize=8, color=INK)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(RESULTS / "gaps.png", dpi=130)


def table(rows):
    kinds = {"W": "sure space", "D": "drawing", "U": "unsure space"}
    with (RESULTS / "gaps_table.csv").open("w", encoding="utf-8", newline="") as f:
        f.write("# Gap widths measured by this project from: " + CREDIT + "\n")
        f.write("# width: clear space between the ink of the two sides, closest ink at the same height, in small-letter heights.\n")
        f.write("# An unsure space lies inside one map word: word_a and word_b are then the same, and 'after_sign' says after which sign.\n")
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["page", "word_a", "word_b", "after_sign", "kind", "width", "sides_checked_by_a_person"])
        n = 0
        for r in rows:
            if r["kind"] in kinds and r["g1"] == r["g1"]:
                out.writerow([r["page"], r["word_a"], r["word_b"], r["cut"] or "", kinds[r["kind"]],
                              f"{r['g1']:.2f}", r["person"]])
                n += 1
    return n


def places(rows, names):
    """Ten places for a person to look at, picked by fixed rules (the most extreme of each sort)."""
    para = [r for r in rows if r["para"] and r["g1"] == r["g1"] and r["person"] == 0 and r["words_in_line"] >= 6]

    def show(r, why):
        if r["kind"] == "W":
            text = f"{names[r['word_a']][0]} | {names[r['word_b']][0]}"
            where = f"{r['word_a']} and {r['word_b']}"
        else:
            where = f"{r['word_a']}, after sign {r['cut']}"
            text = f"{names[r['word_a']][0]} ({r['left']} | {r['right']})"
        return f"{where}; {text}; measured {r['g1']:.2f}; {why}"

    def pick(sel, key, n, why, seen):
        got = []
        for r in sorted([r for r in para if sel(r)], key=key):
            if r["page"] not in seen:
                seen.add(r["page"])
                got.append(show(r, why))
            if len(got) == n:
                break
        return got

    seen, out = set(), []
    plain = lambda r: names[r["word_a"]][0].isascii() and names[r["word_b"]][0].isascii()
    mid = lambda r: plain(r) and 1 < r["word_index"] < r["words_in_line"] - 3
    near = lambda target: (lambda r: abs(r["g1"] - target))
    out += pick(lambda r: r["kind"] == "W" and mid(r) and (r["left"], r["right"]) == ("y", "q"), near(0.35), 2,
                "sure space, y then q, that measures as narrow as a gap inside a word: is it really a space?", seen)
    out += pick(lambda r: r["kind"] == "W" and mid(r) and (r["left"], r["right"]) in (("r", "a"), ("l", "k")), near(0.35), 2,
                "sure space of group 2 that measures very narrow: one word or two?", seen)
    out += pick(lambda r: r["kind"] == "W" and mid(r) and (r["left"], r["right"]) == ("y", "q"), near(2.5), 1,
                "sure space, y then q, that measures very wide: is the ink of both words all there?", seen)
    out += pick(lambda r: r["kind"] == "U" and plain(r), near(1.5), 1,
                "unsure space that measures as wide as a full space: would you call it sure?", seen)
    out += pick(lambda r: r["kind"] == "U" and plain(r), near(0.2), 1,
                "unsure space that measures as narrow as a gap inside a word: is there a space at all?", seen)
    out += pick(lambda r: r["kind"] == "I" and plain(r) and r["len_a"] >= 4, near(1.5), 1,
                "inside a word, yet measures as wide as a full space: missed space, or ink the machine lost?", seen)
    out += pick(lambda r: r["kind"] == "W" and plain(r) and r["word_index"] == r["words_in_line"] - 2, near(0.5), 1,
                "last gap of a line, squeezed: is the scribe running out of room?", seen)
    out += pick(lambda r: r["kind"] == "W" and mid(r), lambda r: r["g1"], 1,
                "the map puts these two words on top of each other: has the machine misplaced one?", seen)
    return out


if __name__ == "__main__":
    picture()
    rows = read("explore") + read("check")
    print("table rows", table(rows))
    names = {**word_strings("explore"), **word_strings("check")}
    lines = places(rows, names)
    (RESULTS / "gaps_places.txt").write_text(
        "Ten places to check by eye. Word ids are those of the Zandbergen-Landini file (unsure spaces joined).\n"
        "Widths measured from: " + CREDIT + "\n\n" + "\n".join(f"{i + 1}. {x}" for i, x in enumerate(lines)) + "\n",
        encoding="utf-8", newline="\n")
    print(len(lines), "places written to results/gaps_places.txt")
