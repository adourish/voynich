"""Follow-up 6: one simple picture, results/ideas.png. Five small panels, one for each idea.

Colours are cyan, yellow and magenta only, and every series has its own shape as well, so the picture can be
read without telling colours apart. Circles are the first half of the open leaves, squares the second half.

    python src/ideas_plot.py
"""
import csv
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ideas_common import RESULTS

CYAN, YELLOW, MAGENTA, DARK = "#00a6c8", "#e0b000", "#c8008c", "#222222"
STAGES = [("explore", "o", "first half"), ("check", "s", "second half")]


def rows(name):
    path = RESULTS / name
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load(name):
    path = RESULTS / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def mid(values):
    return float(np.median([float(v) for v in values]))


def panel_latin(ax):
    """Letters (left to right) against the tie (bottom to top), Currier B layout."""
    for stage, shape, label in STAGES:
        yard = [r for r in rows(f"ideas_yardstick_{stage}.csv") if r["pages"] == "B"]
        if not yard:
            continue
        book = next(r for r in yard if r["group"] == "book")
        ax.scatter(float(book["M1"]), float(book["M3"]), marker="*", s=260, color=DARK, zorder=5,
                   label="the book" if stage == "explore" else None)
        data = [r for r in rows(f"ideas_latin_{stage}.csv") if r["pages"] == "B" and r["book"].startswith("latin_1484")]
        for cipher, colour, mark in (("none", CYAN, "o"), ("many signs, 1 group", MAGENTA, "^"),
                                     ("many signs, 2 groups", YELLOW, "D")):
            xs, ys = [], []
            for strength in ("plain", "light", "medium", "heavy"):
                got = [r for r in data if r["cipher"] == cipher and r["strength"] == strength]
                xs.append(mid(r["M1"] for r in got))
                ys.append(mid(r["M3"] for r in got))
            ax.plot(xs, ys, "-", color=colour, lw=1, alpha=0.7)
            ax.scatter(xs, ys, marker=mark, s=[30, 60, 90, 120], color=colour, edgecolor=DARK, linewidth=0.6,
                       alpha=1.0 if stage == "explore" else 0.45,
                       label={"none": "shortened Latin, no cipher", "many signs, 1 group": "under a many-signs cipher",
                              "many signs, 2 groups": "the same, 2 groups a letter"}[cipher]
                       if stage == "explore" else None)
    ax.set_xlabel("how hard the next letter is to guess (bits)")
    ax.set_ylabel("tie between neighbouring words (bits)")
    ax.set_title("1. Shortened Latin (bigger mark = shortened more)\nCurrier B layout; pale marks = second half", fontsize=9)
    ax.legend(fontsize=7, loc="center right")


