"""Half 1: (a) which sign pairs carry the tie; (b) how much context helps, by
cross-validated prediction (folds = leaves) so no small-table bias."""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines


def pairs_with_meta(lines):
    """(leaf, w1, w2) for adjacent words within a line (sure '.' and unsure ',' gaps)."""
    out = []
    for p, ln in lines:
        for k in range(len(ln.words) - 1):
            if ln.gaps[k] in ".,":
                out.append((p.leaf, ln.words[k], ln.words[k + 1], ln.gaps[k]))
    return out


def cell_table(pairs):
    """Top PMI cells and cumulative share of total MI (G-statistic decomposition)."""
    n = len(pairs)
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    cells = []
    total = 0.0
    for (x, y), c in cxy.items():
        contrib = c / n * math.log2(c * n / (cx[x] * cy[y]))
        total += contrib
        cells.append((abs(contrib), contrib, x, y, c, c * n / (cx[x] * cy[y])))
    cells.sort(reverse=True)
    print(f"total MI={total:.4f} over {len(cells)} non-empty cells; top cells:")
    cum = 0.0
    for i, (a, contrib, x, y, c, ratio) in enumerate(cells[:15]):
        cum += contrib
        print(f"  {x!r:8}->{y!r:8} n={c:5d} obs/exp={ratio:5.2f} contrib={contrib:+.4f} cum={cum/total:5.1%}")
    k = 0
    cum = 0.0
    for a, contrib, *_ in cells:
        cum += contrib
        k += 1
        if cum >= 0.8 * total:
            break
    print(f"  cells to reach 80% of MI: {k}")


class Backoff:
    """P(y | ctx) = (c(ctx,y) + a*P(y)) / (c(ctx) + a); a fixed."""
    def __init__(self, a=1.5):
        self.a = a

    def fit(self, data):
        self.joint = Counter(data)
        self.ctx = Counter(x for x, _ in data)
        self.marg = Counter(y for _, y in data)
        self.n = len(data)
        self.v = len(self.marg) + 1

    def logloss(self, data):
        ll = 0.0
        for x, y in data:
            py = (self.marg[y] + 1) / (self.n + self.v)
            p = (self.joint[(x, y)] + self.a * py * 10) / (self.ctx[x] + self.a * 10)
            ll += -math.log2(p)
        return ll / len(data)


def cv_logloss(examples, ctx_fn, tgt_fn, folds=5, seed=3):
    """examples: (leaf, w1, w2, gap). Returns mean held-out bits for predicting tgt from ctx."""
    leaves = sorted({e[0] for e in examples})
    rng = random.Random(seed)
    rng.shuffle(leaves)
    fold_of = {lf: i % folds for i, lf in enumerate(leaves)}
    tot, cnt = 0.0, 0
    for f in range(folds):
        train = [(ctx_fn(w1, w2), tgt_fn(w1, w2)) for lf, w1, w2, g in examples if fold_of[lf] != f]
        test = [(ctx_fn(w1, w2), tgt_fn(w1, w2)) for lf, w1, w2, g in examples if fold_of[lf] == f]
        if not test:
            continue
        m = Backoff()
        m.fit(train)
        tot += m.logloss(test) * len(test)
        cnt += len(test)
    return tot / cnt


def main():
    pages = load_half(1)
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        ex = pairs_with_meta(lines)
        print(f"=== Currier {lang}: {len(ex)} adjacent pairs ===")
        g = loader.glyphs
        last1 = lambda w1, w2: g(w1)[-1]
        last2 = lambda w1, w2: "".join(g(w1)[-2:])
        first1_prev = lambda w1, w2: g(w1)[0]
        whole_prev = lambda w1, w2: w1
        nothing = lambda w1, w2: ""
        y_first = lambda w1, w2: g(w2)[0]
        y_first2 = lambda w1, w2: "".join(g(w2)[:2])
        y_second = lambda w1, w2: g(w2)[1] if len(g(w2)) > 1 else "$"
        y_last = lambda w1, w2: g(w2)[-1]

        cell_table([(g(w1)[-1], g(w2)[0]) for _, w1, w2, _ in ex])

        base = cv_logloss(ex, nothing, y_first)
        print(f"predict FIRST sign of next word (held-out bits/sign):")
        print(f"  no context        {base:.4f}")
        for name, fn in (("last sign", last1), ("last 2 signs", last2),
                         ("first sign of prev", first1_prev), ("whole prev word", whole_prev)):
            v = cv_logloss(ex, fn, y_first)
            print(f"  {name:18} {v:.4f}  gain {base - v:+.4f}")
        print("predict SECOND sign of next word:")
        b2 = cv_logloss(ex, nothing, y_second)
        v2 = cv_logloss(ex, last1, y_second)
        v2b = cv_logloss(ex, lambda w1, w2: (g(w1)[-1], g(w2)[0]), y_second)
        print(f"  none {b2:.4f}; last sign gain {b2 - v2:+.4f}; (last sign) beyond first-of-next "
              f"{cv_logloss(ex, lambda w1,w2: g(w2)[0], y_second) - v2b:+.4f}")
        print("predict LAST sign of next word:")
        bl = cv_logloss(ex, nothing, y_last)
        vl = cv_logloss(ex, last1, y_last)
        print(f"  none {bl:.4f}; last sign of prev gain {bl - vl:+.4f}")
        print("reverse direction: predict LAST sign of PREVIOUS word:")
        rb = cv_logloss(ex, nothing, lambda w1, w2: g(w1)[-1])
        rv = cv_logloss(ex, lambda w1, w2: g(w2)[0], lambda w1, w2: g(w1)[-1])
        rv2 = cv_logloss(ex, lambda w1, w2: w2, lambda w1, w2: g(w1)[-1])
        print(f"  none {rb:.4f}; first sign of next gain {rb - rv:+.4f}; whole next word gain {rb - rv2:+.4f}")


if __name__ == "__main__":
    main()
