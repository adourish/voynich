"""Follow-up 7: measure the clear space between words, and between signs inside words, from traced ink.

    python src/gaps.py explore        # writes work/gaps_explore.csv (work/ is not in git)
    python src/gaps.py check          # second half; refused until the claims are committed in PLAN.md

Data: Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0), snapshot of 22 November 2026,
with the held-back leaves already cut out. It is read from outside the repository (MAP below).

How the map lines up with our typed text: a map word is a word of the Zandbergen-Landini file with the
unsure spaces (commas) joined. So an unsure space lies INSIDE a map word, between two of its letters, and
the map's own reading holds no mark for it.

What is measured, for every place between two signs in a line ("boundary"):
  kind W  sure space between two map words        kind D  drawing between two map words
  kind U  unsure space inside a map word           kind I  between two signs inside a word
  kind X  inside a word but not measurable         kind M  between words but not measurable
Only ink is used (the pixels the map gives to letters), never the word boxes.

Widths, in pixels; "band" is the strip where small letters sit, so tails and tall signs do not count:
  g1   closest ink at the same height: the smallest clear run, over the rows of the band
  g1m  the middle (median) clear run over those rows
  g2   edge to edge inside the band: leftmost ink of the right side less rightmost ink of the left side
  g3   edge to edge of all the ink, tails and tall signs included (the crude way)
  g4   closest ink in any direction, all the ink
  g1s  as g1, but ink the map gave to no letter ("stray") also counts
The band follows the slope of the line: a straight line is fitted through the middles of the small
letters (a o e c i) of the line, and the band is that line give or take half a small-letter height.
"""
import csv
import datetime
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from loader import ROOT, glyphs, held_back_leaves, leaf_of, load

import os
MAP = Path(os.environ.get("VOYNICH_GAPS", Path(__file__).resolve().parent.parent.parent / "voynich-gaps" / "open"))
SPLIT = ROOT / "data/tie_split.json"
WORK = ROOT / "work"
CHECK_LOG = ROOT / "logs/gaps_check_half_access.log"
MARKER = "Follow-up 7 claims, written before the second half was touched"
SMALL = set("aoeci")
PERSON = ("owner-traced", "owner-answered")
FIELDS = ["page", "line", "line_kind", "language", "section", "seq", "kind", "word_a", "word_b", "cut",
          "left", "right", "g1", "g1m", "g2", "g3", "g4", "g1s", "rows", "h_line", "h_page", "n_small",
          "trust_a", "trust_b", "word_index", "words_in_line", "x", "line_x0", "line_x1", "len_a", "len_b",
          "next_drawing", "prev_drawing"]


