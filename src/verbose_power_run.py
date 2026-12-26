"""Round 7, test 3: can the many-spellings search find a cipher we planted ourselves?

VERBOSE.md calls the many-spellings cipher "dead as built": the best of 800 settings reaches 1 of the
seven hard measures in Currier B. That verdict only means something if the same search and the same
hit rule WOULD succeed when the text really is such a cipher. So here a text made by a known cipher
setting stands in for the book (same layout as the first half of Currier B), and we run:

  truth : the planted setting itself, with new seeds and another part of the plain text, scored by
          the same hit rule against the planted text's own ranges  -> how strict is the rule?
  search: the same search (400 chance draws, then 2 rounds of 100 small changes for each of 2 fits),
          with fresh draws that have never seen the plant -> does it get back to the plant?

    python -I src/verbose_power_run.py
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verbose_make as vm
import verbose_run as vr
from period_common import book_text

OUT = vr.RESULTS / "verbose_power.json"
HARD5 = ["M3", "line-end tie", "M6", "M10", "M8"]


def plants():
    best = json.loads((vr.RESULTS / "verbose_search_B.json").read_text(encoding="utf-8"))
    near = dict(best["makers"]["cipher"]["best"]["narrow"][0]["setting"], key=424242, index=900001)
    return [("nearest to the book (the search's best B setting, new key)", near),
            ("counter by word, 8 spellings, letter pieces, Italian", vm.draw("cipher", 1, tag="plant")),
            ("counter by line, 2 spellings, whole words, Latin", vm.draw("cipher", 0, tag="plant"))]


def ranges(pages, groups=8):
    """The planted text's own value and range for every number: leave one group of pages out."""
    value = vr.full_text(pages)
    left = [vr.full_text([p for i, p in enumerate(pages) if i % groups != g]) for g in range(groups)]
    out = {}
    for k in value:
        v = np.array([x[k] for x in left], dtype=float)
        v = v[~np.isnan(v)]
        se = float(np.sqrt((len(v) - 1) / len(v) * ((v - v.mean()) ** 2).sum())) if len(v) > 1 else float("nan")
        out[k] = {"value": value[k], "low": value[k] - 1.96 * se, "high": value[k] + 1.96 * se}
    out["slot order"] = vr.slot_score(pages, splits=2)
    return out


def score(setting, stuff, shape, like, book, plant_flagged, seed0):
    """Five texts of a setting against the planted text's ranges: the seven hard measures."""
    texts = [vm.make(setting, stuff, shape, seed=seed0 + s) for s in range(vr.SEEDS)]
    texts = [t for t in texts if t is not None]
    if not texts:
        return None
    entry = {"texts": [vr.full_text(p, seed=s) for s, p in enumerate(texts)],
             "slot order": vr.slot_score(texts[0], splits=1)}
    hits = {}
    for k in HARD5:
        v = np.array([x[k] for x in entry["texts"]], dtype=float)
        v = v[~np.isnan(v)]
        hits[k] = bool(len(v)) and vr.overlap(float(v.min()), float(v.max()), book[k]["low"], book[k]["high"])
    s = entry["slot order"]
    hits["slot order"] = vr.overlap(s["low"], s["high"], book["slot order"]["low"], book["slot order"]["high"])
    flagged = vr.period_check(texts[0], like, seed=seed0)["flagged"]
    hits["period"] = flagged == plant_flagged          # same answer from the period finder as the plant
    return {"hits": hits, "hard hit of 7": int(sum(hits.values())),
            "middle": {k: round(float(np.nanmedian([x[k] for x in entry["texts"]])), 4) for k in HARD5 + ["M1", "length"]}}


def search(target, stuff, shape, tag):
    tries, failed = [], 0

    def one(setting):
        nonlocal failed
        pages = vm.make(setting, stuff, shape, seed=1000 + setting["index"])
        if pages is None:
            failed += 1
            return
        got = vr.quick(pages)
        tries.append({"setting": setting, "quick": got, "loss": {f: vr.loss(got, target, f) for f in vr.FITS}})

    for i in range(vr.DRAWS):
        one(vm.draw("cipher", i, tag=f"power-{tag}"))
    index = vr.DRAWS
    for fit in vr.FITS:
        for rnd in range(vr.ROUNDS):
            parents = sorted(tries, key=lambda x: x["loss"][fit])[:vr.PARENTS]
            for j in range(vr.PER_ROUND):
                one(vm.change(parents[j % len(parents)]["setting"], index, f"{fit}-{rnd}-power-{tag}"))
                index += 1
    best = {fit: min(tries, key=lambda x: x["loss"][fit]) for fit in vr.FITS}
    quart = {fit: [round(float(q), 2) for q in np.quantile([x["loss"][fit] for x in tries], [0, 0.25, 0.5, 0.75])]
             for fit in vr.FITS}
    return best, quart, failed


def main():
    side = vr.Side("explore", "B")
    stuff, shape = side.stuff(), side.shape
    like = book_text(side.pages, "B")
    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"plants": {}}
    for n, (name, setting) in enumerate(plants()):
        if name in out["plants"]:
            continue
        t = time.time()
        planted = vm.make(setting, stuff, shape, seed=777000 + n, stage="check")
        if planted is None:
            out["plants"][name] = {"made": False}
            continue
        target = vr.quick(planted)
        book = ranges(planted)
        plant_flagged = vr.period_check(planted, like, seed=555 + n)["flagged"]
        truth = score(setting, stuff, shape, like, book, plant_flagged, seed0=880000 + 100 * n)
        print(name, "| truth hits", truth["hard hit of 7"], truth["hits"], f"({time.time() - t:.0f}s)", flush=True)
        best, quart, failed = search(target, stuff, shape, tag=str(n))
        found = {}
        for fit, b in best.items():
            sc = score(b["setting"], stuff, shape, like, book, plant_flagged, seed0=990000 + 100 * n)
            same = {k: b["setting"].get(k) == setting.get(k) for k in ("rule", "K", "unit", "book", "tables")}
            found[fit] = {"loss": round(b["loss"][fit], 2), "setting": b["setting"], "same as plant": same, **(sc or {})}
            print(name, "| search", fit, "loss", found[fit]["loss"], "hits", sc and sc["hard hit of 7"], same, flush=True)
        out["plants"][name] = {"made": True, "setting": setting, "target": target, "period flagged": plant_flagged,
                               "truth": truth, "search best": found, "search loss quartiles": quart,
                               "search could not make": failed, "seconds": round(time.time() - t)}
        OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("[wrote results/verbose_power.json]")


if __name__ == "__main__":
    main()
