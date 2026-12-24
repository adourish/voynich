"""Make texts whose nature we know: ciphers of real text, two kinds of nonsense, and shuffles.

Everything takes a seed and gives the same answer every time. Nothing here is fitted to the
manuscript. The nonsense word parts are made to look like the well-known word shapes (qo-, -dy),
but no counts were taken from it. The nonsense makers follow published ideas, not published code:
self-copying after Timm and Schinner (2020), table and grille after Rugg (2004).

Ciphers return (cipher words, key). `decode_*` turns them back, so meaning can be checked.
"""
import random
import string

SYMBOLS = string.ascii_letters + string.digits
SIGNS = "acdehiklnoqrsty"           # small alphabet for the many-letter cipher and the nonsense


# ---------- ciphers ----------

def substitution(words, seed):
    """One letter becomes one other sign, always the same one."""
    rng = random.Random(seed)
    alphabet = sorted(set("".join(words)))
    signs = list(SYMBOLS[:len(alphabet)])
    rng.shuffle(signs)
    key = dict(zip(alphabet, signs))
    return ["".join(key[c] for c in w) for w in words], key


def decode_substitution(words, key):
    back = {v: k for k, v in key.items()}
    return ["".join(back[c] for c in w) for w in words]


def homophonic(words, seed, signs_total=55):
    """Common letters get several signs, picked at random each time."""
    rng = random.Random(seed)
    text = "".join(words)
    alphabet = sorted(set(text))
    if not len(alphabet) <= signs_total <= len(SYMBOLS):
        raise ValueError("signs_total must lie between the alphabet size and 62")
    share = {c: 1 for c in alphabet}
    for _ in range(signs_total - len(alphabet)):       # next sign to the most crowded letter
        share[max(alphabet, key=lambda c: text.count(c) / share[c])] += 1
    pool = list(SYMBOLS[:signs_total])
    rng.shuffle(pool)
    key = {c: [pool.pop() for _ in range(share[c])] for c in alphabet}
    return ["".join(rng.choice(key[c]) for c in w) for w in words], key


def decode_homophonic(words, key):
    back = {s: c for c, signs in key.items() for s in signs}
    return ["".join(back[s] for s in w) for w in words]


def verbose_key(alphabet, rng, variants=1):
    """Each letter gets `variants` groups of 1 to 3 signs; no group is the start of another."""
    need = len(alphabet) * variants
    groups = list(SIGNS)
    while len(groups) < need:                          # lengthen a random short group
        short = [g for g in groups if len(g) < 3]
        if not short:
            raise ValueError("too many groups for three signs")
        g = rng.choice(short)
        groups.remove(g)
        groups += [g + s for s in rng.sample(SIGNS, 5)]
    rng.shuffle(groups)
    return {c: [groups.pop() for _ in range(variants)] for c in alphabet}


def verbose(words, seed, variants=1):
    """One letter becomes a group of one to three signs. Spaces stay where they were."""
    rng = random.Random(seed)
    key = verbose_key(sorted(set("".join(words))), rng, variants)
    return ["".join(rng.choice(key[c]) for c in w) for w in words], key


def decode_verbose(words, key):
    back = {g: c for c, groups in key.items() for g in groups}
    out = []
    for w in words:
        plain, start = "", 0
        for end in range(1, len(w) + 1):
            if w[start:end] in back:
                plain, start = plain + back[w[start:end]], end
        if start != len(w):
            raise ValueError(f"cannot decode {w!r}")
        out.append(plain)
    return out


# ---------- spaces placed by rule (the main new idea in PLAN.md, step 5) ----------

def space_table(seed, signs=SIGNS, strong=0.25):
    """Chance of a space between each pair of signs: a random quarter of pairs like to break."""
    rng = random.Random(seed)
    return {(a, b): (0.85 if rng.random() < strong else 0.03) for a in signs for b in signs}


def respace(lines, table, seed, shortest=2, longest=9):
    """Throw the spaces away and put new ones in by looking only at the two signs around a gap.

    lines: list of lists of words. Each line is treated alone, so nothing crosses a line end.
    The same rule can be used on a cipher and on nonsense, so spaces cannot favour either.
    """
    rng = random.Random(seed)
    out = []
    for line in lines:
        stream, words, current = "".join(line), [], ""
        for i, sign in enumerate(stream):
            current += sign
            if i + 1 == len(stream):
                break
            chance = table.get((sign, stream[i + 1]), 0.03)
            if len(current) >= longest or (len(current) >= shortest and rng.random() < chance):
                words.append(current)
                current = ""
        if current:
            words.append(current)
        out.append(words)
    return out


# ---------- nonsense ----------

