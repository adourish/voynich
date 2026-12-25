"""Follow-up 5: three direct tests for number-like structure. Works on any text given as pages -> lines -> words.

    t = Arrays(pages, signs)            # signs: how to cut a word into signs (list, or loader.glyphs)
    slot_test(t.spell, ...)             # 1. a fixed-slot grammar, scored on words it has not seen
    order_test(t, ...)                  # 2. do neighbours go up or down steadily under some ranking of signs?
    curves(t)                           # 3. quantity-like curves: first-sign pattern, evenly filled slots

All settings (REPEAT, EXTRA, RIDGE, RARE and so on) were fixed before any score was looked at.

1. The grammar is one "master row" of signs. A word fits if its signs can be read off the row from left to
   right; a sign may be used up to REPEAT times in a row where it stands (iii, xxxx). Roman numerals written
   additively fit the row m d c l x v i j exactly. The row has one place per sign, plus EXTRA places that the
   fitting may give to any signs a second time. Every text gets the same EXTRA and REPEAT.
   Guard against "a loose grammar fits anything": the row is fitted on half of the different words and scored
   on the other half, and the same row is also scored on false words: the held-out words with their signs
   scrambled, and random words of the same lengths drawn from the same signs.
2. Each word gets a value: a weighted sum of what signs it has, its first sign, its last sign and its length.
   The weights are fitted on half of the pages and scored on the other half.
3. See curves().
"""
import numpy as np

REPEAT = 9          # how often one sign may repeat in its place
EXTRA = 5           # extra places in the row, beyond one per sign
RARE = 0.002        # signs rarer than this share of all signs in the different words get no place
SWEEPS = 6
RIDGE = 0.05
LENGTHS = (3, 4, 5, 6, 7)


class Arrays:
    """A text as arrays: one entry per word in reading order."""

    def __init__(self, pages, signs=list):
        ids, vocab, word, line, page, pos, length = {}, [], [], [], [], [], []
        n_line = 0
        for p, lines in enumerate(pages):
            for words in lines:
                if not words:
                    continue
                for i, w in enumerate(words):
                    if w not in ids:
                        ids[w] = len(vocab)
                        vocab.append(w)
                    word.append(ids[w])
                    line.append(n_line)
                    page.append(p)
                    pos.append(i)
                    length.append(len(words))
                n_line += 1
        self.vocab = vocab
        self.spell = [tuple(signs(w)) for w in vocab]
        self.word, self.line, self.page = (np.array(x, dtype=np.int64) for x in (word, line, page))
        self.pos, self.length = np.array(pos, dtype=np.int64), np.array(length, dtype=np.int64)
        self.n = len(word)
        self.freq = np.bincount(self.word, minlength=len(vocab))


# ---------- 1. the fixed-slot grammar ----------

def sign_table(spells):
    """Signs common enough to get a place, most common first."""
    count = {}
    for s in spells:
        for g in s:
            count[g] = count.get(g, 0) + 1
    total = sum(count.values())
    keep = sorted((g for g in count if count[g] >= RARE * total), key=lambda g: (-count[g], g))
    return {g: i for i, g in enumerate(keep)}, count


def pad(spells, ids):
    """Words as rows of sign numbers; -1 after the end, -2 for a sign with no place."""
    width = max((len(s) for s in spells), default=1)
    out = np.full((len(spells), width), -1, dtype=np.int64)
    for i, s in enumerate(spells):
        out[i, :len(s)] = [ids.get(g, -2) for g in s]
    return out


def accepts(row, words, repeat=REPEAT):
    """For each word: can it be read off the master row from left to right?"""
    size, n_signs = len(row), int(max(max(row), words.max(initial=0))) + 1
    nxt = np.full((n_signs, size + 2), size, dtype=np.int64)       # next place at or after i holding sign s
    for i in range(size - 1, -1, -1):
        nxt[:, i] = nxt[:, i + 1]
        nxt[row[i], i] = i
    held = np.array(list(row) + [-9], dtype=np.int64)              # held[-1] is a sign nothing matches
    cur = np.full(len(words), -1, dtype=np.int64)
    rep = np.zeros(len(words), dtype=np.int64)
    ok = np.ones(len(words), dtype=bool)
    for p in range(words.shape[1]):
        s = words[:, p]
        ok &= s != -2
        act = (s >= 0) & ok
        ss = np.where(act, s, 0)
        stay = act & (held[cur] == ss) & (rep < repeat)
        move = act & ~stay
        j = nxt[ss, np.minimum(cur + 1, size)]
        ok &= ~(move & (j >= size))
        go = move & ok
        cur = np.where(go, j, cur)
        rep = np.where(stay, rep + 1, np.where(go, 1, rep))
    return ok


