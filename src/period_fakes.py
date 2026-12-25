"""Follow-up 10, step 1: does the period finder work on made-up texts where the answer is known?

    python src/period_fakes.py            # every made-up text, 200 shuffles each -> results/period_fakes.json
    python src/period_fakes.py quick      # 40 shuffles, a look only

The made-up texts sit on the layout of the first half's Currier B pages (words per line, paragraph marks,
page places). Only the layout of the book is used here, none of its words.

Texts with a planted period (the cipher is a classical one with several alphabets):
  key every sign           the alphabet changes with every letter and comes round after L letters
  ... afresh each line     the same, but the key starts again at each line
  key every word           the alphabet changes with every word and comes round after L words
  weak key                 the alphabets differ only in the 3 commonest letters
  ... then many signs      after the keyed step each letter is written as one to three signs (so a period
                           counted in letters is no longer a fixed number of signs)
  table each line          each line has its own alphabet; they come round after L lines, or never
  table each page          each page has its own alphabet; they come round after L pages
Texts with no period: plain Latin, Italian and Finnish verse, three one-table ciphers of Latin, shuffled
Latin, and three kinds of nonsense (ours by copying, ours by table and card, the published copy sample).
"""
import json
import sys
import time

import numpy as np

import controls as c
from loader import glyphs
from make_compare_texts import read
from period_common import (RESULTS, Coded, book_text, letters, load_half, made_text, save_json, scan, shape_of,
                           slim, summary)
from period_layers import layers

LATIN, ITALIAN, FINNISH = "latin_1484_travel", "italian_1350s_chronicle", "finnish_1849_verse"


def tables(alphabet, count, seed, weak=0, common=None):
    """`count` alphabets: each maps a letter to a letter. weak=3: they differ only in the 3 commonest letters,
    which trade places among a few spare signs."""
    rng = np.random.default_rng(seed)
    base = dict(zip(alphabet, rng.permutation(alphabet)))
    if not weak:
        return [dict(zip(alphabet, rng.permutation(alphabet))) for _ in range(count)]
    out = []
    spare = [chr(0x3b1 + i) for i in range(weak * count)]            # extra signs, Greek letters
    for t in range(count):
        table = dict(base)
        for j, letter in enumerate(common[:weak]):
            table[letter] = spare[t * weak + j]
        out.append(table)
    return out


def encipher(pages, pick, tabs):
    """pages -> lines -> words. pick(state) says which alphabet to use for a letter.
    state: page number, line in page, line count, word count, letter count, letter in line."""
    out, n_line, n_word, n_letter = [], 0, 0, 0
    for pi, page in enumerate(pages):
        new_page = []
        for li, line in enumerate(page):
            new_line, in_line = [], 0
            for w in line:
                new = []
                for ch in w:
                    t = tabs[pick(pi, li, n_line, n_word, n_letter, in_line) % len(tabs)]
                    new.append(t[ch])
                    n_letter += 1
                    in_line += 1
                new_line.append("".join(new))
                n_word += 1
            new_page.append(new_line)
            n_line += 1
        out.append(new_page)
    return out


def verbose_pages(pages, seed, shape):
    return c.pour(c.verbose(c.flat(pages), seed)[0], shape)


