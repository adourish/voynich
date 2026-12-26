"""Round 10: test the stroke counter on made-up cut-outs with a known number of strokes.

The panel asked that the counter be checked on pictures where the answer is known, not on typed labels. Each made-up
cut-out is a row of n short slanted strokes drawn on a parchment-like ground, joined at the foot by thin links, then
blurred and given noise. Stroke width, spacing, slant, blur and ink darkness are varied at random. No manuscript
pixel is used. The counter (strokes_run.measure) is run unchanged.

    python -I src/strokes_fake.py
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT
from strokes_run import measure

SEED, EACH = 20261226, 400


def fake(n, rng, hard):
    h = rng.randint(14, 22)                               # height of the small letters
    gap = rng.uniform(0.45, 0.75) * h if not hard else rng.uniform(0.28, 0.45) * h
    thick = rng.randint(3, 5)
    slant = rng.uniform(-0.35, 0.35) * h
    pad = 8
    w = int(pad * 2 + gap * (n - 1) + abs(slant) + thick + 4)
    ground = rng.randint(170, 205)
    ink = rng.randint(60, 110) if not hard else rng.randint(90, 135)
    im = Image.new("L", (w, h + 12), ground)
    d = ImageDraw.Draw(im)
    x0 = pad + max(0, -slant)
    for k in range(n):
        x = x0 + k * gap + rng.uniform(-1, 1)
        d.line([(x + slant, 6), (x, 6 + h)], fill=ink, width=thick)
        if k < n - 1 and rng.random() < 0.8:              # thin link at the foot, as in a joined hand
            d.line([(x, 6 + h), (x + gap + slant * 0.2, 6 + h - rng.uniform(0.1, 0.3) * h)], fill=ink + 25, width=2)
    im = im.filter(ImageFilter.GaussianBlur(rng.uniform(0.6, 1.4) if not hard else rng.uniform(1.4, 2.2)))
    a = np.asarray(im).astype(float) + np.random.normal(0, 7, (h + 12, w))
    return np.clip(a, 0, 255).astype("uint8"), h


def main():
    rng = random.Random(SEED)
    np.random.seed(SEED)
    out = {}
    for name, hard in (("clear", False), ("cramped, faint and blurred", True)):
        res = {}
        for n in (2, 3, 4, 5):
            got = Counter()
            for _ in range(EACH):
                cut, h = fake(n, rng, hard)
                m = measure(cut, 6, 6 + h)
                got[int(round(m[0])) if m else -1] += 1
            res[f"{n} strokes"] = {"counted right": round(got[n] / EACH, 3), "one too few": round(got[n - 1] / EACH, 3),
                                   "one too many": round(got[n + 1] / EACH, 3)}
        out[name] = res
    (ROOT / "results" / "strokes_fake.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
