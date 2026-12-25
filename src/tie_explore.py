"""Follow-up 4: take the join between words apart (techniques 1 to 5 and 7 of the task).

    python src/tie_explore.py explore        # the exploring half of the open leaves
    python src/tie_explore.py check          # the other half; only after the claims are committed in PLAN.md
    python src/tie_explore.py real           # real texts with their own line ends (no manuscript)

Everything is written to results/tie_anatomy_<half>.json as it is worked out.
"""
import json
import re
import sys

import numpy as np

import tie
from loader import ROOT
from make_compare_texts import RAW, letters_only
from tie import DRAWING, LINE_END, SURE, UNSURE, Tokens, tie_excess

RESULTS = ROOT / "results"


def r3(x):
    return [round(float(v), 4) for v in x] if isinstance(x, (tuple, list, np.ndarray)) else round(float(x), 4)


def sign_name(names, i):
    return "".join(names[i]) if i in names else "other"


# ---------- 1. which sign pairs carry it ----------

def which_pairs(t, at, seed=0):
    rng = np.random.default_rng(seed)
    out = {}
    cells, joint, outer, ln, fn = tie.cell_table(t, at, rng)
    total = float(cells.sum())
    order = np.argsort(-cells, axis=None)
    top = []
    running = 0.0
    for flat in order[:12]:
        i, j = divmod(int(flat), cells.shape[1])
        running += cells[i, j]
        top.append({"last": sign_name(ln, i), "first": sign_name(fn, j), "bits": r3(cells[i, j]),
                    "share": r3(cells[i, j] / total), "running share": r3(running / total),
                    "seen": int(round(joint[i, j] * len(at))), "expected": int(round(outer[i, j] * len(at)))})
    out["total bits"] = r3(total)
    out["top cells"] = top
    out["cells above zero"] = int((cells > 0.002).sum())
    out["sum of plus cells"] = r3(cells[cells > 0].sum())
    out["sum of minus cells"] = r3(cells[cells < 0].sum())
    # avoided pairs: the most negative cells
    out["most avoided"] = []
    for flat in np.argsort(cells, axis=None)[:6]:
        i, j = divmod(int(flat), cells.shape[1])
        out["most avoided"].append({"last": sign_name(ln, i), "first": sign_name(fn, j), "bits": r3(cells[i, j]),
                                    "seen": int(round(joint[i, j] * len(at))),
                                    "expected": int(round(outer[i, j] * len(at)))})

    # how many separate habits: squared singular values against re-dealt pairs
    a, b = t.feature("last1")[t.word[at]], t.feature("first1")[t.word[at + 1]]
    page = t.page[at]
    sv, u, vt, rows, cols, (pa, pb, ka, kb) = tie.spectrum(a, b)
    null = np.array([tie.spectrum(a, b[tie.deal(page, rng)])[0][:8] for _ in range(200)])
    out["habit axes"] = {"real": r3(sv[:8]), "shuffle mean": r3(null.mean(0)),
                         "shuffle 97.5% of the largest": r3(np.percentile(null[:, 0], 97.5)),
                         "axes above the shuffle": int((sv > np.percentile(null[:, 0], 97.5)).sum()),
                         "share of axis 1": r3((sv[0] - null[:, 0].mean()) / (sv.sum() - null.sum(1).mean())
                                               if sv.sum() > null.sum(1).mean() else float("nan")),
                         "share of axes 1-2": r3((sv[:2].sum() - null[:, :2].sum(1).mean()) /
                                                 (sv.sum() - tie.spectrum(a, b[tie.deal(page, rng)])[0].sum())),
                         "share of axes 1-3": r3((sv[:3].sum() - null[:, :3].sum(1).mean()) /
                                                 (sv.sum() - tie.spectrum(a, b[tie.deal(page, rng)])[0].sum()))}
    # which signs sit at each end of the first two axes
    counts_a, counts_b = np.bincount(pa, minlength=ka), np.bincount(pb, minlength=kb)
    keep_a = np.flatnonzero(np.bincount(a) >= 20)
    keep_b = np.flatnonzero(np.bincount(b) >= 20)

    def pooled_name(names, keep, i):
        return sign_name(names, int(keep[i])) if i < len(keep) else "other"
    for axis in (0, 1, 2):
        la = sorted(((float(u[k, axis]), pooled_name(ln, keep_a, int(rows[k]))) for k in range(len(rows))))
        fa = sorted(((float(vt[axis, k]), pooled_name(fn, keep_b, int(cols[k]))) for k in range(len(cols))))
        out[f"axis {axis + 1} last signs"] = [(n, round(v, 2)) for v, n in la if abs(v) >= 0.15]
        out[f"axis {axis + 1} first signs"] = [(n, round(v, 2)) for v, n in fa if abs(v) >= 0.15]

    # one two-way split of last signs against one two-way split of first signs
    side_a = (u[:, 0] > 0)[np.searchsorted(rows, pa)]
    side_b = (vt[0] > 0)[np.searchsorted(cols, pb)]

    def split_stat(r, pg, g):
        return tie.excess(side_a[r].astype(np.int64), side_b[r].astype(np.int64), pg, g, 30)[0]
    out["one two-way split"] = r3(tie.with_range(split_stat, page, seed))

    # leave signs out: the tie among the pairs that are left
    def without(drop_last, drop_first):
        keep = ~np.isin(a, list(drop_last)) & ~np.isin(b, list(drop_first))

        def stat(r, pg, g):
            r = r[keep[r]]
            return tie.excess(a[r], b[r], page[r], g, 30)[0]
        return keep.mean(), stat
    full = tie.excess(a, b, page, rng, 50)[0]
    candidates = [("last", int(i)) for i in np.flatnonzero(np.bincount(a) >= 100)] + \
                 [("first", int(i)) for i in np.flatnonzero(np.bincount(b) >= 100)]
    single = []
    for side, i in candidates:
        share, stat = without({i} if side == "last" else set(), {i} if side == "first" else set())
        value = stat(np.arange(len(a)), page, rng)
        single.append({"side": side, "sign": sign_name(ln if side == "last" else fn, i), "tie left": r3(value),
                       "pairs left": r3(share)})
    out["leave one sign out"] = sorted(single, key=lambda d: d["tie left"])
    dl, df, greedy = set(), set(), []
    for _ in range(5):
        best = None
        for side, i in candidates:
            if (side == "last" and i in dl) or (side == "first" and i in df):
                continue
            share, stat = without(dl | {i} if side == "last" else dl, df | {i} if side == "first" else df)
            value = stat(np.arange(len(a)), page, rng)
            if best is None or value < best[0]:
                best = (value, side, i, share, stat)
        value, side, i, share, stat = best
        (dl if side == "last" else df).add(i)
        greedy.append({"dropped": f"{side} sign {sign_name(ln if side == 'last' else fn, i)}",
                       "tie left": r3(tie.with_range(stat, page, seed)), "pairs left": r3(share)})
    out["drop the heaviest signs one after another"] = greedy
    out["tie with all signs"] = r3(full)
    return out


