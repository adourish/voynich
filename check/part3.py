"""Part 3: spaces put in by a sign-pair table, on a cipher stream and a nonsense stream.

Usage: python part3.py <stream: cipher|copy> <table: learned|random> <cut: unit|any> [n_fakes]
"""
from pathlib import Path
import random
import sys
import time
from collections import Counter

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "check"))
sys.path.insert(0, str(ROOT / "src"))
from core import Text, ms_lines, subset, glyphs, m_join, m_le, m_split, m_endings, m_space  # noqa: E402
import controls as C  # noqa: E402
from loader import layout  # noqa: E402
from make_compare_texts import read  # noqa: E402

stream_kind, table_kind, cut_kind = sys.argv[1:4]
NF = int(sys.argv[4]) if len(sys.argv) > 4 else 20
NSH = 10

ms = ms_lines()
B = subset(ms, "language", "B")
# B page shape in signs per line, and paragraph starts
B_lines = [[(sum(len(glyphs(w)) for w in words), np_) for (words, g, np_) in p["lines"]] for p in B]
total = sum(n for page in B_lines for n, _ in page)

# learned table: chance of a space between two signs, from ALL open pages (glyph signs)
T_all = Text(ms)
cnt, sp = Counter(), Counter()
for a, b, s in T_all.places:
    cnt[(a, b)] += 1
    sp[(a, b)] += s
overall = sum(sp.values()) / sum(cnt.values())
learned = {k: (sp[k] + 5 * overall) / (cnt[k] + 5) for k in cnt}   # smoothed: rare pairs pulled to the mean
sign_freq = Counter(x for p in ms for (words, g, _) in p["lines"] for w in words for x in glyphs(w))
inventory = [s for s, _ in sign_freq.most_common(20)]
inv_w = [sign_freq[s] for s in inventory]


def random_table(rng):
    keys = list(learned)
    vals = list(learned.values())
    rng.shuffle(vals)
    return dict(zip(keys, vals))


def cipher_stream(seed):
    rng = random.Random(seed)
    latin = read("latin_1484_travel")
    letters = sorted(set("".join(latin)))
    key = {}
    used = set()
    for ch in letters:
        while True:
            L = rng.choices([1, 2, 3], [0.3, 0.4, 0.3])[0]
            g = tuple(rng.choices(inventory, inv_w, k=L))
            if g not in used:
                used.add(g); key[ch] = g; break
    start = rng.randrange(len(latin) // 3)
    units, n = [], 0
    for w in latin[start:] + latin[:start]:
        for ch in w:
            units.append(key[ch]); n += len(key[ch])
        if n > total * 1.2:
            break
    return units


def copy_stream(seed):
    words = C.flat(C.self_copy(B_shape_words, seed))
    units = [tuple(glyphs(w)) for w in words]
    while sum(map(len, units)) < total * 1.2:
        units += units[: len(units) // 4]
    return units


B_shape_words = [[len(words) for (words, g, _) in p["lines"]] for p in B]


def cut(units, rng):
    signs, ends = [], set()
    for u in units:
        signs.extend(u); ends.add(len(signs))
    pages, at = [], 0
    for page in B_lines:
        lines = []
        for n, np_ in page:
            if cut_kind == "any":
                stop = at + n
            else:                                  # nearest unit end to the target
                cands = [e for e in range(at + 1, at + 3 * n + 4) if e in ends]
                stop = min(cands, key=lambda e: abs(e - at - n)) if cands else at + n
            lines.append((signs[at:stop], np_))
            at = stop
        pages.append(lines)
    return pages


def respace(pages, table, rng):
    out = []
    for page in pages:
        lines = []
        for signs, np_ in page:
            words, cur = [], [signs[0]]
            for a, b in zip(signs, signs[1:]):
                if rng.random() < table.get((a, b), overall):
                    words.append("".join(cur)); cur = [b]
                else:
                    cur.append(b)
            words.append("".join(cur))
            lines.append((words, ["."] * (len(words) - 1), np_))
        out.append(dict(name="", language="B", section="", hand="", lines=lines))
    return out


def measure_fake(pages, rng):
    T = Text(pages, "glyph")
    r = {}
    for nm, fn, kind in [("join", m_join, "page"), ("le", m_le, "page"), ("endings", m_endings, "page")]:
        v = fn(T, T.tok)
        b = np.mean([fn(T, T.shuffled(T.group(kind), rng)) for _ in range(NSH)])
        r[nm] = (v, v - b)
    v = m_split(T, T.tok)
    r["split"] = (v, v - np.mean([m_split(T, T.shuffled(T.group("page"), rng)) for _ in range(5)]))
    r["space"] = (m_space(T.places), 0.0)
    r["words"] = (len(T.tok), 0)
    r["le/join"] = (r["le"][0] / r["join"][0], r["le"][1] / r["join"][1] if r["join"][1] else np.nan)
    return r


t0 = time.time()
rows = []
for f in range(NF):
    seed = 1000 + f
    rng = random.Random(seed)
    nrng = np.random.default_rng(seed)
    units = cipher_stream(seed) if stream_kind == "cipher" else copy_stream(seed)
    table = learned if table_kind == "learned" else random_table(rng)
    pages = respace(cut(units, rng), table, rng)
    rows.append(measure_fake(pages, nrng))
keys = ["words", "join", "le", "le/join", "split", "endings", "space"]
print(f"{stream_kind}/{table_kind}/{cut_kind} n={NF}")
for k in keys:
    raw = np.array([r[k][0] for r in rows]); ex = np.array([r[k][1] for r in rows])
    print(f"  {k:8s} raw {raw.min():.4f}..{raw.max():.4f} (mean {raw.mean():.4f})  "
          f"excess {np.nanmin(ex):+.4f}..{np.nanmax(ex):+.4f} (mean {np.nanmean(ex):+.4f})")
print("secs", round(time.time() - t0), flush=True)
