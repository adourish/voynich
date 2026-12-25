"""Follow-up 5: texts made of numbers, poured into the book's own layout.

    from numbers_make import KINDS, VARIANTS, make
    pages = make("roman small", "plain", shape, seed=1)      # pages -> lines -> words

Every setting here was fixed before any score was looked at. Nothing is fitted to the manuscript.
One character is one sign in every text made here.

Eight kinds, two settings each (16 in all):
  roman small / roman large    amounts of 1 to 199, or 100 to 9,999, each size about as likely as the next
                               (log-uniform), written the medieval way: additive (iiii, not iv) and a final j
  count ones / count uneven    a running count by ones, or a tally going up by 1 to 9 each time
  sorted wide / sorted narrow  amounts of 1 to 1,999 (or 1 to 199), sorted from small to large on each page
  table slow / table fast      a star-position table: degrees (0 to 29) then minutes (0 to 59), one step on
                               at each entry; slow planets, or a fast moon-like body; a new table on each page
  accounts money / accounts weights   "item x li v s iij d" with a "summa" now and then; or amount and unit
                               (lb oz dr sc gr m) as in a recipe
  code order / code chance     each word of a real Latin text (1484) swapped for its number in a word list,
                               numbered in alphabetical order, or by chance
  base amounts / base code     the same kind of numbers in base 20, one sign per digit (20 signs)
  multi amounts / multi code   the same again, each base-20 digit written as a group of 1 to 3 signs

Six variants of each:
  plain        the numbers run on through lines and pages
  line         each line starts again (count from the start, sort inside the line, a new table row, a new
               account entry). For kinds where that changes nothing the text is the same as "plain".
  check        a check sign in front of each word, worked out from the word before it (its value modulo 5)
  check+line   the same, and everything starts again at each line
  carry        an amount longer than four signs is carried over into a second word (big part, small part)
  carry+line   the same, each line starts again, and no amount is carried over a line end
"""
import math
import random

import controls as c
from make_compare_texts import read

CHECK = "bfgpw"                         # check signs: used by no numeral and no unit word
DIGITS = "acdehiklmnoqrstuvxyz"         # twenty digit signs for base 20
ROMAN = ((1000, "m"), (500, "d"), (100, "c"), (50, "l"), (10, "x"), (5, "v"), (1, "i"))
VARIANTS = ["plain", "line", "check", "check+line", "carry", "carry+line"]
CODE_TEXT = "latin_1484_travel"


# ---------- ways of writing a number: each gives pieces (text, value), big end first ----------

def roman_pieces(n):
    """Additive Roman numeral in pieces, one per kind of sign. Zero is the sign o, as in old tables."""
    if n == 0:
        return [("o", 0)]
    pieces = []
    for value, sign in ROMAN:
        k, n = divmod(n, value)
        if k:
            pieces.append((sign * k, k * value))
    text, value = pieces[-1]
    if text.endswith("i"):                           # medieval habit: the last i is written j
        pieces[-1] = (text[:-1] + "j", value)
    return pieces


def roman(n):
    return "".join(text for text, _ in roman_pieces(n))


def base_digits(n, base=20):
    digits = []
    while True:
        n, d = divmod(n, base)
        digits.append(d)
        if n == 0:
            return digits[::-1]


def base_pieces(n, signs):
    """signs: one text per digit. One piece per digit."""
    digits = base_digits(n, len(signs))
    return [(signs[d], d * len(signs) ** (len(digits) - 1 - i)) for i, d in enumerate(digits)]


def split(pieces):
    """Cut a written number in two words near the middle, between pieces. None if it is short."""
    total = sum(len(text) for text, _ in pieces)
    if total <= 4 or len(pieces) < 2:
        return None
    best, run = None, 0
    for cut in range(1, len(pieces)):
        run += len(pieces[cut - 1][0])
        if best is None or abs(run - total / 2) < best[0]:
            best = (abs(run - total / 2), cut)
    cut = best[1]
    return [("".join(t for t, _ in part), sum(v for _, v in part)) for part in (pieces[:cut], pieces[cut:])]


def log_uniform(rng, low, high):
    return min(high, int(math.exp(rng.uniform(math.log(low), math.log(high + 1)))))


# ---------- what is written: each kind hands out entries, an entry is a list of numbers and unit words ----------

class Sums:
    restarts = False

    def __init__(self, rng, low, high):
        self.rng, self.low, self.high = rng, low, high

    def restart(self, where, room, line_mode):
        pass

    def entry(self):
        return [log_uniform(self.rng, self.low, self.high)]


class Count:
    restarts = True

    def __init__(self, rng, step):
        self.rng, self.step, self.n = rng, step, 0

    def restart(self, where, room, line_mode):
        if where == "line":
            self.n = 0 if self.step == 1 else self.rng.randint(0, 2000)

    def entry(self):
        self.n += 1 if self.step == 1 else self.rng.randint(1, self.step)
        return [self.n]


class Sorted:
    restarts = True

    def __init__(self, rng, high):
        self.rng, self.high, self.queue = rng, high, []

    def restart(self, where, room, line_mode):
        if where == ("line" if line_mode else "page"):
            self.queue = sorted(log_uniform(self.rng, 1, self.high) for _ in range(room))

    def entry(self):
        return [self.queue.pop(0)]


