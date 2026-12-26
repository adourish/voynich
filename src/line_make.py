"""Round 9: the "line maker". The making process the panel described in round 8, built as a text-maker.

Everything it knows is learned from the first half of the open pages of one Currier language:
  1. page settings   each made page takes the four spelling leanings (-ain/-aiin, e/ee, k/t, ch/sh) of one real page
  2. words           a new word is a real word drawn by how common it is, or (chance p_chain) built sign by sign,
                     each sign chosen from what follows the sign before it in real words
  3. reuse           with chance p_reuse the next word is a word already written on this page
  4. copy            with chance p_copy it is the word standing at the same place in the line above, often with
                     one sign changed
  5. the tie         several candidates are made and one is picked by how well its first sign suits the last
                     sign of the word before (strength gamma). The tie starts afresh on every line
  6. dressing, last  a tall sign in front of a paragraph's first word; p or f along its first line; d, y or s in
                     front of other line-first words; an m ending on some line-last words
It has no message: nothing is enciphered. Four numbers are fitted (p_chain, p_reuse, p_copy, gamma, and the
number of candidates); the rest are counted straight off the first half.

    from line_make import learn, make
"""
import random
from collections import Counter, defaultdict

from loader import glyphs
import pagetail_run as pt

GALLOWS = ("p", "t", "k", "f")
SW = list(pt.SWITCHES.items())


def page_rows(pages):
    """[(starts_paragraph, [sign-tuples])] for each page, paragraph lines only."""
    out = []
    for p in pages:
        rows = [(bool(l.starts_paragraph), [tuple(glyphs(w)) for w in l.words if glyphs(w)])
                for l in p.lines if l.kind[:1] == "P" and l.words]
        out.append([(s, ws) for s, ws in rows if ws])
    return out


def set_switch(name, g, want):
    if name == "-ain / -aiin":
        cut = 4 if g[-4:] == ("a", "i", "i", "n") else 3
        return g[:-cut] + (("a", "i", "i", "n") if want else ("a", "i", "n"))
    if name == "one e / two e":
        end = ("d", "y") if g[-2:] == ("d", "y") else ("y",)
        body = g[:-len(end)]
        k = 0
        while k < len(body) and body[-1 - k] == "e":
            k += 1
        return body[:len(body) - k] + ("e",) * (want + 1) + end
    pair = ("k", "t") if name == "k / t" else ("ch", "sh")
    for i, x in enumerate(g):
        if x in pair:
            return g[:i] + (pair[want],) + g[i + 1:]
    return g


