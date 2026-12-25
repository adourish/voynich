"""Follow-up 11: two makers of text, built from descriptions only. New file; nothing old is touched.

    from verbose_make import book_stuff, draw, change, make, read_back

  cipher   a many-spellings cipher ("verbose homophonic"): each plain letter is written as one of K groups
           of 1 to 4 signs, and a state that changes through the text picks the group
  number   a number code: each plain word is swapped for one of its K numbers from a code book, and the
           number is written in slots that follow the order signs keep inside the book's words

The five rules for the rolling choice (the same names for both makers):
  cards          a fresh chance draw each time (even shares, or uneven like 5:2:2:2:1:1)
  count letter   spelling 1, 2 ... K, 1, 2 ... stepping with each plain letter, never starting again
  count word     the same, stepping once a written word
  count line     stepping with each letter (cipher) or word (number code), starting again at each line
  last sign      the last sign written picks the spelling; each line starts fresh

What is taken from the book (first half only, one Currier language at a time): runs of 1 to 4 signs seen
at word starts, word ends, anywhere, and as whole short words (the cipher's groups are drawn from these),
and the one row of signs fitted by numbers_tests.fit_row (the number code's slots are cut from it).
The table of which sign follows which across a space is NOT used.

No outside program was downloaded or run. The cipher follows public summaries of the Naibbe cipher
(pieces of one or two letters, several tables, cards) and of its line-reset variant (last sign, fresh
lines); its real tables are not known to us.
"""
import random
from collections import Counter

import numpy as np

import numbers_tests as nt
from loader import glyphs
from make_compare_texts import read

PLAIN = ["latin_1484_travel", "italian_1350s_chronicle"]
RULES = ["cards", "count letter", "count word", "count line", "last sign"]
KS = (2, 4, 8)
ABSTRACT = "abdefgijklmnopqrstuvxyz"          # made-up signs for texts that must not use the book
TOP = 120                                      # runs kept per length in each pool


# ---------- what is taken from the book ----------

def pools_from(spell, freq):
    """Runs of 1 to 4 signs with their counts: {"start", "end", "any", "whole"} -> list of (run, count)."""
    single = Counter()
    for s, f in zip(spell, freq):
        for g in s:
            single[g] += int(f)
    ok = {g for g, n in single.items() if n >= 50 and g.isascii() and g.isalpha()} - {"c", "h"}
    counts = {k: Counter() for k in ("start", "end", "any", "whole")}
    for s, f in zip(spell, freq):
        f, size = int(f), len(s)
        for n in (1, 2, 3, 4):
            for i in range(size - n + 1):
                run = s[i:i + n]
                if not set(run) <= ok:
                    continue
                counts["any"][run] += f
                if i == 0:
                    counts["start"][run] += f
                if i + n == size:
                    counts["end"][run] += f
                if n == size:
                    counts["whole"][run] += f
    out = {}
    for name, cnt in counts.items():
        keep = []
        for n in (1, 2, 3, 4):
            runs = sorted((r for r in cnt if len(r) == n), key=lambda r: (-cnt[r], r))[:TOP]
            keep += [(r, cnt[r]) for r in runs]
        out[name] = keep
    return out, {g: single[g] for g in ok}


def abstract_pools(seed=0, top=TOP):
    """Pools of made-up signs, for texts that must not use the book. Every run counts the same."""
    rng = random.Random(seed)
    signs = list(ABSTRACT)
    runs = [(s,) for s in signs]
    for n in (2, 3, 4):
        seen = set()
        while len(seen) < min(top, len(signs) ** n - 20):
            seen.add(tuple(rng.choice(signs) for _ in range(n)))
        runs += sorted(seen)
    pool = [(r, 1) for r in runs]
    return {k: pool for k in ("start", "end", "any", "whole")}, {s: 1 for s in signs}


def slot_row(spell):
    """The book's own sign order: the plain row of follow-up 5, as a list of signs."""
    ids, _ = nt.sign_table(spell)
    plain, _ = nt.fit_row(nt.pad(spell, ids), len(ids))
    names = list(ids)
    # a lone c or h is left out: next to another sign it would be read back as ch or sh
    return [names[i] for i in plain if names[i].isascii() and names[i].isalpha() and names[i] not in ("c", "h")]


