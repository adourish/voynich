"""Question 3: the published sample of a copy-and-change generator vs Currier B blocks of matched size."""
from pathlib import Path
import json, math
from collections import Counter
import numpy as np
from common import *
ROOT = Path(__file__).resolve().parent.parent

def ent(c):
    n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values() if v)

def read_sample():
    lines = [l.split() for l in open(ROOT / "data/timm_schinner/generated_text.txt", encoding="utf-8")
             if l.strip() and not l.startswith("#")]
    pages = []
    for i in range(0, len(lines), 29):
        pg = [Line([word_tuple(w) for w in l], [False] * (len(l) - 1), j == 0) for j, l in enumerate(lines[i:i + 29])]
        pages.append(pg)
    return pages

def eva_lines(text):
    return [" ".join("".join(SIGN_NAME[s] for s in w) for w in l.words) for pg in text for l in pg]

def h2(text):
    big, uni = Counter(), Counter()
    for s in eva_lines(text):
        for a, b in zip(s, s[1:]):
            big[a, b] += 1; uni[a] += 1
    return ent(big) - ent(uni)

def space_rule(text):
    joint, sp = Counter(), Counter()
    for pg in text:
        for l in pg:
            for i, w in enumerate(l.words):
                for a, b in zip(w, w[1:]):
                    joint[a, b, 0] += 1; sp[0] += 1
                if i + 1 < len(l.words) and not l.brk[i]:
                    joint[w[-1], l.words[i + 1][0], 1] += 1; sp[1] += 1
    pair = Counter()
    for (a, b, s), v in joint.items():
        pair[a, b] += v
    hs = ent(sp); hcond = ent(joint) - ent(pair)
    return 1 - hcond / hs

def hapax_share(text):
    c = Counter(w for pg in text for l in pg for w in l.words)
    return sum(v == 1 for v in c.values()) / len(c)

def one_apart(a, b):
    la, lb = len(a), len(b)
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if abs(la - lb) != 1:
        return False
    if la < lb:
        a, b = b, a
    for i in range(len(a)):
        if a[:i] + a[i + 1:] == b:
            return True
    return False

def near_share(tok, types, cache):
    hit = 0
    for i in range(1, len(tok)):
        t = tok[i]; f = False
        for j in range(max(0, i - 10), i):
            u = tok[j]
            k = (t, u) if t < u else (u, t)
            r = cache.get(k)
            if r is None:
                r = one_apart(types[t], types[u]); cache[k] = r
            if r:
                f = True; break
        hit += f
    return hit / (len(tok) - 1)

def near_copies(text, nshuf=50, seed=0):
    P = Prepared(text); tok = P.tok.tolist(); cache = {}
    real = near_share(tok, P.types, cache)
    rng = np.random.default_rng(seed); base = []
    for _ in range(nshuf):
        t = list(tok); rng.shuffle(t); base.append(near_share(t, P.types, cache))
    return real - float(np.mean(base))

def all_numbers(text, seed=0):
    r = Prepared(text).measure(50, seed)
    return {"h2": h2(text), "join": r["join"], "line": r["line"], "share": r["share"], "split": r["split"],
            "end": r["end"], "space_rule": space_rule(text), "hapax": hapax_share(text),
            "near": near_copies(text, 50, seed)}

def blocks(text, size):
    out, cur, n = [], [], 0
    for pg in text:
        cur.append(pg); n += sum(len(l.words) for l in pg)
        if n >= size:
            out.append(cur); cur, n = [], 0
    if n >= 0.6 * size:
        out.append(cur)
    return out

S = read_sample()
B = manuscript("B")
nS = sum(len(l.words) for pg in S for l in pg)
print("sample words", nS, "pages", len(S), "B words", sum(len(l.words) for pg in B for l in pg))
size = 2200
res = {"whole_sample": all_numbers(S, 1)}
print("whole sample", {k: round(v, 4) for k, v in res["whole_sample"].items()}, flush=True)
for name, T in (("sample", S), ("B", B)):
    rows = []
    for i, bl in enumerate(blocks(T, size)):
        r = all_numbers(bl, i); r["words"] = sum(len(l.words) for pg in bl for l in pg); rows.append(r)
        print(name, i, {k: round(v, 4) for k, v in r.items()}, flush=True)
    res[name] = rows
json.dump(res, open(ROOT / "check2/q3.json", "w"), indent=1)
