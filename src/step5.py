"""Step 5: did a habit of the pen put the spaces in? Seven text makers, same effort each.

    python src/step5.py search B V3a     # 500 random settings for one maker, keep the 10 best, make 100 texts
    python src/step5.py all              # every maker, Currier B then A (slow; skips what is already done)
    python src/step5.py table            # the tables for RESULTS.md

Makers (PLAN.md step 5). "a" = the space table learned from the open pages, "b" = random tables.
    V1  many-signs cipher, spaces where the real words end
    V2  many-signs cipher, a space after every one or two letters
    V3  many-signs cipher as a stream, spaces by the rule, a line ends only where a letter's code ends
    V4  the same, but a line may cut a letter's code
    T3  twin of V3: same settings, plaintext letters shuffled first
    N1  self-copied words
    N3  self-copied units as a stream, spaces by the rule, a line ends only where a unit ends

Fitting uses only M1, M8, M10 and the mean word length. M3 to M7 are never looked at when fitting.
"""
import bisect
import csv
import itertools
import json
import math
import random
import sys
from collections import Counter

import numpy as np

import controls as c
import label as lb
import measures as m
import tried
from loader import ROOT, glyphs, load
from make_compare_texts import read
from step3 import paragraph_pages, pick

RESULTS = ROOT / "results"
WORK = ROOT / "work"
BOOKS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy"]
MAKERS = ["V1", "V2", "V3a", "V3b", "V4a", "V4b", "T3a", "T3b", "N1", "N3a", "N3b"]
SETTINGS, KEEP, SEEDS = 500, 10, 10
FIT = ("M1", "M8", "M10", "length")
_plain = {}


# ---------- what is taken from the open pages ----------

class Book:
    """Shapes, the pool of sign pieces, the learned space table and the fitting targets."""

    def __init__(self, language, commas="split"):
        """commas: "split" keeps the transcriber's unsure spaces (step 5), "join" ignores them (follow-up)."""
        every = paragraph_pages(load(commas=commas))
        pages = pick(every, language)
        lines = [[l for l in p.lines if l.kind[0] == "P" and l.words] for p in pages]
        self.word_shape = [[len(l.words) for l in page] for page in lines]
        self.sign_shape = [[sum(len(glyphs(w)) for w in l.words) for l in page] for page in lines]
        # pieces of 1 to 3 signs common inside words, counted on all open paragraph pages
        counts = Counter()
        for p in every:
            for l in p.lines:
                if l.kind[0] == "P":
                    for w in l.words:
                        g = tuple(glyphs(w))
                        for n in (1, 2, 3):
                            counts.update(g[i:i + n] for i in range(len(g) - n + 1))
        clean = {k: v for k, v in counts.items() if all(s.isascii() and s.isalpha() for s in k)}
        singles = sorted((k for k in clean if len(k) == 1 and clean[k] >= 100), key=lambda k: -clean[k])
        longer = [sorted((k for k in clean if len(k) == n and set(k) <= {s[0] for s in singles}),
                         key=lambda k: -clean[k])[:50] for n in (2, 3)]
        self.pool = singles + longer[0] + longer[1]
        self.pool_count = [clean[k] for k in self.pool]
        self.signs = [s[0] for s in singles]
        self.sign_count = [clean[s] for s in singles]
        # learned space table for this Currier language: chance of a gap between each pair of signs
        gap, seen = Counter(), Counter()
        for page in lines:
            for l in page:
                parts = [glyphs(w) for w in l.words]
                for i, g in enumerate(parts):
                    seen.update(zip(g, g[1:]))
                    if i + 1 < len(parts) and l.gaps[i] != "-":
                        pair = (g[-1], parts[i + 1][0])
                        gap[pair] += 1
                        seen[pair] += 1
        self.overall = sum(gap.values()) / sum(seen.values())
        self.learned = {pair: gap[pair] / n for pair, n in seen.items() if n >= 5}
        t = m.from_manuscript(pages, glyphs)
        self.text = t
        self.target = t.fit_numbers(np.random.default_rng(0), 100)


def plain(book):
    if book not in _plain:
        _plain[book] = read(book)
    return _plain[book]


# ---------- pieces shared by the makers ----------

