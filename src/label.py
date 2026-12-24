"""Label a text by its nearest neighbours among texts whose nature we know (PLAN.md step 2)."""
import csv

import numpy as np

from measures import NAMES


def save_table(path, rows):
    """rows: list of dicts with the same keys."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{v:.5f}" if isinstance(v, float) else v) for k, v in row.items()})


def load_table(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in NAMES:
            if key in row:
                row[key] = float(row[key]) if row[key] not in ("", "nan") else float("nan")
    return rows


def matrix(rows, names=NAMES):
    return np.array([[row[n] for n in names] for row in rows], dtype=float)


def distances(x, pool, spread):
    """Mean squared difference, each measure divided by its spread, over the measures both have."""
    d = ((pool - x) / spread) ** 2
    return np.nanmean(d, axis=1)


def label(x, pool, kinds, spread, k=5):
    """The most common kind among the k nearest; a draw goes to the nearer side. Also gives the neighbours."""
    d = distances(x, pool, spread)
    order = np.argsort(d, kind="stable")[:k]
    votes = {}
    for rank, i in enumerate(order):
        count, best = votes.get(kinds[i], (0, rank))
        votes[kinds[i]] = (count + 1, best)
    winner = min(votes, key=lambda kind: (-votes[kind][0], votes[kind][1]))
    return winner, order, d[order]


def spread_of(pool):
    s = np.nanstd(pool, axis=0)
    s[~(s > 0)] = 1.0
    return s
