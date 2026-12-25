"""Follow-up 10: is there a repeating period in the text? Shared tools. New file; nothing old is touched.

    from period_common import load_half, book_text, made_text, Coded, scan

The idea is the one used to break a repeating-key cipher. If the writer changed a key (or any state) on a
cycle, the text matches a shifted copy of itself better when the shift is a whole number of cycles.

Words used in this file
  stream     the text read one way, as a row of symbols: every sign, every single typed letter, the first
             sign of each word, the last sign, the whole word, the word's length, or a run of signs or words
  offset     how far a copy of the stream is shifted, counted in signs or in words
  match rate at an offset: the share of places where the stream and its shifted copy show the same symbol
             (the "index of coincidence at an offset", also called autocorrelation for symbols)
  clock      which pairs of places are compared: any two places on the same page ("page clock") or only two
             places in the same line ("line clock")
  comb       for a trial period N: the match rate at offsets N, 2N, 3N ... less the match rate at all the
             other offsets. A true period N gives a positive comb at N (and at its multiples).
  pooled     the stream is dealt into N columns by its place counted from the start of the line or page,
             and the match rate inside the columns is taken (the classical column test). This also finds a
             key that starts afresh at each line or page.
  shuffle    "in the line": the words of each line are dealt out again inside that line, the first and last
             word stay. "in the page": words are dealt among the same kind of place (line-first, line-last,
             middle) inside the page. Both keep the layout. A key that steps on with each sign or word
             cannot survive either.

Only loader.load() is used, so the held-back leaves are never loaded.
"""
import datetime
import json
import re
import subprocess

import numpy as np

from loader import ROOT, glyphs, held_back_leaves, load

SPLIT = ROOT / "data/tie_split.json"
RESULTS = ROOT / "results"
CHECK_LOG = ROOT / "logs/period_check_half_access.log"
MARKER = "Follow-up 10 claims, written before the second half was touched"

K_SIGN, K_SIGN_LINE = 400, 60        # largest offset in signs: page clock, line clock
K_WORD, K_WORD_LINE = 120, 12        # largest offset in words
N_SIGN = list(range(2, 121))         # trial periods in signs, page clock
N_SIGN_LINE = list(range(2, 21))
N_WORD = list(range(2, 41))          # trial periods in words, page clock
N_WORD_LINE = list(range(2, 6))
NEAR_SIGN, NEAR_WORD = 21, 5         # page clock: offsets below these are "near" (next-door words), kept apart
NEAR_SIGN_LINE, NEAR_WORD_LINE = 11, 3


# ---------- texts ----------

