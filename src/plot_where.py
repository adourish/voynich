"""Draw results/where-it-lands.png: the manuscript beside languages, ciphers and nonsense.

    python src/plot_where.py

Across: how hard the next letter is to guess (M1). Up: how much the end of one word tells you
about the start of the next (M3). Currier B pages; every text is cut to the same pages.
Colours are cyan, yellow and magenta on a dark ground, and each kind has its own shape, so the
picture does not depend on telling red from green.
"""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import label as lb  # noqa: E402
from loader import ROOT  # noqa: E402

RESULTS = ROOT / "results"
CYAN, YELLOW, MAGENTA, WHITE, GROUND, GREY = "#35d6f0", "#ffd92e", "#ff5fd2", "#ffffff", "#10141f", "#9aa3b5"


def run():
    controls = lb.load_table(RESULTS / "step3_controls_B.csv")
    book = {r["pages"]: r for r in lb.load_table(RESULTS / "step3_manuscript.csv")
            if r["copy"] == "ZL" and r["unsure spaces"] == "kept"}
    fakes = [r for r in lb.load_table(RESULTS / "step5_texts.csv") if r["language"] == "B"]

    fig, ax = plt.subplots(figsize=(6, 7.6), dpi=200)
    fig.patch.set_facecolor(GROUND)
    ax.set_facecolor(GROUND)

    def dots(rows, colour, shape, size=70, filled=True, **more):
        ax.scatter([r["M1"] for r in rows], [r["M3"] for r in rows], s=size, marker=shape,
                   facecolors=colour if filled else "none", edgecolors=colour, linewidths=1.6, **more)

    def cloud(maker, colour, shape):
        rows = [r for r in fakes if r["maker"] == maker]
        dots(rows, colour, shape, size=26, filled=False, alpha=0.75)
        return np.median([r["M1"] for r in rows]), np.median([r["M3"] for r in rows])

    language = [r for r in controls if r["maker"] == "plain"]
    verbose = [r for r in controls if r["maker"] == "verbose"]
    homophonic = [r for r in controls if r["maker"] == "homophonic"]
    nonsense = [r for r in controls if r["class"] == "nonsense"]
    v3 = cloud("V3a", YELLOW, "^")
    n3 = cloud("N3a", MAGENTA, "s")
    dots(language, CYAN, "o")
    dots(verbose + homophonic, YELLOW, "^")
    dots(nonsense, MAGENTA, "s")
    for pages in ("B", "A"):
        ax.scatter(book[pages]["M1"], book[pages]["M3"], s=420, marker="*", facecolors=WHITE,
                   edgecolors=WHITE, zorder=5)
        ax.annotate(f"The manuscript,\nCurrier {pages} pages", (book[pages]["M1"], book[pages]["M3"]),
                    xytext=(-15, 0), textcoords="offset points", color=WHITE, fontsize=10.5,
                    fontweight="bold", va="center", ha="right")

    def say(text, xy, colour, **more):
        ax.text(xy[0], xy[1], text, color=colour, fontsize=10.5, linespacing=1.25, **more)

    sample = json.loads((RESULTS / "followup_sample_whole.json").read_text(encoding="utf-8"))
    ax.scatter(sample["M1"], sample["M3"], s=150, marker="s", facecolors=MAGENTA, edgecolors=WHITE,
               linewidths=1.6, zorder=4)
    ax.annotate("Nonsense, the\npublished\nprogram", (sample["M1"], sample["M3"]),
                xytext=(0.95, -0.068), color=MAGENTA, fontsize=10.5, linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color=MAGENTA, linewidth=1, shrinkB=7))

    say("Real languages\n(5 old books)", (3.42, 0.2), CYAN)
    say("Ciphers, one letter\nto several signs", (2.2, -0.058), YELLOW)
    say("Ciphers, several\nsigns to choose from", (3.82, 0.135), YELLOW)
    say("Nonsense, our own\ncopy-and-change", (3.75, -0.058), MAGENTA)
    say("Nonsense,\ntable and card", (0.95, 0.06), MAGENTA)
    say("Cipher with spaces\nput in by a pen habit\n(hollow, 100 texts)", (2.6, 0.55), YELLOW)
    say("Nonsense with spaces\nput in by a pen habit\n(hollow, 100 texts)", (3.42, 0.31), MAGENTA)

    ax.set_xlabel("How hard the next letter is to guess (bits)\nleft = very predictable", color=WHITE, fontsize=11)
    ax.set_ylabel("How much a word's last sign tells you about\nthe next word's first sign (bits)",
                  color=WHITE, fontsize=11)
    ax.set_title("Where the manuscript lands", color=WHITE, fontsize=15, fontweight="bold", loc="left", pad=24)
    ax.text(0, 1.012, "Each mark is one text, cut to the same pages.", transform=ax.transAxes, color=GREY,
            fontsize=9.5)
    ax.tick_params(colors=GREY, labelsize=10)
    for side in ax.spines.values():
        side.set_color(GREY)
    ax.grid(color=GREY, alpha=0.18, linewidth=0.6)
    ax.set_xlim(0.9, 5.0)
    ax.set_ylim(-0.085, 0.75)
    fig.text(0.02, 0.012, "Shapes: circle = language, triangle = cipher, square = nonsense, star = the manuscript.",
             color=GREY, fontsize=8.5)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(RESULTS / "where-it-lands.png", facecolor=GROUND)
    print("saved", RESULTS / "where-it-lands.png")


if __name__ == "__main__":
    run()
