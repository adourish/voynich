"""Round 9: line maker, version 2. Version 1 (line_make.py) is left as it was.

Changes, each aimed at one miss of version 1 (LINEMAKER.md):
  word shape      built words look two signs back, not one                      (letters, space rule)
  the tie         the next word's first sign is fitted to the WHOLE word before when that word is common,
                  else to its last two signs, else to its last sign              (what the whole first word adds)
  copying         a copy comes from near the same place in the line above (up to two places either side),
                  or from the last three words of the same line; not always the exact place above
                                                                                 (near copies, the period finder's beat)
  split words     sometimes a word is written as two words, cut at a place where real words are cut
                                                                                 (split words)
It still has no message. Fitted numbers: p_chain, p_reuse, p_above, p_recent, p_change, p_split, gamma, k.

    from line_make2 import learn, make
"""
import random
from collections import Counter, defaultdict

import line_make as v1
from line_make import GALLOWS, SW, set_switch, page_rows


def learn(pages):
    L = v1.learn(pages)
    rows = page_rows(pages)
    stock = Counter(w for pg in rows for _s, ws in pg for w in ws)
    nxt2 = defaultdict(Counter)
    for w, c in stock.items():
        seq = ("^", "^") + w + ("$",)
        for i in range(2, len(seq)):
            nxt2[(seq[i - 2], seq[i - 1])][seq[i]] += c
    L["chain2"] = {a: (list(c), list(c.values())) for a, c in nxt2.items()}
    # the tie at three depths
    by_word, by_two, by_one, first = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter), Counter()
    for pg in rows:
        for _s, ws in pg:
            for a, b in zip(ws, ws[1:]):
                by_word[a][b[0]] += 1
                by_two[a[-2:]][b[0]] += 1
                by_one[a[-1]][b[0]] += 1
                first[b[0]] += 1
    n = sum(first.values())
    L["first"] = {b: c / n for b, c in first.items()}
    L["by_word"] = {a: c for a, c in by_word.items() if sum(c.values()) >= 12}
    L["by_two"] = {a: c for a, c in by_two.items() if sum(c.values()) >= 25}
    L["by_one"] = dict(by_one)
    # where real words are cut: a pair of neighbours whose joined form is itself a word of the stock
    cuts = Counter()
    for pg in rows:
        for _s, ws in pg:
            for a, b in zip(ws, ws[1:]):
                if a + b in stock:
                    cuts[(a[-1], b[0])] += 1
    L["cuts"] = cuts
    return L


def tie_weight(L, prev, b):
    base = L["first"].get(b, 1e-4)
    for table, key in ((L["by_word"], prev), (L["by_two"], prev[-2:]), (L["by_one"], prev[-1])):
        c = table.get(key)
        if c:
            tot = sum(c.values())
            return ((c.get(b, 0) + 0.5) / (tot + 0.5 * len(L["first"]))) / base
    return 1.0


def chain_word(L, rng):
    for _ in range(50):
        w, a, b = [], "^", "^"
        while len(w) < 12:
            ks, vs = L["chain2"][(a, b)]
            a, b = b, rng.choices(ks, vs)[0]
            if b == "$":
                break
            w.append(b)
        if w and b == "$":
            return tuple(w)
    return rng.choices(*L["stock"])[0]


def split(w, L, rng):
    at = [(i, L["cuts"].get((w[i - 1], w[i]), 0)) for i in range(1, len(w))]
    at = [(i, c) for i, c in at if c > 0]
    if not at:
        return None
    i = rng.choices([i for i, _c in at], [c for _i, c in at])[0]
    return w[:i], w[i:]


def make(setting, L, shape, seed):
    rng = random.Random(seed)
    g = lambda x: setting[x]
    out = []
    for page in shape:
        rates = rng.choice(L["settings"])
        written, above, lines = [], None, []
        for starts, n in page:
            base, shown, wait = [], [], None
            for j in range(n):
                if wait is not None:
                    w, wait = wait, None
                else:
                    cands = []
                    for _ in range(g("k") if j else 1):
                        r = rng.random()
                        w = None
                        if above and r < g("p_above"):
                            i = j + rng.choice((-2, -1, 0, 0, 1, 2))
                            if 0 <= i < len(above):
                                w = above[i]
                        elif base and r < g("p_above") + g("p_recent"):
                            w = rng.choice(base[-3:])
                        if w is not None:
                            if rng.random() < g("p_change") and len(w) > 1:
                                i = rng.randrange(len(w))
                                w = w[:i] + (rng.choices(*L["signs"])[0],) + w[i + 1:]
                        elif written and r < g("p_above") + g("p_recent") + g("p_reuse"):
                            w = rng.choice(written)
                        else:
                            w = chain_word(L, rng) if rng.random() < g("p_chain") else rng.choices(*L["stock"])[0]
                            for name, fn in SW:
                                if fn(w):
                                    w = set_switch(name, w, int(rng.random() < rates[name]))
                        cands.append(w)
                    if j and g("gamma") > 0:
                        w = rng.choices(cands, [tie_weight(L, base[-1], c[0]) ** g("gamma") for c in cands])[0]
                    else:
                        w = cands[0]
                    if j < n - 1 and len(w) >= 4 and rng.random() < g("p_split"):
                        two = split(w, L, rng)
                        if two:
                            w, wait = two
                base.append(w)
                written.append(w)
                s = w
                if j == 0 and starts:
                    if s[0] not in GALLOWS and rng.random() < L["para"][0] / 0.9:
                        s = (rng.choices(L["para"][1], L["para"][2])[0],) + s
                elif j == 0:
                    if rng.random() < L["line"][0]:
                        s = (rng.choices(L["line"][1], L["line"][2])[0],) + s
                elif starts and rng.random() < L["first line p"]:
                    sign = "f" if rng.random() < L["f share"] else "p"
                    at = [i for i, x in enumerate(s) if x in ("t", "k")]
                    if at and rng.random() < 0.3:
                        s = s[:at[0]] + (sign,) + s[at[0] + 1:]
                    else:
                        i = 2 if s[:2] == ("q", "o") else (1 if s[0] == "o" else 0)
                        s = s[:i] + (sign,) + s[i:]
                if j == n - 1 and n > 1 and rng.random() < L["end m"] and s[-1] in ("n", "r", "l", "y"):
                    s = (s[:-4] if s[-4:] == ("a", "i", "i", "n") else s[:-3] if s[-3:] == ("a", "i", "n") else s[:-1])
                    s = s + (("a", "m") if not s or s[-1] != "a" else ("m",))
                shown.append("".join(s))
            lines.append(shown)
            above = base
        out.append(lines)
    return out