def fit_row(words, n_signs, extra=EXTRA, repeat=REPEAT, start=None):
    """Fit the master row to the words (each different word counts once). Returns (plain row, row with extras)."""
    def score(row):
        return int(accepts(row, words, repeat).sum())

    def climb(row):
        best = score(row)
        for _ in range(SWEEPS):
            moved = False
            for a in range(len(row)):
                top, where = best, None
                item = row[a]
                rest = row[:a] + row[a + 1:]
                for b in range(len(row)):
                    if b == a:
                        continue
                    got = score(rest[:b] + [item] + rest[b:])
                    if got > top:
                        top, where = got, b
                if where is not None:
                    row, best, moved = rest[:where] + [item] + rest[where:], top, True
            if not moved:
                break
        return row, best

    if start is None:                               # start from each sign's mean place in the words
        total, seen = np.zeros(n_signs), np.zeros(n_signs)
        for w in words:
            w = w[w >= 0]
            if len(w) > 1:
                np.add.at(total, w, np.arange(len(w)) / (len(w) - 1))
                np.add.at(seen, w, 1)
        start = [int(i) for i in np.argsort(total / np.maximum(seen, 1), kind="stable")]
    plain, _ = climb(list(start))
    row = list(plain)
    for _ in range(extra):
        top, pick = score(row), None
        for s in range(n_signs):
            for b in range(len(row) + 1):
                got = score(row[:b] + [s] + row[b:])
                if got > top:
                    top, pick = got, (s, b)
        if pick is None:
            break
        row = row[:pick[1]] + [pick[0]] + row[pick[1]:]
    if len(row) > len(plain):
        row, _ = climb(row)
    return plain, row


def false_words(words, rng, sign_share, copies=5):
    """Scrambled twins of the words, and random words of the same lengths from the same signs."""
    scrambled = np.repeat(words, copies, axis=0)
    random_words = scrambled.copy()
    for i in range(len(scrambled)):
        k = int((scrambled[i] != -1).sum())
        scrambled[i, :k] = rng.permutation(scrambled[i, :k])
        random_words[i, :k] = rng.choice(len(sign_share), size=k, p=sign_share)
    return scrambled, random_words


def score_row(row, words, rng, sign_share, repeat=REPEAT):
    """Counts by word length (1 to 12+): held-out words, how many fit, and the same for the two kinds of false word."""
    lengths = np.minimum((words != -1).sum(axis=1), 12)
    scrambled, random_words = false_words(words, rng, sign_share)
    out = np.zeros((13, 6))
    for col, (w, fit) in enumerate(((words, accepts(row, words, repeat)),
                                    (scrambled, accepts(row, scrambled, repeat)),
                                    (random_words, accepts(row, random_words, repeat)))):
        ln = np.minimum((w != -1).sum(axis=1), 12)
        out[:, 2 * col] = np.bincount(ln, minlength=13)
        out[:, 2 * col + 1] = np.bincount(ln, weights=fit, minlength=13)
    return out


def summarise(counts):
    """counts: (13, 6) summed over folds. Shares overall, and the mean over word lengths 3 to 7."""
    tot = counts.sum(axis=0)
    out = {"unseen words": int(tot[0]),
           "fit": tot[1] / max(tot[0], 1), "false scrambled": tot[3] / max(tot[2], 1),
           "false random": tot[5] / max(tot[4], 1)}
    out["gain"] = out["fit"] - out["false scrambled"]
    fits, falses, randoms = [], [], []
    for k in LENGTHS:
        if counts[k, 0] >= 20:
            fits.append(counts[k, 1] / counts[k, 0])
            falses.append(counts[k, 3] / counts[k, 2])
            randoms.append(counts[k, 5] / counts[k, 4])
    if fits:
        out.update({"fit, same lengths": float(np.mean(fits)), "false scrambled, same lengths": float(np.mean(falses)),
                    "false random, same lengths": float(np.mean(randoms)),
                    "gain, same lengths": float(np.mean(fits) - np.mean(falses)), "lengths used": len(fits)})
    else:
        out.update({"fit, same lengths": float("nan"), "false scrambled, same lengths": float("nan"),
                    "false random, same lengths": float("nan"), "gain, same lengths": float("nan"),
                    "lengths used": 0})
    # 95% range for the share of unseen words that fit (plain binomial)
    se = np.sqrt(out["fit"] * (1 - out["fit"]) / max(tot[0], 1))
    out["fit low"], out["fit high"] = out["fit"] - 1.96 * se, out["fit"] + 1.96 * se
    return {k: (float(v) if not isinstance(v, int) else v) for k, v in out.items()}


