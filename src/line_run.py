"""Round 9: fit the line maker on the first half, then score it in full.

    python src/line_run.py fit B            search four numbers on the first half (quick loss, wide fit)
    python src/line_run.py full explore B   the frozen setting, every measure, first half
    python src/line_run.py full check B     the same on the second half: only after the guess is published
Add "2" at the end for version 2 of the maker (line_make2.py); its files are named line2_*.
"""
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import line_make as lm
import line_make2
import measures as m
import verbose_run as vr
from loader import glyphs
from period_common import book_text

OUT = vr.RESULTS
DRAWS, LOCAL = 160, 80
REASON = "round 9 line maker: frozen setting scored once on the second half"
TAG = "line"


def draw2(rng):
    return {"p_chain": round(rng.uniform(0, 0.8), 3), "p_reuse": round(rng.uniform(0, 0.5), 3),
            "p_above": round(rng.uniform(0, 0.25), 3), "p_recent": round(rng.uniform(0, 0.25), 3),
            "p_change": round(rng.uniform(0.2, 1), 3), "p_split": round(rng.uniform(0, 0.25), 3),
            "gamma": round(rng.uniform(0, 3), 2), "k": rng.choice([2, 4, 8, 16])}


TOPS = {"p_chain": 0.95, "p_reuse": 0.7, "p_above": 0.4, "p_recent": 0.4, "p_change": 1.0, "p_split": 0.4, "gamma": 4}


def near2(s, rng):
    t = dict(s)
    key = rng.choice(list(TOPS) + ["k"])
    if key == "k":
        t["k"] = rng.choice([2, 4, 8, 16])
    else:
        t[key] = round(min(TOPS[key], max(0.0, t[key] + rng.gauss(0, 0.12 * TOPS[key]))), 3)
    return t


def draw3(rng):
    return {"p_chain": round(rng.uniform(0, 0.5), 3), "p_same": round(rng.uniform(0, 0.3), 3),
            "p_up": round(rng.uniform(0, 0.3), 3), "p_near": round(rng.uniform(0, 0.2), 3),
            "p_reuse": round(rng.uniform(0, 0.5), 3), "p_split": round(rng.uniform(0, 0.1), 3),
            "gamma": round(rng.uniform(0, 3), 2), "k": rng.choice([2, 4, 8, 16])}


TOPS3 = {"p_chain": 0.9, "p_same": 0.5, "p_up": 0.5, "p_near": 0.4, "p_reuse": 0.7, "p_split": 0.3, "gamma": 4}
EXTRA = None                                             # version 3 adds two reuse numbers to the fit
EXTRA_SCALE = {"line above": 0.01, "comes back": 0.006}


def near3(s, rng):
    t = dict(s)
    key = rng.choice(list(TOPS3) + ["k"])
    if key == "k":
        t["k"] = rng.choice([2, 4, 8, 16])
    else:
        t[key] = round(min(TOPS3[key], max(0.0, t[key] + rng.gauss(0, 0.12 * TOPS3[key]))), 3)
    return t


def draw4(rng):
    return {"alpha": round(100 * 15 ** rng.random(), 1), "d": round(rng.uniform(0.3, 0.95), 3),
            "local": round(rng.uniform(0, 2), 3), "p_edit": round(rng.uniform(0, 0.8), 3),
            "p_chain": round(rng.uniform(0, 0.7), 3), "p_split": round(rng.uniform(0, 0.1), 3),
            "gamma": round(rng.uniform(0, 3), 2), "k": rng.choice([2, 4, 8, 16])}


TOPS4 = {"alpha": 2500, "d": 0.99, "local": 3, "p_edit": 0.95, "p_chain": 0.9, "p_split": 0.3, "gamma": 4}


def near4(s, rng):
    t = dict(s)
    key = rng.choice(list(TOPS4) + ["k"])
    if key == "k":
        t["k"] = rng.choice([2, 4, 8, 16])
    else:
        t[key] = round(min(TOPS4[key], max(0.0, t[key] + rng.gauss(0, 0.1 * TOPS4[key]))), 3)
    return t


def draw(rng):
    return {"p_chain": round(rng.uniform(0, 0.6), 3), "p_reuse": round(rng.uniform(0, 0.7), 3),
            "p_copy": round(rng.uniform(0, 0.3), 3), "gamma": round(rng.uniform(0, 3), 2), "k": rng.choice([2, 4, 8, 16])}


def near(s, rng):
    t = dict(s)
    key = rng.choice(["p_chain", "p_reuse", "p_copy", "gamma", "k"])
    if key == "k":
        t["k"] = rng.choice([2, 4, 8, 16])
    else:
        top = {"p_chain": 0.9, "p_reuse": 0.85, "p_copy": 0.5, "gamma": 4}[key]
        t[key] = round(min(top, max(0.0, t[key] + rng.gauss(0, 0.12 * top))), 3)
    return t


