"""Picture for the geometry test: how aligned twins fade with distance, and how far the
one-line-up count sits above the vocabulary-preserving null. Reads results/geometry.json,
writes results/geometry.png."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT

RESULTS = ROOT / "results"
CYAN, YELLOW, MAGENTA = "#00d0e0", "#ffd400", "#ff40c0"
GROUND, INK, GREY = "#1c1c24", "#f0f0f0", "#8a8a96"
STYLE = {"Currier B": (MAGENTA, "o"), "Currier A": (CYAN, "s"), "all open pages": (YELLOW, "^")}


def main():
    data = json.loads((RESULTS / "geometry.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6), facecolor=GROUND)
    for ax in (ax1, ax2):
        ax.set_facecolor(GROUND)
        for s in ax.spines.values():
            s.set_color(GREY)
        ax.tick_params(colors=INK)

    # Panel 1: fade with distance, each group normalised to its own one-line-up count
    for g in groups:
        col, mark = STYLE[g["group"]]
        xs = list(range(1, len(g["by_gap"]) + 1))
        base = g["by_gap"]["1"]
        ys = [100 * g["by_gap"][str(d)] / base for d in xs]
        ax1.plot(xs, ys, marker=mark, color=col, label=g["group"], linewidth=2, markersize=6)
    ax1.set_xlabel("lines up", color=INK, fontsize=9)
    ax1.set_ylabel("aligned twins, % of the one-line-up count", color=INK, fontsize=9)
    ax1.set_title("Aligned twins fade as you look further up", color=INK, fontsize=10)
    ax1.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8)

    # Panel 2: one-line-up count against two vocabulary-keeping nulls (the slot null is left out: see text)
    names = [g["group"] for g in groups]
    freq = [g["vs_freq_null"]["ratio"] for g in groups]
    shuf = [g["vs_shuffle_null"]["ratio"] for g in groups]
    x = list(range(len(groups)))
    w = 0.34
    ax2.bar([i - w / 2 for i in x], freq, w, color=YELLOW, label="word-stock kept (looser)")
    ax2.bar([i + w / 2 for i in x], shuf, w, color=CYAN, label="word-stock + layout kept (strict floor)")
    ax2.axhline(1.0, color=GREY, linestyle="--", linewidth=1)
    for i in x:
        ax2.text(i - w / 2, freq[i] + 0.03, f"x{freq[i]}", color=INK, ha="center", fontsize=8)
        ax2.text(i + w / 2, shuf[i] + 0.03, f"x{shuf[i]}", color=INK, ha="center", fontsize=8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, color=INK, fontsize=9)
    ax2.set_ylabel("one-line-up aligned twins, times chance", color=INK, fontsize=9)
    ax2.set_ylim(0, 2.25)
    ax2.set_title("Above two vocabulary-keeping nulls  (dashed = chance)", color=INK, fontsize=10)
    ax2.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=7.5, loc="upper right")

    fig.tight_layout()
    fig.savefig(RESULTS / "geometry.png", dpi=130, facecolor=GROUND)
    print("wrote", RESULTS / "geometry.png")


if __name__ == "__main__":
    main()
