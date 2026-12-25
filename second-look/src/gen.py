"""The simplest made-up text: a one-sign-memory machine.

State: the last sign written. A space does not clear the state (the boundary table X
is used to pick the next word's first sign). A line start clears it fully.
Tables trained on half 1 per language:
  S0(first sign at line start), W(next sign | prev sign) within word,
  p_end(space | prev sign, signs written in current word) -> simpler: word ends when
  W emits the end token '$'; X(first sign of next word | last sign of prev word).
Line lengths (words per line) copied from the real layout.

Then the same measurement battery is run on real half-1 text and on generated text:
tie at the space, tie across line breaks, d=2 falloff, within-word MI, sign entropy,
conditional entropy, word lengths, share of attested vocabulary, last->last MI.
"""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines
from mi import mi_bits, perm_null

END = "$"


def train(lines):
    S0 = Counter()
    W = defaultdict(Counter)   # within-word transitions, with END
    X = defaultdict(Counter)   # across sure space: last sign -> first sign
    g = loader.glyphs
    for p, ln in lines:
        gl = [g(w) for w in ln.words]
        S0[gl[0][0]] += 1
        for gs in gl:
            for a, b in zip(gs, gs[1:]):
                W[a][b] += 1
            W[gs[-1]][END] += 1
        for k in range(len(ln.words) - 1):
            if ln.gaps[k] == ".":
                X[gl[k][-1]][gl[k + 1][0]] += 1
    return S0, W, X


def sample(rng, counter):
    tot = sum(counter.values())
    r = rng.random() * tot
    for k, v in counter.items():
        r -= v
        if r <= 0:
            return k
    return k


def gen_word(rng, W, first, maxlen=12):
    out = [first]
    while len(out) < maxlen:
        nxt = sample(rng, W[out[-1]]) if W[out[-1]] else END
        if nxt == END:
            break
        out.append(nxt)
    return out


def generate(lines, S0, W, X, seed=41):
    rng = random.Random(seed)
    out = []
    for p, ln in lines:                      # copy the real layout line by line
        n = len(ln.words)
        words = []
        first = sample(rng, S0)
        words.append(gen_word(rng, W, first))
        for _ in range(n - 1):
            last = words[-1][-1]
            first = sample(rng, X[last]) if X[last] else sample(rng, S0)
            words.append(gen_word(rng, W, first))
        out.append(words)
    return out


def generate_salad(lines, seed=43):
    """Rival: same real words, same layout, order i.i.d. — word salad."""
    rng = random.Random(seed)
    g = loader.glyphs
    vocab = [g(w) for p, ln in lines for w in ln.words]
    return [[list(rng.choice(vocab)) for _ in ln.words] for p, ln in lines]


def battery(linewords, vocab=None, name="?"):
    """linewords: list of lines, each a list of glyph-lists."""
    bound, cross, d2, within, lastlast = [], [], [], [], []
    stream = []
    wlens = Counter()
    for lw in linewords:
        for i, gs in enumerate(lw):
            within.extend(zip(gs, gs[1:]))
            stream.extend(gs)
            wlens[len(gs)] += 1
        for k in range(len(lw) - 1):
            bound.append((lw[k][-1], lw[k + 1][0]))
            lastlast.append((lw[k][-1], lw[k + 1][-1]))
        for k in range(len(lw) - 2):
            d2.append((lw[k][-1], lw[k + 2][0]))
    for l1, l2 in zip(linewords, linewords[1:]):
        if l1 and l2:
            cross.append((l1[-1][-1], l2[0][0]))

    def ex(pairs, reps=60):
        if len(pairs) < 30:
            return float("nan")
        o = mi_bits(pairs)
        nm, _ = perm_null(pairs, reps=reps)
        return o - nm

    c1 = Counter(stream)
    n = len(stream)
    h1 = -sum(c / n * math.log2(c / n) for c in c1.values())
    cb = Counter(zip(stream, stream[1:]))
    h2 = -sum(c / (n - 1) * math.log2(c / (n - 1)) for c in cb.values())
    hcond = h2 - h1
    mean_len = sum(k * v for k, v in wlens.items()) / sum(wlens.values())
    words = Counter("".join(gs) for lw in linewords for gs in lw)
    att = ""
    if vocab is not None:
        share = sum(c for w, c in words.items() if w in vocab) / sum(words.values())
        att = f" attested={share:.2f}"
    print(f"  {name:12} boundMI={ex(bound):.3f} crossline={ex(cross):.3f} d2={ex(d2):.3f} "
          f"lastlast={ex(lastlast):.3f} withinword={ex(within):.3f} H1={h1:.2f} Hcond={hcond:.2f} "
          f"meanlen={mean_len:.2f} types={len(words)}{att}")


def main():
    pages = load_half(1)
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        print(f"=== Currier {lang} ===")
        S0, W, X = train(lines)
        g = loader.glyphs
        real = []
        for p, ln in lines:
            real.append([g(w) for w in ln.words])
        vocab = {w for p, ln in lines for w in ln.words}
        battery(real, vocab, "real")
        gen = generate(lines, S0, W, X)
        battery(gen, vocab, "one-sign")
        salad = generate_salad(lines)
        battery(salad, vocab, "word-salad")


if __name__ == "__main__":
    main()