def half_leaves(which):
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    assert not (set(split["explore"]) | set(split["check"])) & held_back_leaves()
    if which == "check":
        committed = subprocess.run(["git", "show", "HEAD:PLAN.md"], cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8").stdout
        if MARKER not in committed:
            raise PermissionError("The follow-up 7 claims are not committed in PLAN.md yet.")
        with CHECK_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\tgap widths measured\n")
    elif which != "explore":
        raise ValueError("which must be 'explore' or 'check'")
    return set(split[which])


def map_words(leaves):
    """word_id -> row of words.tsv, for the pages of these leaves only. Held-back leaves are refused."""
    held = held_back_leaves()
    out = {}
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            leaf = leaf_of(r["page"])
            if leaf in held:
                raise PermissionError("a held-back leaf is in the map folder")
            if leaf in leaves:
                out[r["word_id"]] = r
    return out


def map_string(reading):
    """The map's reading as one string in the loader's spelling (a rare sign is one character)."""
    out = []
    for tok in reading.split():
        if tok.startswith("@") and tok.endswith(";"):
            out.append(chr(0xE000 + int(tok[1:-1])))
        else:
            out.append(tok.replace("+", ""))
    return "".join(out)


def lines_of(leaves):
    """For each page: list of (line, joined words, gaps, comma places per joined word)."""
    joined = {p.name: p for p in load(commas="join") if p.leaf in leaves}
    split = {p.name: p for p in load(commas="split") if p.leaf in leaves}
    out = {}
    for name, page in joined.items():
        rows = []
        for lj, ls in zip(page.lines, split[name].lines):
            assert lj.number == ls.number
            commas, k = [], 0
            for w in lj.words:                       # which split words make up this joined word
                cuts, got = [], ""
                while got != w:
                    got += ls.words[k]
                    k += 1
                    if got != w:
                        cuts.append(len(got))
                    assert len(got) <= len(w), (name, lj.number, w)
                commas.append(cuts)
            assert k == len(ls.words)
            rows.append((lj, commas))
        out[name] = (page, rows)
    return out


# ---------- ink ----------

def right_profile(x, y, lo, n):
    """Rightmost ink in each of n rows starting at row lo; -1 where a row has none."""
    out = np.full(n, -1, dtype=np.int64)
    keep = (y >= lo) & (y < lo + n)
    np.maximum.at(out, y[keep] - lo, x[keep])
    return out


def left_profile(x, y, lo, n):
    big = np.iinfo(np.int64).max
    out = np.full(n, big, dtype=np.int64)
    keep = (y >= lo) & (y < lo + n)
    np.minimum.at(out, y[keep] - lo, x[keep])
    return out


def widths(ax, ay, bx, by, lo, hi, sax=None, say=None, sbx=None, sby=None):
    """All the widths between ink A (left) and ink B (right). Band is rows lo..hi inclusive."""
    nan = float("nan")
    out = {"g1": nan, "g1m": nan, "g2": nan, "g3": nan, "g4": nan, "g1s": nan, "rows": 0}
    if len(ax) == 0 or len(bx) == 0:
        return out
    out["g3"] = float(bx.min() - ax.max() - 1)
    n = max(hi - lo + 1, 1)
    big = np.iinfo(np.int64).max
    ra, lb = right_profile(ax, ay, lo, n), left_profile(bx, by, lo, n)
    has_a, has_b = ra >= 0, lb < big
    if has_a.any() and has_b.any():
        out["g2"] = float(lb[has_b].min() - ra[has_a].max() - 1)
    both = has_a & has_b
    if both.any():
        clear = lb[both] - ra[both] - 1
        out["g1"], out["g1m"], out["rows"] = float(clear.min()), float(np.median(clear)), int(both.sum())
        if sax is not None:
            ra2, lb2 = ra.copy(), lb.copy()
            mid = (np.median(ra[both]) + np.median(lb[both])) / 2
            if len(sax):                              # stray ink left of the middle joins A, right of it joins B
                keep = sax <= mid
                ra2 = np.maximum(ra2, right_profile(sax[keep], say[keep], lo, n))
            if len(sbx):
                keep = sbx > mid
                lb2 = np.minimum(lb2, left_profile(sbx[keep], sby[keep], lo, n))
            both2 = (ra2 >= 0) & (lb2 < big)
            out["g1s"] = float((lb2[both2] - ra2[both2] - 1).min())
    # closest in any direction, all the ink: use the full right edge of A and left edge of B
    y0 = int(min(ay.min(), by.min()))
    m = int(max(ay.max(), by.max())) - y0 + 1
    fa, fb = right_profile(ax, ay, y0, m), left_profile(bx, by, y0, m)
    ia, ib = np.flatnonzero(fa >= 0), np.flatnonzero(fb < big)
    dx = np.maximum(fb[ib][None, :] - fa[ia][:, None] - 1, 0).astype(float)
    dy = np.maximum(np.abs(ib[None, :] - ia[:, None]) - 1, 0).astype(float)
    out["g4"] = float(np.sqrt(dx * dx + dy * dy).min())
    return out


def fit_line(xs, ys):
    """A straight line through the points, with far-off points dropped once. Returns (slope, level)."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    if len(xs) < 4 or np.ptp(xs) < 1:
        return 0.0, float(np.median(ys)) if len(ys) else float("nan")
    slope, level = np.polyfit(xs, ys, 1)
    rest = ys - (slope * xs + level)
    keep = np.abs(rest - np.median(rest)) <= max(2.5 * 1.4826 * np.median(np.abs(rest - np.median(rest))), 3)
    if keep.sum() >= 4 and np.ptp(xs[keep]) >= 1:
        slope, level = np.polyfit(xs[keep], ys[keep], 1)
    return float(slope), float(level)


class WordInk:
    """The traced ink of one map word, by letter."""

    def __init__(self, x, y, letter):
        own = letter >= 0
        self.x, self.y, self.letter = x[own], y[own], letter[own]
        self.sx, self.sy = x[~own], y[~own]

    def small_letters(self, text):
        """(middle x, middle y, height) of each small letter that has ink."""
        out = []
        for i, ch in enumerate(text):
            if ch in SMALL:
                sel = self.letter == i
                if sel.any():
                    ys = self.y[sel]
                    out.append((float(self.x[sel].mean()), (ys.min() + ys.max()) / 2, int(ys.max() - ys.min() + 1)))
        return out


def measure_page(name, page, rows, words, mask):
    """All boundaries of one page, in reading order."""
    index = {w: i for i, w in enumerate(mask["words"].tolist())}
    order = np.argsort(mask["word"], kind="stable")
    wsorted = mask["word"][order]
    xs, ys, ls = mask["x"][order].astype(np.int64), mask["y"][order].astype(np.int64), mask["letter"][order]
    starts = np.searchsorted(wsorted, np.arange(len(index) + 1))

    def ink(word_id):
        i = index.get(word_id)
        if i is None:
            return None
        s = slice(starts[i], starts[i + 1])
        return WordInk(xs[s], ys[s], ls[s])

    # pass 1: the ink of every word, and the small letters of every line
    prepared, heights = [], []
    for line, commas in rows:
        items = []
        for j, w in enumerate(line.words):
            wid = f"{name}.{line.number}.w{j + 1}"
            row = words.get(wid)
            wi = ink(wid) if row is not None else None
            if wi is not None and len(wi.x) == 0:
                wi = None
            same = row is not None and map_string(row["reading"]) == w
            items.append((wid, w, row, wi, same, commas[j]))
        small = [s for wid, w, row, wi, same, _ in items if wi is not None and same for s in wi.small_letters(w)]
        heights += [s[2] for s in small]
        prepared.append((line, items, small))
    h_page = float(np.median(heights)) if heights else float("nan")

    out = []
    for line, items, small in prepared:
        slope, level = fit_line([s[0] for s in small], [s[1] for s in small])
        h_line = float(np.median([s[2] for s in small])) if small else float("nan")
        h = h_line if len(small) >= 8 else h_page
        have = [it[3] for it in items if it[3] is not None]
        x0 = min((int(w.x.min()) for w in have), default=-1)
        x1 = max((int(w.x.max()) for w in have), default=-1)
        base = {"page": name, "line": line.number, "line_kind": line.kind, "language": page.language,
                "section": page.section, "h_line": h_line, "h_page": h_page, "n_small": len(small),
                "words_in_line": len(items), "line_x0": x0, "line_x1": x1}
        seq = 0

        def band(xmid):
            c = slope * xmid + level
            return int(np.ceil(c - h / 2)), int(np.floor(c + h / 2))

        def emit(**kw):
            nonlocal seq
            row = dict(base, seq=seq, **kw)
            seq += 1
            out.append(row)

        for j, (wid, w, row, wi, same, cuts) in enumerate(items):
            signs = glyphs(w)
            trust = row["trust"] if row else ""
            # inside the word
            pos = 0
            for k in range(len(signs) - 1):
                pos += len(signs[k])
                kind = "U" if pos in cuts else "I"
                common = dict(word_a=wid, word_b=wid, cut=k + 1, left=signs[k], right=signs[k + 1],
                              trust_a=trust, trust_b=trust, word_index=j, len_a=len(signs), len_b=len(signs))
                if wi is None or not same or not np.isfinite(h) or not np.isfinite(level):
                    emit(kind="X" if kind == "I" else "XU", **common)
                    continue
                a, b = wi.letter < pos, wi.letter >= pos
                if not a.any() or not b.any():
                    emit(kind="X" if kind == "I" else "XU", **common)
                    continue
                xmid = (wi.x[a].max() + wi.x[b].min()) / 2
                lo, hi = band(xmid)
                g = widths(wi.x[a], wi.y[a], wi.x[b], wi.y[b], lo, hi, wi.sx, wi.sy, wi.sx, wi.sy)
                emit(kind=kind, x=xmid, **common, **g)
            # after the word
            if j + 1 == len(items):
                continue
            nwid, nw, nrow, nwi, nsame, _ = items[j + 1]
            drawing = line.gaps[j] == "-"
            common = dict(word_a=wid, word_b=nwid, cut=0, left=signs[-1], right=glyphs(nw)[0],
                          trust_a=trust, trust_b=nrow["trust"] if nrow else "", word_index=j,
                          len_a=len(signs), len_b=len(glyphs(nw)),
                          next_drawing=int("-" in line.gaps[j + 1:]), prev_drawing=int("-" in line.gaps[:j]))
            ok = (wi is not None and nwi is not None and row["image"] == nrow["image"]
                  and np.isfinite(h) and np.isfinite(level))
            if not ok:
                emit(kind="MD" if drawing else "M", **common)
                continue
            xmid = (wi.x.max() + nwi.x.min()) / 2
            lo, hi = band(xmid)
            g = widths(wi.x, wi.y, nwi.x, nwi.y, lo, hi, wi.sx, wi.sy, nwi.sx, nwi.sy)
            emit(kind="D" if drawing else "W", x=xmid, **common, **g)
    return out


def run(which):
    leaves = half_leaves(which)
    words = map_words(leaves)
    pages = lines_of(leaves)
    WORK.mkdir(exist_ok=True)
    path = WORK / f"gaps_{which}.csv"
    count = defaultdict(int)
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, FIELDS, restval="")
        out.writeheader()
        for name, (page, rows) in pages.items():       # one page at a time: memory is short
            file = MAP / "masks" / f"{name}.npz"
            if not file.exists():
                continue
            with np.load(file, allow_pickle=False) as mask:
                for row in measure_page(name, page, rows, words, mask):
                    out.writerow(row)
                    count[row["kind"]] += 1
    print(which, dict(count), "->", path)


if __name__ == "__main__":
    run(sys.argv[1])