def load_half(which, reason=None):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 10 claims are not committed in PLAN.md yet.")
        if not reason or len(reason) < 15:
            raise PermissionError("The second half needs a written reason.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{reason}\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    keep = set(split[which])
    return [p for p in load() if p.leaf in keep]


def ordinal(name):
    """Place of a page in the book, counted in pages: f1r is 2, f1v is 3, f2r is 4 ... (foldout panels share)."""
    m = re.match(r"f(\d+)([rv])", name)
    if not m:
        return 2 * 85 + 1          # the big foldout, counted with leaf 85
    return 2 * int(m.group(1)) + (m.group(2) == "v")


def book_text(pages, language, drop_sections=()):
    """Paragraph text of one Currier language, as a list of page records (see made_text for the shape)."""
    out = []
    for p in pages:
        if p.language != language or p.section in drop_sections:
            continue
        lines = [(list(l.words), bool(l.starts_paragraph)) for l in p.lines if l.kind[0] == "P" and l.words]
        if lines:
            out.append({"name": p.name, "ordinal": ordinal(p.name), "leaf": p.leaf, "quire": p.quire,
                        "bifolio": p.bifolio, "section": p.section, "lines": lines})
    return out


def made_text(pages_of_words, like):
    """A made-up text (pages -> lines -> words) given the page records and paragraph marks of `like`."""
    out = []
    for page, model in zip(pages_of_words, like):
        rec = {k: v for k, v in model.items() if k != "lines"}
        rec["lines"] = [(list(words), flag) for words, (_, flag) in zip(page, model["lines"]) if words]
        if rec["lines"]:
            out.append(rec)
    return out


def shape_of(text):
    return [[len(words) for words, _ in page["lines"]] for page in text]


def letters(word):
    return list(word)


# ---------- one text, coded as numbers ----------

class Coded:
    """A text coded for one way of cutting words into signs.

    mask_first: the first word of every paragraph is blanked: it keeps its place but matches nothing.
    """

    def __init__(self, text, signs=glyphs, mask_first=False):
        sign_ids, word_ids = {}, {}
        self.text = text
        self.wsigns, wid, wmask = [], [], []
        self.line_start, self.line_end, self.line_page, self.line_first = [], [], [], []
        self.page_lines = []
        for pi, page in enumerate(text):
            first_line = len(self.line_start)
            for words, flag in page["lines"]:
                self.line_start.append(len(wid))
                for j, w in enumerate(words):
                    s = signs(w)
                    self.wsigns.append(np.array([sign_ids.setdefault(g, len(sign_ids)) for g in s], dtype=np.int64))
                    wid.append(word_ids.setdefault(w, len(word_ids)))
                    wmask.append(bool(mask_first and flag and j == 0))
                self.line_end.append(len(wid))
                self.line_page.append(pi)
                self.line_first.append(flag)
            self.page_lines.append((first_line, len(self.line_start)))
        self.n_signs, self.n_words, self.n_pages = len(sign_ids), len(wid), len(text)
        self.sign_names = list(sign_ids)
        self.wid = np.array(wid)
        self.wmask = np.array(wmask)
        self.wlen = np.array([len(s) for s in self.wsigns])
        self.wfirst = np.array([s[0] for s in self.wsigns])
        self.wlast = np.array([s[-1] for s in self.wsigns])
        self.blank = [np.full(len(s), -1, dtype=np.int64) for s in self.wsigns]
        # where each word slot sits
        self.slot_line = np.repeat(np.arange(len(self.line_start)),
                                   np.array(self.line_end) - np.array(self.line_start))
        self.slot_page = np.array(self.line_page)[self.slot_line]
        self.slot_in_line = np.arange(self.n_words) - np.array(self.line_start)[self.slot_line]
        self.page_word_start = np.array([self.line_start[a] for a, b in self.page_lines])
        self.page_word_end = np.array([self.line_end[b - 1] for a, b in self.page_lines])
        self.pad_sign = np.full(K_SIGN, -1, dtype=np.int64)
        # word-unit layout with a pad after each page
        lay = []
        for a, b in zip(self.page_word_start, self.page_word_end):
            lay += [np.arange(a, b), np.full(K_WORD, -1)]
        self.word_layout = np.concatenate(lay)
        self.word_page_starts = np.flatnonzero(np.r_[True, (self.word_layout[1:] >= 0) & (self.word_layout[:-1] < 0)])
        self.word_page_starts = self.word_page_starts[:self.n_pages]
        safe = np.where(self.word_layout >= 0, self.word_layout, 0)
        self.word_layout_line = np.where(self.word_layout >= 0, self.slot_line[safe], -1)
        self.word_layout_pos = np.where(self.word_layout >= 0, self.slot_in_line[safe], -1)
        self.word_layout_pagepos = np.where(self.word_layout >= 0, safe - self.page_word_start[self.slot_page[safe]], -1)

    # ----- orders: which word sits in which slot -----

    def order_base(self):
        return np.arange(self.n_words)

    def order_in_line(self, rng):
        """Words dealt again inside each line; the first and last word of the line stay."""
        order = np.arange(self.n_words)
        for a, b in zip(self.line_start, self.line_end):
            if b - a >= 4:
                order[a + 1:b - 1] = rng.permutation(order[a + 1:b - 1])
        return order

    def order_in_page(self, rng):
        """Words dealt among the same kind of place (line-first, line-last, middle) inside the page.
        Blanked paragraph-first words stay."""
        order = np.arange(self.n_words)
        starts, ends = np.array(self.line_start), np.array(self.line_end)
        for a, b in self.page_lines:
            firsts = [s for s in starts[a:b] if not self.wmask[s]]
            lasts = [e - 1 for s, e in zip(starts[a:b], ends[a:b]) if e - s >= 2]
            mids = [i for s, e in zip(starts[a:b], ends[a:b]) for i in range(s + 1, e - 1)]
            for group in (firsts, lasts, mids):
                if len(group) > 1:
                    group = np.array(group)
                    order[group] = rng.permutation(group)
        return order

    # ----- streams -----

    def sign_stream(self, order):
        """Signs in reading order, a pad of K_SIGN blanks after each page. Also line number, place in line
        and place in page of every sign (-1 at pads)."""
        pieces, lines, pos_line, pos_page = [], [], [], []
        for (la, lb) in self.page_lines:
            at_page = 0
            for li in range(la, lb):
                a, b = self.line_start[li], self.line_end[li]
                got = [self.blank[i] if self.wmask[i] else self.wsigns[i] for i in order[a:b]]
                n = sum(len(g) for g in got)
                pieces += got
                lines.append(np.full(n, li))
                pos_line.append(np.arange(n))
                pos_page.append(np.arange(at_page, at_page + n))
                at_page += n
            pieces.append(self.pad_sign)
            for group in (lines, pos_line, pos_page):
                group.append(self.pad_sign)
        return (np.concatenate(pieces), np.concatenate(lines), np.concatenate(pos_line),
                np.concatenate(pos_page))

    def word_stream(self, order, what):
        values = {"first sign of word": self.wfirst, "last sign of word": self.wlast, "whole word": self.wid,
                  "word length": self.wlen}[what]
        got = np.where(self.wmask[order], -1, values[order])
        return np.where(self.word_layout >= 0, got[np.where(self.word_layout >= 0, self.word_layout, 0)], -1)


def runs(stream, length, base):
    """Each place becomes the run of `length` symbols that starts there; a run that touches a blank is blank."""
    n = len(stream) - length + 1
    code = np.zeros(n, dtype=np.int64)
    ok = np.ones(n, dtype=bool)
    for j in range(length):
        part = stream[j:j + n]
        ok &= part >= 0
        code = code * base + np.where(part >= 0, part, 0)
    return np.r_[np.where(ok, code, -1), np.full(length - 1, -1)]


def page_starts(stream_line):
    """Index where each page begins in a padded stream (pads are -1 in `stream_line`)."""
    real = stream_line >= 0
    return np.flatnonzero(real & ~np.r_[False, real[:-1]] & np.r_[True, stream_line[:-1] < 0])


def count_matches(stream, K, starts=None, same_line=None):
    """Matches at offsets 1..K. Blanks (-1) match nothing.

    Returns totals [K]; with `starts`, also per-page counts [pages, K]; with same_line (a list of masks, one
    per offset), also the totals for pairs in the same line.
    """
    other = np.where(stream >= 0, stream, -2)
    total = np.zeros(K, dtype=np.int64)
    per_page = np.zeros((len(starts), K), dtype=np.int64) if starts is not None else None
    in_line = np.zeros(len(same_line), dtype=np.int64) if same_line is not None else None
    for k in range(1, K + 1):
        eq = stream[:-k] == other[k:]
        if starts is not None:
            per_page[:, k - 1] = np.add.reduceat(eq.view(np.int8), starts, dtype=np.int64)
            total[k - 1] = per_page[:, k - 1].sum()
        else:
            total[k - 1] = np.count_nonzero(eq)
        if same_line is not None and k <= len(same_line):
            in_line[k - 1] = np.count_nonzero(eq & same_line[k - 1])
    return total, per_page, in_line


def count_pairs(stream, K, starts, lines=None, k_line=0):
    """How many pairs of real symbols there are at each offset: per page [pages, K], and in the same line."""
    real = (stream >= 0).view(np.int8)
    per_page = np.zeros((len(starts), K), dtype=np.int64)
    masks, in_line = [], np.zeros(k_line, dtype=np.int64)
    for k in range(1, K + 1):
        both = real[:-k] & real[k:]
        per_page[:, k - 1] = np.add.reduceat(both, starts, dtype=np.int64)
        if lines is not None and k <= k_line:
            mask = (lines[:-k] == lines[k:]) & both.astype(bool)
            masks.append(mask)
            in_line[k - 1] = np.count_nonzero(mask)
    return per_page, masks, in_line


def pooled(stream, pos, periods, n_sym):
    """Match rate inside columns, for each trial period: symbols are dealt into columns by pos mod N."""
    real = stream >= 0
    s, p = stream[real], pos[real]
    out = np.zeros(len(periods))
    for i, n in enumerate(periods):
        col = p % n
        table = np.bincount(col * n_sym + s, minlength=n * n_sym).reshape(n, n_sym).astype(np.float64)
        size = table.sum(1)
        out[i] = (table * (table - 1)).sum() / max((size * (size - 1)).sum(), 1.0)
    return out


def comb_masks(K, periods):
    """[K, periods] True where the offset (1..K) is a multiple of the period."""
    k = np.arange(1, K + 1)[:, None]
    return (k % np.array(periods)[None, :]) == 0


def comb(matches, pairs, masks, first=1):
    """Match rate at multiples of each period less the rate at the other offsets. matches: [..., K].
    Offsets below `first` are left out of both sides."""
    use = (np.arange(1, masks.shape[0] + 1) >= first)[:, None].astype(np.float64)
    m, o = masks * use, (1 - masks) * use
    hit = matches @ m / np.maximum(pairs @ m, 1)
    miss = matches @ o / np.maximum(pairs @ o, 1)
    return hit - miss


def normal_tail(z):
    from math import erfc, sqrt
    return 0.5 * erfc(z / sqrt(2))


def kasiski(stream, starts_unused, pairs, length, base, K, first, periods):
    """The Kasiski idea: find runs of `length` symbols that come back on the same page, note the gap between
    the two places, and ask whether gaps that are a multiple of N are commoner than their share of all places.
    A run that carries on is counted once. No shuffle: the count of repeats is taken as given."""
    r = runs(stream, length, base)
    other = np.where(r >= 0, r, -2)
    found = np.zeros(K)
    for k in range(first, K + 1):
        eq = r[:-k] == other[k:]
        found[k - 1] = np.count_nonzero(eq & ~np.r_[False, eq[:-1]])
    use = np.arange(1, K + 1) >= first
    n = found[use].sum()
    out = {"repeats": float(n), "periods": [], "z": [], "share": [], "share expected": []}
    for N in periods:
        mult = use & (np.arange(1, K + 1) % N == 0)
        f = pairs[mult].sum() / pairs[use].sum()
        if n * f < 5:
            continue
        hits = found[mult].sum()
        out["periods"].append(N)
        out["z"].append(float((hits - n * f) / np.sqrt(n * f * (1 - f))))
        out["share"].append(float(hits / n))
        out["share expected"].append(float(f))
    if out["z"]:
        i = int(np.argmax(out["z"]))
        out.update({"best": out["periods"][i], "best z": out["z"][i],
                    "chance in this view": min(1.0, len(out["z"]) * normal_tail(out["z"][i]))})
    else:
        out.update({"best": None, "best z": 0.0, "chance in this view": 1.0})
    return out


def standardise(data, shuffles):
    """How many shuffle spreads the data stands above the shuffle mean, and the same for each shuffle against
    the other shuffles (so a shuffle is judged exactly as the data is)."""
    S = shuffles.shape[0]
    mean, sd = shuffles.mean(0), shuffles.std(0, ddof=1)
    z = np.where(sd > 0, (data - mean) / np.where(sd > 0, sd, 1), 0.0)
    total, squares = shuffles.sum(0), (shuffles ** 2).sum(0)
    m_i = (total - shuffles) / (S - 1)
    v_i = (squares - shuffles ** 2 - (S - 1) * m_i ** 2) / (S - 2)
    ok = v_i > 1e-30
    z_i = np.where(ok, (shuffles - m_i) / np.sqrt(np.where(ok, v_i, 1)), 0.0)
    return z, z_i, mean, sd


def spectrum_matrix(K):
    """Periods looked at by the Fourier view of a match-rate curve of length K, and the matrix that does it."""
    freq = np.linspace(3.0 / K, 0.5, 2 * K)
    k = np.arange(1, K + 1)[:, None]
    return 1.0 / freq, np.exp(-2j * np.pi * k * freq[None, :]) / np.sqrt(K)


def tail(data_max, shuffle_max):
    """Share of shuffles whose biggest value is at least the data's biggest value (with the usual +1)."""
    return float((1 + np.count_nonzero(shuffle_max >= data_max)) / (len(shuffle_max) + 1))


SIGN_STREAMS = ["signs"]
WORD_STREAMS = ["first sign of word", "last sign of word", "whole word", "word length"]


def _streams(coded, order):
    """All the streams of one ordering: name -> (stream, unit, extras)."""
    out = {}
    s, lines, pos_line, pos_page = coded.sign_stream(order)
    out["signs"] = (s, "sign", (lines, pos_line, pos_page))
    for name in WORD_STREAMS:
        out[name] = (coded.word_stream(order, name), "word", None)
    return out


def scan(coded, shuffles=200, seed=1, null="line", note=None):
    """The whole scan of one coded text against one kind of shuffle.

    Returns a dict: for every view its numbers; for every method the chance that shuffles do as well.
    Views: "<stream> | page clock | each offset", "... | comb", "... | Fourier", "<stream> | line clock | ...",
    "<stream> | pooled from line start", "<stream> | pooled from page start".
    """
    rng = np.random.default_rng(seed)
    deal = coded.order_in_line if null == "line" else coded.order_in_page
    line_clock = null == "line"       # the line a sign sits in is only fixed under the in-line shuffle
    base = _streams(coded, coded.order_base())
    s0, lines0, pos_line0, pos_page0 = (base["signs"][0],) + base["signs"][2]
    sign_starts = page_starts(lines0)
    word_starts = coded.word_page_starts
    setup = {}
    for name, (stream, unit, _) in base.items():
        K = K_SIGN if unit == "sign" else K_WORD
        kl = (K_SIGN_LINE if unit == "sign" else K_WORD_LINE) if line_clock else 0
        starts = sign_starts if unit == "sign" else word_starts
        ln = lines0 if unit == "sign" else coded.word_layout_line
        pairs_page, masks, pairs_line = count_pairs(stream, K, starts, ln if kl else None, kl)
        setup[name] = dict(K=K, kl=kl, starts=starts, pairs_page=pairs_page, masks=masks if kl else None,
                           pairs_line=pairs_line)
    pooled_streams = ["signs", "first sign of word", "whole word", "word length"]

    def measure(order, keep_pages):
        st = _streams(coded, order)
        got = {}
        s, lines, pos_line, pos_page = (st["signs"][0],) + st["signs"][2]
        for name, (stream, unit, _) in st.items():
            cfg = setup[name]
            total, per_page, in_line = count_matches(stream, cfg["K"], cfg["starts"] if keep_pages else None,
                                                     cfg["masks"])
            got[name] = (total, per_page, in_line)
        pool = {}
        n_word = len(set(coded.wid)) + 1
        sizes = {"signs": coded.n_signs, "first sign of word": coded.n_signs, "whole word": n_word,
                 "word length": int(coded.wlen.max()) + 1}
        for name in pooled_streams:
            if name == "signs":
                pool[name + " | pooled from line start"] = pooled(s, pos_line, N_SIGN_LINE, sizes[name])
                pool[name + " | pooled from page start"] = pooled(s, pos_page, N_SIGN, sizes[name])
            else:
                w = st[name][0]
                pool[name + " | pooled from line start"] = pooled(w, coded.word_layout_pos, N_WORD_LINE, sizes[name])
                pool[name + " | pooled from page start"] = pooled(w, coded.word_layout_pagepos, N_WORD, sizes[name])
        return got, pool

    data, data_pool = measure(coded.order_base(), True)
    S = shuffles
    acc = {name: dict(total=np.zeros((S, cfg["K"])), page_sum=np.zeros_like(cfg["pairs_page"], dtype=np.float64),
                      line=np.zeros((S, cfg["kl"]))) for name, cfg in setup.items()}
    acc_pool = {name: np.zeros((S, len(v))) for name, v in data_pool.items()}
    for i in range(S):
        got, pool = measure(deal(rng), True)
        for name, (total, per_page, in_line) in got.items():
            acc[name]["total"][i] = total
            acc[name]["page_sum"] += per_page
            if in_line is not None:
                acc[name]["line"][i] = in_line
        for name, v in pool.items():
            acc_pool[name][i] = v

    kas = {}
    views, family = {}, {"near offsets": [], "far offsets": [], "comb": [], "pooled": [], "Fourier": []}

    def add(view, method, labels, z, z_i, value, mean, sd, extra=None):
        best = int(np.argmax(z))
        low = int(np.argmin(z))
        views[view] = {"method": method, "tested": len(labels), "best": labels[best], "best z": float(z[best]),
                       "best value": float(value[best]), "best shuffle mean": float(mean[best]),
                       "best shuffle spread": float(sd[best]), "chance in this view": tail(z.max(), z_i.max(1)),
                       "lowest": labels[low], "lowest z": float(z[low]),
                       "chance of the lowest": tail((-z).max(), (-z_i).max(1)),
                       "labels": list(labels), "z": [round(float(x), 3) for x in z],
                       "value": [float(x) for x in value], "shuffle mean": [float(x) for x in mean],
                       "shuffle spread": [float(x) for x in sd]}
        if extra:
            views[view].update(extra)
        family[method].append((z.max(), z_i.max(1)))

    for name, cfg in setup.items():
        unit = "sign" if name in SIGN_STREAMS else "word"
        K = cfg["K"]
        pairs = cfg["pairs_page"].sum(0).astype(np.float64)
        tot, shuf = data[name][0].astype(np.float64), acc[name]["total"]
        rate, rate_s = tot / pairs, shuf / pairs
        z, z_i, mean, sd = standardise(rate, rate_s)
        near = NEAR_SIGN if unit == "sign" else NEAR_WORD
        offs = list(range(1, K + 1))
        cut = near - 1
        add(f"{name} | page clock | near offsets", "near offsets", offs[:cut], z[:cut], z_i[:, :cut], rate[:cut],
            mean[:cut], sd[:cut])
        add(f"{name} | page clock | far offsets", "far offsets", offs[cut:], z[cut:], z_i[:, cut:], rate[cut:],
            mean[cut:], sd[cut:])
        periods = N_SIGN if unit == "sign" else N_WORD
        masks = comb_masks(K, periods)
        c_d, c_s = comb(tot, pairs, masks, near), comb(shuf, pairs, masks, near)
        zc, zc_i, cm, cs = standardise(c_d, c_s)
        # range of each comb height above shuffles, leaving out one page at a time
        dp, sp, pp = data[name][1].astype(np.float64), acc[name]["page_sum"] / S, cfg["pairs_page"].astype(np.float64)
        full = c_d - comb(sp.sum(0), pairs, masks, near)
        loo = np.array([comb(dp.sum(0) - dp[j], pairs - pp[j], masks, near)
                        - comb(sp.sum(0) - sp[j], pairs - pp[j], masks, near) for j in range(len(dp))])
        n = len(dp)
        se = np.sqrt((n - 1) / n * ((loo - loo.mean(0)) ** 2).sum(0))
        add(f"{name} | page clock | comb", "comb", periods, zc, zc_i, c_d, cm, cs,
            {"height above shuffles": [float(x) for x in full], "height se (leave one page out)": [float(x) for x in se]})
        per, E = spectrum_matrix(K)
        use = (np.arange(1, K + 1) >= near).astype(np.float64)
        p_d, p_s = np.abs((z * use) @ E) ** 2, np.abs((z_i * use) @ E) ** 2
        zf, zf_i, fm, fs = standardise(p_d, p_s)
        add(f"{name} | page clock | Fourier", "Fourier", [round(float(x), 2) for x in per], zf, zf_i, p_d, fm, fs)
        if cfg["kl"]:
            kl = cfg["kl"]
            near = NEAR_SIGN_LINE if unit == "sign" else NEAR_WORD_LINE
            pl = cfg["pairs_line"].astype(np.float64)
            keep = pl > 0
            tl, sl = data[name][2].astype(np.float64), acc[name]["line"]
            rate, rate_s = tl / np.where(keep, pl, 1), sl / np.where(keep, pl, 1)
            z, z_i, mean, sd = standardise(rate, rate_s)
            offs, cut = list(range(1, kl + 1)), near - 1
            add(f"{name} | line clock | near offsets", "near offsets", offs[:cut], z[:cut], z_i[:, :cut], rate[:cut],
                mean[:cut], sd[:cut])
            add(f"{name} | line clock | far offsets", "far offsets", offs[cut:], z[cut:], z_i[:, cut:], rate[cut:],
                mean[cut:], sd[cut:])
            periods = N_SIGN_LINE if unit == "sign" else N_WORD_LINE
            masks = comb_masks(kl, periods)
            zc, zc_i, cm, cs = standardise(comb(tl, pl, masks, near), comb(sl, pl, masks, near))
            add(f"{name} | line clock | comb", "comb", periods, zc, zc_i, comb(tl, pl, masks, near), cm, cs)
        if name in ("signs", "whole word"):
            for length in ((4, 7) if name == "signs" else (2,)):
                base_n = coded.n_signs if name == "signs" else len(set(coded.wid)) + 1
                kas[f"runs of {length} {'signs' if name == 'signs' else 'words'}"] = kasiski(
                    base[name][0], None, pairs, length, base_n, K, near, periods if False else (N_SIGN if unit == "sign" else N_WORD))
    for name, value in data_pool.items():
        stream = name.split(" | ")[0]
        periods = {("signs", True): N_SIGN_LINE, ("signs", False): N_SIGN}.get(
            (stream, "line start" in name), N_WORD_LINE if "line start" in name else N_WORD)
        z, z_i, mean, sd = standardise(value, acc_pool[name])
        add(name, "pooled", periods, z, z_i, value, mean, sd)

    methods = {}
    for method, parts in family.items():
        d = max(p[0] for p in parts)
        s = np.max(np.stack([p[1] for p in parts]), axis=0)
        methods[method] = {"views": len(parts), "tested": sum(v["tested"] for v in views.values() if v["method"] == method),
                           "biggest z": float(d), "shuffle 95% mark": float(np.quantile(s, 0.95)),
                           "chance": tail(d, s)}
    tested = sum(len(v["z"]) for v in kas.values())
    best = max(kas.values(), key=lambda v: v["best z"])
    methods["Kasiski"] = {"views": len(kas), "tested": tested, "biggest z": best["best z"],
                          "chance": min(1.0, tested * normal_tail(best["best z"]))}
    return {"note": note, "null": null, "shuffles": S, "pages": coded.n_pages, "words": coded.n_words,
            "signs": int(sum(len(x) for x in coded.wsigns)), "methods": methods, "views": views, "Kasiski": kas,
            "tested in all": sum(v["tested"] for v in views.values()) + tested}


def summary(result, top=6):
    """A few plain lines about one scan."""
    lines = [f"  pages {result['pages']}, words {result['words']}, signs {result['signs']}, "
             f"shuffle '{result['null']}' x {result['shuffles']}, things tested {result['tested in all']}"]
    for method, m in result["methods"].items():
        lines.append(f"  {method:12s} biggest z {m['biggest z']:7.2f}  (95% of shuffles under "
                     f"{m.get('shuffle 95% mark', float('nan')):.2f})  chance {m['chance']:.4f}")
    for name, v in result["Kasiski"].items():
        lines.append(f"    Kasiski, {name}: repeats {v['repeats']:.0f}, best period {v['best']}, z {v['best z']:.2f}")
    ranked = sorted([kv for kv in result["views"].items() if kv[1]["method"] != "near offsets"],
                    key=lambda kv: -kv[1]["best z"])[:top]
    for view, v in ranked:
        lines.append(f"    {view:55s} best {v['best']!s:>7} z {v['best z']:6.2f} chance {v['chance in this view']:.4f}")
    return "\n".join(lines)


def save_json(path, thing):
    path.write_text(json.dumps(thing, indent=1) + "\n", encoding="utf-8", newline="\n")


def slim(result):
    """A scan without its long lists, for a small results file."""
    out = {k: v for k, v in result.items() if k != "views"}
    out["views"] = {name: {k: v for k, v in view.items()
                           if k not in ("labels", "z", "value", "shuffle mean", "shuffle spread",
                                        "height above shuffles", "height se (leave one page out)")}
                    for name, view in result["views"].items()}
    return out
