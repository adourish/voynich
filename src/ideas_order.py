"""Follow-up 6, idea 5: is there more order if the text is read another way?

A "reading" says which two things come one after the other: two words, or two signs. For each reading we
measure the tie (mutual information, bits) between the first thing and the second over all such pairs. Then
the second things are dealt out again among places of the same kind, and the tie is measured again, 5,000
times. A hidden order should give a tie above nearly all of those deals. What a deal holds still is listed
with each reading; it always keeps the page layout, and what stands first and last in each line.

A plain mirror reading (every line read right to left, signs and all) cannot be tested this way: it has
exactly the same pairs as the normal reading. So right to left is tested in the one form that differs:
the words taken right to left, each word still written left to right.

Readings (x then y)
  along the line            last sign of a word, first sign of the next word. The normal reading; for scale.
  words right to left       last sign of a word, first sign of the word to its LEFT
  down a column, from left  word k of a line, then word k of the next line: (a) the two words themselves,
                            (b) last sign of the upper, first sign of the lower
  down a column, from right the same, counting words from the right-hand end of the line
  next line                 last sign of a line, first sign of the next line. The normal reading; for scale.
  every other line          last sign of a line, first sign of the line after next
  back and forth            last sign of a line's last word, first sign of the NEXT line's last word
                            (the next line taken from its right-hand end, words still written left to right)
  bottom to top             last sign of a line, first sign of the line ABOVE
  first words read down     the first words of the lines as a text of their own: (a) last sign of one, first
                            sign of the next, (b) the two words themselves
  first signs read down     first sign of a line, first sign of the next line
  last signs read down      last sign of a line, last sign of the next line

What the deal holds still
  along the line, words right to left: the second things are dealt among the same places on the same page
      (words that are first or last in their line stay where they are).
  down a column: words are dealt inside their own line (first and last word stay). So lines stay as alike
      or unlike as they are; only "which column" is lost.
  all the line-to-line readings: lines are dealt inside their own paragraph (the first line of a paragraph
      stays out of it, because it is a special line). A line is never paired with itself.
"Words themselves": the 200 commonest words each count as themselves, all others as one "other" word.
"""
import random

import numpy as np

DEALS = 5000
TOP = 200
READINGS = ["along the line", "words right to left",
            "down a column, from left: words", "down a column, from left: signs",
            "down a column, from right: words", "down a column, from right: signs",
            "next line", "every other line", "back and forth", "bottom to top",
            "first words read down: signs", "first words read down: words",
            "first signs read down", "last signs read down"]
SCALE = ["along the line", "next line"]              # normal readings, reported for scale, not counted as tests
TESTS = [r for r in READINGS if r not in SCALE]