def slot_test(spells, freq=None, seed=0, splits=2):
    """Fit on half of the different words, score on the other half, both ways round, `splits` times.

    Returns results for the plain row and for the row with extras, and the share of all running words that a
    row fitted on every word covers (that last figure is the loose one: nothing is held out).
    """
    rng = np.random.default_rng(seed)
    ids, count = sign_table(spells)
    words = pad(spells, ids)
    share = np.array([count[g] for g in ids], dtype=float)
    share /= share.sum()
    totals = {"plain": np.zeros((13, 6)), "extra": np.zeros((13, 6))}
    per_fold = {"plain": [], "extra": []}
    for _ in range(splits):
        half = rng.permutation(len(words)) % 2
        for fold in (0, 1):
            plain, extra = fit_row(words[half != fold], len(ids))
            for name, row in (("plain", plain), ("extra", extra)):
                got = score_row(row, words[half == fold], rng, share)
                totals[name] += got
                per_fold[name].append(summarise(got)["gain"])
    out = {name: summarise(totals[name]) for name in totals}
    for name in totals:
        if per_fold[name]:
            out[name]["gain, lowest fold"] = float(min(per_fold[name]))
            out[name]["gain, highest fold"] = float(max(per_fold[name]))
    plain, extra = fit_row(words, len(ids))
    names = list(ids)
    freq = np.ones(len(words)) if freq is None else np.asarray(freq, dtype=float)
    for name, row in (("plain", plain), ("extra", extra)):
        fit = accepts(row, words)
        out[name]["row"] = " ".join(names[i] for i in row)
        out[name]["all running words covered (nothing held out)"] = float((freq * fit).sum() / freq.sum())
        out[name]["all different words covered (nothing held out)"] = float(fit.mean())
    out["signs with a place"] = len(ids)
    out["different words"] = len(words)
    out["_fit"] = {"ids": ids, "plain": plain, "extra": extra}
    return out


def transfer(fit, spells_new, spells_old, seed=0):
    """Score rows fitted on one text on the words of another text that the first text never had."""
    rng = np.random.default_rng(seed)
    old = set(spells_old)
    fresh = [s for s in dict.fromkeys(spells_new) if s not in old]
    ids = fit["ids"]
    if not fresh:
        return {}
    words = pad(fresh, ids)
    share = np.ones(len(ids)) / len(ids)
    count = np.zeros(len(ids))
    for s in spells_old:
        for g in s:
            if g in ids:
                count[ids[g]] += 1
    share = count / count.sum()
    return {name: summarise(score_row(fit[name], words, rng, share)) for name in ("plain", "extra")}


# ---------- 2. a ranking of signs under which neighbours go up or down steadily ----------

def features(spells):
    """One row per different word: how many of each sign, which sign is first, which is last, the length."""
    ids, _ = sign_table(spells)
    k = len(ids)
    x = np.zeros((len(spells), 3 * k + 1))
    for i, s in enumerate(spells):
        for g in s:
            if g in ids:
                x[i, ids[g]] += 1
        if s[0] in ids:
            x[i, k + ids[s[0]]] = 1
        if s[-1] in ids:
            x[i, 2 * k + ids[s[-1]]] = 1
        x[i, 3 * k] = len(s)
    return x


def centre(x, group):
    """Take each group's mean off."""
    g = np.unique(group, return_inverse=True)[1]
    sums = np.zeros((g.max() + 1, x.shape[1]))
    np.add.at(sums, g, x)
    return x - (sums / np.bincount(g)[:, None])[g]