def make_key(letters, book, rng, variants, length_weight, by_count):
    """Each letter gets up to `variants` code groups from the pool; no group is the start of another."""
    left = list(range(len(book.pool)))
    key = {x: [] for x in letters}
    for _ in range(variants):
        for letter in letters:                              # most common letter first
            if not left:
                break
            weights = [length_weight[len(book.pool[i]) - 1] * (book.pool_count[i] if by_count else 1)
                       for i in left]
            if sum(weights) <= 0:
                break
            g = book.pool[rng.choices(left, weights)[0]]
            key[letter].append(g)
            left = [i for i in left if book.pool[i][:len(g)] != g and g[:len(book.pool[i])] != book.pool[i]]
    return key if all(key.values()) else None


def respace(signs, table, default, rng, shortest, longest):
    """One line: a list of signs in, a list of words (tuples of signs) out."""
    words, current = [], []
    last = len(signs) - 1
    for i, sign in enumerate(signs):
        current.append(sign)
        if i == last:
            break
        if len(current) >= longest or (len(current) >= shortest and
                                       rng.random() < table.get((sign, signs[i + 1]), default)):
            words.append(current)
            current = []
    if current:
        words.append(current)
    return words


def stream_lines(units, sign_shape, whole_units):
    """Cut a run of units (tuples of signs) into lines of about the manuscript's length in signs."""
    pages = []
    if whole_units:
        source = iter(units)
        for page_shape in sign_shape:
            page = []
            for length in page_shape:
                line = []
                while len(line) < length:
                    unit = next(source, None)
                    if unit is None:
                        raise ValueError("text too short for the shape")
                    line.extend(unit)
                page.append(line)
            pages.append(page)
    else:
        signs = [s for u in units for s in u]
        if len(signs) < sum(map(sum, sign_shape)):
            raise ValueError("text too short for the shape")
        at = 0
        for page_shape in sign_shape:
            page = []
            for length in page_shape:
                page.append(signs[at:at + length])
                at += length
            pages.append(page)
    return pages


def encode(words, key, rng):
    return [[rng.choice(key[x]) for x in w] for w in words]


def self_copied(count, book, rng, new, exact, reach, parts, above=0.0, shape=None):
    """Self-copying after Timm and Schinner, with words built from the pool. Returns words (sign tuples).

    With a shape, gives pages -> lines -> words and may copy from the line above (N1).
    """
    cum = list(itertools.accumulate(book.pool_count))
    sign_cum = list(itertools.accumulate(book.sign_count))

    def invent():
        k = rng.choices((1, 2, 3), parts)[0]
        return tuple(s for _ in range(k) for s in book.pool[bisect.bisect(cum, rng.random() * cum[-1])])

    def sign():
        return book.signs[bisect.bisect(sign_cum, rng.random() * sign_cum[-1])]

    def change(word):
        at = rng.randrange(len(word))
        kind = rng.choice(("swap", "swap", "add", "drop"))
        if kind == "drop" and len(word) > 2:
            return word[:at] + word[at + 1:]
        if kind == "add" and len(word) < 10:
            return word[:at] + (sign(),) + word[at:]
        return word[:at] + (sign(),) + word[at + 1:]

    history = [invent() for _ in range(20)]

    def next_word(line_above=None, i=0):
        if rng.random() < new:
            word = invent()
        else:
            if line_above and rng.random() < above:
                word = line_above[min(i, len(line_above) - 1)]
            else:
                word = history[-rng.randint(1, min(reach, len(history)))]
            if rng.random() >= exact:
                word = change(word)
        history.append(word)
        return word

    if shape is None:
        return [next_word() for _ in range(count)]
    pages = []
    for page_shape in shape:
        page = []
        for length in page_shape:
            page.append([next_word(page[-1] if page else None, i) for i in range(length)])
        pages.append(page)
    return pages


# ---------- settings and texts ----------

