"""Follow-up 5: the picture, results/numbers.png. Reads results/numbers_direct_*.json only.

    python src/numbers_plot.py

Colours are cyan, yellow and magenta, and every group has its own shape as well, so colour is never the only signal.
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from loader import ROOT

RESULTS = ROOT / "results"
CYAN, YELLOW, MAGENTA, INK = "#00b7d4", "#ffd400", "#d4007f", "#222222"
ROWS = ["The book, Currier A", "The book, Currier B", "The book, signs scrambled\ninside each word",
        "Language texts", "Ciphers of them\n(several signs a letter)", "Rule-made nonsense",
        "Roman numeral amounts", "Counts and sorted lists", "Tables and accounts",
        "Code book in Roman numerals", "Base 20, one sign a digit", "Base 20, several signs a digit"]
STYLE = {"book": ("*", MAGENTA, 330), "scrambled": ("X", MAGENTA, 110), "language": ("o", YELLOW, 90),
         "cipher": ("^", YELLOW, 90), "nonsense": ("D", "white", 70), "numbers": ("s", CYAN, 80)}
KIND_ROW = {"roman": 6, "count": 7, "sorted": 7, "table": 8, "accounts": 8, "code": 9, "base": 10, "multi": 11}


def row_of(r):
    if r["group"] == "book":
        return 0 if r["pages"] == "A" else 1
    if r["group"] == "numbers":
        return KIND_ROW[r["kind"].split()[0]]
    return {"scrambled": 2, "language": 3, "cipher": 4, "nonsense": 5}[r["group"]]


def main():
    halves = {name: json.loads((RESULTS / f"numbers_direct_{name}.json").read_text(encoding="utf-8"))
              for name in ("explore", "check")}
    fig, axes = plt.subplots(1, 2, figsize=(15, 8.2), sharey=True)
    panels = [(axes[0], lambda r: r.get("slots", {}).get("plain", {}).get("gain, same lengths"),
               "Do the signs keep one fixed order inside words?",
               "Unseen words that fit one fixed order of signs,\nless scrambled words that fit   (0 = no order, 1 = always)"),
              (axes[1], lambda r: r["order"]["trend"] if r.get("variant", "plain") in ("plain", "line") else None,
               "Do words rise steadily along a line, as in a count or a list?",
               "How well a word's place in its line follows its fitted value\n(0 = not at all, 1 = perfectly; first and last word of a line left out)")]
    for ax, value, title, label in panels:
        for name, data in halves.items():
            big = name == "check"
            for i, r in enumerate(data):
                x = value(r)
                if x is None or x != x:
                    continue
                marker, colour, size = STYLE[r["group"]]
                jitter = ((i * 7) % 11 - 5) * 0.035 if r["group"] not in ("book", "scrambled") else 0.0
                ax.scatter(x, row_of(r) + jitter, marker=marker,
                           s=size if big else size * 0.35, facecolor=colour if big else "none",
                           edgecolor=INK if big else colour if colour != "white" else INK,
                           linewidth=1.0 if big else 1.3, zorder=3 if big else 2, alpha=1.0 if big else 0.9)
        for y in range(len(ROWS)):
            ax.axhline(y, color="#dddddd", linewidth=0.8, zorder=1)
        ax.axvline(0, color=INK, linewidth=0.8, zorder=1)
        ax.set_xlim(-0.12, 1.05)
        ax.set_title(title, fontsize=14, loc="left", pad=10)
        ax.set_xlabel(label, fontsize=11.5)
        ax.tick_params(labelsize=11)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes[0].set_yticks(range(len(ROWS)))
    axes[0].set_yticklabels(ROWS, fontsize=12)
    axes[0].set_ylim(len(ROWS) - 0.45, -0.6)
    handles = [plt.scatter([], [], marker=m, s=min(s, 150), facecolor=c, edgecolor=INK, label=lab)
               for lab, (m, c, s) in (("the book", STYLE["book"]), ("the book, scrambled", STYLE["scrambled"]),
                                      ("number text", STYLE["numbers"]), ("language text", STYLE["language"]),
                                      ("cipher", STYLE["cipher"]), ("nonsense", STYLE["nonsense"]))]
    handles.append(plt.scatter([], [], marker="s", s=30, facecolor="none", edgecolor=CYAN, linewidth=1.3,
                               label="small hollow marks: first half of the leaves"))
    handles.append(plt.scatter([], [], marker="s", s=80, facecolor=CYAN, edgecolor=INK,
                               label="large filled marks: second half (the check)"))
    fig.legend(handles=handles, loc="lower center", ncol=4, fontsize=11, frameon=False)
    fig.suptitle("Could the Voynich text be numbers?  The book beside number texts, languages, ciphers and nonsense",
                 fontsize=15, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.09, 1, 0.95))
    fig.savefig(RESULTS / "numbers.png", dpi=130)
    print("saved", RESULTS / "numbers.png")


if __name__ == "__main__":
    main()