def entropy(counts):
    c = counts[counts > 0].astype(float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def mi(a, b):
    if len(a) == 0:
        return float("nan")
    kb = int(b.max()) + 1
    joint = np.unique(a * kb + b, return_counts=True)[1]
    return entropy(np.bincount(a)) + entropy(np.bincount(b)) - entropy(joint)


def deal(group, rng):
    order = np.argsort(group + rng.random(len(group)), kind="stable")
    out = np.empty_like(order)
    out[np.argsort(group, kind="stable")] = order
    return out


class Layout:
    """pages: list of pages; a page is a list of (words, starts a paragraph). Words are lists of signs."""

    def __init__(self, pages, signs=list):
        word, page, line, pos, length, para = [], [], [], [], [], []
        n_line, n_para = -1, -1
        for p, lines in enumerate(pages):
            for i, (words, new) in enumerate(lines):
                if not words:
                    continue
                n_line += 1
                if new or i == 0:
                    n_para += 1
                for k, w in enumerate(words):
                    word.append(w)
                    page.append(p)
                    line.append(n_line)
                    pos.append(k)
                    length.append(len(words))
                    para.append(n_para)
        ids = {}
        self.word = np.array([ids.setdefault(w, len(ids)) for w in word], dtype=np.int64)
        self.vocab = list(ids)
        spell = [signs(w) for w in self.vocab]
        sign_ids = {}
        self.first = np.array([sign_ids.setdefault(s[0], len(sign_ids)) for s in spell], dtype=np.int64)
        self.last = np.array([sign_ids.setdefault(s[-1], len(sign_ids)) for s in spell], dtype=np.int64)
        freq = np.bincount(self.word)
        top = np.full(len(self.vocab), min(TOP, len(self.vocab)), dtype=np.int64)
        order = np.argsort(-freq, kind="stable")[:TOP]
        top[order] = np.arange(len(order))
        self.top = top
        self.page, self.line, self.pos = np.array(page), np.array(line), np.array(pos)
        self.length, self.para = np.array(length), np.array(para)
        self.n = len(word)
        self.n_lines = n_line + 1
        # one row per line: its first token, last token, paragraph, and whether it opens the paragraph
        self.line_start = np.flatnonzero(self.pos == 0)
        self.line_end = np.flatnonzero(self.pos == self.length - 1)
        self.line_para = self.para[self.line_start]
        self.line_opens = np.r_[True, self.line_para[1:] != self.line_para[:-1]]

    # each reading gives: x tokens, y tokens, x feature, y feature, group for dealing the y tokens
    def pairs(self, reading):
        F, L, W = self.first[self.word], self.last[self.word], self.top[self.word]
        edge = (self.pos == 0) | (self.pos == self.length - 1)
        if reading in ("along the line", "words right to left"):
            x = np.flatnonzero(self.pos < self.length - 1)
            y = x + 1
            if reading == "words right to left":
                x, y = y, x
            group = self.page[y] * 2 + edge[y]
            return x, y, L, F, group
        if reading.startswith("down a column"):
            from_right = "from right" in reading
            key = (self.length - 1 - self.pos) if from_right else self.pos
            width = int(key.max()) + 2
            where = {}
            for i in np.flatnonzero(~edge):
                where[(self.line[i], key[i])] = i
            x, y = [], []
            for (ln, k), i in where.items():
                j = where.get((ln + 1, k))
                if j is not None and self.para[i] == self.para[j]:
                    x.append(i)
                    y.append(j)
            x, y = np.array(x, dtype=np.int64), np.array(y, dtype=np.int64)
            if reading.endswith("words"):
                return x, y, W, W, self.line[y]
            return x, y, L, F, self.line[y]
        # line-to-line readings: work on lines, then turn into tokens
        rows = np.arange(self.n_lines)
        step = 2 if reading == "every other line" else 1
        a, b = rows[:-step], rows[step:]
        ok = (self.line_para[a] == self.line_para[b]) & ~self.line_opens[a] & ~self.line_opens[b]
        a, b = a[ok], b[ok]
        S, E = self.line_start, self.line_end
        if reading in ("next line", "every other line"):
            return E[a], S[b], L, F, self.line_para[b]
        if reading == "back and forth":
            return E[a], E[b], L, F, self.line_para[b]
        if reading == "bottom to top":
            return E[b], S[a], L, F, self.line_para[a]
        if reading == "first words read down: signs":
            return S[a], S[b], L, F, self.line_para[b]
        if reading == "first words read down: words":
            return S[a], S[b], W, W, self.line_para[b]
        if reading == "first signs read down":
            return S[a], S[b], F, F, self.line_para[b]
        if reading == "last signs read down":
            return E[a], E[b], L, L, self.line_para[b]
        raise ValueError(reading)

    def test(self, reading, deals=DEALS, seed=0):
        rng = np.random.default_rng(seed)
        x, y, fx, fy, group = self.pairs(reading)
        if len(x) < 30:
            return {"pairs": int(len(x)), "tie": float("nan"), "above the deals": float("nan"),
                    "in spreads": float("nan"), "chance": float("nan")}
        a, b = fx[x], fy[y]
        a = np.unique(a, return_inverse=True)[1]
        b = np.unique(b, return_inverse=True)[1]
        group = np.unique(group, return_inverse=True)[1]
        seen = mi(a, b)
        line_to_line = not (reading in ("along the line", "words right to left") or reading.startswith("down"))
        x_line, y_line = self.line[x], self.line[y]

        def one_deal():
            order = deal(group, rng)
            if line_to_line:
                # a line must not be paired with itself: the first version allowed it, which made the dealt
                # ties too high (a line always matches itself) and the test too hard to pass
                for i in np.flatnonzero(x_line == y_line[order]):
                    mates = np.flatnonzero(group == group[i])
                    for j in rng.permutation(mates):
                        if x_line[i] != y_line[order[j]] and x_line[j] != y_line[order[i]]:
                            order[i], order[j] = order[j], order[i]
                            break
            return order

        dealt = np.array([mi(a, b[one_deal()]) for _ in range(deals)])
        sd = float(dealt.std())
        return {"pairs": int(len(x)), "tie": float(seen), "above the deals": float(seen - dealt.mean()),
                "in spreads": float((seen - dealt.mean()) / sd) if sd > 0 else float("nan"),
                "chance": float((1 + (dealt >= seen).sum()) / (deals + 1))}

    def all_tests(self, deals=DEALS, seed=0):
        return {r: self.test(r, deals, seed + i) for i, r in enumerate(READINGS)}


# ---------- made-up texts with a planted order ----------

PLANTS = ["none", "normal", "columns", "every other line", "back and forth", "bottom to top",
          "right to left", "first words", "first signs", "last signs"]
EXPECT = {"columns": ["down a column, from left: words", "down a column, from left: signs"],
          "every other line": ["every other line"], "back and forth": ["back and forth"],
          "bottom to top": ["bottom to top"], "right to left": ["words right to left"],
          "first words": ["first words read down: signs", "first words read down: words"],
          "first signs": ["first signs read down"], "last signs": ["last signs read down"],
          "none": [], "normal": []}


def plant(words, shape, order, seed):
    """Pour a real text into the layout so that it reads in the given order. Returns pages of (words, False).

    "none": the words of each page in chance order. "first words": the first words of the lines, read down,
    are running text and everything else is in chance order. "first signs" / "last signs": everything is in
    chance order, and a letter of a running text is put in front of each line (or after it).
    """
    rng = random.Random(f"order|{order}|{seed}")
    source = iter(words)
    hidden = iter("".join(words[::-1]))
    pages = []
    for page_shape in shape:
        size = sum(page_shape)
        cells = [[None] * n for n in page_shape]
        if order in ("none", "first words", "first signs", "last signs"):
            chunk = [next(source) for _ in range(size)]
            if order == "first words":
                head, rest = chunk[:len(page_shape)], chunk[len(page_shape):]
                rng.shuffle(rest)
                rest = iter(rest)
                for i, n in enumerate(page_shape):
                    cells[i] = [head[i]] + [next(rest) for _ in range(n - 1)]
            else:
                rng.shuffle(chunk)
                it = iter(chunk)
                cells = [[next(it) for _ in range(n)] for n in page_shape]
                if order == "first signs":
                    for row in cells:
                        row[0] = next(hidden) + row[0]
                if order == "last signs":
                    for row in cells:
                        row[-1] = row[-1] + next(hidden)
        else:
            lines = list(range(len(page_shape)))
            if order == "columns":
                places = [(i, k) for k in range(max(page_shape)) for i in lines if k < page_shape[i]]
            elif order == "every other line":
                places = [(i, k) for i in lines[0::2] + lines[1::2] for k in range(page_shape[i])]
            elif order == "back and forth":
                places = [(i, k) for i in lines
                          for k in (range(page_shape[i]) if i % 2 == 0 else reversed(range(page_shape[i])))]
            elif order == "bottom to top":
                places = [(i, k) for i in reversed(lines) for k in range(page_shape[i])]
            elif order == "right to left":
                places = [(i, k) for i in lines for k in reversed(range(page_shape[i]))]
            elif order == "normal":
                places = [(i, k) for i in lines for k in range(page_shape[i])]
            else:
                raise ValueError(order)
            for i, k in places:
                cells[i][k] = next(source)
        pages.append([(row, False) for row in cells])
    return pages
