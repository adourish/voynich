"""Follow-up 8: the picture, results/recipes.png. Reads results/recipes_structure_*.json."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from loader import ROOT

CYAN, MAGENTA, YELLOW = "#00a5c8", "#c8009a", "#e6c200"
LOOK = {"book": (CYAN, "*", 260), "recipes": (MAGENTA, "s", 110), "list": (MAGENTA, "D", 90),
        "prose": (YELLOW, "o", 100), "verse": (YELLOW, "^", 110)}
NAMES = {"book, Currier A": "book, Currier A", "book, Currier B": "book, Currier B",
         "book, star section": "book, star section", "book, plant section": "book, plant section",
         "recipes": "recipes, about 1390", "latin_1753_catalogue": "plant list, 1753",
         "latin_1484_travel": "Latin travel book", "italian_1350s_chronicle": "Italian chronicle",
         "german_1464_building": "German building book", "hebrew_1204_philosophy": "Hebrew philosophy",
         "finnish_1849_verse": "Finnish verse"}
FLOOR = 0.0005


def rows(stage):
    path = ROOT / f"results/recipes_structure_{stage}.json"
    if not path.exists():
        return []
    return [r for r in json.loads(path.read_text(encoding="utf-8")) if r["treatment"] == "plain" and r["name"] in NAMES]


def main():
    halves = {"explore": rows("explore"), "check": rows("check")}
    fig, (left, right) = plt.subplots(1, 2, figsize=(13.5, 6.2))
    for stage, data in halves.items():
        big = stage == "check"
        for r in data:
            colour, shape, size = LOOK[r["kind"]]
            x = max(r["open 1: seen"][0], FLOOR)
            y = max(r["runs of 3 come back, seen"], FLOOR)
            left.scatter(x, y, s=size if big else size * 0.45, marker=shape, facecolors=colour if big else "none",
                         edgecolors="black" if big else colour, linewidths=0.8 if big else 1.6, zorder=3)
            if (big or not halves["check"]) and r["kind"] != "book":
                left.annotate(NAMES[r["name"]], (x, y), textcoords="offset points", xytext=(7, 5), fontsize=8)
    left.set_xscale("log")
    left.set_yscale("log")
    left.set_xlabel("Chance that two entries open with the same word")
    left.set_ylabel("Share of three-word runs seen again within 1,500 words")
    left.set_title("Set openings and set phrases")
    left.grid(True, which="major", alpha=0.3)
    left.set_xticks([0.001, 0.01, 0.1, 1])
    left.set_xticklabels(["1 in 1,000", "1 in 100", "1 in 10", "always"])
    left.set_yticks([0.001, 0.01, 0.1])
    left.set_yticklabels(["0.1%", "1%", "10%"])
    left.set_xlim(0.0007, 1.5)
    left.set_ylim(0.0005, 0.4)
    note = ["the book: Currier A, Currier B,", "star section and plant section,", "both halves (eight stars)"]
    left.text(0.03, 0.30, chr(10).join(note), transform=left.transAxes, fontsize=8)
    left.text(0.03, 0.95, "low and to the left: no set openings, no set phrases", transform=left.transAxes, fontsize=8)

    order = list(NAMES)
    for stage, data in halves.items():
        big = stage == "check"
        for r in data:
            colour, shape, size = LOOK[r["kind"]]
            y = len(order) - order.index(r["name"]) + (0.16 if big else -0.16)
            v, se = r["order: word"]
            right.errorbar(v, y, xerr=1.96 * se, fmt="none", ecolor="black", elinewidth=1, capsize=3, zorder=2)
            right.scatter(v, y, s=(size if big else size * 0.45) * 0.7, marker=shape, facecolors=colour if big else "none",
                          edgecolors="black" if big else colour, linewidths=0.8 if big else 1.6, zorder=3)
    right.axvline(0, color="black", linewidth=0.8)
    right.set_yticks([len(order) - i for i in range(len(order))])
    right.set_yticklabels([NAMES[n] for n in order])
    right.set_xlabel("How much the place in the entry tells about the word there (bits; 0 = nothing)")
    right.set_title("A fixed order inside entries")
    right.grid(True, axis="x", alpha=0.3)

    key = [plt.scatter([], [], s=140, marker="*", facecolors=CYAN, edgecolors="black", label="the book"),
           plt.scatter([], [], s=70, marker="s", facecolors=MAGENTA, edgecolors="black", label="recipes"),
           plt.scatter([], [], s=60, marker="D", facecolors=MAGENTA, edgecolors="black", label="plant list"),
           plt.scatter([], [], s=70, marker="o", facecolors=YELLOW, edgecolors="black", label="prose books"),
           plt.scatter([], [], s=70, marker="^", facecolors=YELLOW, edgecolors="black", label="verse"),
           plt.scatter([], [], s=70, marker="o", facecolors="grey", edgecolors="black", label="filled: second half"),
           plt.scatter([], [], s=35, marker="o", facecolors="none", edgecolors="grey", linewidths=1.6,
                       label="small and hollow: first half")]
    fig.legend(handles=key, loc="lower center", ncol=7, frameon=False, fontsize=9)
    fig.suptitle("Does the book behave like recipes? Entries of the book beside recipes, a list, prose and verse", fontsize=12)
    fig.tight_layout(rect=(0, 0.06, 1, 0.95))
    fig.savefig(ROOT / "results/recipes.png", dpi=130)


if __name__ == "__main__":
    main()
