"""Follow-up checks after step 5 (PLAN.md, "Follow-ups"). Not clean tests: the ideas came from the results.

    python src/followup.py run f2 B      # one frame, one Currier language (slow; skips what is done)
    python src/followup.py table         # tables and results/followup_*.csv
    python src/followup.py sample        # follow-up 3: the authors' published sample text

Frames
    f1  the book as in step 5 (unsure spaces kept); only the new makers V5 and T5
    f2  the book with unsure spaces ignored; every maker fitted again

New makers
    V5  as V3, but a line ends only at the end of a plain-text word
    T5  twin of V5: the letters are shuffled first, the word lengths stay

Every text gets both line-end figures: "M4" as frozen in step 1, and "M4f" with the fairer shuffle,
which moves words only between places of the same kind (line-first, line-last, middle) on a page.
"""
import json
import random
import sys
from collections import Counter

import numpy as np

import controls as c
import label as lb
import measures as m
import step5
import tried
from loader import ROOT, glyphs, load

RESULTS, WORK = ROOT / "results", ROOT / "work"
OLD = ["V1", "V2", "V3a", "V3b", "V4a", "V4b", "T3a", "T3b", "N1", "N3a", "N3b"]
NEW = ["V5a", "V5b", "T5a", "T5b"]
FRAMES = {"f1": ("split", NEW), "f2": ("join", OLD + NEW)}
NAMES = m.NAMES + ["M4f"]


# ---------- the fairer line-end figure ----------

def place_shuffle(t, rng):
    """Words move only between places of the same kind (first, last, middle, alone) on the same page."""
    change = t.line[1:] != t.line[:-1]
    first = np.r_[True, change]
    last = np.r_[change, True]
    key = t.page * 4 + first * 2 + last
    out = np.empty_like(t.word)
    out[np.argsort(key, kind="stable")] = t.word[np.argsort(key + rng.random(t.n), kind="stable")]
    return out


def measure(t, n=100, seed=0):
    """The ten frozen numbers plus M4f."""
    out = m.measure_all(t, n, seed, parts=True)
    rng = np.random.default_rng(seed + 7919)
    base = float(np.mean([t.raw_m4(place_shuffle(t, rng)) for _ in range(n)]))
    out["M4f"] = (out["raw M4"] - base) / out["M3"] if out["M3"] >= 0.005 else float("nan")
    return {k: out[k] for k in NAMES}


# ---------- the new makers ----------

def draw(maker, book, index):
    """V5 and T5 take V3's settings, number for number, so that only the line cut differs."""
    if maker[:2] in ("V5", "T5"):
        s = step5.draw_setting("V3" + maker[2:], book, index)
        s["maker"] = maker
        return s
    return step5.draw_setting(maker, book, index)


def make(setting, book, seed):
    maker = setting["maker"]
    if maker[:2] not in ("V5", "T5"):
        return step5.make(setting, book, seed)
    rng = random.Random(f"{maker}-{setting['index']}-{seed}")
    if maker.endswith("a"):
        table, default = book.learned, book.overall
    else:
        table, default = c.space_table(setting["table_seed"], book.signs, setting["strong"]), 0.03
    words = step5.plain(setting["book"])
    start = (seed * 1500) % 8000
    words = words[start:] + words[:start]
    letters = [x for x, _ in Counter("".join(words)).most_common()]
    key = step5.make_key(letters, book, random.Random(setting["key_seed"]), setting["variants"],
                         setting["length_weight"], setting["by_count"])
    if key is None:
        return None
    if maker[:2] == "T5":                                   # shuffle the letters, keep the word lengths
        run = [x for w in words for x in w]
        rng.shuffle(run)
        cut, at = [], 0
        for w in words:
            cut.append(run[at:at + len(w)])
            at += len(w)
        words = cut
    source = iter(words)
    pages = []
    waiting = None
    for page_shape in book.sign_shape:
        page = []
        for length in page_shape:
            line = []
            while True:
                if waiting is None:
                    w = next(source, None)
                    if w is None:
                        return None
                    waiting = [s for x in w for s in rng.choice(key[x])]
                # take the word if the line is empty or the word brings the line nearer its length
                if line and abs(len(line) + len(waiting) - length) >= abs(len(line) - length):
                    break
                line += waiting
                waiting = None
            page.append(line)
        pages.append(page)
    return [[["".join(w) for w in step5.respace(line, table, default, rng, setting["shortest"],
                                                 setting["longest"])] for line in page] for page in pages]


