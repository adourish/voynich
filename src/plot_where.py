"""Draw results/where-it-lands.png: the manuscript beside languages, ciphers and nonsense.

    python src/plot_where.py

Across: how hard the next letter is to guess (M1). Up: how much the end of one word tells you
about the start of the next (M3). Currier B pages; every text is cut to the same pages.
Colours are cyan, yellow and magenta on a dark ground, and each kind has its own shape, so the
picture does not depend on telling red from green.
"""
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
    for pages, name in (("B", "The manuscript\n(Currier B pages)"), ("A", "The manuscript\n(Currier A pages)")):
        ax.scatter(book[pages]["M1"], book[pages]["M3"], s=420, marker="*", facecolors=WHITE,
                   edgecolors=WHITE, zorder=5)
        ax.annotate(name, (book[pages]["M1"], book[pages]["M3"]), xytext=(12, 2), textcoords="offset points",
                    color=WHITE, fontsize=11, fontweight="bold", va="center")

    def say(text, xy, colour, **more):
        ax.text(xy[0], xy[1], text, color=colour, fontsize=10.5, linespacing=1.25, **more)

    say("Real languages\n(5 old books)", (3.02, 0.145), CYAN)
    say("Ciphers, one letter\nto several signs", (2.2, -0.035), YELLOW)
    say("Ciphers, several\nsigns to choose from", (4.1, 0.105), YELLOW)
    say("Nonsense,\ncopy-and-change", (3.62, -0.035), MAGENTA)
    say("Nonsense,\ntable and card", (1.42, 0.05), MAGENTA)
    say("Cipher with spaces\nput in by a pen habit\n(hollow, 100 texts)", (v3[0] + 0.25, v3[1] + 0.03), YELLOW)
    say("Nonsense with spaces\nput in by a pen habit\n(hollow, 100 texts)", (n3[0] + 0.2, n3[1] + 0.02), MAGENTA)

    ax.set_xlabel("How hard the next letter is to guess (bits)\nleft = very predictable", color=WHITE, fontsize=11)
    ax.set_ylabel("How much a word's last sign tells you about\nthe next word's first sign (bits)",
                  color=WHITE, fontsize=11)
    ax.set_title("Where the manuscript lands", color=WHITE, fontsize=15, fontweight="bold", loc="left", pad=12)
    ax.tick_params(colors=GREY, labelsize=10)
    for side in ax.spines.values():
        side.set_color(GREY)
    ax.grid(color=GREY, alpha=0.18, linewidth=0.6)
    ax.set_xlim(1.3, 5.0)
    ax.set_ylim(-0.06, None)
    fig.text(0.02, 0.012, "Shapes: circle = language, triangle = cipher, square = nonsense, star = the manuscript.",
             color=GREY, fontsize=8.5)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(RESULTS / "where-it-lands.png", facecolor=GROUND)
    print("saved", RESULTS / "where-it-lands.png")


if __name__ == "__main__":
    run()