def texts(like, quick=False):
    """Yield (name, kind, planted, pages of words, signs)."""
    shape = shape_of(like)
    size = sum(map(sum, shape))
    latin = read(LATIN)[:size]
    plain = c.pour(latin, shape)
    alphabet = sorted(set("".join(latin)))
    counts = {a: 0 for a in alphabet}
    for w in latin:
        for ch in w:
            counts[ch] += 1
    common = sorted(alphabet, key=lambda a: -counts[a])
    ordinals = [p["ordinal"] for p in like]
    quires = {q: i for i, q in enumerate(dict.fromkeys(p["quire"] for p in like))}
    quire_of = [quires[p["quire"]] for p in like]
    rng = np.random.default_rng(99)
    line_draw = rng.integers(0, 500, size=sum(len(p) for p in shape))

    def keyed(L, how, seed, weak=0):
        tabs = tables(alphabet, 500 if how == "line none" else L, seed, weak, common)
        pick = {"sign": lambda pi, li, nl, nw, nc, il: nc,
                "sign line": lambda pi, li, nl, nw, nc, il: il,
                "word": lambda pi, li, nl, nw, nc, il: nw,
                "line": lambda pi, li, nl, nw, nc, il: li,
                "line none": lambda pi, li, nl, nw, nc, il: int(line_draw[nl]),
                "page": lambda pi, li, nl, nw, nc, il: ordinals[pi],
                "quire": lambda pi, li, nl, nw, nc, il: quire_of[pi]}[how]
        return encipher(plain, pick, tabs)

    for L in (3, 7, 12, 31):
        yield f"key every sign, length {L}", "period", ("sign", L), keyed(L, "sign", L), list
    yield "key every sign, length 7, afresh each line", "period", ("sign line", 7), keyed(7, "sign line", 8), list
    for L in (2, 5):
        yield f"key every word, length {L}", "period", ("word", L), keyed(L, "word", 20 + L), list
    yield "weak key every sign, length 7", "period", ("sign", 7), keyed(7, "sign", 31, weak=3), list
    yield "weak key every word, length 5", "period", ("word", 5), keyed(5, "word", 32, weak=3), list
    yield "key every sign, length 7, then many signs", "smeared", ("sign", 7), \
        verbose_pages(keyed(7, "sign", 41), 41, shape), list
    yield "key every word, length 5, then many signs", "period", ("word", 5), \
        verbose_pages(keyed(5, "word", 42), 42, shape), list
    for L in (2, 3):
        yield f"table each line, round of {L}", "line period", ("line", L), keyed(L, "line", 50 + L), list
    yield "weak table each line, round of 2", "line period", ("line", 2), keyed(2, "line", 55, weak=3), list
    yield "table each line, no round", "line state", ("line", 0), keyed(0, "line none", 56), list
    for L in (2, 4):
        yield f"table each page, round of {L}", "page period", ("page", L), keyed(L, "page", 60 + L), list
    yield "weak table each page, round of 2", "page period", ("page", 2), keyed(2, "page", 65, weak=3), list
    yield "table each gathering", "page state", ("quire", 0), keyed(len(quires), "quire", 66), list

    yield "plain Latin", "none", None, plain, list
    yield "plain Italian", "none", None, c.pour(read(ITALIAN)[:size], shape), list
    yield "plain Finnish verse", "none", None, c.pour(read(FINNISH)[:size], shape), list
    yield "Latin, all words shuffled", "none", None, c.shuffle_all(plain, 1), list
    for s in (1, 2):
        yield f"Latin, one-table cipher {s}", "none", None, c.pour(c.substitution(latin, s)[0], shape), list
        yield f"Latin, several signs for a letter {s}", "none", None, c.pour(c.homophonic(latin, s)[0], shape), list
        yield f"Latin, a letter as one to three signs {s}", "none", None, c.pour(c.verbose(latin, s)[0], shape), list
    for s in (1, 2, 3):
        yield f"nonsense by copying {s}", "none", None, c.self_copy(shape, s), glyphs
        yield f"nonsense by table and card {s}", "none (but the table comes round)", None, c.table_grille(shape, s), glyphs
    from ideas_common import sample_words
    yield "published copy-and-change sample", "none", None, c.pour(sample_words()[:size], shape), glyphs


def judge(result, planted):
    """Was a period flagged, by which method, and was the planted one the top answer?"""
    chance = {m: v["chance"] for m, v in result["methods"].items() if m in PERIOD_METHODS}
    out = {"lowest chance over the four methods": min(chance.values()), "flagged": min(chance.values()) <= MARK,
           "flagged by": [m for m, c in chance.items() if c <= MARK]}
    for method in ("comb", "pooled", "Fourier", "far offsets"):
        name, v = max(((n, v) for n, v in result["views"].items() if v["method"] == method), key=lambda kv: kv[1]["best z"])
        out[f"top {method}"] = f"{name} = {v['best']} (z {v['best z']:.1f})"
    name, v = max(result["Kasiski"].items(), key=lambda kv: kv[1]["best z"])
    out["top Kasiski"] = f"{name} = {v['best']} (z {v['best z']:.1f})"
    if planted and planted[0] in ("sign", "sign line", "word"):
        unit, L = planted
        want = [v for name, v in result["views"].items()
                if v["method"] in ("comb", "pooled")
                and (name.split(" | ")[0] in ("signs",) if unit.startswith("sign") else
                     name.split(" | ")[0] in ("first sign of word", "last sign of word", "whole word"))]
        best = max(want, key=lambda v: v["best z"])
        out["best period in the right streams"] = best["best"]
        out["its z"] = best["best z"]
        out["planted"] = L
        out["found"] = bool(out["flagged"] and best["best"] % L == 0 and best["chance in this view"] <= MARK)
    return out