# ---------- running ----------

def search(frame, language, maker, book):
    out = WORK / f"{frame}_{language}_{maker}.json"
    if out.exists():
        return
    log = []
    if maker[0] == "T":                                     # a twin takes its cipher's ten best settings
        source = json.loads((WORK / f"{frame}_{language}_V{maker[1:]}.json").read_text(encoding="utf-8"))
        best = [dict(s, maker=maker) for s in source["best"]]
    else:
        for index in range(step5.SETTINGS):
            setting = draw(maker, book, index)
            pages = make(setting, book, 0)
            if pages is None:
                setting["loss"] = None
            else:
                numbers = m.from_words(pages, glyphs).fit_numbers(np.random.default_rng(index), 10)
                setting.update({f"fit {k}": round(numbers[k], 4) for k in step5.FIT})
                setting["loss"] = round(step5.loss(numbers, book.target), 4)
            log.append(setting)
        best = sorted((s for s in log if s["loss"] is not None), key=lambda s: s["loss"])[:step5.KEEP]
    texts = []
    for setting in best:
        for seed in range(1, step5.SEEDS + 1):
            pages = make(setting, book, seed)
            if pages is None:
                continue
            row = {"frame": frame, "language": language, "maker": maker, "setting": setting["index"], "seed": seed}
            row.update(measure(m.from_words(pages, glyphs), seed=seed))
            texts.append(row)
    out.write_text(json.dumps({"target": book.target, "best": best, "log": log, "texts": texts}), encoding="utf-8")
    print(frame, language, maker, "settings", len(log), "no text", sum(s["loss"] is None for s in log),
          "best", [s.get("loss") for s in best[:2]], "texts", len(texts), flush=True)


def book_numbers(frame, language, book=None):
    """The book's own numbers in this frame, worked out once and kept."""
    out = WORK / f"{frame}_{language}_book.json"
    if not out.exists():
        book = book or step5.Book(language, FRAMES[frame][0])
        out.write_text(json.dumps(measure(book.text, seed=1)), encoding="utf-8")
    return json.loads(out.read_text(encoding="utf-8"))


def run(frame, language):
    WORK.mkdir(exist_ok=True)
    book = step5.Book(language, FRAMES[frame][0])
    book_numbers(frame, language, book)
    for maker in FRAMES[frame][1]:
        search(frame, language, maker, book)