def learn(pages):
    rows = page_rows(pages)
    L = {}
    stock = Counter(w for pg in rows for _s, ws in pg for w in ws)
    L["stock"] = (list(stock), list(stock.values()))
    nxt = defaultdict(Counter)
    for w, c in stock.items():
        seq = ("^",) + w + ("$",)
        for a, b in zip(seq, seq[1:]):
            nxt[a][b] += c
    L["chain"] = {a: (list(c), list(c.values())) for a, c in nxt.items()}
    L["signs"] = (list(nxt["^"]), list(nxt["^"].values()))
    # the tie: how much more often first sign b follows last sign a, inside a line
    pair, last, first = Counter(), Counter(), Counter()
    for pg in rows:
        for _s, ws in pg:
            for a, b in zip(ws, ws[1:]):
                pair[(a[-1], b[0])] += 1
                last[a[-1]] += 1
                first[b[0]] += 1
    n = sum(pair.values())
    L["tie"] = {(a, b): ((pair[(a, b)] + 0.5) / (last[a] + 0.5 * len(first))) / ((first[b] + 0.5) / (n + 0.5 * len(first)))
                for a in last for b in first}
    # page settings
    glob = {}
    for name, fn in SW:
        v = [r[1] for pg in rows for _s, ws in pg for w in ws for r in [fn(w)] if r]
        glob[name] = sum(v) / len(v)
    L["settings"] = []
    for pg in rows:
        one = {}
        for name, fn in SW:
            v = [r[1] for _s, ws in pg for w in ws for r in [fn(w)] if r]
            one[name] = (sum(v) + 5 * glob[name]) / (len(v) + 5)
        L["settings"].append(one)
    # dressing, counted
    mid = Counter(w[0] for pg in rows for _s, ws in pg for w in ws[1:])
    n_mid = sum(mid.values())
    para = Counter(ws[0][0] for pg in rows for s, ws in pg if s)
    line = Counter(ws[0][0] for pg in rows for s, ws in pg if not s)
    n_para, n_line = sum(para.values()), sum(line.values())
    ex = {g: max(0.0, para[g] / n_para - mid[g] / n_mid) for g in GALLOWS}
    L["para"] = (sum(ex.values()), list(ex), list(ex.values()))
    ex = {g: max(0.0, line[g] / n_line - mid[g] / n_mid) for g in ("d", "y", "s")}
    L["line"] = (sum(ex.values()), list(ex), list(ex.values()))
    fl = [w for pg in rows for s, ws in pg if s for w in ws[1:]]
    body = [w for pg in rows for s, ws in pg if not s for w in ws[1:]]
    rate = lambda ws: sum(any(g in ("p", "f", "cph", "cfh") for g in w) for w in ws) / max(1, len(ws))
    L["first line p"] = max(0.0, rate(fl) - rate(body))
    L["f share"] = sum(any(g in ("f", "cfh") for g in w) for w in fl) / max(1, sum(any(g in ("p", "f", "cph", "cfh") for g in w) for w in fl))
    ends = [ws[-1] for pg in rows for _s, ws in pg if len(ws) > 1]
    inner = [w for pg in rows for _s, ws in pg for w in ws[:-1]]
    L["end m"] = max(0.0, sum(w[-1] == "m" for w in ends) / len(ends) - sum(w[-1] == "m" for w in inner) / len(inner))
    L["shape"] = [[(s, len(ws)) for s, ws in pg] for pg in rows]
    return L


def chain_word(L, rng):
    for _ in range(50):
        w, cur = [], "^"
        while len(w) < 12:
            ks, vs = L["chain"][cur]
            cur = rng.choices(ks, vs)[0]
            if cur == "$":
                break
            w.append(cur)
        if w and cur == "$":
            return tuple(w)
    return rng.choices(*L["stock"])[0]


def make(setting, L, shape, seed):
    """shape: [[(starts_paragraph, words in the line)]] per page. Returns pages -> lines -> word strings."""
    rng = random.Random(seed)
    p_chain, p_reuse, p_copy, gamma, k = (setting[x] for x in ("p_chain", "p_reuse", "p_copy", "gamma", "k"))
    tie = L["tie"]
    out = []
    for page in shape:
        rates = rng.choice(L["settings"])
        written, above, lines = [], None, []
        for starts, n in page:
            base, shown = [], []
            for j in range(n):
                cands = []
                for _ in range(k if j else 1):
                    r = rng.random()
                    if above is not None and j < len(above) and r < p_copy:
                        w = above[j]
                        if rng.random() < 0.6 and len(w) > 1:
                            i = rng.randrange(len(w))
                            w = w[:i] + (rng.choices(*L["signs"])[0],) + w[i + 1:]
                    elif written and r < p_copy + p_reuse:
                        w = rng.choice(written)
                    else:
                        w = chain_word(L, rng) if rng.random() < p_chain else rng.choices(*L["stock"])[0]
                        for name, fn in SW:
                            if fn(w):
                                w = set_switch(name, w, int(rng.random() < rates[name]))
                    cands.append(w)
                if j and gamma > 0:
                    a = base[-1][-1]
                    w = rng.choices(cands, [tie.get((a, c[0]), 1.0) ** gamma for c in cands])[0]
                else:
                    w = cands[0]
                base.append(w)
                written.append(w)
                # dressing by place, on the written form only
                s = w
                if j == 0 and starts:
                    if s[0] not in GALLOWS and rng.random() < L["para"][0] / max(1e-9, 1 - 0.1):
                        s = (rng.choices(L["para"][1], L["para"][2])[0],) + s
                elif j == 0:
                    if rng.random() < L["line"][0]:
                        s = (rng.choices(L["line"][1], L["line"][2])[0],) + s
                elif starts and rng.random() < L["first line p"]:
                    sign = "f" if rng.random() < L["f share"] else "p"
                    at = [i for i, g in enumerate(s) if g in ("t", "k")]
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
