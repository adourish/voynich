"""Run the PREDICTIONS.md claims on half 2. Prints each claim with numbers and PASS/FAIL."""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines
from mi import mi_bits, perm_null, boot_leaf
from explore1 import collect
from explore2 import pairs_with_meta, cv_logloss
from explore3 import pmi_map, corr
from explore5 import lam_model
from explore6 import family_test
from explore7 import shuffle_null
from gen import train, generate, battery

g = loader.glyphs
RESULTS = []


def check(name, cond, detail):
    mark = "PASS" if cond else "FAIL"
    RESULTS.append((name, mark, detail))
    print(f"[{mark}] {name}: {detail}")


def excess(pairs, reps=100):
    if len(pairs) < 30:
        return float("nan"), float("nan")
    obs = mi_bits(pairs)
    nm, nsd = perm_null(pairs, reps=reps)
    return obs - nm, nsd


def main():
    pages2 = load_half(2)
    pages1 = load_half(1)
    for lang in ("A", "B"):
        lines = lang_lines(pages2, lang)
        print(f"\n########## Currier {lang}: {len(lines)} lines ##########")
        within, across = collect(lines)
        dot = [(a, b) for _, a, b, gp, _ in within if gp == "."]
        comma = [(a, b) for _, a, b, gp, _ in within if gp == ","]
        draw = [(a, b) for _, a, b, gp, _ in within if gp == "-"]
        ww = []
        for p, ln in lines:
            for w in ln.words:
                gs = g(w)
                ww.extend(zip(gs, gs[1:]))

        e_dot, sd_dot = excess(dot)
        by_leaf = defaultdict(list)
        for lf, a, b, gp, _ in within:
            if gp == ".":
                by_leaf[lf].append((a, b))
        lo, hi = boot_leaf(by_leaf, mi_bits, reps=100)
        lim = (0.06, 0.16) if lang == "A" else (0.15, 0.27)
        check(f"C1 {lang} dot tie", lim[0] <= e_dot <= lim[1] and e_dot > 3 * sd_dot,
              f"excess={e_dot:.4f} (+-{sd_dot:.4f}), predicted {lim}, MI boot95=[{lo:.3f},{hi:.3f}], n={len(dot)}")

        apairs = [(a, b) for _, a, b in across]
        e_a, sd_a = excess(apairs)
        check(f"C2 {lang} no cross-line tie", abs(e_a) <= 0.06 or (e_a <= 0.08 or e_a <= 3 * sd_a),
              f"excess={e_a:.4f} (+-{sd_a:.4f}), n={len(apairs)}")

        e_c, sd_c = excess(comma)
        e_d, sd_d = excess(draw)
        e_w, _ = excess(ww, reps=20)
        draw_ok = math.isnan(e_d) or (e_d < 2 * sd_d or e_d < e_dot / 2)
        check(f"C3 {lang} gradient", e_w > e_c > 2 * e_dot and draw_ok,
              f"withinword={e_w:.3f} comma={e_c:.3f} (+-{sd_c:.3f}) dot={e_dot:.3f} drawing={e_d:.3f} (+-{sd_d:.3f}, n={len(draw)})")

        ex = pairs_with_meta(lines)
        y_first = lambda w1, w2: g(w2)[0]
        base = cv_logloss(ex, lambda w1, w2: "", y_first)
        g1 = base - cv_logloss(ex, lambda w1, w2: g(w1)[-1], y_first)
        g2 = base - cv_logloss(ex, lambda w1, w2: "".join(g(w1)[-2:]), y_first)
        gw = base - cv_logloss(ex, lambda w1, w2: w1, y_first)
        lastlast = [(g(w1)[-1], g(w2)[-1]) for _, w1, w2, _ in ex]
        e_ll, sd_ll = excess(lastlast)
        y_second = lambda w1, w2: g(w2)[1] if len(g(w2)) > 1 else "$"
        med = cv_logloss(ex, lambda w1, w2: g(w2)[0], y_second) - \
              cv_logloss(ex, lambda w1, w2: (g(w1)[-1], g(w2)[0]), y_second)
        check(f"C4 {lang} edge-local", g1 >= g2 - 0.02 and g1 >= gw - 0.02 and abs(e_ll) < 0.03 and med <= 0.005,
              f"gain last={g1:+.4f} last2={g2:+.4f} whole={gw:+.4f}; last->last excess={e_ll:.4f}; mediation extra={med:+.4f}")

        d2 = []
        for p, ln in lines:
            for k in range(len(ln.words) - 2):
                if all(gp in ".," for gp in ln.gaps[k:k + 2]):
                    d2.append((g(ln.words[k])[-1], g(ln.words[k + 2])[0]))
        e_d1, _ = excess([(a, b) for _, a, b, gp, _ in within if gp in ".,"])
        e_d2, sd_d2 = excess(d2)
        check(f"C5 {lang} strict adjacency", e_d2 < 0.3 * e_d1,
              f"d1={e_d1:.4f} d2={e_d2:.4f} ratio={e_d2/e_d1:.2f}")

        # C6 cells
        n = len(dot)
        cxy = Counter(dot)
        cx = Counter(a for a, _ in dot)
        cy = Counter(b for _, b in dot)
        cells = sorted(((c / n * math.log2(c * n / (cx[x] * cy[y])), x, y) for (x, y), c in cxy.items()),
                       key=lambda t: -abs(t[0]))
        total = sum(c for c, _, _ in cells)
        cum, k80 = 0.0, 0
        for c, x, y in cells:
            cum += c
            k80 += 1
            if cum >= 0.8 * total:
                break
        def sign_of(x, y):
            c = cxy.get((x, y), 0)
            exp = cx[x] * cy[y] / n
            return (c + 0.25) / (exp + 0.25)
        if lang == "B":
            pos = [("y", "q"), ("r", "a"), ("s", "a"), ("o", "l")]
            neg = [("n", "q"), ("l", "q"), ("y", "ch"), ("y", "sh")]
        else:
            pos = [("r", "a"), ("y", "q"), ("y", "k"), ("o", "l")]
            neg = [("y", "ch"), ("y", "sh")]
        ok_signs = all(sign_of(*c) > 1 for c in pos) and all(sign_of(*c) < 1 for c in neg)
        check(f"C6 {lang} few carriers", k80 <= 12 and ok_signs,
              f"cells for 80%={k80}; obs/exp " + " ".join(f"{x}->{y}:{sign_of(x,y):.2f}" for x, y in pos + neg))

        r1, n1 = corr(pmi_map(ww), pmi_map(dot))
        r2, n2 = corr(pmi_map(comma, min_exp=3.0), pmi_map(dot))
        check(f"C7 {lang} pattern mirror", r1 >= 0.35 and r2 >= 0.5,
              f"withinword~dot r={r1:.3f} ({n1}), comma~dot r={r2:.3f} ({n2})")

        raw, _ = excess([(a, b) for _, a, b, gp, _ in within if gp in ".,"])
        obs_l, nm_l, _ = shuffle_null(lines, "line", reps=40)
        obs_p, nm_p, _ = shuffle_null(lines, "page", reps=40)
        check(f"C8 {lang} not composition", (obs_l - nm_l) >= 0.7 * raw and (obs_p - nm_p) >= 0.7 * raw,
              f"raw={raw:.4f} line-null excess={obs_l-nm_l:.4f} page-null excess={obs_p-nm_p:.4f}")

        print(f"-- C9 {lang} family tests (want p<0.05 in B, <0.2 in A):")
        family_test(ex, "w2", True, f"C9 {lang} prefix")
        family_test(ex, "w1", False, f"C9 {lang} final-sign")

        rows = defaultdict(Counter)
        for _, w1, w2, _ in ex:
            last = g(w1)[-1]
            first = g(w2)[0]
            cl = "q" if first == "q" else ("chsh" if first in ("ch", "sh") else ("o" if first == "o" else None))
            if cl:
                rows[cl][last] += 1
        fy = lambda r: rows[r]["y"] / max(sum(rows[r].values()), 1)
        fn_q = rows["q"]["n"] / max(sum(rows["q"].values()), 1)
        if lang == "B":
            ok = fy("q") >= 0.70 and fy("chsh") <= 0.45 and fn_q <= 0.10
        else:
            ok = fy("q") >= 1.5 * fy("chsh")
        check(f"C10 {lang} q-profile", ok,
              f"P(prev=y|q-)={fy('q'):.2f} P(prev=y|ch/sh-)={fy('chsh'):.2f} P(prev=n|q-)={fn_q:.2f}")

        # C11 transfer: X from half 1 scores half-2 dot pairs
        lines1 = lang_lines(pages1, lang)
        _, _, X1 = train(lines1)
        marg = Counter(b for _, b in dot)
        nm2 = sum(marg.values())
        v = len(marg) + 1
        tot_m = tot_x = 0.0
        for a, b in dot:
            pm = (marg[b] + 1) / (nm2 + v)
            tot_m += -math.log2(pm)
            ca = sum(X1[a].values())
            px = (X1[a][b] + 10 * pm) / (ca + 10)
            tot_x += -math.log2(px)
        gain = (tot_m - tot_x) / len(dot)
        need = 0.04 if lang == "A" else 0.12
        check(f"C11 {lang} cross-half transfer", gain >= need,
              f"gain={gain:.4f} bits/pair (need >= {need})")

        # C12 line edges
        firstd = {"start": Counter(), "mid": Counter()}
        lastd = {"end": Counter(), "mid": Counter()}
        for p, ln in lines:
            nw = len(ln.words)
            for k, w in enumerate(ln.words):
                gs = g(w)
                firstd["start" if k == 0 else "mid"][gs[0]] += 1
                lastd["end" if k == nw - 1 else "mid"][gs[-1]] += 1
        def kl(c1, c2):
            s1, s2 = sum(c1.values()), sum(c2.values())
            keys = set(c1) | set(c2)
            v = len(keys)
            return sum((c1[k] + 0.5) / (s1 + v / 2) * math.log2(((c1[k] + 0.5) / (s1 + v / 2)) / ((c2[k] + 0.5) / (s2 + v / 2))) for k in keys)
        k1, k2 = kl(firstd["start"], firstd["mid"]), kl(lastd["end"], lastd["mid"])
        m_end = lastd["end"]["m"] / sum(lastd["end"].values())
        m_mid = lastd["mid"]["m"] / sum(lastd["mid"].values())
        need_kl = 0.3 if lang == "A" else 0.5
        check(f"C12 {lang} line edges special", k1 >= need_kl and k2 >= need_kl and m_end > 3 * m_mid,
              f"KL first={k1:.3f} last={k2:.3f}; m at end {100*m_end:.1f}% vs mid {100*m_mid:.1f}%")

        # C13 one-sign machine trained on half 2
        S0, W, X = train(lines)
        real = [[g(w) for w in ln.words] for p, ln in lines]
        genl = generate(lines, S0, W, X, seed=47)
        print(f"-- C13 {lang} battery (real vs one-sign):")
        vocab = {w for p, ln in lines for w in ln.words}
        battery(real, vocab, "real")
        battery(genl, vocab, "one-sign")

    print("\n=== summary ===")
    for name, mark, _ in RESULTS:
        print(f"{mark} {name}")


if __name__ == "__main__":
    main()
