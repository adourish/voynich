"""Follow-up 11: the many-spellings cipher and the number code, searched, frozen and scored. One step at a time.

    python src/verbose_run.py keys             # step 1, made-up signs only: does a changing-length step hide a counter?
    python src/verbose_run.py search B         # 800 settings a maker, fitted on the first half (also: A)
    python src/verbose_run.py full explore B   # the frozen settings measured in full on the first half
    python src/verbose_run.py full check B     # the same on the second half; only once the claims are committed
    python src/verbose_run.py report explore   # hits and misses, both Currier languages

Fitting uses the first half only. Narrow fit: letters, signs in a word, words seen once, the tie. Wide fit: those
and split words and near copies. Everything else is never fitted. The held-back leaves are never loaded: only
loader.load() is used, and each half is picked by leaf name from data/tie_split.json.
"""
import csv
import datetime
import json
import subprocess
import sys
import time

import numpy as np

import controls as c
import measures as m
import numbers_tests as nt
import tie_makers as tmk
import verbose_make as vm
from loader import ROOT, glyphs, held_back_leaves, load
from make_compare_texts import read
from period_common import Coded, book_text, made_text, scan
from tie import Tokens

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
CHECK_LOG = ROOT / "logs/verbose_check_half_access.log"
MARKER = "Follow-up 11 claims, written before the second half was touched"

DRAWS, ROUNDS, PER_ROUND, PARENTS = 400, 2, 100, 20
KEEP, SEEDS, SCANNED = 10, 5, 3
FITS = {"narrow": ["M1", "length", "M8", "M3"], "wide": ["M1", "length", "M8", "M3", "M6", "M10"]}
SCALE = {"M1": 0.1, "length": 0.4, "M8": 0.07, "M3": 0.03, "M6": 0.03, "M10": 0.015}
HARD = ["M3", "line-end tie", "M6", "M10", "M8", "slot order", "period"]
OTHER = ["M2", "M4", "M5", "M7", "M9", "two away", "biggest pair", "whole first word"]
TEN = list(m.NAMES)
PERIOD_MARK = 0.0125
PLAIN_NAMES = {"M1": "letters (M1)", "M2": "word order (M2)", "M3": "the tie (M3)",
               "M4": "share of the tie left at line ends (M4)", "M5": "space rule (M5)", "M6": "split words (M6)",
               "M7": "endings of neighbours (M7)", "M8": "words seen once (M8)", "M9": "pairs come back (M9)",
               "M10": "near copies (M10)", "length": "signs in a word", "line-end tie": "tie across line ends, bits",
               "two away": "tie two words away", "biggest pair": "share of the tie in its biggest pair",
               "whole first word": "what the whole first word adds", "slot order": "slot order score",
               "period": "period finder"}


# ---------- the two halves ----------

def load_half(which, reason=None):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 11 claims are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load() if p.leaf in keep]


class Side:
    """Paragraph text of one Currier language in one half."""

    def __init__(self, which, language, pages=None):
        if pages is None:
            reason = "follow-up 11: frozen settings scored once on the second half" if which == "check" else None
            pages = [p for p in load_half(which, reason) if p.language == language
                     and any(l.kind[0] == "P" and l.words for l in p.lines)]
        self.which, self.language, self.pages = which, language, pages
        self.tokens = Tokens(pages, language)
        self.lines = [[l.words for l in p.lines if l.kind[0] == "P" and l.words] for p in pages]
        self.shape = [[len(w) for w in page] for page in self.lines]

    def without(self, group, groups=8):
        return Side(self.which, self.language, [p for i, p in enumerate(self.pages) if i % groups != group])

    def stuff(self):
        t = self.tokens
        return vm.book_stuff(t.spell, np.bincount(t.word, minlength=len(t.vocab)))


# ---------- measuring ----------