class Table:
    restarts = True

    def __init__(self, rng, fast):
        self.rng, self.fast, self.at, self.speed = rng, fast, 0, 59

    def restart(self, where, room, line_mode):
        if where == "page":
            self.speed = None if self.fast else self.rng.choice([2, 5, 31, 59])
        self.at = self.rng.randrange(30 * 60)

    def entry(self):
        self.at += self.rng.randint(710, 900) if self.speed is None else self.speed
        return [(self.at // 60) % 30, self.at % 60]


class Money:
    restarts = True

    def __init__(self, rng):
        self.rng, self.total, self.left = rng, 0, rng.randint(6, 12)

    def restart(self, where, room, line_mode):
        pass

    def parts(self, pence):
        out = []
        for unit, size in (("li", 240), ("s", 12), ("d", 1)):
            k, pence = divmod(pence, size)
            if k:
                out += [k, unit]
        return out

    def entry(self):
        if self.left == 0:
            out = ["summa"] + self.parts(self.total)
            self.total, self.left = 0, self.rng.randint(6, 12)
            return out
        pence = log_uniform(self.rng, 1, 2400)
        self.total += pence
        self.left -= 1
        return ["item"] + self.parts(pence)


class Weights:
    restarts = True

    def __init__(self, rng):
        self.rng = rng

    def restart(self, where, room, line_mode):
        pass

    def entry(self):
        unit = self.rng.choices(["lb", "oz", "dr", "sc", "gr", "m"], [1, 4, 6, 3, 2, 1])[0]
        return [log_uniform(self.rng, 1, 12), unit]


class Code:
    restarts = False

    def __init__(self, rng, words, by_chance):
        listed = sorted(set(words))
        if by_chance:
            rng.shuffle(listed)
        self.number = {w: i + 1 for i, w in enumerate(listed)}
        self.words, self.at = words, 0

    def restart(self, where, room, line_mode):
        pass

    def entry(self):
        self.at += 1
        return [self.number[self.words[(self.at - 1) % len(self.words)]]]


def _content(name, rng, size, offset):
    if name in ("code order", "base code", "multi code"):
        return Code(rng, read(CODE_TEXT)[offset:offset + size], False)
    return {"roman small": lambda: Sums(rng, 1, 199), "roman large": lambda: Sums(rng, 100, 9999),
            "count ones": lambda: Count(rng, 1), "count uneven": lambda: Count(rng, 9),
            "sorted wide": lambda: Sorted(rng, 1999), "sorted narrow": lambda: Sorted(rng, 199),
            "table slow": lambda: Table(rng, False), "table fast": lambda: Table(rng, True),
            "accounts money": lambda: Money(rng), "accounts weights": lambda: Weights(rng),
            "code chance": lambda: Code(rng, read(CODE_TEXT)[offset:offset + size], True),
            "base amounts": lambda: Sums(rng, 1, 9999), "multi amounts": lambda: Sums(rng, 1, 9999)}[name]()


KINDS = ["roman small", "roman large", "count ones", "count uneven", "sorted wide", "sorted narrow",
         "table slow", "table fast", "accounts money", "accounts weights", "code order", "code chance",
         "base amounts", "base code", "multi amounts", "multi code"]
FAMILY = {k: k.split()[0] for k in KINDS}


def same_as_plain(kind, variant):
    """True when this variant would be the very same text as another one (nothing to start again)."""
    return variant == "line" and kind.split()[0] in ("roman", "code", "base", "multi")


def make(kind, variant, shape, seed, offset=0):
    """A number text in the given shape (pages -> words per line). Returns pages -> lines -> words.

    offset: where in the Latin text the code kinds start reading (so two texts need not share words).
    """
    rng = random.Random(f"{kind}|{seed}")            # the same numbers under every variant
    content = _content(kind, rng, sum(map(sum, shape)), offset)
    family = kind.split()[0]
    if family == "base":
        signs = list(DIGITS)
        random.Random(f"digits|{seed}").shuffle(signs)
        pieces_of = lambda n: base_pieces(n, signs)
    elif family == "multi":
        key = c.verbose_key(list(range(20)), random.Random(f"groups|{seed}"))
        signs = [key[d][0] for d in range(20)]
        pieces_of = lambda n: base_pieces(n, signs)
    else:
        pieces_of = roman_pieces
    line_mode, check, carry = variant.endswith("line"), variant.startswith("check"), variant.startswith("carry")
    pages, waiting, before = [], [], None
    for page_shape in shape:
        content.restart("page", sum(page_shape), line_mode)
        before = None                                # the check chain starts again on every page
        page = []
        for length in page_shape:
            if line_mode:
                content.restart("line", length, line_mode)
                waiting, before = [], None
            line = []
            while len(line) < length:
                if not waiting:
                    waiting = list(content.entry())
                thing = waiting.pop(0)
                if isinstance(thing, tuple):         # second half of a carried amount
                    word, value = thing
                elif isinstance(thing, str):         # a unit word
                    word, value = thing, len(thing)
                else:
                    pieces = pieces_of(thing)
                    halves = split(pieces) if carry else None
                    if halves and not (line_mode and length - len(line) == 1):
                        (word, value), rest = halves
                        waiting.insert(0, rest)
                    else:
                        word, value = "".join(t for t, _ in pieces), thing
                if check:
                    word = CHECK[(before or 0) % 5] + word
                line.append(word)
                before = value
            page.append(line)
        pages.append(page)
    return pages