def draw_setting(maker, book, index):
    """Setting number `index` for a maker: the same every time."""
    rng = random.Random(f"{maker}-{index}")
    kind = maker[:2]
    s = {"maker": maker, "index": index}
    if kind in ("V1", "V2", "V3", "V4", "T3"):
        raw = [rng.expovariate(1) for _ in range(3)]
        s.update(book=rng.choice(BOOKS), variants=rng.choice((1, 2, 3)),
                 length_weight=[round(x / sum(raw), 3) for x in raw], by_count=rng.random() < 0.5,
                 key_seed=rng.randrange(10 ** 6))
    if kind == "V2":
        s["two"] = round(rng.random(), 3)
    if kind in ("N1", "N3"):
        raw = [rng.expovariate(1) for _ in range(3)]
        s.update(new=round(math.exp(rng.uniform(math.log(0.003), math.log(0.15))), 4),
                 exact=round(rng.uniform(0, 0.7), 3),
                 reach=int(math.exp(rng.uniform(math.log(5), math.log(300)))),
                 parts=[round(x / sum(raw), 3) for x in raw])
    if kind == "N1":
        s["above"] = round(rng.uniform(0, 0.8), 3)
    if kind in ("V3", "V4", "T3", "N3"):
        s.update(shortest=rng.choice((1, 2)), longest=rng.choice(range(5, 13)))
        if maker.endswith("b"):
            s.update(table_seed=rng.randrange(10 ** 6), strong=round(rng.uniform(0.1, 0.5), 3))
    return s