def invent_word(rng):
    """A pronounceable-looking made-up word: start, middle, end."""
    return (rng.choice(["", "", "q", "o", "ch", "s", "d", "t", "k"]) +
            "".join(rng.choice(["a", "e", "o", "ka", "te", "ol", "ee", "i"]) for _ in range(rng.randint(1, 3))) +
            rng.choice(["", "y", "n", "r", "l", "dy", "in", "s"]))


def change_word(word, rng):
    """Change, add or drop one sign."""
    at = rng.randrange(len(word))
    kind = rng.choice(["swap", "swap", "add", "drop"])
    if kind == "drop" and len(word) > 2:
        return word[:at] + word[at + 1:]
    if kind == "add" and len(word) < 10:
        return word[:at] + rng.choice(SIGNS) + word[at:]
    return word[:at] + rng.choice(SIGNS) + word[at + 1:]


def self_copy(shape, seed, new=0.03, exact=0.25, above=0.4, reach=60):
    """Meaningless text: nearly every word copies an earlier one, often with a small change.

    shape: pages -> words per line (see loader.layout). Returns pages -> lines -> words.
    new: share of invented words. exact: share of copies left unchanged.
    above: share of copies taken from the line above. reach: how many words back others go.
    """
    rng = random.Random(seed)
    history, pages = [invent_word(rng) for _ in range(20)], []
    for page_shape in shape:
        page = []
        for length in page_shape:
            line = []
            for i in range(length):
                if rng.random() < new:
                    word = invent_word(rng)
                else:
                    if page and rng.random() < above:
                        word = page[-1][min(i, len(page[-1]) - 1)]
                    else:
                        word = history[-rng.randint(1, min(reach, len(history)))]
                    if rng.random() >= exact:
                        word = change_word(word, rng)
                line.append(word)
                history.append(word)
            page.append(line)
        pages.append(page)
    return pages


def make_table(rng, rows=40, columns=39):
    """Rugg-style table: columns repeat start / middle / end, common parts filled in more often."""
    parts = [["", "", "", "q", "qo", "o", "ch", "s", "d", "y"],
             ["ke", "te", "ka", "ol", "ee", "che", "", "od", "kai", "ta"],
             ["dy", "y", "in", "n", "l", "r", "", "aiin", "ey", "s"]]
    weights = [10, 8, 7, 6, 5, 4, 3, 2, 1, 1]
    return [[rng.choices(parts[c % 3], weights)[0] for c in range(columns)] for _ in range(rows)]


def table_grille(shape, seed, table=None, grilles=None):
    """Meaningless text: slide a card with three holes over a table of word parts.

    A grille is three row offsets, one per hole. A new grille is taken for every page.
    """
    rng = random.Random(seed)
    table = table or make_table(rng)
    grilles = grilles or [tuple(rng.randint(0, 3) for _ in range(3)) for _ in range(6)]
    rows, steps = len(table), len(table[0]) // 3
    pages, place = [], 0
    for page_shape in shape:
        grille = grilles[len(pages) % len(grilles)]
        page = []
        for length in page_shape:
            line = []
            while len(line) < length:
                row, step = divmod(place, steps)
                word = "".join(table[(row + grille[h]) % rows][step * 3 + h] for h in range(3))
                place = (place + 1) % (rows * steps)
                if word:
                    line.append(word)
            page.append(line)
        pages.append(page)
    return pages


# ---------- shuffles (pages -> lines -> words in and out; the shape never changes) ----------

def pour(words, shape):
    """Fill the shape with words in order. Stops when the words run out."""
    source, pages = iter(words), []
    for page_shape in shape:
        page = []
        for length in page_shape:
            line = []
            for _ in range(length):
                word = next(source, None)
                if word is None:
                    return pages + ([page + [line]] if line else [page] if page else [])
                line.append(word)
            page.append(line)
        pages.append(page)
    return pages


def shape_of(pages):
    return [[len(line) for line in page] for page in pages]


def flat(pages):
    return [w for page in pages for line in page for w in line]


def shuffle_all(pages, seed):
    """Words moved anywhere in the text."""
    words = flat(pages)
    random.Random(seed).shuffle(words)
    return pour(words, shape_of(pages))


def shuffle_in_page(pages, seed):
    """Words moved only inside their page."""
    rng, out = random.Random(seed), []
    for page in pages:
        words = flat([page])
        rng.shuffle(words)
        out += pour(words, shape_of([page]))
    return out


def shuffle_in_line(pages, seed):
    """Words moved only inside their line."""
    rng = random.Random(seed)
    return [[rng.sample(line, len(line)) for line in page] for page in pages]


def shuffle_letters(pages, seed):
    """Letters moved inside their word."""
    rng = random.Random(seed)
    return [[["".join(rng.sample(w, len(w))) for w in line] for line in page] for page in pages]
