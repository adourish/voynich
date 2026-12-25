"""Half 1:
A) Distance falloff: edge tie and whole-word predictability at distance 1,2,3 in the line.
B) Spelling-flex: does prev ending predict w2's FIRST sign even given the REST of w2?
   And does it predict the REST given the first sign? (conditional, CV logloss)
C) One-parameter model: boundary P(b|a) ~ P(b) * (within-word obs/exp ratio)^lam.
   How much of the boundary tie does the within-word grammar explain?
"""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines
from mi import mi_bits, perm_null
from explore2 import pairs_with_meta, cv_logloss


def dist_falloff(lines, tag):
    g = loader.glyphs
    for d in (1, 2, 3):
        pairs, ex = [], []
        for p, ln in lines:
            for k in range(len(ln.words) - d):
                if all(gp in ".," for gp in ln.gaps[k:k + d]):
                    pairs.append((g(ln.words[k])[-1], g(ln.words[k + d])[0]))
                    ex.append((p.leaf, ln.words[k], ln.words[k + d], "."))
        obs = mi_bits(pairs)
        nm, nsd = perm_null(pairs, reps=100)
        base = cv_logloss(ex, lambda w1, w2: "", lambda w1, w2: w2)
        whole = cv_logloss(ex, lambda w1, w2: w1, lambda w1, w2: w2)
        print(f"  {tag} d={d}: n={len(pairs):5d} edge excess={obs-nm:.4f} (+-{nsd:.4f})  wholeword->word gain {base-whole:+.3f}")


def flex_tests(ex, tag):
    g = loader.glyphs
    first2 = lambda w1, w2: g(w2)[0]
    rest2 = lambda w1, w2: "".join(g(w2)[1:])
    last1 = lambda w1, w2: g(w1)[-1]
    rest1 = lambda w1, w2: "".join(g(w1)[:-1])
    # predict first sign of w2: from rest of w2 alone vs rest + prev last
    a = cv_logloss(ex, rest2, first2)
    b = cv_logloss(ex, lambda w1, w2: (rest2(w1, w2), last1(w1, w2)), first2)
    # predict rest of w2: from first sign vs first sign + prev last
    c = cv_logloss(ex, first2, lambda w1, w2: rest2(w1, w2))
    d = cv_logloss(ex, lambda w1, w2: (first2(w1, w2), last1(w1, w2)), lambda w1, w2: rest2(w1, w2))
    print(f"  {tag} w2 side: CMI(prev-last ; FIRST | rest) ~ {a-b:+.4f} bits; CMI(prev-last ; REST | first) ~ {c-d:+.4f}")
    # mirror for w1: predict last sign of w1 from rest of w1 vs rest + next first
    e = cv_logloss(ex, rest1, last1)
    f = cv_logloss(ex, lambda w1, w2: (rest1(w1, w2), first2(w1, w2)), last1)
    gg = cv_logloss(ex, last1, lambda w1, w2: rest1(w1, w2))
    h = cv_logloss(ex, lambda w1, w2: (last1(w1, w2), first2(w1, w2)), lambda w1, w2: rest1(w1, w2))
    print(f"  {tag} w1 side: CMI(next-first ; LAST | rest) ~ {e-f:+.4f} bits; CMI(next-first ; REST | last) ~ {gg-h:+.4f}")


def lam_model(lines, tag, seed=19):
    """Boundary pairs (dot only). Within-word ratio r(a,b)=obs/exp (smoothed).
    Model P(b|a) ~ Pm(b)*r(a,b)^lam, lam fit on train folds; CV logloss vs full table."""
    g = loader.glyphs
    ww, ex = [], []
    for p, ln in lines:
        for w in ln.words:
            gs = g(w)
            ww.extend(zip(gs, gs[1:]))
        for k in range(len(ln.words) - 1):
            if ln.gaps[k] == ".":
                ex.append((p.leaf, g(ln.words[k])[-1], g(ln.words[k + 1])[0]))
    cxy = Counter(ww)
    cx = Counter(a for a, _ in ww)
    cy = Counter(b for _, b in ww)
    n = len(ww)

    def ratio(a, b):
        exp = (cx[a] + 1) * (cy[b] + 1) / n
        return (cxy[(a, b)] + 0.5) / max(exp, 0.5)

    leaves = sorted({e[0] for e in ex})
    rng = random.Random(seed)
    rng.shuffle(leaves)
    folds = 5
    fold_of = {lf: i % folds for i, lf in enumerate(leaves)}
    tot = {"base": 0.0, "lam": 0.0, "full": 0.0}
    cnt = 0
    for f in range(folds):
        train = [(a, b) for lf, a, b in ex if fold_of[lf] != f]
        test = [(a, b) for lf, a, b in ex if fold_of[lf] == f]
        if not test:
            continue
        marg = Counter(b for _, b in train)
        nt = len(train)
        v = len(marg) + 1
        bs = sorted(marg)

        def p_lam(lam, a):
            ws = [(marg[b] + 1) / (nt + v) * ratio(a, b) ** lam for b in bs]
            z = sum(ws)
            return {b: w / z for b, w in zip(bs, ws)}

        def ll_lam(lam, data):
            cache = {}
            s = 0.0
            for a, b in data:
                if a not in cache:
                    cache[a] = p_lam(lam, a)
                s += -math.log2(cache[a].get(b, 1 / (nt + v)))
            return s / len(data)

        best = min((ll_lam(l / 10, train), l / 10) for l in range(0, 16))
        lamv = best[1]
        # full conditional table with backoff
        joint = Counter(train)
        ctx = Counter(a for a, _ in train)
        def ll_full(data):
            s = 0.0
            for a, b in data:
                pb = (marg[b] + 1) / (nt + v)
                s += -math.log2((joint[(a, b)] + 15 * pb) / (ctx[a] + 15))
            return s / len(data)
        base = -sum(math.log2((marg[b] + 1) / (nt + v)) for _, b in test) / len(test)
        tot["base"] += base * len(test)
        tot["lam"] += ll_lam(lamv, test) * len(test)
        tot["full"] += ll_full(test) * len(test)
        cnt += len(test)
    base, lam, full = tot["base"] / cnt, tot["lam"] / cnt, tot["full"] / cnt
    print(f"  {tag}: no-ctx {base:.4f}; bigram^lam {lam:.4f} (gain {base-lam:+.4f}); full table {full:.4f} (gain {base-full:+.4f}); share explained {100*(base-lam)/(base-full):.0f}% (last lam={lamv})")


def main():
    pages = load_half(1)
    print("=== A) distance falloff ===")
    for lang in ("A", "B"):
        dist_falloff(lang_lines(pages, lang), f"Currier {lang}")
    print("=== B) spelling-flex conditionals ===")
    for lang in ("A", "B"):
        ex = pairs_with_meta(lang_lines(pages, lang))
        flex_tests(ex, f"Currier {lang}")
    print("=== C) within-word bigram^lambda model of the boundary ===")
    for lang in ("A", "B"):
        lam_model(lang_lines(pages, lang), f"Currier {lang}")


if __name__ == "__main__":
    main()