def quick_text(t, seed=0):
    """The six numbers a fit may use, from a frozen-measures Text."""
    rng = np.random.default_rng(seed)
    w = t.word
    tie = t.raw_m3(w) - float(np.mean([t.raw_m3(t.shuffle_page(rng)) for _ in range(5)]))
    split = t.raw_m6(w) - float(np.mean([t.raw_m6(t.shuffle_page(rng)) for _ in range(3)]))
    near = t.raw_m10(w) - float(np.mean([t.raw_m10(t.shuffle_all(rng)) for _ in range(3)]))
    length = float(sum(len(s) * f for s, f in zip(t.spell, t.freq)) / t.n)
    return {"M1": t.m1(), "length": length, "M8": t.m8(), "M3": float(tie), "M6": float(split), "M10": float(near)}


def quick(pages, signs=glyphs):
    return quick_text(m.from_words(pages, signs))


def loss(got, target, fit):
    return float(sum(((got[k] - target[k]) / SCALE[k]) ** 2 for k in FITS[fit]))


def _join(frozen, extra):
    out = {k: frozen[k] for k in TEN}
    out.update({"length": extra["word length"], "line-end tie": extra["tie across line ends (bits)"],
                "two away": extra["tie two words away"], "biggest pair": extra["share of the tie in its biggest pair"],
                "whole first word": extra["extra from the whole first word"]})
    return {k: float(v) for k, v in out.items()}


def full_text(pages, seed=0):
    """Every number but the slot order and the period, for a made text (pages -> lines -> words)."""
    frozen = m.measure_all(m.from_words(pages, glyphs), n=30, seed=seed)
    return _join(frozen, tmk.numbers(pages=pages, n=30, seed=seed))


def full_book(side, seed=0):
    half = object.__new__(tmk.Half)
    half.pages, half.tokens = side.pages, side.tokens
    frozen = m.measure_all(m.from_manuscript(side.pages, glyphs), n=30, seed=seed)
    return _join(frozen, tmk.numbers(half=half, n=30, seed=seed))


def book_with_ranges(side, groups=8):
    value = full_book(side)
    left = [full_book(side.without(g, groups)) for g in range(groups)]
    out = {}
    for k in value:
        v = np.array([x[k] for x in left], dtype=float)
        v = v[~np.isnan(v)]
        se = float(np.sqrt((len(v) - 1) / len(v) * ((v - v.mean()) ** 2).sum())) if len(v) > 1 else float("nan")
        out[k] = {"value": value[k], "low": value[k] - 1.96 * se, "high": value[k] + 1.96 * se}
    return out


def slot_score(pages, splits):
    a = nt.Arrays(pages, glyphs)
    got = nt.slot_test(a.spell, a.freq, splits=splits)["plain"]
    return {"value": got["gain, same lengths"], "low": got["gain, lowest fold"], "high": got["gain, highest fold"]}


def period_check(pages, like, seed, signs=glyphs, shuffles=200):
    r = scan(Coded(made_text(pages, like), signs), shuffles=shuffles, seed=seed)
    chance = {k: r["methods"][k]["chance"] for k in ("comb", "pooled", "Fourier")}
    name, v = max(((n, v) for n, v in r["views"].items() if v["method"] in ("comb", "pooled")),
                  key=lambda kv: kv[1]["best z"])
    return {"chance": chance, "flagged": min(chance.values()) <= PERIOD_MARK,
            "flagged by": [k for k, x in chance.items() if x <= PERIOD_MARK],
            "top comb or columns": f"{name} = {v['best']}", "its z": round(v["best z"], 1),
            "biggest Kasiski z": round(r["methods"]["Kasiski"]["biggest z"], 1)}


def save(path, thing):
    path.write_text(json.dumps(thing, indent=1) + "\n", encoding="utf-8", newline="\n")


# ---------- step 1: does a changing-length step hide a counter key? (made-up signs, the book's layout only) ----------

