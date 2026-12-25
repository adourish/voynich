"""Follow-up 9, part 3: the line-start habit in texts whose own lines we hold, and in our own makers.

    python src/linestarts_texts.py

Writes results/linestarts_texts.json. Plan: PLAN.md, "Follow-up 9". Shuffles are inside the paragraph (way 1)
and inside blocks of four lines (way 4); first letter of each line for language texts, first sign otherwise.
"""
import json

import numpy as np

import controls as c
import linestarts_common as lc
import tie_makers as tmk
from linestarts_common import Lines, save, short, test
from linestarts_kill import blocks
from linestarts_score import book_text, refill, scores, show
from loader import ROOT, glyphs
from make_compare_texts import read
from recipes_make import entries

PAGES = 20


def in_pages(paragraphs, n=PAGES):
    """Paragraphs cut into n stretches, so that ranges can be found by leaving one stretch out."""
    size = max(1, -(-len(paragraphs) // n))
    return [paragraphs[i:i + size] for i in range(0, len(paragraphs), size)]


def sample_lines():
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    return [l.split() for l in text.splitlines() if l.strip() and not l.startswith("#")]


def sample_paragraphs(short_line=40):
    out, current = [], []
    for words in sample_lines():
        current.append(words)
        if len(" ".join(words)) < short_line:
            out.append(current)
            current = []
    if current:
        out.append(current)
    return out


def look(name, text, signs, original, out, s5=False):
    L = Lines(text=text, signs=signs)
    first = L.feature("first sign")[0]
    r = {"line ends original": original, "lines": int(L.n), "paragraphs": int(L.para.max() + 1),
         "way 1": test(L, first, shuffles=500), "way 4": test(L, first, group=blocks(L), shuffles=0),
         "scores": scores(L, shuffles=200, s5=s5)}
    out[name] = r
    print(f"{name:52} {short(r['way 1'])}")
    print(f"{'':52} way 4 ratio %.2f (%.2f to %.2f)   %s" % (r["way 4"]["ratio"], *r["way 4"]["ratio range"],
                                                           show(r["scores"])), flush=True)
    save("linestarts_texts.json", out)


def run():
    out = {}
    paras = sample_paragraphs()
    tall = np.mean([glyphs(p[0][0])[0] in ("p", "f", "k", "t") for p in paras])
    out["published sample: paragraphs taken"] = {"paragraphs": len(paras), "share that open with a tall sign": float(tall)}
    print("sample paragraphs", len(paras), "open with a tall sign %.2f" % tall)
    look("published copy-and-change sample, paragraphs", in_pages(paras), glyphs, "yes", out, s5=True)
    look("published copy-and-change sample, one block", in_pages([[l for p in paras for l in p]], 1), glyphs, "yes", out)
    look("Finnish verse, verse lines", in_pages(entries("finnish_1849_verse")), list, "yes", out)
    look("recipes about 1390, one step a line", in_pages(entries("recipes_1390")), list, "no (cut by us at printed points)", out)
    look("recipes 1381, one step a line", in_pages(entries("recipes_1381")), list, "no (cut by us at printed points)", out)
    plant = [e[0] for e in entries("latin_1753_catalogue")]
    look("plant list, one entry a line, ten a paragraph", in_pages([plant[i:i + 10] for i in range(0, len(plant), 10)]),
         list, "entries yes", out)

    L = Lines()
    text = book_text(L, "B")
    shape = [[len(l) for para in page for l in para] for page in text]

    def on_layout(pages):
        lines = [l for page in pages for l in page]
        assert len(lines) == sum(len(p) for p in shape)
        return refill(text, lines)
    size = sum(map(sum, shape))
    for book in ("latin_1484_travel", "italian_1350s_chronicle", "german_1464_building"):
        look(f"{book} poured into the book's lines (B)", on_layout(c.pour(read(book)[:size], shape)), list, "no", out)
    for seed in (1, 2, 3):
        look(f"step-2 copy maker, seed {seed}", on_layout(c.self_copy(shape, seed)), glyphs, "fresh", out, s5=True)
    for seed in (1, 2, 3):
        look(f"step-2 table maker, seed {seed}", on_layout(c.table_grille(shape, seed)), glyphs, "fresh", out)
    # The tie makers read the published sample as their word stock, and it runs out on the whole B layout
    # (first try, in TRIED.csv). So they get the first pages of the layout, up to 9,000 words.
    cut, words = 0, 0
    while cut < len(shape) and words + sum(shape[cut]) <= 9000:
        words += sum(shape[cut])
        cut += 1
    text, shape = text[:cut], shape[:cut]
    flat_n = sum(len(p) for p in shape)
    explore = tmk.Half("explore")
    table, ranked = explore.habit()
    stuff = (shape, table, ranked, explore.pool())
    frozen = json.loads((lc.RESULTS / "tie_makers_search.json").read_text(encoding="utf-8"))
    for maker, label in (("C", "tie maker, copy-and-change"), ("V", "tie maker, many-signs cipher")):
        rows = []
        for k, best in enumerate(frozen[maker]["best"]):
            made = tmk.make(best["setting"], stuff, 100 + k)
            if made is None:
                continue
            Lm = Lines(text=on_layout(made), signs=glyphs)
            f = Lm.feature("first sign")[0]
            r = test(Lm, f, shuffles=200)
            rows.append([r["ratio"], r["seen"], r["expected"], r["chance of so few"],
                         test(Lm, f, lag=2, shuffles=0)["ratio"]])
        rows = np.array(rows)
        out[f"{label}, its {len(rows)} kept settings"] = {
            "line ends original": "fresh", "texts": int(len(rows)),
            "ratio, middle": float(np.median(rows[:, 0])), "ratio, lowest and highest": [float(rows[:, 0].min()), float(rows[:, 0].max())],
            "seen, middle": float(np.median(rows[:, 1])), "expected, middle": float(np.median(rows[:, 2])),
            "texts flagged at the 1-in-20 mark": int((rows[:, 3] <= 0.05).sum()),
            "ratio 2 lines apart, middle": float(np.median(rows[:, 4]))}
        print(label, out[f"{label}, its {len(rows)} kept settings"], flush=True)
        save("linestarts_texts.json", out)


if __name__ == "__main__":
    run()
