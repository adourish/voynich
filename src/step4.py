"""Step 4: how much hidden cipher text could sit in self-copied nonsense without us noticing?

    python src/step4.py
"""
import random

import controls as c
import label as lb
import measures as m
from make_compare_texts import read
from make_controls import read_control
from step2 import RESULTS

SHARES = (0, 5, 10, 25, 50, 100)
SEEDS = range(101, 121)


def mixed(shape, latin, share, seed):
    """Self-copied nonsense with `share` percent of its lines replaced by a cipher of Latin."""
    pages = c.self_copy(shape, seed)
    cipher = iter(c.verbose(latin, seed)[0])
    places = [(p, i) for p, page in enumerate(pages) for i in range(len(page))]
    for p, i in random.Random(seed).sample(places, round(len(places) * share / 100)):
        pages[p][i] = [next(cipher) for _ in pages[p][i]]
    return pages


def run():
    pool = [r for r in lb.load_table(RESULTS / "step2_measures.csv") if r["shape"] == "full"]
    x = lb.matrix(pool)
    spread, kinds = lb.spread_of(x), [r["class"] for r in pool]
    shape = c.shape_of(read_control("latin_1484_travel.plain"))
    latin = read("latin_1484_travel")
    rows = []
    for share in SHARES:
        found = 0
        for seed in SEEDS:
            numbers = m.measure_all(m.from_words(mixed(shape, latin, share, seed)), seed=seed)
            got, order, dist = lb.label(lb.matrix([numbers])[0], x, kinds, spread)
            found += got != "nonsense"
            row = {"cipher lines %": share, "seed": seed, "label": got,
                   "nearest": " | ".join(pool[i]["name"] for i in order)}
            row.update(numbers)
            rows.append(row)
        print(f"{share:3}% cipher lines: found {found} of {len(SEEDS)}", flush=True)
    lb.save_table(RESULTS / "step4_hidden.csv", rows)


if __name__ == "__main__":
    run()
