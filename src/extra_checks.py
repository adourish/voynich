"""Extra looks made after the second agent's report, to settle where we differed. Not part of the plan's tests.

    python src/extra_checks.py
"""
import numpy as np

import measures as m
from loader import glyphs, load
from make_controls import read_control
from step3 import paragraph_pages, pick


def word_order(t, top, keep_ends, rng, n=100):
    """Tie between linked neighbours as a share of word entropy, less a shuffle inside lines.

    keep_ends: the shuffle leaves the first and last word of each line where they are.
    """
    order = np.argsort(-t.freq, kind="stable")
    small = np.full(len(t.vocab), min(top, len(t.vocab)), dtype=np.int64)
    small[order[:top]] = np.arange(min(top, len(t.vocab)))
    k = int(small.max()) + 1
    at = np.flatnonzero(t.link)
    h = m.entropy(np.bincount(small[t.word]))

    def raw(word):
        return m.tie(small[word[at]], small[word[at + 1]], k, k) / h

    def shuffled():
        if not keep_ends:
            return t.shuffle_line(rng)
        free = np.flatnonzero(~t.fixed)
        out = t.word.copy()
        out[free] = t.word[free[np.argsort(t.line[free] + rng.random(free.size), kind="stable")]]
        return out
    return raw(t.word) - float(np.mean([raw(shuffled()) for _ in range(n)]))


def run():
    rng = np.random.default_rng(11)
    pages = paragraph_pages(load())
    keep = [i for i, p in enumerate(pages) if p.language == "B"]
    texts = {f"manuscript {x}": m.from_manuscript(pick(pages, x), glyphs) for x in ("A", "B", "all")}
    for name in ("latin_1484_travel.plain", "italian_1350s_chronicle.plain", "hebrew_1204_philosophy.plain",
                 "latin_1484_travel.verbose.1", "latin_1484_travel.shuffled.1", "self_copy.1"):
        control = read_control(name)
        texts[name + " (B pages)"] = m.from_words([control[i] for i in keep],
                                                  glyphs if name.startswith("self") else list)
    print("word order, % of word entropy:   top 2000, plan's shuffle | top 2000, ends kept | "
          "top 200, plan's shuffle | top 200, ends kept | same word twice running: real, shuffled")
    for name, t in texts.items():
        cells = [100 * word_order(t, top, ends, rng) for top in (2000, 200) for ends in (False, True)]
        at = np.flatnonzero(t.link)
        twice = float((t.word[at] == t.word[at + 1]).mean())
        base = float(np.mean([(s[at] == s[at + 1]).mean() for s in (t.shuffle_line(rng) for _ in range(100))]))
        print(f"{name:42}" + "".join(f"{c:9.2f}" for c in cells) + f"   {twice:.4f} {base:.4f}")


if __name__ == "__main__":
    run()