PERIOD_METHODS = ("comb", "pooled", "Fourier", "Kasiski")
MARK = 0.0125          # 0.05 shared among the four methods that can show a period


def dilution(shuffles=200):
    """How weak a key is still found? The alphabets differ in ONE letter only; the letter gets rarer down the list.
    Saved in results/period_fakes_weak.json."""
    like = book_text(load_half("explore"), "B")
    shape = shape_of(like)
    latin = read(LATIN)[:sum(map(sum, shape))]
    plain = c.pour(latin, shape)
    alphabet = sorted(set("".join(latin)))
    joined = "".join(latin)
    common = sorted(alphabet, key=lambda a: -joined.count(a))
    out = {}
    for unit, L in (("sign", 7), ("word", 5)):
        for rank in (1, 4, 8, 12, 16, 19):
            if rank > len(common):
                continue
            letter = common[rank - 1]
            share = joined.count(letter) / len(joined)
            tabs = tables(alphabet, L, 70 + rank, weak=1, common=[letter])
            pick = (lambda pi, li, nl, nw, nc, il: nc) if unit == "sign" else (lambda pi, li, nl, nw, nc, il: nw)
            text = made_text(encipher(plain, pick, tabs), like)
            r = scan(Coded(text, list), shuffles=shuffles, seed=300 + rank, null="line")
            j = judge(r, (unit, L))
            v = r["views"]["signs | page clock | comb"]
            i = v["labels"].index(L)
            key = f"key every {unit}, length {L}, only the letter ranked {rank} changes"
            out[key] = {"share of the text that changes": share, "judge": j,
                        "comb height in signs at the planted period": v["height above shuffles"][i],
                        "its z": v["z"][i]}
            print(key, f"share {share:.3f}", "found", j["found"], "flagged by", j["flagged by"], j["top comb"],
                  f"height {v['height above shuffles'][i]:.5f} z {v['z'][i]:.1f}", flush=True)
            save_json(RESULTS / "period_fakes_weak.json", out)


if __name__ == "__main__":
    if "weak" in sys.argv:
        dilution()
        sys.exit()
    quick = "quick" in sys.argv
    only = [a for a in sys.argv[1:] if a != "quick"]
    S = 40 if quick else 200
    like = book_text(load_half("explore"), "B")
    path = RESULTS / ("period_fakes_quick.json" if quick else "period_fakes.json")
    done = json.loads(path.read_text(encoding="utf-8")) if path.exists() and not quick else {}
    for n, (name, kind, planted, pages, signs) in enumerate(texts(like), 1):
        if name in done or (only and not any(o in name for o in only)):
            continue
        t = time.time()
        text = made_text(pages, like)
        r = scan(Coded(text, signs), shuffles=S, seed=n, null="line", note=name)
        got = layers(text, signs, shuffles=S, seed=n)
        row = {"kind": kind, "planted": planted, "judge": judge(r, planted), "scan": slim(r),
               "layers": {"families": got["families"], "gathering": got["gathering"]}}
        done[name] = row
        print(f"{name} [{kind}] {time.time() - t:.0f}s\n{summary(r)}\n  judge: {row['judge']}")
        print("  layers:", {k: (v["best"], round(v["best z"], 2), round(v["chance"], 4))
                            for k, v in row["layers"]["families"].items()}, flush=True)
        if not quick:
            save_json(path, done)
    # page and gathering rounds once more on the layout of the first half's Currier A pages (more leaves)
    like = book_text(load_half("explore"), "A")
    for n, (name, kind, planted, pages, signs) in enumerate(texts(like), 1):
        key = name + " | on the Currier A layout"
        wanted = kind in ("page period", "page state") or name in ("plain Latin", "Latin, all words shuffled",
                                                                 "nonsense by copying 1", "plain Italian")
        if not wanted or key in done or (only and not any(o in name for o in only)):
            continue
        text = made_text(pages, like)
        got = layers(text, signs, shuffles=S, seed=n)
        done[key] = {"kind": kind, "planted": planted, "layers": {"families": got["families"], "gathering": got["gathering"]}}
        print(key, {k: (v["best"], round(v["best z"], 2), round(v["chance"], 4)) for k, v in got["families"].items()},
              {k: (round(v["same gathering less other gathering"], 5), round(v["low"], 5), round(v["high"], 5), v["matched pairs"])
               for k, v in got["gathering"].items()}, flush=True)
        if not quick:
            save_json(path, done)
