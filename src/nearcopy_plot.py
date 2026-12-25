"""Picture for the near-copy test: how far above chance the near-twin rate sits, and where
the one changed sign falls. Reads results/nearcopy.json, writes results/nearcopy.png."""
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


def main():
    data = json.loads((RESULTS / "nearcopy.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    names = [g["group"] for g in groups]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6), facecolor=GROUND)
    for ax in (ax1, ax2):
        ax.set_facecolor(GROUND)
        for s in ax.spines.values():
            s.set_color(GREY)
        ax.tick_params(colors=INK)

    # Panel 1: near-twin rate, observed vs chance
    x = range(len(groups))
    obs = [g["rate"] for g in groups]
    chance = [g["shuffled_rate"] for g in groups]
    w = 0.38
    ax1.bar([i - w / 2 for i in x], obs, w, color=CYAN, label="in the book")
    ax1.bar([i + w / 2 for i in x], chance, w, color=GROUND, edgecolor=GREY, hatch="///", label="chance (shuffled)")
    for i, g in enumerate(groups):
        if g["p_value"] < 0.01:
            ax1.text(i - w / 2, g["rate"] + 0.006, "*", color=YELLOW, ha="center", fontsize=16, fontweight="bold")
        ax1.text(i, 0.02, f"x{g['ratio']}", color=INK, ha="center", fontsize=9)
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(names, color=INK, fontsize=9)
    ax1.set_ylabel("share of words with a one-sign twin above", color=INK, fontsize=9)
    ax1.set_ylim(0, 0.55)
    ax1.set_title("Near-twin rate vs chance  (* = clearly above, p<0.01)", color=INK, fontsize=10)
    ax1.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8, loc="upper right")

    # Panel 2: where the changed sign falls
    slots = ["front", "middle", "end"]
    cols = {"front": CYAN, "middle": YELLOW, "end": MAGENTA}
    w2 = 0.26
    for j, sl in enumerate(slots):
        vals = []
        for g in groups:
            tot = sum(g["by_slot"].values()) or 1
            vals.append(100 * g["by_slot"][sl] / tot)
        ax2.bar([i + (j - 1) * w2 for i in x], vals, w2, color=cols[sl], label=sl)
    ax2.set_xticks(list(x))
    ax2.set_xticklabels(names, color=INK, fontsize=9)
    ax2.set_ylabel("share of the changed sign (%)", color=INK, fontsize=9)
    ax2.set_ylim(0, 60)
    ax2.set_title("Which sign changed in the near-twin", color=INK, fontsize=10)
    ax2.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8, loc="upper right")

    fig.tight_layout()
    fig.savefig(RESULTS / "nearcopy.png", dpi=130, facecolor=GROUND)
    print("wrote", RESULTS / "nearcopy.png")


if __name__ == "__main__":
    main()
