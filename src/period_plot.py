"""Follow-up 10: the one picture, results/period.png.

    python src/period_plot.py

Top: a made-up Latin text with a planted key 7 signs long. Bottom: the book (Currier B), both halves.
Each dot is one offset: how far the match rate at that offset stands above the shuffles, in shuffle spreads.
Colours are cyan, yellow and magenta on a dark ground, and each line has its own marker shape.
"""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import controls as c  # noqa: E402
from loader import ROOT  # noqa: E402
from make_compare_texts import read  # noqa: E402
from period_common import RESULTS, Coded, book_text, load_half, made_text, scan, shape_of  # noqa: E402
from period_fakes import LATIN, encipher, tables  # noqa: E402
from period_report import offsets_z  # noqa: E402

CYAN, YELLOW, MAGENTA, GROUND, INK = "#00d0e0", "#ffd400", "#ff40c0", "#1c1c24", "#f0f0f0"
SHOW = 150


def planted():
    path = RESULTS / "period_plot_planted.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    like = book_text(load_half("explore"), "B")
    shape = shape_of(like)
    latin = read(LATIN)[:sum(map(sum, shape))]
    alphabet = sorted(set("".join(latin)))
    text = made_text(encipher(c.pour(latin, shape), lambda pi, li, nl, nw, nc, il: nc, tables(alphabet, 7, 7)), like)
    r = scan(Coded(text, list), shuffles=200, seed=2, null="line")
    z, first = offsets_z(r, "signs")
    out = {"z": z.tolist(), "first far offset": first, "mark": r["methods"]["far offsets"]["shuffle 95% mark"]}
    path.write_text(json.dumps(out) + "\n", encoding="utf-8", newline="\n")
    return out


def book(which):
    run = json.loads((ROOT / "work" / f"period_{which}.json").read_text(encoding="utf-8"))["runs"]["B | main"]
    z, first = offsets_z(run, "signs")
    return z, first, run["methods"]["far offsets"]["shuffle 95% mark"]


def main():
    fake = planted()
    z1, first, mark1 = book("explore")
    z2, _, mark2 = book("check")
    k = np.arange(1, SHOW + 1)
    fig, axes = plt.subplots(2, 1, figsize=(11, 7.5), facecolor=GROUND)
    for ax in axes:
        ax.set_facecolor(GROUND)
        ax.tick_params(colors=INK, labelsize=10)
        for side in ax.spines.values():
            side.set_color(INK)
        ax.axvspan(0.5, first - 0.5, color="#555566", alpha=0.6)
        ax.axhline(0, color=INK, lw=0.6)
        ax.set_xlim(0.5, SHOW + 0.5)
        ax.set_ylabel("Spreads above the shuffles", color=INK, fontsize=11)
    ax = axes[0]
    zf = np.array(fake["z"])[:SHOW]
    ax.plot(k, zf, color=YELLOW, lw=0.8, marker="s", ms=3.5, label="Made-up text: Latin under a key 7 signs long")
    for m in range(7, SHOW + 1, 7):
        ax.axvline(m, color=INK, lw=0.3, ls=":")
    ax.set_title("A planted key shows as a row of spikes, one every 7 signs", color=INK, fontsize=13, loc="left")
    ax.legend(loc="upper right", facecolor=GROUND, edgecolor=INK, labelcolor=INK, fontsize=10)
    ax = axes[1]
    ax.plot(k, z1[:SHOW], color=CYAN, lw=0.8, marker="o", ms=3.5, label="The book, Currier B, first half")
    ax.plot(k, z2[:SHOW], color=MAGENTA, lw=0.8, marker="^", ms=3.5, label="The book, Currier B, second half")
    level = max(mark1, mark2)
    ax.axhline(level, color=INK, lw=1, ls="--")
    ax.text(SHOW, level + 0.3, "95 of 100 shuffles never get above this line at any far offset", color=INK,
            fontsize=9, ha="right")
    ax.set_ylim(-13, 13)
    ax.text(first / 2, 9.2, "next-door\nwords:\nkept apart", color=INK, fontsize=8, ha="center")
    ax.set_title("The book shows no such row: past next-door words, nothing clears the line", color=INK, fontsize=13,
                 loc="left")
    ax.set_xlabel("Offset: how many signs the copy of the text is shifted", color=INK, fontsize=11)
    ax.legend(loc="lower right", facecolor=GROUND, edgecolor=INK, labelcolor=INK, fontsize=10)
    fig.tight_layout()
    fig.savefig(RESULTS / "period.png", dpi=130, facecolor=GROUND)


if __name__ == "__main__":
    main()