# ---------- 2. what carries it ----------

def what_carries(t, at, seed=0):
    out = {}
    for f in ("last1", "pen", "last2", "last3", "len", "word"):
        out[f"{f} of the first word with the first sign of the second"] = r3(tie_excess(t, at, f, "first1", seed=seed))
    for f in ("pen", "last2", "last3", "len", "word"):
        out[f"extra beyond the last sign: {f}"] = r3(tie_excess(t, at, f, "first1", hold="~last1", seed=seed))
    for f in ("second", "first2", "first3", "len", "word"):
        out[f"last sign of the first word with {f} of the second"] = r3(tie_excess(t, at, "last1", f, seed=seed))
    for f in ("second", "first2", "first3", "len", "word"):
        out[f"extra beyond the first sign: {f}"] = r3(tie_excess(t, at, "last1", f, hold="=first1", seed=seed))
    out["last sign with last sign (as M7)"] = r3(tie_excess(t, at, "last1", "last1", seed=seed))
    out["first sign with first sign"] = r3(tie_excess(t, at, "first1", "first1", seed=seed))
    # two and three words away
    for lag in (2, 3):
        far = t.pairs(lag=lag)
        out[f"{lag} words away: last sign with first sign"] = r3(tie_excess(t, far, "last1", "first1", lag=lag, seed=seed))
        out[f"{lag} words away: pairs"] = int(len(far))
    far = t.pairs(lag=2)
    middle_last = t.feature("last1")[t.word[far + 1]]
    out["2 words away, holding the middle word's last sign still"] = r3(
        tie_excess(t, far, "last1", "first1", lag=2, extra=middle_last, seed=seed))
    middle_first = t.feature("first1")[t.word[far + 1]]
    out["2 words away, holding the middle word's first sign still"] = r3(
        tie_excess(t, far, "last1", "first1", lag=2, extra=middle_first, side="first", seed=seed))
    return out


# ---------- 3. drawings, sure and unsure spaces, line ends ----------

