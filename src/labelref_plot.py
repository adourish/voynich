"""Picture for the label-reference test. Left: at the picture-section level a label word lands
in its own topic's text no more than in a random topic's (flat -> labels are not topic names).
Right: at the page level there is a small lift over chance (same-page word reuse, local copying).
Near-match hit rate (within one sign). Reads results/labelref.json, writes results/labelref.png."""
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


def panel(ax, groups, level, title):
    names = [g["group"] for g in groups]
    x = list(range(len(groups)))
    w = 0.38
    obs = [g[level]["near"]["observed"] for g in groups]
    null = [g[level]["near"]["null_mean"] for g in groups]
    ax.bar([i - w / 2 for i in x], obs, w, color=[COLOR[n] for n in names], label="its own picture")
    ax.bar([i + w / 2 for i in x], null, w, color=GROUND, edgecolor=GREY, hatch="///",
           label="a random other one (chance)")
    for i in x:
        ax.text(i - w / 2, obs[i] + 0.012, f"{obs[i]:.2f}", color=INK, ha="center", fontsize=8)
        ax.text(i + w / 2, null[i] + 0.012, f"{null[i]:.2f}", color=GREY, ha="center", fontsize=8)
        if groups[i][level]["near"]["p"] < 0.01:
            ax.text(i - w / 2, obs[i] + 0.045, "*", color=YELLOW, ha="center", fontsize=13, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(names, color=INK, fontsize=9)
    ax.set_ylim(0, max(obs + null) + 0.12)
    ax.set_ylabel("label words found in that text (near match)", color=INK, fontsize=8.5)
    ax.set_title(title, color=INK, fontsize=9.5)
    ax.legend(facecolor=GROUND, edgecolor=GREY, labelcolor=INK, fontsize=8, loc="upper right")


def main():
    data = json.loads((RESULTS / "labelref.json").read_text(encoding="utf-8"))
    groups = data["groups"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6), facecolor=GROUND)
    for ax in (ax1, ax2):
        ax.set_facecolor(GROUND)
        for s in ax.spines.values():
            s.set_color(GREY)
        ax.tick_params(colors=INK)
    panel(ax1, groups, "section", "By picture-section: labels do not name their topic")
    panel(ax2, groups, "page", "By page: a small same-page lift (* p<0.01)")
    fig.tight_layout()
    fig.savefig(RESULTS / "labelref.png", dpi=130, facecolor=GROUND)
    print("wrote", RESULTS / "labelref.png")


if __name__ == "__main__":
    main()
