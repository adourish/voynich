"""Build the ready-made control texts in data/controls/ (one manuscript line per text line,
blank line between pages) and list them in data/controls/index.json.

Shape: the OPEN pages' paragraph text, so controls can be compared with the open pages directly.
For the final test, call build() with the held-back pages' layout (see PLAN.md step 8).
"""
import json

import controls as c
from loader import ROOT, layout, load
from make_compare_texts import read

OUT = ROOT / "data/controls"
SEEDS = (1, 2, 3)
PLAIN = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building",
         "hebrew_1204_philosophy", "finnish_1849_verse"]


def build(shape, seeds=SEEDS):
    """Yield (name, kind, pages)."""
    size = sum(map(sum, shape))
    for book in PLAIN:
        words = read(book)[:size]
        plain = c.pour(words, shape)
        yield f"{book}.plain", "language", plain
        for s in seeds:
            yield f"{book}.substitution.{s}", "cipher", c.pour(c.substitution(words, s)[0], shape)
            yield f"{book}.homophonic.{s}", "cipher", c.pour(c.homophonic(words, s)[0], shape)
            yield f"{book}.verbose.{s}", "cipher", c.pour(c.verbose(words, s)[0], shape)
            yield f"{book}.shuffled.{s}", "shuffle", c.shuffle_all(plain, s)
    for s in seeds:
        yield f"self_copy.{s}", "nonsense", c.self_copy(shape, s)
        yield f"table_grille.{s}", "nonsense", c.table_grille(shape, s)


def save(path, pages):
    path.write_text("\n\n".join("\n".join(" ".join(l) for l in p) for p in pages) + "\n",
                    encoding="utf-8", newline="\n")


def read_control(name):
    text = (OUT / f"{name}.txt").read_text(encoding="utf-8").rstrip("\n")
    return [[line.split() for line in page.split("\n")] for page in text.split("\n\n")]


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    index = []
    for name, kind, pages in build(layout(load())):
        save(OUT / f"{name}.txt", pages)
        index.append({"name": name, "kind": kind, "words": len(c.flat(pages))})
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(len(index), "control texts of", {row["words"] for row in index}, "words")