def which_gaps(t, seed=0):
    out = {"pairs": {tie.KIND_NAMES[k]: int((t.gap == k).sum()) for k in tie.KIND_NAMES}}
    for kind in (UNSURE, DRAWING, LINE_END):
        res = tie.crossing_score(t, (kind,), seed=seed)
        out[f"habit score across: {tie.KIND_NAMES[kind]}"] = res["test"]
        out["habit score across: sure space (other pages' table)"] = res["train_kind_held_out"]
    # the plain tie for each kind, re-dealt over the whole language (few pairs per page)
    for kind in (SURE, UNSURE, DRAWING, LINE_END):
        at = t.pairs((kind,))
        if len(at) >= 50:
            hold = "page" if kind in (SURE, UNSURE) else "all"
            out[f"plain tie across: {tie.KIND_NAMES[kind]}"] = r3(tie_excess(t, at, "last1", "first1", hold=hold, n=100, seed=seed))
    # sure spaces in lines that hold a drawing, and by place in the line
    has_drawing = np.zeros(int(t.line.max()) + 1, dtype=bool)
    has_drawing[t.line[t.gap == DRAWING]] = True
    out["habit score: sure spaces in lines with a drawing"] = tie.crossing_score(
        t, (SURE,), where=lambda at: has_drawing[t.line[at]], seed=seed)["test"]
    out["habit score: first pair of a line"] = tie.crossing_score(t, (SURE,), where=lambda at: t.pos[at] == 0, seed=seed)["test"]
    out["habit score: last pair of a line"] = tie.crossing_score(
        t, (SURE,), where=lambda at: t.pos[at] == t.length[at] - 2, seed=seed)["test"]
    out["habit score: pairs in the middle"] = tie.crossing_score(
        t, (SURE,), where=lambda at: (t.pos[at] > 0) & (t.pos[at] < t.length[at] - 2), seed=seed)["test"]
    # pairs next to a drawing gap (the pair before and the pair after)
    near = np.zeros(t.n, dtype=bool)
    d = np.flatnonzero(t.gap == DRAWING)
    near[np.clip(d - 1, 0, t.n - 1)] = True
    near[np.clip(d + 1, 0, t.n - 1)] = True
    out["habit score: sure spaces right beside a drawing"] = tie.crossing_score(t, (SURE,), where=lambda at: near[at], seed=seed)["test"]
    out["do words by a drawing look like line-edge words (mean log2 odds, standard error, words)"] = {
        k: [round(v[0], 3), round(v[1], 3), v[2]] for k, v in tie.edge_likeness(t).items()}
    return out


# ---------- 4. choosing or changing ----------

D_STATS = [("second word: rest after the first sign", "last1", "rest_first", "=first1"),
           ("second word: its last two signs", "last1", "tail2", "=first1"),
           ("second word: whole word", "last1", "word", "=first1"),
           ("first word: rest before the last sign", "rest_last", "first1", "~last1"),
           ("first word: its first two signs", "head2", "first1", "~last1"),
           ("first word: whole word", "word", "first1", "~last1")]


def beyond_edge(t, at, seed=0, ranges=True):
    """Does the rest of a word know about the neighbour's edge sign, beyond what its own edge sign tells?"""
    out = {}
    for label, fa, fb, hold in D_STATS:
        if ranges:
            out[label] = r3(tie_excess(t, at, fa, fb, hold=hold, seed=seed))
        else:
            a = t.feature(fa)[t.word[at]]
            b = t.feature(fb)[t.word[at + 1]]
            rng = np.random.default_rng(seed)
            if hold.startswith("="):
                g = tie.group_key(t.page[at], t.feature(hold[1:])[t.word[at + 1]])
                out[label] = tie.excess(a, b, g, rng, 30)[0]
            else:
                g = tie.group_key(t.page[at], t.feature(hold[1:])[t.word[at]])
                out[label] = tie.excess(b, a, g, rng, 30)[0]
    return out


def habit_table(t, at):
    """log2( p(last, first) / (p(last) p(first)) ) and the two conditional tables, lightly smoothed."""
    last, first = t.feature("last1"), t.feature("first1")
    ka, kb = int(last.max()) + 1, int(first.max()) + 1
    c = np.bincount(last[t.word[at]] * kb + first[t.word[at + 1]], minlength=ka * kb).reshape(ka, kb) + 0.1
    p = c / c.sum()
    return np.log2(p / (p.sum(1, keepdims=True) * p.sum(0, keepdims=True))), p


