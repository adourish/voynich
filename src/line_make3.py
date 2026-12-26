"""Line maker, version 3. Versions 1 and 2 are left as they were.

Changes, each from a counted fault found in the second blind reading (BLIND4.md):
  clean stock     new words are drawn from words seen inside lines only (not line-first, not line-last, not in a
                  paragraph's first line), so marks that belong to a place are not carried to other places
  marks           a line-start or paragraph-start sign is not put on a word that already starts with y, d, s, q or a
                  tall sign; a first-line p or f takes the place of a tall sign when it would sit beside one
  near copies     a changed copy must be a real word one sign away, not a word with a random sign in it
  whole reuse     a word can be taken unchanged from earlier in the same line (p_same) or from the line above (p_up),
                  with common words favoured
It still has no message. Fitted numbers: p_chain, p_same, p_up, p_near, p_reuse, p_split, gamma, k.

    from line_make3 import learn, make
"""
import random
from collections import Counter, defaultdict

import line_make2 as v2
from line_make import GALLOWS, SW, set_switch, page_rows
from line_make2 import chain_word, split, tie_weight

FRONT = ("y", "d", "s", "q") + GALLOWS


def one_away(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]:
        i += 1
    return a[i:] == b[i + 1:]


def learn(pages):
    L = v2.learn(pages)
    rows = page_rows(pages)
    stock = Counter(w for pg in rows for starts, ws in pg if not starts for w in ws[1:-1])
    L["stock"] = (list(stock), list(stock.values()))
    L["count"] = stock
    nxt2 = defaultdict(Counter)
    for w, c in stock.items():
        seq = ("^", "^") + w + ("$",)
        for i in range(2, len(seq)):
            nxt2[(seq[i - 2], seq[i - 1])][seq[i]] += c
    L["chain2"] = {a: (list(c), list(c.values())) for a, c in nxt2.items()}
    L["by_len"] = defaultdict(list)
    for w in stock:
        L["by_len"][len(w)].append(w)
    L["near"] = {}
    return L


def neighbour(L, w, rng):
    got = L["near"].get(w)
    if got is None:
        ws = [x for n in (len(w) - 1, len(w), len(w) + 1) for x in L["by_len"].get(n, []) if one_away(w, x)]
        got = L["near"][w] = (ws, [L["count"][x] for x in ws])
    return rng.choices(*got)[0] if got[0] else w


def pick(L, words, rng):
    return rng.choices(words, [L["count"].get(w, 0) + 1 for w in words])[0]


def make(setting, L, shape, seed):
    rng = random.Random(seed)
    g = lambda x: setting[x]
    a1 = g("p_same")
    a2 = a1 + g("p_up")
    a3 = a2 + g("p_near")
    a4 = a3 + g("p_reuse")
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
                        if base and r < a1:
                            w = pick(L, base, rng)
                        elif above and a1 <= r < a2:
                            w = pick(L, above, rng)
                        elif (base or above) and a2 <= r < a3:
                            near = base[-3:] + (above[max(0, j - 2):j + 3] if above else [])
                            w = neighbour(L, rng.choice(near), rng) if near else rng.choices(*L["stock"])[0]
                        elif written and a3 <= r < a4:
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
                    if s[0] not in FRONT and rng.random() < L["para"][0] / 0.9:
                        s = (rng.choices(L["para"][1], L["para"][2])[0],) + s
                elif j == 0:
                    if s[0] not in FRONT and rng.random() < L["line"][0]:
                        s = (rng.choices(L["line"][1], L["line"][2])[0],) + s
                elif starts and rng.random() < L["first line p"]:
                    sign = "f" if rng.random() < L["f share"] else "p"
                    at = [i for i, x in enumerate(s) if x in ("t", "k")]
                    i = 2 if s[:2] == ("q", "o") else (1 if s[0] == "o" else 0)
                    if at and (rng.random() < 0.3 or i in at or i - 1 in at):
                        s = s[:at[0]] + (sign,) + s[at[0] + 1:]
                    elif not any(x in GALLOWS for x in s[max(0, i - 1):i + 1]):
                        s = s[:i] + (sign,) + s[i:]
                if j == n - 1 and n > 1 and rng.random() < L["end m"] and s[-1] in ("n", "r", "l", "y"):
                    s = (s[:-4] if s[-4:] == ("a", "i", "i", "n") else s[:-3] if s[-3:] == ("a", "i", "n") else s[:-1])
                    s = s + (("a", "m") if not s or s[-1] != "a" else ("m",))
                shown.append("".join(s))
            lines.append(shown)
            above = base
        out.append(lines)
    return out


def reuse(text):
    """Two numbers for the fit: share of a line's words also in the line above; words that come back later in
    their own line (not next to themselves), per word. text: pages -> lines -> words."""
    share = pairs = back = n = 0
    for pg in text:
        for line in pg:
            n += len(line)
            back += sum(w in line[:max(0, i - 1)] for i, w in enumerate(line))
        for up, lo in zip(pg, pg[1:]):
            pairs += 1
            share += len(set(up) & set(lo)) / len(set(lo))
    return {"line above": share / max(1, pairs), "comes back": back / max(1, n)}
