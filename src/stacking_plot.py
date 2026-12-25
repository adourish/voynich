"""Picture for follow-up 13: do repeated runs sit stacked on top of each other?

Reads results/stacking.json and draws one bar per group and run length: how many times more
stacked pairs than the within-page shuffle gives (a ratio of 1 is pure chance).

Colours are cyan, yellow and magenta on a dark ground; a star marks a result that beats
chance at better than 1 in 100.

    python src/stacking_plot.py       # writes results/stacking.png
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

RESULTS = ROOT / "results"
CYAN, YELLOW, MAGENTA, GROUND, INK = "#00d0e0", "#ffd400", "#ff40c0", "#1c1c24", "#f0f0f0"
COLOURS = {"Currier B": CYAN, "Currier A": YELLOW, "all open pages": MAGENTA}


def main():
    data = json.loads((RESULTS / "stacking.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    lengths = [r["length"] for r in groups[0]["by_length"]]
    x = np.arange(len(lengths))
    w = 0.26

    fig, ax = plt.subplots(figsize=(10, 6), facecolor=GROUND)
    ax.set_facecolor(GROUND)
    for i, g in enumerate(groups):
        name = g["group"]
        ratios = [r["ratio"] for r in g["by_length"]]
        ps = [r["p_value"] for r in g["by_length"]]
        xs = x + (i - 1) * w
        bars = ax.bar(xs, ratios, w, color=COLOURS[name], edgecolor=GROUND, linewidth=2,
                      label=f"{name} ({g['pages']} pages)")
        for xi, r, p, bar in zip(xs, ratios, ps, bars):
            star = " *" if p < 0.01 else ""
            ax.text(xi, r + 0.03, f"{r:.2f}{star}", ha="center", va="bottom",
                    color=INK, fontsize=10, fontweight="bold")

    ax.axhline(1.0, color=INK, lw=1.2, ls="--")
    ax.text(len(lengths) - 1 + 0.42, 1.0, "  chance", color=INK, fontsize=10, va="center")
    ax.set_xticks(x)
    ax.set_xticklabels([f"runs of {n} signs" for n in lengths], color=INK, fontsize=11)
    ax.set_ylabel("How many times more stacked than chance", color=INK, fontsize=11)
    ax.set_ylim(0, 2.5)
    ax.tick_params(colors=INK, labelsize=10)
    for side in ax.spines.values():
        side.set_color(INK)
    ax.set_title("Repeated runs sit stacked a little more than chance — most of all in Currier A",
                 color=INK, fontsize=14, loc="left")
    ax.text(0, -0.17, "A star marks better than 1 in 100 against chance. A ratio of 2 means twice as many "
                      "stacked pairs as a shuffle of each run's place in its own row gives.",
            transform=ax.transAxes, color=INK, fontsize=9)
    ax.legend(loc="upper left", facecolor=GROUND, edgecolor=INK, labelcolor=INK, fontsize=10)
    fig.tight_layout()
    fig.savefig(RESULTS / "stacking.png", dpi=130, facecolor=GROUND)
    print("wrote", RESULTS / "stacking.png")


if __name__ == "__main__":
    main()
