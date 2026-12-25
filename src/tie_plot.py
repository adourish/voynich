"""Follow-up 4: the picture results/tie.png. Cyan, yellow and magenta; every series has its own shape too."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from loader import ROOT

RESULTS = ROOT / "results"
CYAN, MAGENTA, YELLOW, INK = "#00a6c8", "#c2187a", "#f2c200", "#222222"


def main():
    halves = {h: json.loads((RESULTS / f"tie_anatomy_{h}.json").read_text(encoding="utf-8")) for h in ("explore", "check")}
    fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5.6), gridspec_kw={"width_ratios": [1, 1.25]})

    # left: which pairs of signs carry the tie, Currier B
    pairs = [("y", "q"), ("r", "a"), ("n", "ch"), ("n", "o"), ("l", "k"), ("s", "a"), ("o", "l")]
    for h, colour, marker, label, shift in (("explore", CYAN, "o", "first half of the open leaves", 0.12),
                                            ("check", MAGENTA, "s", "second half", -0.12)):
        cells = {(c["last"], c["first"]): c["share"] for c in halves[h]["B"]["1 which pairs"]["top cells"]}
        ys = [len(pairs) - i + shift for i in range(len(pairs))]
        xs = [100 * cells.get(p, float("nan")) for p in pairs]
        left.hlines(ys, 0, xs, color=colour, linewidth=2)
        left.plot(xs, ys, marker, color=colour, markeredgecolor=INK, markersize=9, linestyle="none", label=label)
    left.set_yticks([len(pairs) - i for i in range(len(pairs))])
    left.set_yticklabels([f"word ends in {a}, next starts with {b}" for a, b in pairs])
    left.set_xlabel("share of the whole tie, in percent\n(the shares of all pairs add to 100; some pairs count against)")
    left.set_title("Which sign pairs carry the tie (Currier B)")
    left.set_xlim(0, 55)
    left.legend(loc="lower right", frameon=False)

    # right: does the habit cross each kind of gap
    kinds = [("sure space", "habit score across: sure space (other pages' table)"),
             ("unsure space", "habit score across: unsure space"),
             ("drawing in the line", "habit score across: drawing"),
             ("line end", "habit score across: line end")]
    series = [("B", "explore", CYAN, "o", "Currier B, first half"), ("B", "check", MAGENTA, "s", "Currier B, second half"),
              ("A", "explore", YELLOW, "^", "Currier A, first half"), ("A", "check", YELLOW, "v", "Currier A, second half")]
    for k, (language, h, colour, marker, label) in enumerate(series):
        gaps = halves[h][language]["3 which gaps"]
        xs = [i + (k - 1.5) * 0.17 for i in range(len(kinds))]
        ys = [gaps[key]["value"] for _, key in kinds]
        low = [gaps[key]["value"] - gaps[key]["low"] for _, key in kinds]
        high = [gaps[key]["high"] - gaps[key]["value"] for _, key in kinds]
        right.errorbar(xs, ys, yerr=[low, high], fmt=marker, color=colour, ecolor=INK, elinewidth=1.2, capsize=3,
                       markeredgecolor=INK, markersize=9, linestyle="none", label=label)
    right.axhline(0, color=INK, linewidth=1)
    right.set_xticks(range(len(kinds)))
    right.set_xticklabels([name for name, _ in kinds])
    right.set_ylabel("how much of the usual habit shows, in bits\n(0 = none; the bars are the likely range)")
    right.set_xlabel("what lies between the two words")
    right.set_title("Where the tie holds, and where it mostly stops")
    right.legend(loc="upper right", frameon=False)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(RESULTS / "tie.png", dpi=130)


if __name__ == "__main__":
    main()