def book_stuff(spell, freq):
    """Everything a maker may take from (the first half of) the book."""
    pools, sign_count = pools_from(spell, freq)
    return {"pools": pools, "sign_count": sign_count, "row": slot_row(spell)}


# ---------- plain text ----------

_plain = {}


def plain_words(book, stage):
    """The first half of a plain text for exploring, the second half for the check."""
    if book not in _plain:
        _plain[book] = read(book)
    words = _plain[book]
    half = len(words) // 2
    return words[:half] if stage == "explore" else words[half:]


def all_words(book):
    plain_words(book, "explore")
    return _plain[book]


# ---------- the rolling choice ----------

def odds_for(k, odds):
    return [1.0] * k if odds == "flat" else [5.0 if i == 0 else 2.0 if i < (k + 1) // 2 else 1.0 for i in range(k)]


class Roll:
    """The state that picks which spelling is written next."""

    def __init__(self, rule, k, odds, sign_state, rng):
        self.rule, self.k, self.rng, self.sign_state = rule, k, rng, sign_state
        self.weights = odds_for(k, odds)
        self.letters = self.words = self.in_line = 0
        self.last = None

    def new_line(self):
        self.in_line, self.last = 0, None

    def pick(self):
        if self.rule == "cards":
            return self.rng.choices(range(self.k), self.weights)[0]
        if self.rule == "count letter":
            return self.letters % self.k
        if self.rule == "count word":
            return self.words % self.k
        if self.rule == "count line":
            return self.in_line % self.k
        if self.rule == "last sign":
            return 0 if self.last is None else self.sign_state[self.last]
        raise ValueError(self.rule)


# ---------- the many-spellings cipher ----------

def build_table(letters, k, pool, rng, weights, by_count, family, taken=(), free=True):
    """Each letter gets k groups from the pool. free: no group is the start of another (or of one in `taken`).
    family: chance that a further spelling is an earlier one with one sign changed. None if the pool runs out."""
    chosen = list(taken)

    def clash(g, h):
        return g[:len(h)] == h or h[:len(g)] == g if free else g == h

    left = [(g, weights[len(g) - 1] * (n if by_count else 1)) for g, n in pool]
    left = [x for x in left if x[1] > 0 and not any(clash(x[0], h) for h in chosen)]
    signs = sorted({s for g, _ in pool for s in g})
    table = {x: [] for x in letters}
    for i in range(k):
        for letter in letters:
            g = None
            if i and rng.random() < family:
                for _ in range(20):
                    base = list(rng.choice(table[letter]))
                    base[rng.randrange(len(base))] = rng.choice(signs)
                    cand = tuple(base)
                    if not any(clash(cand, h) for h in chosen):
                        g = cand
                        break
            if g is None:
                if not left:
                    return None
                g = left[rng.choices(range(len(left)), [w for _, w in left])[0]][0]
            table[letter].append(g)
            chosen.append(g)
            left = [x for x in left if not clash(x[0], g)]
    return table


def cipher_key(setting, stuff):
    """The tables: lone letter, first letter, middle letter, last letter. None if they cannot be built."""
    words = all_words(setting["book"])
    letters = [x for x, _ in Counter("".join(words)).most_common()]
    rng = random.Random(setting["key"])
    k, w, by, fam, pools = setting["K"], setting["weights"], setting["by_count"], setting["family"], stuff["pools"]
    if setting["tables"] == "one":
        t = build_table(letters, k, pools["any"], rng, w, by, fam)
        tabs = {"lone": t, "first": t, "middle": t, "last": t}
    elif setting["unit"] == "words":
        first = build_table(letters, k, pools["start"], rng, w, by, fam)
        middle = build_table(letters, k, pools["any"], rng, w, by, fam)
        last = middle and build_table(letters, k, pools["end"], rng, w, by, fam,
                                      taken=[g for gs in middle.values() for g in gs])
        tabs = {"lone": first, "first": first, "middle": middle, "last": last}
    else:
        lone = build_table(letters, k, pools["whole"], rng, w, by, fam, free=False)
        first = build_table(letters, k, pools["start"], rng, w, by, fam)
        last = build_table(letters, k, pools["end"], rng, w, by, fam)
        tabs = {"lone": lone, "first": first, "middle": first, "last": last}
    if any(t is None for t in tabs.values()):
        return None
    signs = sorted({s for t in tabs.values() for gs in t.values() for g in gs for s in g})
    return {"tables": tabs, "sign_state": {s: rng.randrange(k) for s in signs}}


def plain_units(setting, need, stage, rng):
    """What each written word stands for: a plain word, or a piece of one or two plain letters."""
    words = plain_words(setting["book"], stage)
    start = rng.randrange(len(words))
    words = words[start:] + words[:start]
    if setting["unit"] == "words":
        return (words * (need // len(words) + 1))[:need]
    stream = "".join(words)
    units, at = [], 0
    while len(units) < need:
        if at + 2 > len(stream):
            at = 0
        n = 1 if rng.random() < setting["single"] else 2
        units.append(stream[at:at + n])
        at += n
    return units


def place(j, n):
    return "lone" if n == 1 else "first" if j == 0 else "last" if j == n - 1 else "middle"


def make_cipher(setting, stuff, shape, seed, stage="explore", key=None, tell=None):
    """Pages -> lines -> words (strings of signs). tell: a dict that gets the plain units, for the read-back test."""
    key = key or cipher_key(setting, stuff)
    if key is None:
        return None
    rng = random.Random(seed)
    tabs = key["tables"]
    units = plain_units(setting, sum(map(sum, shape)), stage, rng)
    lone = {g for gs in tabs["lone"].values() for g in gs} if setting["tables"] != "one" else set()
    roll = Roll(setting["rule"], setting["K"], setting["odds"], key["sign_state"], rng)
    pages, n, clashes = [], 0, 0
    for page in shape:
        out = []
        for count in page:
            roll.new_line()
            line = []
            for u in units[n:n + count]:
                groups = []
                for j, letter in enumerate(u):
                    options = tabs[place(j, len(u))][letter]
                    s = roll.pick()
                    g = options[s]
                    if j == 1 and len(u) == 2 and lone:           # a pair must not look like a lone letter
                        for step in range(1, len(options)):
                            if groups[0] + g not in lone:
                                break
                            g = options[(s + step) % len(options)]
                        else:
                            clashes += 1
                    groups.append(g)
                    roll.last = g[-1]
                    roll.letters += 1
                    roll.in_line += 1
                roll.words += 1
                line.append("".join(s for g in groups for s in g))
            n += count
            out.append(line)
        pages.append(out)
    if tell is not None:
        tell.update({"units": units, "clashes": clashes})
    return pages


def read_cipher(pages, setting, key, signs=glyphs):
    """Turn cipher words back into plain units. Raises ValueError if a word cannot be read."""
    tabs = key["tables"]
    back = {name: {g: letter for letter, gs in t.items() for g in gs} for name, t in tabs.items()}

    def eat(word, at, table):
        for end in range(at + 1, min(at + 4, len(word)) + 1):
            if word[at:end] in table:
                return table[word[at:end]], end
        raise ValueError(f"cannot read {word!r}")

    out = []
    for page in pages:
        for line in page:
            for w in line:
                word = tuple(signs(w))
                if setting["tables"] == "one":
                    plain, at = "", 0
                    while at < len(word):
                        letter, at = eat(word, at, back["first"])
                        plain += letter
                elif setting["unit"] == "pairs":
                    if word in back["lone"]:
                        plain = back["lone"][word]
                    else:
                        a, at = eat(word, 0, back["first"])
                        if word[at:] not in back["last"]:
                            raise ValueError(f"cannot read {word!r}")
                        plain = a + back["last"][word[at:]]
                else:
                    plain, at = eat(word, 0, back["first"])
                    rest = {**back["middle"], **back["last"]}
                    while at < len(word):
                        letter, at = eat(word, at, rest)
                        plain += letter
                out.append(plain)
    return out


# ---------- the number code ----------

def notation(setting, stuff, capacity, rng):
    """Cut the row into slots and give each slot its digits. Returns (slots, digits) or None if too small.

    digits[j] is the list of strings of slot j; digits[j][0] is the empty string, standing for zero."""
    row = list(stuff["row"])
    n_slots = setting["slots"]
    if len(row) < n_slots:
        return None
    cuts = sorted(rng.sample(range(1, len(row)), n_slots - 1))
    slots = [row[a:b] for a, b in zip([0] + cuts, cuts + [len(row)])]
    count = stuff["sign_count"]

    def ordered(strings, first_sign):
        if setting["fill"] == "chance":
            rng.shuffle(strings)
            return strings
        return sorted(strings, key=lambda s: -count.get(first_sign[s], 0))

    def build(level):
        digits = []
        for slot in slots:
            strings, first = [], {}
            for a in slot:
                first[(a,)] = a
                strings.append((a,))
            if level >= 1:
                for a in slot:
                    first[(a, a)] = a
                    strings.append((a, a))
            if level >= 2:
                for i, a in enumerate(slot):
                    for b in slot[i + 1:]:
                        first[(a, b)] = a
                        strings.append((a, b))
            if level >= 3:
                for i, a in enumerate(slot):
                    for j, b in enumerate(slot[i + 1:], i + 1):
                        for cc in slot[j + 1:]:
                            first[(a, b, cc)] = a
                            strings.append((a, b, cc))
            digits.append([()] + ordered(strings, first))
        return digits

    for level in range(1 if setting["rich"] else 0, 4):
        state = rng.getstate()
        digits = build(level)
        if int(np.prod([float(len(d)) for d in digits])) > capacity:
            return slots, digits
        rng.setstate(state)
    return None


def write_number(n, digits, small_first):
    """A number as its non-empty digit strings, in row order."""
    order = range(len(digits)) if small_first else range(len(digits) - 1, -1, -1)
    got = {}
    for j in order:
        n, d = divmod(n, len(digits[j]))
        got[j] = digits[j][d]
    if n:
        raise ValueError("number too large for the notation")
    return [got[j] for j in range(len(digits)) if got[j]]


def number_key(setting, stuff):
    words = all_words(setting["book"])
    rng = random.Random(setting["key"])
    count = Counter(words)
    if setting["order"] == "freq":
        listed = sorted(count, key=lambda w: (-count[w], w))
    elif setting["order"] == "alpha":
        listed = sorted(count)
    else:
        listed = sorted(count)
        rng.shuffle(listed)
    k, v = setting["K"], len(listed)
    made = notation(setting, stuff, v * k + 1, rng)
    if made is None:
        return None
    slots, digits = made
    signs = sorted({s for slot in slots for s in slot})
    return {"rank": {w: i for i, w in enumerate(listed)}, "words": listed, "slots": slots, "digits": digits,
            "sign_state": {s: rng.randrange(k) for s in signs}}


def code_number(rank, s, k, v, block):
    return rank * k + s + 1 if block else s * v + rank + 1


def make_number(setting, stuff, shape, seed, stage="explore", key=None, tell=None):
    key = key or number_key(setting, stuff)
    if key is None:
        return None
    rng = random.Random(seed)
    words = plain_words(setting["book"], stage)
    start = rng.randrange(len(words))
    words = words[start:] + words[:start]
    k, v = setting["K"], len(key["words"])
    small_first = setting["endian"] == "small first"
    roll = Roll(setting["rule"], k, setting["odds"], key["sign_state"], rng)
    pages, at, plain = [], 0, []
    for page in shape:
        out = []
        for count in page:
            roll.new_line()
            line = []
            while len(line) < count:
                w = words[at % len(words)]
                at += 1
                parts = write_number(code_number(key["rank"][w], roll.pick(), k, v, setting["block"]),
                                     key["digits"], small_first)
                if len(parts) >= 2 and count - len(line) >= 2 and rng.random() < setting["split"]:
                    cut = len(parts) // 2
                    pieces = [parts[:cut], parts[cut:]]
                else:
                    pieces = [parts]
                for piece in pieces:
                    line.append("".join(s for g in piece for s in g))
                roll.last = parts[-1][-1]
                roll.letters += len(w)
                roll.words += 1
                roll.in_line += 1
                plain.append(w)
            out.append(line)
        pages.append(out)
    if tell is not None:
        tell.update({"units": plain})
    return pages


def read_number(pages, setting, key, signs=glyphs):
    """Turn number words back into plain words (only for texts made with no carried numbers)."""
    k, v = setting["K"], len(key["words"])
    small_first = setting["endian"] == "small first"
    where = {s: j for j, slot in enumerate(key["slots"]) for s in slot}
    index = [{d: i for i, d in enumerate(ds)} for ds in key["digits"]]
    sizes = [len(ds) for ds in key["digits"]]
    out = []
    for page in pages:
        for line in page:
            for w in line:
                held = {}
                for s in signs(w):
                    held.setdefault(where[s], []).append(s)
                value = [index[j][tuple(held.get(j, ()))] for j in range(len(sizes))]
                n, scale = 0, 1
                for j in (range(len(sizes)) if small_first else range(len(sizes) - 1, -1, -1)):
                    n += value[j] * scale
                    scale *= sizes[j]
                n -= 1
                rank = n // k if setting["block"] else n % v
                out.append(key["words"][rank])
    return out


# ---------- settings: a chance draw, and a small change ----------

def _field(maker, name, rng):
    if name == "book":
        return rng.choice(PLAIN)
    if name == "K":
        return rng.choice(KS)
    if name == "rule":
        return rng.choice(RULES)
    if name == "odds":
        return rng.choice(["flat", "skew"])
    if name == "key":
        return rng.randrange(10 ** 6)
    if maker == "cipher":
        return {"unit": lambda: rng.choice(["words", "pairs"]),
                "single": lambda: round(rng.uniform(0.2, 0.8), 2),
                "tables": lambda: rng.choice(["one", "position"]),
                "weights": lambda: [round(rng.random(), 2) for _ in range(4)],
                "by_count": lambda: rng.random() < 0.5,
                "family": lambda: rng.choice([0.0, 0.0, round(rng.random(), 2)])}[name]()
    return {"order": lambda: rng.choice(["freq", "alpha", "chance"]),
            "block": lambda: rng.random() < 0.5,
            "slots": lambda: rng.randint(3, 6),
            "rich": lambda: rng.random() < 0.5,
            "fill": lambda: rng.choice(["common", "chance"]),
            "endian": lambda: rng.choice(["small first", "big first"]),
            "split": lambda: rng.choice([0.0, round(rng.uniform(0.05, 0.6), 2)])}[name]()


FIELDS = {"cipher": ["book", "unit", "single", "K", "rule", "odds", "tables", "weights", "by_count", "family", "key"],
          "number": ["book", "K", "rule", "odds", "order", "block", "slots", "rich", "fill", "endian", "split", "key"]}


def draw(maker, index, tag="draw"):
    """Setting number `index` of a maker, drawn by chance."""
    rng = random.Random(f"verbose-{tag}-{maker}-{index}")
    s = {"maker": maker, "index": index}
    for name in FIELDS[maker]:
        s[name] = _field(maker, name, rng)
    return s


def change(setting, index, tag):
    """A small change: one or two fields of a good setting drawn again."""
    rng = random.Random(f"verbose-{tag}-{setting['maker']}-{index}")
    s = dict(setting)
    s["index"] = index
    for name in rng.sample(FIELDS[s["maker"]], rng.choice([1, 2])):
        s[name] = _field(s["maker"], name, rng)
    return s


def make(setting, stuff, shape, seed, stage="explore", tell=None):
    if setting["maker"] == "cipher":
        return make_cipher(setting, stuff, shape, seed, stage, tell=tell)
    return make_number(setting, stuff, shape, seed, stage, tell=tell)