def run_keys():
    like = book_text(load_half("explore"), "B")
    shape = [[len(w) for w, _ in p["lines"]] for p in like]
    signs_many = [chr(0x4E00 + i) for i in range(260)]            # enough single signs for 8 spellings of 26 letters
    lengths = {"1 sign": [1, 0, 0, 0], "1 to 2 signs": [1, 1, 0, 0], "1 to 4 signs": [1, 1, 1, 1]}
    plan = [(rule, k, name) for rule in ("count letter", "count word", "count line") for k in vm.KS for name in lengths]
    plan += [("cards", 4, "1 to 4 signs"), ("last sign", 4, "1 to 4 signs"), ("cards", 4, "1 sign")]
    path = RESULTS / "verbose_keys.json"
    out = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for n, (rule, k, name) in enumerate(plan):
        label = f"{rule} | K {k} | {name}"
        if label in out:
            continue
        if name == "1 sign":
            pool = [((s,), 1) for s in signs_many]
            stuff = {"pools": {x: pool for x in ("start", "end", "any", "whole")}}
        else:
            pools, _ = vm.abstract_pools(1, top=500)
            stuff = {"pools": pools}
        setting = {"maker": "cipher", "index": n, "book": "latin_1484_travel", "unit": "words", "single": 0.5,
                   "K": k, "rule": rule, "odds": "flat", "tables": "one", "weights": lengths[name],
                   "by_count": False, "family": 0.0, "key": 100 + n}
        pages = vm.make_cipher(setting, stuff, shape, seed=n)
        if pages is None:
            out[label] = {"made": False}
        else:
            t = time.time()
            got = period_check(pages, like, seed=n, signs=list)
            got.update({"made": True, "rule": rule, "K": k, "groups": name,
                        "mean signs a letter": round(sum(len(w) for p in pages for l in p for w in l)
                                                     / sum(len(u) for u in _units(setting, stuff, shape, n)), 2)})
            out[label] = got
            print(f"{label:45s} flagged {got['flagged']!s:5} by {got['flagged by']} top {got['top comb or columns']} "
                  f"(z {got['its z']}) ({time.time() - t:.0f}s)", flush=True)
        save(path, out)
    return out


def _units(setting, stuff, shape, seed):
    tell = {}
    vm.make_cipher(setting, stuff, shape, seed=seed, tell=tell)
    return tell["units"]


# ---------- the search (first half only) ----------

