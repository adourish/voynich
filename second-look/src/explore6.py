"""Half 1: spelling-flex vs word-choice, done properly.
A) Hierarchical backoff CMI: does prev-last add to predicting w2's first sign GIVEN w2's rest?
B) Within-family tests: for words attested both as X and PX (P one sign, e.g. q), does the
   previous word's ending predict which form is written? Same for w1's final sign families.
C) Mediation of y->q: compare prev-ending profiles of o-initial vs qo-initial words.
"""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines
from explore2 import pairs_with_meta


def hb_gain(examples, ctx1_fn, ctx2_fn, tgt_fn, folds=5, seed=3, k=8.0):
    """Gain in held-out bits from adding ctx2 on top of ctx1, with 3-level interpolation:
    P(y|c1,c2) -> P(y|c1) -> P(y). Returns (loss_with_c1_only, loss_with_both)."""
    leaves = sorted({e[0] for e in examples})
    rng = random.Random(seed)
    rng.shuffle(leaves)
    fold_of = {lf: i % folds for i, lf in enumerate(leaves)}
    tot1 = tot2 = 0.0
    cnt = 0
    for f in range(folds):
        tr = [e for e in examples if fold_of[e[0]] != f]
        te = [e for e in examples if fold_of[e[0]] == f]
        if not te:
            continue
        j2 = Counter(); c2 = Counter(); j1 = Counter(); c1 = Counter(); m = Counter()
        for lf, w1, w2, g in tr:
            a, b, y = ctx1_fn(w1, w2), ctx2_fn(w1, w2), tgt_fn(w1, w2)
            j2[(a, b, y)] += 1; c2[(a, b)] += 1
            j1[(a, y)] += 1; c1[a] += 1
            m[y] += 1
        n = len(tr); v = len(m) + 1

        def p1(a, y):
            pm = (m[y] + 1) / (n + v)
            return (j1[(a, y)] + k * pm) / (c1[a] + k)

        def p2(a, b, y):
            return (j2[(a, b, y)] + k * p1(a, y)) / (c2[(a, b)] + k)

        for lf, w1, w2, g in te:
            a, b, y = ctx1_fn(w1, w2), ctx2_fn(w1, w2), tgt_fn(w1, w2)
            tot1 += -math.log2(p1(a, y))
            tot2 += -math.log2(p2(a, b, y))
        cnt += len(te)
    return tot1 / cnt, tot2 / cnt


def family_test(ex, side, prefix_mode, tag, min_each=3, reps=2000, seed=23):
    """side='w2': families (X, PX) for the NEXT word; is form choice tied to prev last sign?
    side='w1': families (rest+a, rest+b) for the PREVIOUS word's final sign vs next first sign.
    prefix_mode: for w2, compare forms differing by one initial sign."""
    g = loader.glyphs
    vocab = Counter()
    for _, w1, w2, _ in ex:
        vocab[w2] += 1
    rng = random.Random(seed)
    if side == "w2":
        # family key = form without its first sign if both attested
        fams = {}
        for w in vocab:
            gs = g(w)
            if len(gs) >= 2:
                rest = "".join(gs[1:])
                if rest in vocab and vocab[rest] >= min_each and vocab[w] >= min_each:
                    fams.setdefault(rest, set()).add(gs[0])
        toks = []  # (family, form_class, context)
        for _, w1, w2, _ in ex:
            gs = g(w2)
            ctx = g(w1)[-1]
            if w2 in fams and len(fams[w2]) > 0:
                toks.append((w2, "", ctx))
            elif len(gs) >= 2 and "".join(gs[1:]) in fams:
                toks.append(("".join(gs[1:]), gs[0], ctx))
    else:
        fams = {}
        for _, w1, w2, _ in ex:
            vocab[w1] += 0
        v1 = Counter(w1 for _, w1, _, _ in ex)
        stems = defaultdict(set)
        for w in v1:
            gs = g(w)
            if len(gs) >= 2 and v1[w] >= min_each:
                stems["".join(gs[:-1])].add(gs[-1])
        fams = {s: e for s, e in stems.items() if len(e) >= 2}
        toks = []
        for _, w1, w2, _ in ex:
            gs = g(w1)
            if len(gs) >= 2 and "".join(gs[:-1]) in fams:
                toks.append(("".join(gs[:-1]), gs[-1], g(w2)[0]))
    # statistic: MI between form_class and context, stratified by family.
    # permutation: shuffle contexts WITHIN family.
    def strat_mi(toks):
        total, nn = 0.0, 0
        byfam = defaultdict(list)
        for fam, form, ctx in toks:
            byfam[fam].append((form, ctx))
        for fam, pairs in byfam.items():
            if len(pairs) < 10 or len({f for f, _ in pairs}) < 2:
                continue
            nf = len(pairs)
            cf = Counter(f for f, _ in pairs); cc = Counter(c for _, c in pairs); cj = Counter(pairs)
            mi = sum(c / nf * math.log2(c * nf / (cf[x] * cc[y])) for (x, y), c in cj.items())
            total += mi * nf
            nn += nf
        return total / nn if nn else 0.0, nn
    obs, nn = strat_mi(toks)
    byfam = defaultdict(list)
    for fam, form, ctx in toks:
        byfam[fam].append((form, ctx))
    nulls = []
    for _ in range(200):
        shuf = []
        for fam, pairs in byfam.items():
            ctxs = [c for _, c in pairs]
            rng.shuffle(ctxs)
            shuf.extend((fam, f, c) for (f, _), c in zip(pairs, ctxs))
        nulls.append(strat_mi(shuf)[0])
    nm = sum(nulls) / len(nulls)
    nsd = (sum((v - nm) ** 2 for v in nulls) / (len(nulls) - 1)) ** 0.5
    p = (1 + sum(v >= obs for v in nulls)) / (len(nulls) + 1)
    print(f"  {tag} [{side}]: tokens in usable families={nn}, stratified MI={obs:.4f} null={nm:.4f}+-{nsd:.4f} p~{p:.3f}")


