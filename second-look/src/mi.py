"""Mutual information helpers with permutation nulls and leaf bootstraps."""
import math
import random
from collections import Counter


def mi_bits(pairs):
    """Plug-in mutual information of a list of (x, y) pairs, in bits."""
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += c / n * math.log2(c * n / (cx[x] * cy[y]))
    return mi


def perm_null(pairs, reps=200, seed=0):
    """Shuffle y against x: chance MI (mean, sd) for a table this size/shape."""
    rng = random.Random(seed)
    xs = [x for x, _ in pairs]
    ys = [y for _, y in pairs]
    vals = []
    for _ in range(reps):
        rng.shuffle(ys)
        vals.append(mi_bits(list(zip(xs, ys))))
    m = sum(vals) / reps
    sd = (sum((v - m) ** 2 for v in vals) / (reps - 1)) ** 0.5
    return m, sd


def boot_leaf(items_by_leaf, stat, reps=200, seed=0):
    """Bootstrap over leaves: items_by_leaf is {leaf: [items]}, stat maps [items] -> float."""
    rng = random.Random(seed)
    leaves = sorted(items_by_leaf)
    vals = []
    for _ in range(reps):
        sample = [items_by_leaf[rng.choice(leaves)] for _ in leaves]
        vals.append(stat([it for chunk in sample for it in chunk]))
    vals.sort()
    lo = vals[int(0.025 * reps)]
    hi = vals[int(0.975 * reps) - 1]
    return lo, hi