def pairs(line, lag):
    at = np.flatnonzero(line[:-lag] == line[lag:]) if len(line) > lag else np.zeros(0, dtype=np.int64)
    return at


def corr(a, b):
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def ranks(x):
    """Ranks from 0; equal values share their mean rank."""
    order = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[order] = np.arange(len(x))
    inverse = np.unique(x, return_inverse=True)[1]
    return (np.bincount(inverse, weights=r) / np.bincount(inverse))[inverse]


def deal(group, rng):
    """An order that moves entries only inside their group."""
    order = np.argsort(group + rng.random(len(group)), kind="stable")
    out = np.empty_like(order)
    out[np.argsort(group, kind="stable")] = order
    return out


def order_test(t, train, test, seed=0, shuffles=30, x=None):
    """Fit on the words flagged `train`, score on those flagged `test` (two yes/no arrays over the words).

    Returns, each with the mean of a shuffle taken off (a shuffle inside pages for the "alike" figures, inside
    lines for the others):
      alike 1, alike 2   how alike the values of neighbours are, one word apart and two words apart
                         (rank correlation, for the value fitted to make neighbours most alike)
      trend              correlation between a word's place in its line and the rank of its value among the
                         words of that line, for the value fitted to follow place in the line; first and
                         last word of each line left out. Ranks, so that one wild line cannot swamp the rest.
      trend, all words   the same with the first and last words kept
      up                 share of neighbours where the second has the higher fitted value (0.5 = no direction)
    """
    rng = np.random.default_rng(seed)
    x = features(t.spell) if x is None else x
    mean, sd = x[t.word[train]].mean(axis=0), x[t.word[train]].std(axis=0)
    keep = sd > 0
    z = (x[:, keep] - mean[keep]) / sd[keep]
    out = {}

    def part(flag):
        idx = np.flatnonzero(flag)
        return idx, t.word[idx], t.line[idx], t.page[idx], t.pos[idx], t.length[idx]

    _, w_a, line_a, page_a, pos_a, len_a = part(train)
    _, w_b, line_b, page_b, pos_b, len_b = part(test)
    eye = np.eye(z.shape[1])

    # (i) the value that makes neighbours most alike
    for lag in (1, 2):
        xa = centre(z[w_a], page_a)
        scale = xa.std(axis=0)
        scale[scale == 0] = 1.0                      # scaled again after centring, so the ridge is even-handed
        xa = xa / scale
        at = pairs(line_a, lag)
        if len(at) < 10:
            out[f"alike {lag}"] = float("nan")
            continue
        c0 = xa.T @ xa / len(xa) + RIDGE * eye
        c1 = (xa[at].T @ xa[at + lag] + xa[at + lag].T @ xa[at]) / (2 * len(at))
        low = np.linalg.cholesky(c0)
        inv = np.linalg.inv(low)
        values, vectors = np.linalg.eigh(inv @ c1 @ inv.T)
        weights = (inv.T @ vectors[:, -1]) / scale
        bt = pairs(line_b, lag)

        def alike(words):
            v = ranks(centre(z[words], page_b) @ weights)           # ranks: a few odd words cannot swamp the rest
            return corr(v[bt], v[bt + lag])

        base = np.mean([alike(w_b[deal(page_b, rng)]) for _ in range(shuffles)])
        out[f"alike {lag}"] = alike(w_b) - float(base)

    # (ii) the value that follows place in the line
    for name, inner in (("trend", True), ("trend, all words", False)):
        def pick(pos, length):
            return (length >= 4) & ((pos > 0) & (pos < length - 1) if inner else True)

        ka, kb = pick(pos_a, len_a), pick(pos_b, len_b)
        if ka.sum() < 50 or kb.sum() < 50:
            out[name] = float("nan")
            continue
        xa = centre(z[w_a[ka]], line_a[ka])
        scale = xa.std(axis=0)
        scale[scale == 0] = 1.0
        xa = xa / scale
        ya = centre(pos_a[ka][:, None].astype(float), line_a[ka])[:, 0]
        weights = np.linalg.solve(xa.T @ xa / len(xa) + RIDGE * eye, xa.T @ ya / len(xa)) / scale
        yb = centre(pos_b[kb][:, None].astype(float), line_b[kb])[:, 0]
        lb, wb = line_b[kb], w_b[kb]

        def trend(words):
            v = z[words] @ weights
            order = np.lexsort((rng.random(len(v)), v, lb))        # rank inside the line, ties broken by chance
            rank = np.empty(len(v))
            rank[order] = np.arange(len(v))
            return corr(centre(rank[:, None], lb)[:, 0], yb)

        base = np.mean([trend(wb[deal(lb, rng)]) for _ in range(shuffles)])
        out[name] = trend(wb) - float(base)
        if inner:
            v = z[wb] @ weights
            at = pairs(lb, 1)
            at = at[pos_b[kb][at + 1] == pos_b[kb][at] + 1]
            d = v[at + 1] - v[at]
            out["up"] = float((d > 0).sum() / max((d != 0).sum(), 1))
    return out