def planted(t, kind, strength, seed):
    """The half's own words, shuffled inside pages, with a known cause of the tie put in. Returns Tokens.

    kind: "none", "choose" (the next word is picked from the page's unused words, by how its first sign
    suits the last sign before it), "change first" (the first sign of a word is rewritten to suit the
    word before), "change last" (the last sign is rewritten to suit the word after).
    """
    rng = np.random.default_rng(seed)
    at = t.pairs()
    pmi, p = habit_table(t, at)
    last, first = t.feature("last1"), t.feature("first1")
    first_given_last = p / p.sum(1, keepdims=True)
    last_given_first = (p / p.sum(0, keepdims=True)).T
    last_names, first_names = t.names("last1"), t.names("first1")
    starts = np.flatnonzero(np.r_[True, t.line[1:] != t.line[:-1]])
    ends = np.r_[starts[1:], t.n]
    rows = []
    for p_id in range(int(t.page.max()) + 1):
        lines = [(s, e) for s, e in zip(starts, ends) if t.page[s] == p_id]
        pool = list(rng.permutation(np.concatenate([t.word[s:e] for s, e in lines])))
        for s, e in lines:
            words = []
            for i in range(e - s):
                if kind == "choose" and i > 0:
                    cand = np.array(pool)
                    w = pmi[last[words[-1]], first[cand]] * strength
                    w = np.exp2(w - w.max())
                    k = int(rng.choice(len(cand), p=w / w.sum()))
                    words.append(int(pool.pop(k)))
                else:
                    words.append(int(pool.pop()))
            spelt = [list(t.spell[w]) for w in words]
            if kind == "change first":
                for i in range(1, len(spelt)):
                    if rng.random() < strength:
                        new = int(rng.choice(first_given_last.shape[1], p=first_given_last[last[words[i - 1]]]))
                        spelt[i][0:1] = list(first_names[new])
            if kind == "change last":
                for i in range(len(spelt) - 1):
                    if rng.random() < strength:
                        new = int(rng.choice(last_given_first.shape[1], p=last_given_first[first[words[i + 1]]]))
                        spelt[i][-1:] = list(last_names[new])
            rows.append((p_id, ["\t".join(s) for s in spelt], None, False, None))
    return Tokens(rows=rows, signs=lambda w: w.split("\t"))


def plain_tie(t, seed=0):
    at = t.pairs()
    rng = np.random.default_rng(seed)
    return tie.excess(t.feature("last1")[t.word[at]], t.feature("first1")[t.word[at + 1]], t.page[at], rng, 30)[0]


def tune(t, kind, target, seed=0):
    """Find the strength that gives the half's own tie (to within a twentieth)."""
    low, high = (0.0, 4.0) if kind == "choose" else (0.0, 1.0)
    for _ in range(7):
        mid = (low + high) / 2
        if plain_tie(planted(t, kind, mid, seed)) < target:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def choosing_or_changing(t, at, seed=0, copies=10):
    out = {"book": beyond_edge(t, at, seed)}
    target = tie_excess(t, at, "last1", "first1", seed=seed)[0]
    for kind in ("none", "choose", "change first", "change last"):
        strength = 0.0 if kind == "none" else tune(t, kind, target, seed)
        runs, ties = [], []
        for k in range(copies):
            fake = planted(t, kind, strength, seed + 100 + k)
            ties.append(plain_tie(fake))
            runs.append(beyond_edge(fake, fake.pairs(), seed, ranges=False))
        out[f"planted: {kind}"] = {"strength": round(strength, 3), "tie": r3([np.mean(ties), np.min(ties), np.max(ties)]),
                                   **{label: r3([np.mean([r[label] for r in runs]), np.min([r[label] for r in runs]),
                                                 np.max([r[label] for r in runs])]) for label in runs[0]}}
    return out


# ---------- 5. place in the line, page, scribe, drift ----------

def what_else(t, at, seed=0):
    out = {}
    for hold, label in (("all", "nothing held still (whole language re-dealt)"), ("page", "page held still"),
                        ("page+pos", "page and place from the line start held still"),
                        ("page+end", "page and place from the line end held still"), ("line", "line held still")):
        out[label] = r3(tie_excess(t, at, "last1", "first1", hold=hold, seed=seed))
    labels = [t.label[i] for i in at]
    for part, name in ((0, "section"), (1, "scribe")):
        for value in sorted({lab[part] for lab in labels}):
            rows = np.array([lab[part] == value for lab in labels])
            if rows.sum() >= 800:
                out[f"{name} {value or 'none'} ({int(rows.sum())} pairs)"] = r3(
                    tie_excess(t, at[rows], "last1", "first1", seed=seed))
    # first and second half of each page's lines, and of the pages in order (drift)
    half_pages = t.page[at] < (int(t.page.max()) + 1) // 2
    out["first half of the pages, in book order"] = r3(tie_excess(t, at[half_pages], "last1", "first1", seed=seed))
    out["second half of the pages, in book order"] = r3(tie_excess(t, at[~half_pages], "last1", "first1", seed=seed))
    return out


