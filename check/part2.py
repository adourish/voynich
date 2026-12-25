"""Part 2: try to break the numbers.  Usage: python part2.py a|b|c|d|e"""
from pathlib import Path
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "check"))
from core import (IT, Text, control_lines, fmt, measure, mi, ms_lines, subset,  # noqa: E402
                  m_join, m_le, m_word_mi, m_endings, m_split, m_hapax, m_near, H_of)

part = sys.argv[1]
t0 = time.time()
ms = ms_lines()
NS = 30


def show(label, pages, unit="glyph", nshuf=NS, which=None, correct=False):
    r, T = measure(pages, unit, nshuf, which=which, correct=correct)
    print(f"{label} tokens={r['tokens']}")
    print("   ", fmt(r), flush=True)
    return r


if part == "a":
    for tag, kw in [("IT split", dict(path=IT)), ("ZL join", dict(commas="join")),
                    ("IT join", dict(path=IT, commas="join"))]:
        m = ms_lines(**kw)
        for lang in ("A", "B", "all"):
            show(f"{tag} {lang}", m if lang == "all" else subset(m, "language", lang))

elif part == "b":
    w = ["h2", "join", "le", "space", "split", "endings", "hapax", "near"]
    for unit in ("eva", "group2"):
        for lang in ("A", "B", "all"):
            show(f"unit={unit} {lang}", ms if lang == "all" else subset(ms, "language", lang), unit, which=w[1:])

elif part == "c":
    B = subset(ms, "language", "B")
    groups = [("B herbal", subset(B, "section", "herbal")), ("B stars", subset(B, "section", "stars")),
              ("B balneo", subset(B, "section", "balneological")), ("B hand2", subset(B, "hand", "2")),
              ("B hand3", subset(B, "hand", "3")), ("A herbal", subset(subset(ms, "language", "A"), "section", "herbal")),
              ("A pharma", subset(subset(ms, "language", "A"), "section", "pharmaceutical"))]
    for label, pages in groups:
        show(label, pages)
    # mixing: baseline that shuffles across the whole text instead of inside pages
    for label, pages in [("A", subset(ms, "language", "A")), ("B", B), ("all", ms)]:
        T = Text(pages)
        rng = np.random.default_rng(1)
        for fn, nm in [(m_join, "join"), (m_endings, "endings"), (m_word_mi, "wordmi")]:
            v = fn(T, T.tok)
            out = []
            for kind in ("line", "page", "all"):
                b = np.mean([fn(T, T.shuffled(T.group(kind), rng)) for _ in range(20)])
                out.append(f"{kind}:{v - b:+.4f}")
            print(f"mixing {label} {nm} raw={v:.4f} excess by baseline " + " ".join(out), flush=True)

