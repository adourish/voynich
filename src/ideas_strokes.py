"""Follow-up 6, idea 4: split the signs into pen strokes.

Three ways of splitting, written down here before anything was measured. A stroke is one small letter or
mark below; a sign not in a table stays one stroke of its own.

Stroke names
  c  the small curve, open to the right (the whole of EVA e)
  i  the short slanted line (the whole of EVA i; "minim")
  o  the curve that closes a c into a ring
  j  a tail going down and back to the left
  l  a loop rising above the line
  t  a flick rising from the top of a stroke
  b  a swing rising from the foot of a stroke
  u  the hooked loop of EVA l
  h  the bar joining two curves (the "bench")
  v  the plume above a bench
  d, a   the down-stroke and the angle of EVA q
  g, G   a tall gallows leg: plain, or with a loop
  p, x   the right-hand part of a gallows: a round loop with a foot, or a flourish

MAP 1, "shape parts" (our own reading of the shapes; the finest split)
  e=c  i=i  a=c i  o=c o  y=c j  d=c l  s=c t  r=i t  n=i b  l=i u  m=i b j  q=d a
  ch=c h c  sh=c h c v  k=g p  t=G p  p=g x  f=G x
  ckh=c h g p c  cth=c h G p c  cph=c h g x c  cfh=c h G x c

MAP 2, "stroke families" (after the analytical alphabet on voynich.nu, May 2025, as far as we read it: it
keeps a, o, y, d, l and q whole, and splits the tailed signs and the gallows). Whole signs are written with
capitals here so they do not mix with the strokes.
  e=c  i=i  a=A  o=O  y=Y  d=D  l=E  q=Q  s=c t  r=i t  n=i b  m=i j
  ch=c c  sh=c v c  k=g p  t=G p  p=g x  f=G x   (f is our guess; the page as we read it gave f as p)
  ckh=c g p c  cth=c G p c  cph=c g x c  cfh=c G x c

MAP 3, "curve or line, then a finish" (a coarse split: few strokes, shared as widely as can be defended)
  e=c  i=i  a=c i  o=c o  y=c o j  d=c o l  s=c t  r=i t  n=i t  l=i j  m=i t j  q=i a
  ch=c c  sh=c c v  k=g p  t=g o p  p=g x  f=g o x
  ckh=c g p c  cth=c g o p c  cph=c g x c  cfh=c g o x c
  Here n, r and s end in the same rising tail, y, l and m in the same falling tail, and q starts like i.

For a yardstick, Latin letters are split too (LATIN, a rough book-hand reading of our own):
  i=i u=ii n=ii m=iii v=ii c=c e=c h o=c o a=c i d=c l q=c j g=c o j b=l o p=j o h=l i l=l t=i h r=i t
  s=l t f=l t h y=i j; other letters stay whole.
"""
import numpy as np

MAP1 = {"e": "c", "i": "i", "a": "ci", "o": "co", "y": "cj", "d": "cl", "s": "ct", "r": "it", "n": "ib",
        "l": "iu", "m": "ibj", "q": "da", "ch": "chc", "sh": "chcv", "k": "gp", "t": "Gp", "p": "gx", "f": "Gx",
        "ckh": "chgpc", "cth": "chGpc", "cph": "chgxc", "cfh": "chGxc"}
MAP2 = {"e": "c", "i": "i", "a": "A", "o": "O", "y": "Y", "d": "D", "l": "E", "q": "Q", "s": "ct", "r": "it",
        "n": "ib", "m": "ij", "ch": "cc", "sh": "cvc", "k": "gp", "t": "Gp", "p": "gx", "f": "Gx",
        "ckh": "cgpc", "cth": "cGpc", "cph": "cgxc", "cfh": "cGxc"}
MAP3 = {"e": "c", "i": "i", "a": "ci", "o": "co", "y": "coj", "d": "col", "s": "ct", "r": "it", "n": "it",
        "l": "ij", "m": "itj", "q": "ia", "ch": "cc", "sh": "ccv", "k": "gp", "t": "gop", "p": "gx", "f": "gox",
        "ckh": "cgpc", "cth": "cgopc", "cph": "cgxc", "cfh": "cgoxc"}
MAPS = {"shape parts": MAP1, "stroke families": MAP2, "curve or line": MAP3}
LATIN = {"i": "i", "u": "ii", "n": "ii", "m": "iii", "v": "ii", "c": "c", "e": "ch", "o": "co", "a": "ci",
         "d": "cl", "q": "cj", "g": "coj", "b": "lo", "p": "jo", "h": "li", "l": "l", "t": "ih", "r": "it",
         "s": "lt", "f": "lth", "y": "ij"}
_USED = set("".join(v for m in list(MAPS.values()) + [LATIN] for v in m.values()))


def strokes(sign, table):
    """The strokes of one sign. A sign not in the table becomes one stroke that no table uses."""
    if sign in table:
        return table[sign]
    return sign if (len(sign) == 1 and sign not in _USED) else chr(0xF000 + (hash_stable(sign) % 2000))


def hash_stable(text):
    n = 0
    for ch in text:
        n = (n * 131 + ord(ch)) % 1000003
    return n


def to_strokes(text, table, signs):
    """A text (pages -> lines -> words) with every word written as its strokes, one character a stroke."""
    done = {}
    return [[[done.setdefault(w, "".join(strokes(g, table) for g in signs(w))) for w in line]
             for line in page] for page in text]


