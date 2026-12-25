"""Follow-up 11: the picture. Reads results/verbose_hits_*.json and results/verbose_keys.json.

    python src/verbose_plot.py

Left: how many of the seven hard measures the best frozen setting of each maker reaches, for each Currier
language and each way of fitting. Right: which counter keys the period finder still flags when each letter
is written as a changing number of signs. Colours are cyan, yellow and magenta, and every series also has
its own shape, so nothing depends on telling red from green.
"""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from loader import ROOT  # noqa: E402

RESULTS = ROOT / "results"
CYAN, YELLOW, MAGENTA, DARK = "#00a6c8", "#e0b000", "#c8009a", "#222222"


def best(rows):
    """Most hard hits among the settings that had all seven measured; ties go to more never-fitted hits."""
    full = [r for r in rows if r["hard measured"] == 7]
    return max(full, key=lambda r: (r["hard hits"], r["other never-fitted hits"]))


def main():
    hits = {s: json.loads((RESULTS / f"verbose_hits_{s}.json").read_text(encoding="utf-8"))
            for s in ("explore", "check") if (RESULTS / f"verbose_hits_{s}.json").exists()}
    keys = json.loads((RESULTS / "verbose_keys.json").read_text(encoding="utf-8"))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.25, 1]})

    cells = [("A", "narrow"), ("A", "wide"), ("B", "narrow"), ("B", "wide")]
    for stage, filled, size, nudge in (("explore", False, 90, -0.09), ("check", True, 150, 0.09)):
        if stage not in hits:
            continue
        for maker, colour, mark, shift in (("cipher", CYAN, "o", -0.13), ("number", MAGENTA, "s", 0.13)):
            xs, ys = [], []
            for i, (language, fit) in enumerate(cells):
                rows = hits[stage].get(language, {}).get("cells", {}).get(f"{maker} | {fit}")
                if rows:
                    xs.append(i + shift + nudge)
                    ys.append(best(rows)["hard hits"])
            ax.scatter(xs, ys, s=size, marker=mark, facecolors=colour if filled else "none", edgecolors=colour,
                       linewidths=2, zorder=3,
                       label=f"{'many-spellings cipher' if maker == 'cipher' else 'number code'}, "
                             f"{'second half' if filled else 'first half'}")
    ax.axhline(7, color=YELLOW, linewidth=3, linestyle="--", zorder=1)
    ax.text(3.45, 7.08, "the book: all 7", color=DARK, ha="right", va="bottom", fontsize=10)
    ax.set_xticks(range(4))
    ax.set_xticklabels([f"Currier {l}\n{f} fit" for l, f in cells])
    ax.set_ylim(-0.3, 7.8)
    ax.set_xlim(-0.5, 3.5)
    ax.set_yticks(range(8))
    ax.set_ylabel("hard measures reached, of 7 (best frozen setting)")
    ax.set_title("Neither maker reaches the book on the hard measures together")
    ax.grid(axis="y", color="#dddddd", zorder=0)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=9, frameon=False)

    lengths = ["1 sign", "1 to 2 signs", "1 to 4 signs"]
    rules = [("count letter", "o", CYAN), ("count word", "s", MAGENTA), ("count line", "^", YELLOW)]
    for r_i, (rule, mark, colour) in enumerate(rules):
        for k_i, k in enumerate((2, 4, 8)):
            for l_i, name in enumerate(lengths):
                got = keys.get(f"{rule} | K {k} | {name}")
                if not got or not got.get("made"):
                    continue
                x, y = l_i + (k_i - 1) * 0.22, r_i
                bx.scatter([x], [y], s=190, marker=mark, facecolors=colour if got["flagged"] else "none",
                           edgecolors=colour if got["flagged"] else DARK, linewidths=2, zorder=3)
                bx.text(x, y - 0.33, f"K {k}", ha="center", va="top", fontsize=8, color=DARK)
    bx.set_xticks(range(3))
    bx.set_xticklabels(lengths)
    bx.set_xlabel("each letter written as (K = spellings a letter has)")
    bx.set_yticks(range(3))
    bx.set_yticklabels(["counter\nby letter", "counter\nby word", "counter by letter,\nfresh each line"])
    bx.set_ylim(-0.8, 2.6)
    bx.set_xlim(-0.6, 2.6)
    bx.set_title("Is a counter key still found by the period finder?\nfilled = found, hollow = slipped past")
    bx.grid(color="#eeeeee", zorder=0)
    fig.tight_layout()
    fig.savefig(RESULTS / "verbose.png", dpi=130)


if __name__ == "__main__":
    main()
