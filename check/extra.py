"""Extra: why is the word-order tie below its in-line shuffle baseline?
Word MI with rare words merged (less small-sample bias), and neighbour repeats."""
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "check"))
from core import Text, control_lines, mi, ms_lines, subset, H_of  # noqa: E402

ms = ms_lines()
texts = [("MS A", subset(ms, "language", "A"), "glyph"), ("MS B", subset(ms, "language", "B"), "glyph"),
         ("MS all", ms, "glyph")]
for c in ("latin_1484_travel.plain", "italian_1350s_chronicle.plain", "latin_1484_travel.shuffled.1", "self_copy.1"):
    texts.append((c, control_lines(c, ms), "glyph" if c.startswith("self") else "char"))
for label, pages, unit in texts:
    T = Text(pages, unit)
    rng = np.random.default_rng(5)
    ids, cnt = np.unique(T.tok, return_counts=True)
    out = []
    for K in (30, 200):
        top = ids[np.argsort(-cnt)[:K]]
        mapper = np.full(len(T.signs_of), K, dtype=np.int64)
        mapper[top] = np.arange(K)

        def f(tok):
            return mi(mapper[tok[T.pairs_a]], mapper[tok[T.pairs_b]])
        v = f(T.tok)
        b = [f(T.shuffled(T.group("line"), rng)) for _ in range(30)]
        bp = [f(T.shuffled(T.group("page_pos"), rng)) for _ in range(30)]
        Hk = H_of(mapper[T.tok])
        out.append(f"top{K}: MI {v:.4f} ex(line) {v - np.mean(b):+.4f} (sd {np.std(b):.4f}) "
                   f"ex(page,pos kept) {v - np.mean(bp):+.4f}  share-ex {(v - np.mean(b)) / Hk:+.4f}")
    rep = np.mean(T.tok[T.pairs_a] == T.tok[T.pairs_b])
    rb = np.mean([np.mean(t[T.pairs_a] == t[T.pairs_b]) for t in (T.shuffled(T.group("line"), rng) for _ in range(30))])
    print(label, " | ".join(out), f"| same word twice: {rep:.4f} vs shuffled {rb:.4f}", flush=True)