def mutual(table):
    t = np.asarray(table, dtype=float)

    def h(x):
        x = x[x > 0]
        p = x / x.sum()
        return float(-(p * np.log2(p)).sum())
    return h(t.sum(0)) + h(t.sum(1)) - h(t.ravel())


def grouping_test(last_signs, first_signs, table, tries=2000, seed=0, deals=30):
    """Is the join between words kept when each edge sign is swapped for its edge stroke?

    last_signs, first_signs: the last sign of each first word and the first sign of each second word (lists).
    The last sign becomes its last stroke and the first sign its first stroke. That lumps signs together, so
    the tie can only fall. The question is whether it falls less than when the same signs are lumped together
    by chance: the same number of groups, of the same sizes (counted in different signs), on each side.
    Every tie has the mean tie of `deals` re-dealt copies taken off (the second signs dealt out again among
    the pairs), lumped the same way. A first version took a textbook small-sample term off instead; with many
    rare signs that took off too much and gave shares above 1, so it was replaced.
    Returns the tie for signs and for strokes (bits), the share kept, the middle and 95th point of the share
    kept by chance groupings, and the share of chance groupings that keep as much or more.
    """
    rng = np.random.default_rng(seed)
    a_names, a = np.unique(np.array(last_signs, dtype=object), return_inverse=True)
    b_names, b = np.unique(np.array(first_signs, dtype=object), return_inverse=True)
    ka, kb = len(a_names), len(b_names)

    def joint_of(bb):
        return np.bincount(a * kb + bb, minlength=ka * kb).reshape(ka, kb).astype(float)

    joint = joint_of(b)
    dealt = [joint_of(rng.permutation(b)) for _ in range(deals)]
    a_class = np.unique([strokes(g, table)[-1] for g in a_names], return_inverse=True)[1]
    b_class = np.unique([strokes(g, table)[0] for g in b_names], return_inverse=True)[1]

    def lumped(ac, bc):
        def lump(j):
            t = np.zeros((ac.max() + 1, bc.max() + 1))
            np.add.at(t, (ac[:, None], bc[None, :]), j)
            return mutual(t)
        return lump(joint) - float(np.mean([lump(j) for j in dealt]))

    sign_tie = mutual(joint) - float(np.mean([mutual(j) for j in dealt]))
    stroke_tie = lumped(a_class, b_class)
    by_chance = np.array([lumped(rng.permutation(a_class), rng.permutation(b_class)) for _ in range(tries)])
    return {"tie, signs": float(sign_tie), "tie, strokes": float(stroke_tie),
            "share kept": float(stroke_tie / sign_tie) if sign_tie > 0 else float("nan"),
            "chance middle": float(np.median(by_chance) / sign_tie) if sign_tie > 0 else float("nan"),
            "chance 95th": float(np.quantile(by_chance, 0.95) / sign_tie) if sign_tie > 0 else float("nan"),
            "chance 99th": float(np.quantile(by_chance, 0.99) / sign_tie) if sign_tie > 0 else float("nan"),
            "chance as good": float((1 + (by_chance >= stroke_tie).sum()) / (tries + 1)),
            "groups of last signs": int(a_class.max() + 1), "groups of first signs": int(b_class.max() + 1),
            "last signs": len(a_names), "first signs": len(b_names), "pairs": len(a)}


def inside_and_across(text, table, signs, floor=5.0):
    """Does the way units meet inside words match the way they meet across spaces? For signs and for strokes.

    Inside: the last unit of one sign and the first unit of the next sign in the same word. Across: the last
    unit of a word and the first unit of the next word in the line. For each we take how much more often a
    pair meets than chance (log of seen over expected), and give the correlation of the two over pairs
    expected at least `floor` times in both, weighted by the across count expected.
    """
    out = {}
    for level in ("signs", "strokes"):
        def edge(g, end):
            return g if level == "signs" else strokes(g, table)[end]
        ids, inside, across = {}, {}, {}
        for page in text:
            for line in page:
                spelt = [signs(w) for w in line]
                for s in spelt:
                    for x, y in zip(s, s[1:]):
                        key = (ids.setdefault(edge(x, -1), len(ids)), ids.setdefault(edge(y, 0), len(ids)))
                        inside[key] = inside.get(key, 0) + 1
                for s1, s2 in zip(spelt, spelt[1:]):
                    key = (ids.setdefault(edge(s1[-1], -1), len(ids)), ids.setdefault(edge(s2[0], 0), len(ids)))
                    across[key] = across.get(key, 0) + 1
        k = len(ids)

        def table_of(d):
            t = np.zeros((k, k))
            for (x, y), n in d.items():
                t[x, y] = n
            return t
        ti, ta = table_of(inside), table_of(across)
        ei = ti.sum(1, keepdims=True) * ti.sum(0, keepdims=True) / max(ti.sum(), 1)
        ea = ta.sum(1, keepdims=True) * ta.sum(0, keepdims=True) / max(ta.sum(), 1)
        use = (ei >= floor) & (ea >= floor)
        li = np.log2((ti[use] + 0.5) / (ei[use] + 0.5))
        la = np.log2((ta[use] + 0.5) / (ea[use] + 0.5))
        w = ea[use]
        if use.sum() < 5:
            out[level] = {"pairs compared": int(use.sum()), "match": float("nan")}
            continue
        mi, ma = np.average(li, weights=w), np.average(la, weights=w)
        cov = np.average((li - mi) * (la - ma), weights=w)
        out[level] = {"pairs compared": int(use.sum()),
                      "match": float(cov / np.sqrt(np.average((li - mi) ** 2, weights=w) *
                                                   np.average((la - ma) ** 2, weights=w)))}
    return out