def run_search(language):
    side = Side("explore", language)
    stuff = side.stuff()
    target = quick_text(m.from_manuscript(side.pages, glyphs))
    print(language, "target", {k: round(v, 3) for k, v in target.items()}, "row", " ".join(stuff["row"]), flush=True)
    out = {"language": language, "target": target, "row": stuff["row"], "words": int(side.tokens.n),
           "scale": SCALE, "fits": FITS, "makers": {}}
    rows = []
    for maker in ("cipher", "number"):
        tries, failed = [], 0

        def one(setting, tag):
            nonlocal failed
            pages = vm.make(setting, stuff, side.shape, seed=1000 + setting["index"])
            if pages is None:
                failed += 1
                rows.append({"maker": maker, "tag": tag, **_flat(setting), "made": "no"})
                return
            got = quick(pages)
            entry = {"setting": setting, "tag": tag, "quick": got,
                     "loss": {fit: loss(got, target, fit) for fit in FITS}}
            tries.append(entry)
            rows.append({"maker": maker, "tag": tag, **_flat(setting), "made": "yes",
                         **{k: round(v, 4) for k, v in got.items()},
                         **{f"loss {fit}": round(entry["loss"][fit], 2) for fit in FITS}})

        t = time.time()
        for i in range(DRAWS):
            one(vm.draw(maker, i), "draw")
        print(language, maker, "draws done", len(tries), "made,", failed, "not made", f"({time.time() - t:.0f}s)",
              {fit: round(min(x["loss"][fit] for x in tries), 2) for fit in FITS}, flush=True)
        index = DRAWS
        for fit in FITS:
            for rnd in range(ROUNDS):
                parents = sorted(tries, key=lambda x: x["loss"][fit])[:PARENTS]
                for j in range(PER_ROUND):
                    one(vm.change(parents[j % len(parents)]["setting"], index, f"{fit}-{rnd}-{language}"),
                        f"{fit} round {rnd + 1}")
                    index += 1
                print(language, maker, fit, "round", rnd + 1, "best", round(min(x["loss"][fit] for x in tries), 2),
                      flush=True)
        best = {}
        for fit in FITS:
            seen, kept = set(), []
            for x in sorted(tries, key=lambda x: x["loss"][fit]):
                mark = json.dumps({k: v for k, v in x["setting"].items() if k != "index"}, sort_keys=True)
                if mark not in seen:
                    seen.add(mark)
                    kept.append({"setting": x["setting"], "tag": x["tag"], "loss": round(x["loss"][fit], 3),
                                 "quick": {k: round(v, 4) for k, v in x["quick"].items()}})
                if len(kept) == KEEP:
                    break
            best[fit] = kept
        cells = {}
        for x in tries:
            cell = cells.setdefault(f"{x['setting']['rule']} | K {x['setting']['K']}",
                                    {"made": 0, "best narrow": 1e9, "best wide": 1e9})
            cell["made"] += 1
            for fit in FITS:
                cell[f"best {fit}"] = round(min(cell[f"best {fit}"], x["loss"][fit]), 2)
        out["makers"][maker] = {
            "settings tried": index, "could not make a text": failed, "best": best, "by rule and K": cells,
            "loss, quartiles": {fit: [round(float(q), 1) for q in
                                      np.quantile([x["loss"][fit] for x in tries], [0, 0.25, 0.5, 0.75])]
                                for fit in FITS}}
        save(RESULTS / f"verbose_search_{language}.json", out)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(RESULTS / f"verbose_tries_{language}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return out


def _flat(setting):
    return {k: (" ".join(map(str, v)) if isinstance(v, list) else v) for k, v in setting.items() if k != "maker"}


# ---------- the frozen settings, measured in full ----------

def sample_words():
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    return [w for l in text.splitlines() if l.strip() and not l.startswith("#") for w in l.split()]


def run_full(stage, language):
    explore = Side("explore", language)
    stuff = explore.stuff()
    side = explore if stage == "explore" else Side("check", language)
    like = book_text(side.pages, language)
    assert [[len(w) for w, _ in p["lines"]] for p in like] == side.shape
    search = json.loads((RESULTS / f"verbose_search_{language}.json").read_text(encoding="utf-8"))
    path = RESULTS / f"verbose_full_{stage}_{language}.json"
    out = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    base = 50000 if stage == "explore" else 90000
    if "book" not in out:
        out["book"] = book_with_ranges(side)
        out["book"]["slot order"] = slot_score(side.lines, splits=2)
        out["words"] = int(side.tokens.n)
        save(path, out)
        print(stage, language, "book", {k: round(v["value"], 3) for k, v in out["book"].items()}, flush=True)
    if "references" not in out:
        size = side.tokens.n
        sample = sample_words()
        latin = vm.plain_words("latin_1484_travel", stage)[:size]
        refs = {"published copy-and-change sample": [c.pour(sample[:size] if stage == "explore" else sample[-size:],
                                                            side.shape)],
                "one-spelling cipher of Latin (step 2)": [c.pour(c.verbose(latin, s)[0], side.shape)
                                                          for s in ((1, 2, 3) if stage == "explore" else (4, 5, 6))]}
        out["references"] = {}
        for name, texts in refs.items():
            signs = glyphs if name.startswith("published") else list
            rows = [_join(m.measure_all(m.from_words(t, signs), n=30, seed=i),
                          tmk.numbers(pages=t, n=30, seed=i)) if signs is glyphs else _reference(t, i)
                    for i, t in enumerate(texts)]
            a = nt.Arrays(texts[0], signs)
            got = nt.slot_test(a.spell, a.freq, splits=1)["plain"]
            out["references"][name] = {"texts": rows, "slot order": {"value": got["gain, same lengths"],
                                                                     "low": got["gain, lowest fold"],
                                                                     "high": got["gain, highest fold"]}}
        save(path, out)
    for cell_n, (maker, fit) in enumerate((mk, ft) for mk in ("cipher", "number") for ft in FITS):
        name = f"{maker} | {fit}"
        cell = out.setdefault(name, [])
        for rank, b in enumerate(search["makers"][maker]["best"][fit]):
            if rank < len(cell):
                continue
            t = time.time()
            setting = b["setting"]
            texts = [vm.make(setting, stuff, side.shape, seed=base + 1000 * cell_n + 10 * rank + s, stage=stage)
                     for s in range(SEEDS)]
            entry = {"setting": setting, "loss on the first half": b["loss"],
                     "texts": [full_text(p, seed=s) for s, p in enumerate(texts)],
                     "slot order": slot_score(texts[0], splits=1)}
            if rank < SCANNED:
                entry["period"] = period_check(texts[0], like, seed=base + cell_n * 10 + rank)
            cell.append(entry)
            save(path, out)
            mid = {k: round(float(np.nanmedian([x[k] for x in entry["texts"]])), 3) for k in ("M1", "length", "M3", "M6", "M8", "M10")}
            print(stage, language, name, rank, setting["rule"], "K", setting["K"], mid,
                  "slot", round(entry["slot order"]["value"], 2),
                  "period", entry.get("period", {}).get("flagged", "-"), f"({time.time() - t:.0f}s)", flush=True)
    return out


def _reference(pages, seed):
    """A text whose signs are single characters (the step 2 cipher): measured with one character a sign."""
    frozen = m.measure_all(m.from_words(pages), n=30, seed=seed)
    t = Tokens(rows=[(p, line, None, False, None) for p, page in enumerate(pages) for line in page], signs=list)
    out = {k: float(frozen[k]) for k in TEN}
    out["length"] = float(np.mean([len(t.spell[w]) for w in t.word]))
    for k in ("line-end tie", "two away", "biggest pair", "whole first word"):
        out[k] = float("nan")
    return out


def scan_more(stage, language, name, rank):
    """A period scan for a frozen setting below the 3 best (used only if it hits the other six hard ones)."""
    explore = Side("explore", language)
    stuff = explore.stuff()
    side = explore if stage == "explore" else Side("check", language)
    like = book_text(side.pages, language)
    path = RESULTS / f"verbose_full_{stage}_{language}.json"
    out = json.loads(path.read_text(encoding="utf-8"))
    entry = out[name][rank]
    if "period" not in entry:
        cell_n = [f"{mk} | {ft}" for mk in ("cipher", "number") for ft in FITS].index(name)
        base = 50000 if stage == "explore" else 90000
        pages = vm.make(entry["setting"], stuff, side.shape, seed=base + 1000 * cell_n + 10 * rank, stage=stage)
        entry["period"] = period_check(pages, like, seed=base + cell_n * 10 + rank)
        entry["period"]["scanned after the first report"] = True
        save(path, out)
    return entry["period"]


# ---------- hits and misses ----------

def overlap(a_low, a_high, b_low, b_high):
    if any(x != x for x in (a_low, a_high, b_low, b_high)):
        return False
    return a_low <= b_high and b_low <= a_high


def hits_of(entry, book):
    """measure -> True, False or None (not measured) for one frozen setting."""
    out = {}
    for k in TEN + ["length", "line-end tie", "two away", "biggest pair", "whole first word"]:
        v = np.array([x[k] for x in entry["texts"]], dtype=float)
        v = v[~np.isnan(v)]
        out[k] = bool(len(v)) and overlap(float(v.min()), float(v.max()), book[k]["low"], book[k]["high"])
    s = entry["slot order"]
    out["slot order"] = overlap(s["low"], s["high"], book["slot order"]["low"], book["slot order"]["high"])
    out["period"] = (not entry["period"]["flagged"]) if "period" in entry else None
    return out


def run_report(stage):
    report = {}
    for language in "AB":
        path = RESULTS / f"verbose_full_{stage}_{language}.json"
        if not path.exists():
            continue
        full = json.loads(path.read_text(encoding="utf-8"))
        book = full["book"]
        search = json.loads((RESULTS / f"verbose_search_{language}.json").read_text(encoding="utf-8"))
        rep = report.setdefault(language, {"book": {k: [round(v["value"], 4), round(v["low"], 4), round(v["high"], 4)]
                                                    for k, v in book.items()}, "cells": {}})
        print(f"\n== {stage}, Currier {language}. The book: " +
              ", ".join(f"{k} {v['value']:.3f} ({v['low']:.3f} to {v['high']:.3f})" for k, v in book.items()))
        for name in [f"{mk} | {ft}" for mk in ("cipher", "number") for ft in FITS]:
            if name not in full:
                continue
            fit = name.split(" | ")[1]
            never = [k for k in HARD + OTHER if k not in FITS[fit]]
            rows = []
            for rank, entry in enumerate(full[name]):
                h = hits_of(entry, book)
                mid = {k: float(np.nanmedian([x[k] for x in entry["texts"]])) for k in entry["texts"][0]}
                low = {k: float(np.nanmin([x[k] for x in entry["texts"]])) for k in entry["texts"][0]}
                high = {k: float(np.nanmax([x[k] for x in entry["texts"]])) for k in entry["texts"][0]}
                hard_known = [k for k in HARD if h[k] is not None]
                rows.append({"rank": rank, "rule": entry["setting"]["rule"], "K": entry["setting"]["K"],
                             "setting": entry["setting"],
                             "hard hits": sum(h[k] for k in hard_known), "hard measured": len(hard_known),
                             "hard missed": [k for k in hard_known if not h[k]],
                             "other never-fitted hits": sum(h[k] for k in OTHER), "of": len(OTHER),
                             "other missed": [k for k in OTHER if not h[k]],
                             "ten hits": sum(h[k] for k in TEN), "ten missed": [k for k in TEN if not h[k]],
                             "never-fitted hits": sum(bool(h[k]) for k in never if h[k] is not None),
                             "never-fitted measured": sum(h[k] is not None for k in never),
                             "fitted hits": sum(h[k] for k in FITS[fit]), "fitted": len(FITS[fit]),
                             "middle": {k: round(v, 4) for k, v in mid.items()},
                             "low": {k: round(v, 4) for k, v in low.items()},
                             "high": {k: round(v, 4) for k, v in high.items()},
                             "slot order": entry["slot order"], "period": entry.get("period")})
            rep["cells"][name] = rows
            print(f"-- {name} ({search['makers'][name.split(' | ')[0]]['settings tried']} settings tried)")
            for r in rows:
                print(f"   {r['rank']} {r['rule']:12s} K{r['K']} hard {r['hard hits']}/{r['hard measured']} "
                      f"other {r['other never-fitted hits']}/8 ten {r['ten hits']}/10 fitted {r['fitted hits']}/{r['fitted']}"
                      f"  hard missed: {', '.join(r['hard missed']) or '-'}")
        if "references" in full:
            rep["references"] = rep.get("references", {})
            for name, ref in full["references"].items():
                h = hits_of({"texts": ref["texts"], "slot order": ref["slot order"]}, book)
                rep["references"][name] = {"hits": {k: v for k, v in h.items()},
                                           "middle": {k: round(float(np.nanmedian([x[k] for x in ref["texts"]])), 4)
                                                      for k in ref["texts"][0]},
                                           "slot order": ref["slot order"]}
                print(f"-- {name}: ten {sum(bool(h[k]) for k in TEN)}/10, hard without the period "
                      f"{sum(bool(h[k]) for k in HARD if k != 'period')}/6")
    save(RESULTS / f"verbose_hits_{stage}.json", report)
    return report


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "keys":
        run_keys()
    elif what == "search":
        run_search(sys.argv[2])
    elif what == "full":
        run_full(sys.argv[2], sys.argv[3])
    elif what == "report":
        run_report(sys.argv[2])
    elif what == "scan":
        print(scan_more(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])))