def order_folds(t, seed=0):
    """Pages taken in turn into two halves; fit on one, score on the other, both ways; the mean, and each fold."""
    half = t.page % 2
    x = features(t.spell)
    got = [order_test(t, half != f, half == f, seed + f, x=x) for f in (0, 1)]
    out = {k: float(np.mean([g[k] for g in got])) for k in got[0]}
    out["folds"] = got
    return out


# ---------- 3. quantity-like curves ----------

def entropy(counts):
    c = np.asarray(counts, dtype=float)
    c = c[c > 0]
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def curves(t):
    """Three things a text of quantities would tend to show.

    first-sign curve    Benford's first-digit law, without knowing which sign is which digit: the shares of the
                        first signs, most common first, against log(1 + 1/d) for a base one bigger than the
                        number of first signs in use (those with 1% or more). 0 = the same curve, 1 = no overlap.
                        Also given against a flat curve.
    last-sign evenness  how evenly the last signs are used: 1 = all equally often (as the last digit of a count)
    slot evenness       for each common sign, how evenly its count in a word (0, 1, 2 ...) is spread
    slot dependence     how much knowing that one sign is in a word tells about another sign being in it, as a
                        share of what there is to know. Near 0 for a count in Roman numerals.
    All are counted over running words.
    """
    ids, _ = sign_table(t.spell)
    k = len(ids)
    f = t.freq.astype(float)
    first, last = np.zeros(k), np.zeros(k)
    has = np.zeros((len(t.spell), k), dtype=np.int64)
    for i, s in enumerate(t.spell):
        if s[0] in ids:
            first[ids[s[0]]] += f[i]
        if s[-1] in ids:
            last[ids[s[-1]]] += f[i]
        for g in s:
            if g in ids:
                has[i, ids[g]] += 1
    out = {}
    share = np.sort(first / first.sum())[::-1]
    share = share[share >= 0.01]
    d = np.arange(1, len(share) + 1)
    benford = np.log(1 + 1 / d) / np.log(len(share) + 1)
    share = share / share.sum()
    out["first signs in use"] = int(len(share))
    out["first-sign curve, gap to Benford"] = float(0.5 * np.abs(share - benford).sum())
    out["first-sign curve, gap to flat"] = float(0.5 * np.abs(share - 1 / len(share)).sum())
    used = last[last >= 0.01 * last.sum()]
    out["last signs in use"] = int(len(used))
    out["last-sign evenness"] = entropy(used) / np.log2(len(used)) if len(used) > 1 else 0.0
    present = (has > 0)
    rate = (present * f[:, None]).sum(axis=0) / f.sum()
    common = np.flatnonzero((rate >= 0.05) & (rate <= 0.95))
    even = []
    for s in common:
        counts = np.bincount(has[:, s], weights=f)
        even.append(entropy(counts) / np.log2(len(counts)) if len(counts) > 1 else 0.0)
    out["slot evenness"] = float(np.mean(even)) if even else float("nan")
    told, to_know = 0.0, 0.0
    for a_i, a in enumerate(common):
        to_know += entropy([rate[a], 1 - rate[a]])
        for b in common[a_i + 1:]:
            joint = np.bincount(present[:, a] * 2 + present[:, b], weights=f, minlength=4)
            told += entropy([rate[a], 1 - rate[a]]) + entropy([rate[b], 1 - rate[b]]) - entropy(joint)
    pairs_n = len(common) * (len(common) - 1) / 2
    out["common signs"] = int(len(common))
    out["slot dependence"] = float(told / pairs_n / (to_know / len(common))) if pairs_n else float("nan")
    return out