def run_table():
    summary, texts, settings = [], [], []
    for frame, (commas, makers) in FRAMES.items():
        for language in ("B", "A"):
            real = book_numbers(frame, language)
            print(f"\n{frame} Currier {language}: book, then each maker's middle 95%. * = book inside")
            print(f"{'':6}" + "".join(f"{n:>16}" for n in NAMES))
            print(f"{'book':6}" + "".join(f"{real[n]:>16.3f}" for n in NAMES))
            for maker in makers:
                data = json.loads((WORK / f"{frame}_{language}_{maker}.json").read_text(encoding="utf-8"))
                texts += data["texts"]
                kept = {s["index"] for s in data["best"]}
                for s in data["log"]:
                    settings.append({"frame": frame, "language": language,
                                     "kept": "yes" if s["index"] in kept else "",
                                     **{k: (json.dumps(v) if isinstance(v, list) else v) for k, v in s.items()}})
                x = lb.matrix(data["texts"], NAMES)
                line = f"{maker:6}"
                for j, name in enumerate(NAMES):
                    col = x[:, j]
                    given = col[~np.isnan(col)]
                    if len(given) >= len(col) / 2:
                        low, high = (float(v) for v in np.percentile(given, [2.5, 97.5]))
                        inside = low <= real[name] <= high
                    else:
                        low = high = float("nan")
                        inside = False
                    summary.append({"frame": frame, "language": language, "maker": maker, "measure": name,
                                    "book": float(real[name]), "low": low, "high": high,
                                    "median": float(np.median(given)) if len(given) else float("nan"),
                                    "in range": "yes" if inside else "no", "texts": len(col),
                                    "not given": int(len(col) - len(given))})
                    line += f"{low:>7.3f}:{high:<6.3f}{'*' if inside else ' '} "
                print(line)
    keys = []
    for s in settings:
        keys += [k for k in s if k not in keys]
    lb.save_table(RESULTS / "followup_settings.csv", [{k: s.get(k, "") for k in keys} for s in settings])
    lb.save_table(RESULTS / "followup_texts.csv", texts)
    lb.save_table(RESULTS / "followup_ranges.csv", summary)
    for frame, marks in (("f1", ("M4",)), ("f1", ("M4f",)), ("f2", ("M4f", "M6", "M7"))):
        for language in ("B", "A"):
            ok = [mk for mk in FRAMES[frame][1] if all(
                r["in range"] == "yes" for r in summary
                if r["frame"] == frame and r["language"] == language and r["maker"] == mk and r["measure"] in marks)]
            print(frame, language, "book inside for", marks, ":", ok)


# ---------- follow-up 3: the authors' published sample ----------

BLOCK = 2500


def sample_pages():
    lines = [l.split() for l in (ROOT / "data/timm_schinner/generated_text.txt").read_text(
        encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return [lines[i:i + 29] for i in range(0, len(lines), 29)]      # 29 lines a page, the program's own setting


def blocks_of(pages, count):
    """Cut a list of pages into runs of at least BLOCK words; a short last run is dropped."""
    out, current, words = [], [], 0
    for page in pages:
        current.append(page)
        words += count(page)
        if words >= BLOCK:
            out.append(current)
            current, words = [], 0
    return out


def run_sample():
    rows = []
    for i, block in enumerate(blocks_of(sample_pages(), lambda p: sum(map(len, p)))):
        row = {"text": "sample", "block": i + 1}
        row.update(measure(m.from_words(block, glyphs), seed=i))
        rows.append(row)
    for commas in ("split", "join"):
        pages = step5.paragraph_pages(load(commas=commas))
        for language in ("B", "A"):
            mine = step5.pick(pages, language)
            count = lambda p: sum(len(l.words) for l in p.lines if l.kind[0] == "P")
            for i, block in enumerate(blocks_of(mine, count)):
                row = {"text": f"book {language}, unsure spaces {'kept' if commas == 'split' else 'ignored'}",
                       "block": i + 1}
                row.update(measure(m.from_manuscript(block, glyphs), seed=i))
                rows.append(row)
    lb.save_table(RESULTS / "followup_sample.csv", rows)
    sample = lb.matrix([r for r in rows if r["text"] == "sample"], NAMES)
    print(f"{'':42}" + "".join(f"{n:>15}" for n in NAMES))
    with np.errstate(all="ignore"):
        med = np.nanmedian(sample, axis=0)
    print(f"{'sample: median of its blocks':42}" + "".join(f"{v:>15.3f}" for v in med))
    for name in sorted({r["text"] for r in rows} - {"sample"}):
        x = lb.matrix([r for r in rows if r["text"] == name], NAMES)
        with np.errstate(all="ignore"):
            low, high = np.nanmin(x, axis=0), np.nanmax(x, axis=0)
        print(f"{name + ' (' + str(len(x)) + ' blocks)':42}" + "".join(
            f"{a:>7.3f}:{b:<6.3f}{'*' if a <= v <= b else ' '}" for a, b, v in zip(low, high, med)))


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3])
    else:
        {"table": run_table, "sample": run_sample}[sys.argv[1]]()
