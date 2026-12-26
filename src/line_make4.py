"""Line maker, version 4. Not fitted or scored yet. Versions 1 to 3 are left as they were.

Built on the design six of seven panel models gave in round 11 (ROUND11.md): a rich-get-richer rule with a discount
(a Pitman-Yor process), and new words made by changing one slot of an existing word.

For each word place on a page, with a running count of every word written on the page so far:
  reuse      an existing page word w is chosen with weight (count of w, minus the discount d); words in this line or
             the line above get an extra weight "local". Words used once have little pull, so the common words are
             the ones repeated.
  new word   chosen with weight (alpha + d x number of different words so far). A new word is made
               - by changing one slot of a parent word (chance p_edit), kept only if every step of it is a step seen
                 in real words; the parent is drawn by count from the page's words so far, or from the stock
               - or fresh from the stock or the sign chain, as before
  The marks by place, the page settings and the tie between neighbours are as in version 3.
It still has no message. Numbers to fit: alpha, d, local, p_edit, p_chain, p_split, gamma, k.

    from line_make4 import learn, make
"""
import random
from collections import Counter

import line_make3 as v3
from line_make import GALLOWS, SW, set_switch, page_rows
from line_make2 import chain_word, split, tie_weight
from line_make3 import FRONT


def learn(pages):
    L = v3.learn(pages)
    c = Counter(s for w, n in L["count"].items() for s in w for _ in range(n))
    L["signs4"] = (list(c), list(c.values()))
    return L


def legal(L, w):
    seq = ("^", "^") + w + ("$",)
    return all((seq[i - 2], seq[i - 1]) in L["chain2"] and seq[i] in L["chain2"][(seq[i - 2], seq[i - 1])][0]
               for i in range(2, len(seq)))


def edit(L, w, rng):
    for _ in range(12):
        r, i = rng.random(), rng.randrange(len(w))
        s = rng.choices(*L["signs4"])[0]
        x = w[:i] + (s,) + w[i + 1:] if r < 0.6 else (w[:i] + (s,) + w[i:] if r < 0.85 else w[:i] + w[i + 1:])
        if x and x != w and legal(L, x):
            return x
    return w


def make(setting, L, shape, seed):
    rng = random.Random(seed)
    g = lambda x: setting[x]
    out = []
    for page in shape:
        rates = rng.choice(L["settings"])
        count, above, lines = Counter(), [], []
        for starts, n in page:
            base, shown, wait = [], [], None
            for j in range(n):
                if wait is not None:
                    w, wait = wait, None
                else:
                    near = set(base) | set(above)
                    words = list(count)
                    weights = [max(count[x] - g("d"), 0.0) + (g("local") if x in near else 0.0) for x in words]
                    new = g("alpha") + g("d") * len(count)
                    cands = []
                    for _ in range(g("k") if j else 1):
                        if words and rng.random() * (sum(weights) + new) < sum(weights):
                            w = rng.choices(words, weights)[0]
                        else:
                            if rng.random() < g("p_edit"):
                                parent = rng.choices(words, [count[x] for x in words])[0] if words else rng.choices(*L["stock"])[0]
                                w = edit(L, parent, rng)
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
                count[w] += 1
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


reuse = v3.reuse