def q_mediation(ex, tag):
    g = loader.glyphs
    rows = defaultdict(Counter)
    for _, w1, w2, _ in ex:
        last = g(w1)[-1]
        gs = g(w2)
        if gs[0] == "q":
            rows["q-"][last] += 1
        elif gs[0] == "o":
            rows["o-"][last] += 1
        elif gs[0] in ("ch", "sh"):
            rows["ch/sh-"][last] += 1
    keys = ["y", "n", "r", "l", "s", "o", "m"]
    print(f"  {tag} prev-last profile by next-initial (%, rows sum over shown keys):")
    for r in ("q-", "o-", "ch/sh-"):
        tot = sum(rows[r].values())
        prof = " ".join(f"{k}:{100*rows[r][k]/tot:4.1f}" for k in keys)
        print(f"    {r:7} n={tot:5d}  {prof}")


def main():
    pages = load_half(1)
    g = loader.glyphs
    for lang in ("A", "B"):
        ex = pairs_with_meta(lang_lines(pages, lang))
        print(f"=== Currier {lang} ({len(ex)} pairs) ===")
        rest2 = lambda w1, w2: "".join(g(w2)[1:])
        first2 = lambda w1, w2: g(w2)[0]
        last1 = lambda w1, w2: g(w1)[-1]
        rest1 = lambda w1, w2: "".join(g(w1)[:-1])
        l1, l2 = hb_gain(ex, rest2, last1, first2)
        print(f"  A) predict w2 FIRST | rest-of-w2: {l1:.4f} -> add prev-last: {l2:.4f} (gain {l1-l2:+.4f})")
        l3, l4 = hb_gain(ex, first2, last1, rest2)
        print(f"     predict w2 REST | first: {l3:.4f} -> add prev-last: {l4:.4f} (gain {l3-l4:+.4f})")
        l5, l6 = hb_gain(ex, rest1, first2, last1)
        print(f"     predict w1 LAST | rest-of-w1: {l5:.4f} -> add next-first: {l6:.4f} (gain {l5-l6:+.4f})")
        l7, l8 = hb_gain(ex, last1, first2, rest1)
        print(f"     predict w1 REST | last: {l7:.4f} -> add next-first: {l8:.4f} (gain {l7-l8:+.4f})")
        family_test(ex, "w2", True, f"B) Currier {lang} prefix families")
        family_test(ex, "w1", False, f"B) Currier {lang} final-sign families")
        q_mediation(ex, f"C) Currier {lang}")


if __name__ == "__main__":
    main()