# ---------- 7. real texts with their own line ends ----------

def plant_list_rows():
    """Linnaeus 1753 from the raw file. One entry (a run of lines with no blank line) is one 'line'."""
    lines = (RAW / "pg20771.txt").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if re.search(r"^\[_Indica\._\]", l))
    end = next(i for i, l in enumerate(lines) if i > start and re.search(r"SOURCES$", l))
    entries, current = [], []
    for l in lines[start:end] + [""]:
        if l.strip():
            current.append(l.strip())
        elif current:
            entries.append(" ".join(current))
            current = []
    rows = []
    for e in entries:
        e = re.sub(r"-\s+", "", e) if False else e
        e = re.sub(r"\b[IVXLCDM]+\b", " ", e)
        words = [w for w in letters_only(e.replace("'", " ")) if w.isascii()]
        if words:
            rows.append(words)
    return rows


def verse_rows():
    """Kalevala 1849 from the raw file: every printed verse line is one line."""
    lines = (RAW / "pg7000.txt").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if re.search(r"^  Mieleni minun tekevi,", l))
    end = next(i for i, l in enumerate(lines) if i > start and re.search(r"^\*\*\* END OF", l))
    rows = []
    for l in lines[start:end]:
        if l.startswith("  ") and l.strip():
            words = [w for w in letters_only(l.replace("'", " ")) if w.isascii()]
            if words:
                rows.append(words)
    return rows


def real_text(rows, block=40, limit=40000):
    """Tie inside lines, across the text's own line ends, and the same habit-score as for the book."""
    kept, n = [], 0
    for r in rows:
        if n >= limit:
            break
        kept.append(r)
        n += len(r)
    table = [(i // block, words, None, False, None) for i, words in enumerate(kept)]
    t = Tokens(rows=table, signs=list)
    out = {"lines": len(kept), "words": t.n, "words per line": round(t.n / len(kept), 2),
           "pairs inside lines": int(len(t.pairs())), "line ends": int(len(t.pairs((LINE_END,))))}
    out["tie inside lines"] = r3(tie_excess(t, t.pairs(), "last1", "first1"))
    out["tie across line ends"] = r3(tie_excess(t, t.pairs((LINE_END,)), "last1", "first1"))
    out["tie across line ends, pairs re-dealt over the whole text"] = r3(
        tie_excess(t, t.pairs((LINE_END,)), "last1", "first1", hold="all"))
    res = tie.crossing_score(t, (LINE_END,))
    out["habit score across line ends"] = res["test"]
    out["habit score inside lines (other blocks' table)"] = res["train_kind_held_out"]
    out["beyond the edge sign"] = beyond_edge(t, t.pairs())
    return out


def run_real():
    out = {"latin_1753_plant_list, one entry a line": real_text(plant_list_rows()),
           "finnish_1849_verse, printed verse lines": real_text(verse_rows())}
    long_entries = [r for r in plant_list_rows() if len(r) >= 3]
    out["latin_1753_plant_list, entries of 3 words or more"] = real_text(long_entries)
    (RESULTS / "tie_real_texts.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


# ---------- run ----------

def run(half):
    reason = "follow-up 4: the frozen checks of PLAN.md on the second half" if half == "check" else None
    pages = tie.load_half(half, reason=reason)
    path = RESULTS / f"tie_anatomy_{half}.json"
    out = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for language in ("B", "A"):
        t = Tokens(pages, language)
        at = t.pairs()
        done = out.setdefault(language, {})
        done["counts"] = {"pages": len(t.page_names), "words": t.n, "pairs inside lines": int(len(at))}
        for name, work in (("tie", lambda: r3(tie_excess(t, at, "last1", "first1"))),
                           ("1 which pairs", lambda: which_pairs(t, at)),
                           ("2 what carries it", lambda: what_carries(t, at)),
                           ("3 which gaps", lambda: which_gaps(t)),
                           ("5 what else", lambda: what_else(t, at)),
                           ("4 choosing or changing", lambda: choosing_or_changing(t, at))):
            if name not in done:
                done[name] = work()
                path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
                print(language, name, "done", flush=True)
    return out


if __name__ == "__main__":
    if sys.argv[1] == "real":
        run_real()
    else:
        run(sys.argv[1])