def panel_words(ax):
    """Look-alike quotient by distance on the page."""
    names = ["same line", "1 or 2 lines apart", "3 to 5 lines apart", "6 or more lines apart", "other side of the leaf"]
    short = ["same\nline", "1-2 lines\napart", "3-5 lines\napart", "6+ lines\napart", "other side\nof the leaf"]
    x = np.arange(len(names))
    for stage, shape, label in STAGES:
        pages = load(f"ideas_pages_{stage}.json")
        if not pages:
            continue
        for k, (lang, colour) in enumerate((("A", CYAN), ("B", MAGENTA))):
            b = pages[lang]["bins"]
            y = [b[n]["quotient"] for n in names]
            lo = [b[n]["quotient"] - b[n]["low"] for n in names]
            hi = [b[n]["high"] - b[n]["quotient"] for n in names]
            shift = (-0.24 + 0.16 * k) + (0.0 if stage == "explore" else 0.08)
            ax.errorbar(x + shift, y, yerr=[lo, hi], fmt=shape, color=colour, markeredgecolor=DARK, capsize=2,
                        markersize=6, label=f"the book, Currier {lang}, {label}")
        look = load(f"ideas_words_lookalike_{stage}.json") or []
        for text, colour, mark, name in (("published copy-and-change sample", YELLOW, "v", "copy-and-change sample"),
                                         ("parts b1, latin_1484_travel", DARK, "x", "made-up text with class signs")):
            got = next((r for r in look if r["text"] == text), None)
            if got and stage == "explore":
                ax.plot(x + 0.2, [got["result"]["bins"][n]["quotient"] for n in names], mark + "--", color=colour,
                        markeredgecolor=DARK, markersize=6, lw=1, label=name + " (first half)")
    ax.axhline(1, color=DARK, lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(short, fontsize=7)
    ax.set_ylabel("look-alike words together,\ntimes as often as partner words")
    ax.set_title("2. Do look-alike words keep to the same pages?\n(1 = no more than equally common words)", fontsize=9)
    ax.set_ylim(0.9, 2.15)
    ax.legend(fontsize=6, loc="upper right")


def panel_fillers(ax):
    """Filler score of the five named cuts."""
    named = [("any", "q", "q"), ("first", "o", "first o"), ("last", "y", "last y"), ("run", "e", "repeated e"),
             ("run", "i", "repeated i")]
    x = np.arange(len(named))
    for stage, shape, label in STAGES:
        got = load(f"ideas_fillers_{stage}.json")
        if not got:
            continue
        for k, (lang, colour) in enumerate((("A", CYAN), ("B", MAGENTA))):
            ys = []
            for kind, sign, _ in named:
                hit = [r["score"] for r in got[lang]["scores"] if r["kind"] == kind and r["sign"] == sign]
                ys.append(hit[0] if hit else np.nan)
            shift = (-0.2 + 0.14 * k) + (0.0 if stage == "explore" else 0.07)
            ax.plot(x + shift, ys, shape, color=colour, markeredgecolor=DARK, markersize=7,
                    label=f"the book, Currier {lang}, {label}")
        if stage == "explore":
            sample = {(r["kind"], r["sign"]): r["score"] for r in got["B"]["other texts"]["published copy-and-change sample"]}
            ax.plot(x + 0.22, [sample.get((k, s), np.nan) for k, s, _ in named], "v", color=YELLOW,
                    markeredgecolor=DARK, markersize=7, label="copy-and-change sample (no message)")
    ax.axhline(0.317, color=DARK, lw=1, ls="--")
    ax.text(-0.4, 0.33, "under this line: filler-like", fontsize=7)
    ax.axhspan(0.57, 1.0, color=YELLOW, alpha=0.15)
    ax.text(-0.4, 0.93, "real signs in ciphers of real text score up here", fontsize=7)
    ax.set_xticks(x)
    ax.set_xticklabels([n for _, _, n in named], fontsize=8)
    ax.set_ylim(0, 1)
    ax.set_ylabel("how much the rest of the word tells\nwhether the sign is there (0 = nothing)")
    ax.set_title("3. Fillers: is the sign told by the rest of the word?", fontsize=9)
    ax.legend(fontsize=6, loc="lower left")


def panel_strokes(ax):
    """Share of the tie kept by stroke groups against chance groups."""
    maps = ["shape parts", "stroke families", "curve or line"]
    x = np.arange(len(maps))
    for stage, shape, label in STAGES:
        got = load(f"ideas_strokes_{stage}.json")
        if not got:
            continue
        for k, (lang, colour) in enumerate((("A", CYAN), ("B", MAGENTA))):
            if lang not in got:
                continue
            g = [got[lang]["maps"][n]["grouping"] for n in maps]
            shift = (-0.2 + 0.14 * k) + (0.0 if stage == "explore" else 0.07)
            ax.vlines(x + shift, [v["chance middle"] for v in g], [v["chance 99th"] for v in g], color=DARK, lw=3,
                      alpha=0.35, label="chance groupings: middle to top 1 in 100" if (k == 0 and stage == "explore") else None)
            ax.plot(x + shift, [v["share kept"] for v in g], shape, color=colour, markeredgecolor=DARK, markersize=7,
                    label=f"stroke groups, Currier {lang}, {label}")
    ax.set_xticks(x)
    ax.set_xlim(-0.5, 2.5)
    ax.set_xticklabels(["map 1\nshape parts", "map 2\nstroke families", "map 3\ncurve or line"], fontsize=8)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("share of the tie between words kept")
    ax.set_title("4. Pen strokes: is the tie kept when edge signs\nbecome edge strokes? (above the bar = better than chance)", fontsize=9)
    ax.legend(fontsize=6, loc="lower left")


def panel_order(ax):
    """How far each reading stands above its layout-keeping deals."""
    readings = [("along the line", "normal:\nalong the line"), ("words right to left", "words right\nto left"),
                ("down a column, from left: words", "down a column\n(words)"),
                ("down a column, from left: signs", "down a column\n(signs)"),
                ("first signs read down", "first signs\nof lines"), ("last signs read down", "last signs\nof lines")]
    x = np.arange(len(readings))
    for stage, shape, label in STAGES:
        got = load(f"ideas_order_{stage}.json")
        if not got:
            continue
        for k, (lang, colour) in enumerate((("A", CYAN), ("B", MAGENTA))):
            if lang not in got:
                continue
            ys = [got[lang].get(r, {}).get("in spreads", np.nan) for r, _ in readings]
            shift = (-0.2 + 0.14 * k) + (0.0 if stage == "explore" else 0.07)
            ax.plot(x + shift, np.clip(ys, -6, 40), shape, color=colour, markeredgecolor=DARK, markersize=7,
                    label=f"Currier {lang}, {label}")
            for xi, y in zip(x + shift, ys):
                if y > 40:
                    ax.annotate(f"{y:.0f}", (xi, 40), textcoords="offset points",
                                xytext=(14, 6 if stage == "explore" else -8), ha="left", fontsize=7)
    ax.axhline(0, color=DARK, lw=0.8)
    ax.axhline(3.5, color=DARK, lw=1, ls="--")
    ax.text(1.3, 9.5, "dashed line: about where an order\nwould have to reach to count", fontsize=7)
    ax.set_xticks(x)
    ax.set_xticklabels([n for _, n in readings], fontsize=7)
    ax.set_ylim(-6, 44)
    ax.set_ylabel("order found, in spreads of\nthe layout-keeping deals")
    ax.set_title("5. Reading order: the normal reading stands far out;\nthe first signs of lines, read down, stand out a little", fontsize=9)
    ax.legend(fontsize=6, loc="upper right")


if __name__ == "__main__":
    fig, axes = plt.subplots(2, 3, figsize=(17, 10))
    panel_latin(axes[0, 0])
    panel_words(axes[0, 1])
    panel_fillers(axes[0, 2])
    panel_strokes(axes[1, 0])
    panel_order(axes[1, 1])
    axes[1, 2].axis("off")
    axes[1, 2].text(0.0, 0.95,
                    "How to read this\n\n"
                    "Circles: first half of the open leaves.\n"
                    "Squares: second half, run once after the\nclaims were written down.\n\n"
                    "Cyan: Currier A.  Magenta: Currier B.\n"
                    "Yellow: a made-up text for comparison.\n"
                    "Every series also has its own shape.\n\n"
                    "Held-back leaves were never loaded.\nNo decoding was tried.",
                    va="top", fontsize=10)
    fig.tight_layout()
    fig.savefig(RESULTS / "ideas.png", dpi=110)
    print("saved", RESULTS / "ideas.png")