def fit(language):
    side = vr.Side("explore", language)
    L = lm.learn(side.pages)
    target = vr.quick_text(m.from_manuscript(side.pages, glyphs))
    global EXTRA
    if TAG in ("line3", "line4"):
        EXTRA = lm.reuse(side.lines)
        print("reuse target", EXTRA)
    rng = random.Random(20261229)
    tries = []

    def one(s, i):
        text = lm.make(s, L, L["shape"], seed=1000 + i)
        got = vr.quick(text)
        ls = {f: vr.loss(got, target, f) for f in vr.FITS}
        if EXTRA:
            r = lm.reuse(text)
            got = dict(got, **r)
            ls["wide"] += sum(((r[k] - EXTRA[k]) / EXTRA_SCALE[k]) ** 2 for k in EXTRA)
        tries.append({"setting": s, "quick": got, "loss": ls})

    t = time.time()
    for i in range(DRAWS):
        one(draw(rng), i)
    for i in range(LOCAL):
        best = sorted(tries, key=lambda x: x["loss"]["wide"])[:10]
        one(near(best[i % 10]["setting"], rng), DRAWS + i)
    best = min(tries, key=lambda x: x["loss"]["wide"])
    quart = [round(float(q), 2) for q in np.quantile([x["loss"]["wide"] for x in tries], [0, 0.25, 0.5, 0.75])]
    out = {"language": language, "target": target, "best": best, "tries": len(tries), "loss quartiles (wide)": quart,
           "counted off the first half": {k: L[k] if not isinstance(L[k], tuple) else L[k][0]
                                          for k in ("first line p", "f share", "end m", "para", "line")}}
    (OUT / f"{TAG}_fit_{language}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("target", {k: round(v, 3) for k, v in target.items()})
    print("best  ", {k: round(v, 3) for k, v in best["quick"].items()}, best["setting"], "loss", best["loss"], quart,
          f"{time.time() - t:.0f}s")


def full(stage, language):
    explore = vr.Side("explore", language)
    L = lm.learn(explore.pages)
    setting = json.loads((OUT / f"{TAG}_fit_{language}.json").read_text(encoding="utf-8"))["best"]["setting"]
    if stage == "explore":
        side = explore
    else:
        pages = [p for p in vr.load_half("check", REASON) if p.language == language
                 and any(l.kind[0] == "P" and l.words for l in p.lines)]
        side = vr.Side("check", language, pages)
    shape = [[(s, len(ws)) for s, ws in pg] for pg in lm.page_rows(side.pages)]
    book = json.loads((OUT / f"verbose_full_{stage}_{language}.json").read_text(encoding="utf-8"))["book"]
    like = book_text(side.pages, language)
    base = 60000 if stage == "explore" else 95000
    texts = [lm.make(setting, L, shape, seed=base + s) for s in range(vr.SEEDS)]
    entry = {"texts": [vr.full_text(p, seed=s) for s, p in enumerate(texts)],
             "slot order": vr.slot_score(texts[0], splits=1),
             "period": vr.period_check(texts[0], like, seed=base)}
    hits = vr.hits_of(entry, book)
    rows = {}
    for k in hits:
        if k in ("slot order", "period"):
            continue
        v = [x[k] for x in entry["texts"]]
        rows[k] = {"book": round(book[k]["value"], 4), "book range": [round(book[k]["low"], 4), round(book[k]["high"], 4)],
                   "made, low to high": [round(float(np.nanmin(v)), 4), round(float(np.nanmax(v)), 4)], "hit": hits[k]}
    rows["slot order"] = {"book": book["slot order"], "made": entry["slot order"], "hit": hits["slot order"]}
    rows["period"] = {"made flagged": entry["period"]["flagged"], "hit": hits["period"]}
    hard = {k: hits[k] for k in vr.HARD}
    out = {"stage": stage, "language": language, "setting": setting, "measures": rows,
           "hard hit of 7": int(sum(bool(v) for v in hard.values())), "hard": hard,
           "all hit": int(sum(bool(v) for v in hits.values())), "all measured": len(hits)}
    (OUT / f"{TAG}_full_{stage}_{language}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, r in rows.items():
        print(f"{vr.PLAIN_NAMES.get(k, k):46} {'HIT ' if r['hit'] else 'miss'} {json.dumps({a: b for a, b in r.items() if a != 'hit'})}")
    print("hard:", out["hard hit of 7"], "of 7 |", "all:", out["all hit"], "of", out["all measured"])


if __name__ == "__main__":
    if sys.argv[-1] == "2":
        sys.argv.pop()
        lm, TAG, draw, near, DRAWS, LOCAL = line_make2, "line2", draw2, near2, 300, 150
        REASON = "round 9 line maker version 2: frozen setting scored once on the second half"
    if sys.argv[-1] == "3":
        sys.argv.pop()
        import line_make3
        lm, TAG, draw, near, DRAWS, LOCAL = line_make3, "line3", draw3, near3, 700, 500
        REASON = "line maker version 3 (after the second blind reading): frozen setting scored once on the second half"
    if sys.argv[-1] == "4":
        sys.argv.pop()
        import line_make4
        lm, TAG, draw, near, DRAWS, LOCAL = line_make4, "line4", draw4, near4, 500, 400
        REASON = "line maker version 4 (round 11 design): frozen setting scored once on the second half"
    if sys.argv[1] == "fit":
        fit(sys.argv[2])
    else:
        full(sys.argv[2], sys.argv[3])