elif part == "d":
    for label, pages in [("A", subset(ms, "language", "A")), ("B", subset(ms, "language", "B")), ("all", ms)]:
        T = Text(pages)
        rng = np.random.default_rng(2)
        j = m_join(T, T.tok)
        le = m_le(T, T.tok)
        res = {}
        for kind in ("page", "page_pos", "line"):
            res[("join", kind)] = np.mean([m_join(T, T.shuffled(T.group(kind), rng)) for _ in range(50)])
        for kind in ("page", "page_pos", "le_first"):
            res[("le", kind)] = np.mean([m_le(T, T.shuffled(T.group(kind), rng)) for _ in range(50)])
        print(f"{label}: join raw {j:.4f}; excess page {j - res[('join','page')]:+.4f} "
              f"page_pos {j - res[('join','page_pos')]:+.4f} line {j - res[('join','line')]:+.4f}")
        print(f"   line-end raw {le:.4f}; excess page {le - res[('le','page')]:+.4f} "
              f"page_pos {le - res[('le','page_pos')]:+.4f} le_first {le - res[('le','le_first')]:+.4f}")
        # middle pairs only: neither word first or last in its line
        mid = (T.pos[T.pairs_a] == 1) & (T.pos[T.pairs_b] == 1)
        pa, pb = T.pairs_a[mid], T.pairs_b[mid]

        def jm(tok):
            return mi(T.last[tok[pa]], T.first[tok[pb]])
        v = jm(T.tok)
        b = [jm(T.shuffled(T.group("page_pos"), rng)) for _ in range(50)]
        print(f"   middle-only join: pairs {mid.sum()} raw {v:.4f} base {np.mean(b):.4f} ex {v - np.mean(b):+.4f}")
        # pairs where left word is line-first, or right word is line-last
        for nm, msk in [("left is line-first", T.pos[T.pairs_a] == 0), ("right is line-last", T.pos[T.pairs_b] == 2)]:
            qa, qb = T.pairs_a[msk], T.pairs_b[msk]
            v = mi(T.last[T.tok[qa]], T.first[T.tok[qb]])
            b = [mi(T.last[t[qa]], T.first[t[qb]]) for t in (T.shuffled(T.group("page_pos"), rng) for _ in range(50))]
            print(f"   {nm}: pairs {msk.sum()} raw {v:.4f} ex(page_pos) {v - np.mean(b):+.4f}")
        # same number of pairs: random in-line pairs, size of line-end set
        n = len(T.le_a)
        sub = []
        for _ in range(50):
            k = rng.choice(len(T.pairs_a), n, replace=False)
            sub.append((mi(T.last[T.tok[T.pairs_a[k]]], T.first[T.tok[T.pairs_b[k]]]),
                        mi(T.last[T.tok[T.pairs_a[k]]], T.first[T.tok[T.pairs_b[k]]], True)))
        sub = np.array(sub)
        print(f"   in-line join at n={n} pairs: plug-in {sub[:,0].mean():.4f}+-{sub[:,0].std():.4f}, "
              f"MM {sub[:,1].mean():.4f}; line-end plug-in {le:.4f} MM {m_le(T, T.tok, True):.4f}")
        # distribution of signs at the four positions
        Hl_end = H_of(T.last[T.tok[T.le_a]]); Hl_in = H_of(T.last[T.tok[T.pairs_a]])
        Hf_start = H_of(T.first[T.tok[T.le_b]]); Hf_in = H_of(T.first[T.tok[T.pairs_b]])
        print(f"   entropy last sign: line-last {Hl_end:.3f} vs in-line {Hl_in:.3f}; "
              f"first sign: line-first {Hf_start:.3f} vs in-line {Hf_in:.3f}", flush=True)

elif part == "e":
    N = 8000
    texts = [("MS B", subset(ms, "language", "B"), "glyph"), ("MS all", ms, "glyph")]
    for c in ("latin_1484_travel.plain", "latin_1484_travel.verbose.1", "latin_1484_travel.shuffled.1",
              "self_copy.1", "table_grille.1"):
        texts.append((c, control_lines(c, ms), "glyph" if c.startswith(("self", "table")) else "char"))
    for label, pages, unit in texts:
        rows = []
        for rep in range(5):
            rng = np.random.default_rng(100 + rep)
            order = rng.permutation(len(pages))
            pick, n = [], 0
            for i in order:
                pick.append(pages[i]); n += sum(len(l[0]) for l in pages[i]["lines"])
                if n >= N:
                    break
            pick = [pages[i] for i in sorted(order[:len(pick)])]
            T = Text(pick, unit)
            r = []
            for fn, kind in [(m_join, "page"), (m_endings, "page"), (m_word_mi, "line"), (m_le, "page")]:
                v = fn(T, T.tok); vc = fn(T, T.tok, True)
                b = np.mean([fn(T, T.shuffled(T.group(kind), rng)) for _ in range(20)])
                r += [v, vc, v - b]
            r[6:9] = [x / H_of(T.tok) for x in r[6:9]]
            r += [m_hapax(T.tok), m_split(T, T.tok) - np.mean([m_split(T, T.shuffled(T.group("page"), rng)) for _ in range(5)]),
                  m_near(T, T.tok) - np.mean([m_near(T, T.shuffled(T.group("all"), rng)) for _ in range(5)])]
            rows.append(r)
        a = np.array(rows).mean(0)
        print(f"{label:30s} N~{N}: join raw/MM/ex {a[0]:.4f}/{a[1]:.4f}/{a[2]:+.4f}  endings {a[3]:.4f}/{a[4]:.4f}/{a[5]:+.4f}  "
              f"wordmi share {a[6]:.3f}/{a[7]:.3f}/{a[8]:+.4f}  lineend {a[9]:.4f}/{a[10]:.4f}/{a[11]:+.4f}  "
              f"hapax {a[12]:.3f} split ex {a[13]:+.3f} near ex {a[14]:+.3f}", flush=True)
print("secs", round(time.time() - t0))
