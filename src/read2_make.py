"""Blind reading 2: several sheets, re-lettered, real against machine-made, read by several models.

Two texts with the same page and line shapes:
  real  : paragraph lines of Currier B pages from the first half of the open pages
  made  : the line maker version 2 (LINEMAKER.md), frozen setting, asked for the same shapes
Both are re-lettered with one secret key (each sign becomes a letter), so a reader cannot match the text to the
published transliteration by spelling. Which of X and Y is real is drawn at random and sealed in key.json.
"*" marks a line that starts a paragraph. No held-back page and no second-half page is used.

    python -I src/read2_make.py
"""
import json
import random
import string
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import line_make2 as lm
import verbose_run as vr
from loader import ROOT, glyphs

SEED, WORDS = 20261226, 6000
OUT = ROOT / "results" / "read2"


def main():
    rng = random.Random(SEED)
    side = vr.Side("explore", "B")
    L = lm.learn(side.pages)
    setting = json.loads((ROOT / "results" / "line2_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
    pages = list(side.pages)
    rng.shuffle(pages)
    chosen, n = [], 0
    for p in pages:
        rows = lm.page_rows([p])[0]
        k = sum(len(ws) for _s, ws in rows)
        if 150 <= k <= 600 and n + k <= WORDS + 300:
            chosen.append((p.name, rows))
            n += k
        if n >= WORDS:
            break
    chosen.sort(key=lambda x: x[0])
    shape = [[(s, len(ws)) for s, ws in rows] for _n, rows in chosen]
    made = lm.make(setting, L, shape, seed=SEED)
    real = [[list(ws) for _s, ws in rows] for _n, rows in chosen]
    fake = [[[tuple(glyphs(w)) for w in line] for line in page] for page in made]
    signs = sorted({s for t in (real, fake) for pg in t for line in pg for w in line for s in w})
    pool = list(string.ascii_lowercase + string.ascii_uppercase)[:max(26, len(signs))]
    rng.shuffle(pool)
    key = dict(zip(signs, pool))

    def show(text):
        out = []
        for i, (page, sh) in enumerate(zip(text, shape), 1):
            out.append(f"=== sheet {i} ===")
            for line, (starts, _k) in zip(page, sh):
                out.append(("* " if starts else "  ") + " ".join("".join(key[s] for s in w) for w in line))
        return "\n".join(out)
    real_is = rng.choice("XY")
    texts = {real_is: show(real), ("Y" if real_is == "X" else "X"): show(fake)}
    OUT.mkdir(parents=True, exist_ok=True)
    for k, t in texts.items():
        (OUT / f"text_{k}.txt").write_text(t, encoding="utf-8")
    (OUT / "key.json").write_text(json.dumps({"real": real_is, "pages": [n for n, _ in chosen], "signs": key}, indent=1), encoding="utf-8")
    print(len(chosen), "sheets,", n, "words,", len(signs), "signs;", {k: len(t) for k, t in texts.items()})


if __name__ == "__main__":
    main()
