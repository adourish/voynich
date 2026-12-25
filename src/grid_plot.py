"""Picture for the grid test. Left: almost all the tie is the boundary sign; the whole word
adds only a sliver. Right: that sliver fades with distance and mostly resets at a line break.
Reads results/grid.json, writes results/grid.png."""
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
COLOR = {"Currier B": MAGENTA, "Currier A": CYAN, "all open pages": YELLOW}


def main():
    data = json.loads((RESULTS / "grid.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    names = [g["group"] for g in groups]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6), facecolor=GROUND)
    for ax in (ax1, ax2):
        ax.set_facecolor(GROUND)
        for s in ax.spines.values():
            s.set_color(GREY)
        ax.tick_params(colors=INK)

    # Panel 1: boundary-sign information vs the word-level residue (next word, same line)
    x = list(range(len(groups)))
    w = 0.38
    boundary = [g["same_line_gap1"]["I_lastsign_first_bits"] for g in groups]
    residue = [g["same_line_gap1"]["extra_above_null_bits"] for g in groups]
    ax1.bar([i - w / 2 for i in x], boundary, w, color=GREY, label="the last sign alone")
    ax1.bar([i + w / 2 for i in x], residue, w, color=[COLOR[n] for n in names],
            label="what the whole word adds")
    for i in x:
        ax1.text(i - w / 2, boundary[i] + 0.03, f"{boundary[i]:.2f}", color=INK, ha="center", fontsize=8)
        ax1.text(i + w / 2, residue[i] + 0.03, f"{residue[i]:.2f}", color=INK, ha="center", fontsize=8)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, color=INK, fontsize=9)
    ax1.set_ylabel("information about the next word's first sign (bits)", color=INK, fontsize=8.5)
    ax1.set_title("Most of the tie is the boundary sign, with a real word-level part", color=INK, fontsize=9.5)
    ax1.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8, loc="upper left")

    # Panel 2: the word-level residue at three distances, grouped by hand
    conds = [("same_line_gap1", "next word"), ("same_line_gap2", "two words on"),
             ("across_line_break", "across a\nline break")]
    cx = list(range(len(conds)))
    bw = 0.26
    for gi, g in enumerate(groups):
        vals = [g[k]["extra_above_null_bits"] for k, _ in conds]
        ps = [g[k]["p"] for k, _ in conds]
        xs = [c + (gi - 1) * bw for c in cx]
        ax2.bar(xs, vals, bw, color=COLOR[g["group"]], label=g["group"])
        for xi, v, pv in zip(xs, vals, ps):
            if pv < 0.01:
                ax2.text(xi, v + 0.003, "*", color=YELLOW, ha="center", fontsize=13, fontweight="bold")
    ax2.axhline(0.0, color=GREY, linewidth=1)
    ax2.set_xticks(cx)
    ax2.set_xticklabels([lab for _, lab in conds], color=INK, fontsize=9)
    ax2.set_ylabel("extra word-level information, above chance (bits)", color=INK, fontsize=8.5)
    ax2.set_title("The word's extra fades, and resets at a line break", color=INK, fontsize=10)
    ax2.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8)

    fig.tight_layout()
    fig.savefig(RESULTS / "grid.png", dpi=130, facecolor=GROUND)
    print("wrote", RESULTS / "grid.png")


if __name__ == "__main__":
    main()