def make(setting, book, seed):
    """One text: pages -> lines -> spelled words. None if the setting cannot make one."""
    maker = setting["maker"]
    kind = maker[:2]
    rng = random.Random(f"{maker}-{setting['index']}-{seed}")
    if kind in ("V3", "V4", "T3", "N3"):
        if maker.endswith("a"):
            table, default = book.learned, book.overall
        else:
            table, default = c.space_table(setting["table_seed"], book.signs, setting["strong"]), 0.03
    need_words = sum(map(sum, book.word_shape))
    need_signs = sum(map(sum, book.sign_shape))
    if kind in ("V1", "V2", "V3", "V4", "T3"):
        words = plain(setting["book"])
        start = (seed * 1500) % 8000                         # another passage for every seed
        words = words[start:] + words[:start]
        letters = [x for x, _ in Counter("".join(words)).most_common()]
        key = make_key(letters, book, random.Random(setting["key_seed"]), setting["variants"],
                       setting["length_weight"], setting["by_count"])
        if key is None:
            return None
        if kind == "V1":
            coded = encode(words[:need_words], key, rng)
            flat = ["".join(s for g in w for s in g) for w in coded]
            return c.pour(flat, book.word_shape)
        letters_run = [x for w in words for x in w]
        if kind == "V2":
            out = []
            at = 0
            while len(out) < need_words and at < len(letters_run):
                n = 2 if rng.random() < setting["two"] else 1
                out.append("".join(s for x in letters_run[at:at + n] for s in rng.choice(key[x])))
                at += n
            return c.pour(out, book.word_shape) if len(out) == need_words else None
        shortest_code = min(len(g) for groups in key.values() for g in groups)
        letters_run = letters_run[:need_signs // shortest_code + 50]
        if kind == "T3":
            rng.shuffle(letters_run)
        units = [rng.choice(key[x]) for x in letters_run]
        whole = kind != "V4"
    elif kind == "N1":
        pages = self_copied(0, book, rng, setting["new"], setting["exact"], setting["reach"],
                            setting["parts"], setting["above"], book.word_shape)
        return [[["".join(w) for w in line] for line in page] for page in pages]
    else:                                                    # N3
        units = self_copied(need_signs // 2 + 50, book, rng, setting["new"], setting["exact"],
                            setting["reach"], setting["parts"])
        whole = True
    try:
        lines = stream_lines(units, book.sign_shape, whole)
    except ValueError:
        return None
    return [[["".join(w) for w in respace(line, table, default, rng, setting["shortest"], setting["longest"])]
             for line in page] for page in lines]


def loss(numbers, target):
    return float(sum(((numbers[k] - target[k]) / (0.1 * abs(target[k]))) ** 2 for k in FIT))


def search(language, maker, book=None):
    """500 settings, the 10 best, 10 seeds each. Saves work/step5_<language>_<maker>.json."""
    out = WORK / f"step5_{language}_{maker}.json"
    if out.exists():
        return
    book = book or Book(language)
    if maker.startswith("T3"):                               # the twin takes V3's settings, no search of its own
        source = json.loads((WORK / f"step5_{language}_V3{maker[-1]}.json").read_text(encoding="utf-8"))
        best = [dict(s, maker=maker) for s in source["best"]]
        log = []
    else:
        log = []
        for index in range(SETTINGS):
            setting = draw_setting(maker, book, index)
            pages = make(setting, book, 0)
            if pages is None:
                setting["loss"] = None
            else:
                numbers = m.from_words(pages, glyphs).fit_numbers(np.random.default_rng(index), 10)
                setting.update({f"fit {k}": round(numbers[k], 4) for k in FIT})
                setting["loss"] = round(loss(numbers, book.target), 4)
            log.append(setting)
        good = sorted((s for s in log if s["loss"] is not None), key=lambda s: s["loss"])
        best = good[:KEEP]
    texts = []
    for setting in best:
        for seed in range(1, SEEDS + 1):
            pages = make(setting, book, seed)
            if pages is None:
                continue
            row = {"language": language, "maker": maker, "setting": setting["index"], "seed": seed}
            row.update(m.measure_all(m.from_words(pages, glyphs), seed=seed))
            texts.append(row)
    out.write_text(json.dumps({"target": book.target, "best": best, "log": log, "texts": texts}),
                   encoding="utf-8")
    losses = [s["loss"] for s in log if s["loss"] is not None]
    print(language, maker, "settings", len(log), "could not make a text", len(log) - len(losses),
          "best losses", [s.get("loss") for s in best[:3]], "texts", len(texts), flush=True)


def run_all():
    WORK.mkdir(exist_ok=True)
    for language in ("B", "A"):
        book = Book(language)
        for maker in MAKERS:
            search(language, maker, book)


# ---------- the tables ----------

def manuscript_numbers():
    rows = lb.load_table(RESULTS / "step3_manuscript.csv")
    return {r["pages"]: r for r in rows if r["copy"] == "ZL" and r["unsure spaces"] == "kept"}


def run_table():
    real = manuscript_numbers()
    texts, settings, summary = [], [], []
    for language in ("A", "B"):
        for maker in MAKERS:
            data = json.loads((WORK / f"step5_{language}_{maker}.json").read_text(encoding="utf-8"))
            texts += data["texts"]
            for s in data["log"]:
                settings.append({"language": language, **{k: (json.dumps(v) if isinstance(v, list) else v)
                                                          for k, v in s.items()}})
            kept = {s["index"] for s in data["best"]}
            for s in settings[len(settings) - len(data["log"]):]:
                s["kept"] = "yes" if s["index"] in kept else ""
            x = lb.matrix(data["texts"])
            for j, name in enumerate(m.NAMES):
                col = x[:, j]
                given = col[~np.isnan(col)]
                value = real[language][name]
                if len(given) >= len(col) / 2:
                    low, high = np.percentile(given, [2.5, 97.5])
                    inside = bool(low <= value <= high)
                else:
                    low = high = float("nan")
                    inside = False
                gap = abs(real["A"][name] - real["B"][name])
                summary.append({"language": language, "maker": maker, "measure": name,
                                "manuscript": float(value), "low": float(low), "high": float(high),
                                "in range": "yes" if inside else "no", "texts": len(col),
                                "not given": int(len(col) - len(given)),
                                "wide": "yes" if high - low > 3 * gap else "no"})
    keys = []
    for s in settings:
        keys += [k for k in s if k not in keys]
    settings = [{k: s.get(k, "") for k in keys} for s in settings]
    lb.save_table(RESULTS / "step5_settings.csv", settings)
    lb.save_table(RESULTS / "step5_texts.csv", texts)
    lb.save_table(RESULTS / "step5_ranges.csv", summary)
    for language in ("B", "A"):
        print(f"\nCurrier {language}. Manuscript value, then each maker's middle 95% range. * = manuscript in range")
        print(f"{'':6}" + "".join(f"{n:>16}" for n in m.NAMES))
        print(f"{'book':6}" + "".join(f"{real[language][n]:>16.3f}" for n in m.NAMES))
        for maker in MAKERS:
            cells = [r for r in summary if r["language"] == language and r["maker"] == maker]
            print(f"{maker:6}" + "".join(
                f"{r['low']:>7.3f}:{r['high']:<6.3f}{'*' if r['in range'] == 'yes' else ' '} " for r in cells))
        print("passes (M4, M6, M7 all in range):",
              [maker for maker in MAKERS if all(r["in range"] == "yes" for r in summary
                                                if r["language"] == language and r["maker"] == maker
                                                and r["measure"] in ("M4", "M6", "M7"))])


if __name__ == "__main__":
    if sys.argv[1] == "search":
        WORK.mkdir(exist_ok=True)
        search(sys.argv[2], sys.argv[3])
    else:
        {"all": run_all, "table": run_table}[sys.argv[1]]()
