"""Follow-up 6, idea 5, a closer look at one reading: the first signs of the lines, read down.

The first run flagged it. A hidden text spelt by the first signs would do that, but so would two dull habits:
lines that start like the line above, and first signs that change with the place in the paragraph. This
file asks which.

    python src/ideas_firstsigns.py explore          (or: check)

For each Currier language, on lines inside a paragraph (the paragraph's first line left out):
  same      how often a line starts with the same sign as the line above, and how often after dealing the
            lines out again inside the paragraph (a line never paired with itself)
  tie       the tie between the two first signs, above the deals, at 1, 2 and 3 lines apart
  no same   the tie at 1 line apart when the pairs with the same sign are taken out before measuring
            (dealt pairs with the same sign are taken out too)
  place     the tie when lines are dealt only among lines of the same paragraph that are also in the same
            third of the paragraph (top, middle, bottom): holds "place in the paragraph" still
  last      the same "same" figure for the last sign of the line, for comparison
"""
import json
import sys

import numpy as np

import ideas_order as od
from ideas_common import RESULTS, book_pages, load_half
from loader import glyphs

DEALS = 5000
REASON = "follow-up 6: the five ideas on the second half, settings frozen"


def lines_of(pages, language):
    """One row per line: paragraph number, place in the paragraph, lines in the paragraph, first and last sign."""
    rows, para = [], -1
    for p in book_pages(pages, language):
        first_on_page = True
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            if l.starts_paragraph or first_on_page:
                para += 1
                place = 0
            first_on_page = False
            rows.append([para, place, glyphs(l.words[0])[0], glyphs(l.words[-1])[-1]])
            place += 1
    return rows


def look(rows, seed=0):
    rng = np.random.default_rng(seed)
    para = np.array([r[0] for r in rows])
    place = np.array([r[1] for r in rows])
    size = np.bincount(para)[para]
    out = {}
    for which, col in (("first", 2), ("last", 3)):
        sign = np.unique(np.array([r[col] for r in rows], dtype=object), return_inverse=True)[1]
        for lag in (1, 2, 3):
            a = np.flatnonzero((place >= 1) & (place + lag < size))          # the paragraph's first line is left out
            b = a + lag
            assert (para[a] == para[b]).all()
            thirds = np.minimum(3 * place[b] // np.maximum(size[b], 1), 2)
            for hold, group in (("paragraph", para[b]), ("paragraph and place", para[b] * 3 + thirds)):
                if lag > 1 and hold != "paragraph":
                    continue
                group = np.unique(group, return_inverse=True)[1]
                seen_tie = od.mi(sign[a], sign[b])
                seen_same = float((sign[a] == sign[b]).mean())
                differ = sign[a] != sign[b]
                seen_rest = od.mi(sign[a][differ], sign[b][differ])
                ties, sames, rests = [], [], []
                for _ in range(DEALS if lag == 1 else 1000):
                    order = od.deal(group, rng)
                    for i in np.flatnonzero(a == b[order]):
                        mates = np.flatnonzero(group == group[i])
                        for j in rng.permutation(mates):
                            if a[i] != b[order[j]] and a[j] != b[order[i]]:
                                order[i], order[j] = order[j], order[i]
                                break
                    y = sign[b][order]
                    ties.append(od.mi(sign[a], y))
                    sames.append(float((sign[a] == y).mean()))
                    d = sign[a] != y
                    rests.append(od.mi(sign[a][d], y[d]))
                ties, sames, rests = np.array(ties), np.array(sames), np.array(rests)
                key = f"{which} signs, {lag} apart, deal holds {hold}"
                out[key] = {"pairs": int(len(a)),
                            "tie above deals": float(seen_tie - ties.mean()),
                            "tie in spreads": float((seen_tie - ties.mean()) / ties.std()),
                            "tie chance": float((1 + (ties >= seen_tie).sum()) / (len(ties) + 1)),
                            "same sign, seen": seen_same, "same sign, dealt": float(sames.mean()),
                            "same in spreads": float((seen_same - sames.mean()) / sames.std()),
                            "tie without same-sign pairs, above deals": float(seen_rest - rests.mean()),
                            "without same, in spreads": float((seen_rest - rests.mean()) / rests.std()),
                            "without same, chance": float((1 + (rests >= seen_rest).sum()) / (len(rests) + 1))}
    return out


if __name__ == "__main__":
    stage = sys.argv[1]
    pages = load_half(stage, REASON if stage == "check" else None)
    out = {}
    for language in ("A", "B"):
        out[language] = look(lines_of(pages, language), seed=1)
        (RESULTS / f"ideas_firstsigns_{stage}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                               newline="\n")
        for k, v in out[language].items():
            print(language, k, v["pairs"], "tie +%.3f (%.1f spreads, chance %.4f)" % (
                v["tie above deals"], v["tie in spreads"], v["tie chance"]),
                "same %.3f against %.3f (%.1f)" % (v["same sign, seen"], v["same sign, dealt"], v["same in spreads"]),
                "without same +%.3f (%.1f, %.4f)" % (v["tie without same-sign pairs, above deals"],
                                                     v["without same, in spreads"], v["without same, chance"]),
                flush=True)


# ---------- added while exploring: are the first WORDS of neighbouring lines near copies? which pairs carry it? ----------

def one_change(s, t):
    """True if one swap, add or drop of a sign turns s into t (both tuples, not equal)."""
    if s == t or abs(len(s) - len(t)) > 1:
        return False
    if len(s) == len(t):
        return sum(x != y for x, y in zip(s, t)) == 1
    if len(s) > len(t):
        s, t = t, s
    return any(t[:k] + t[k + 1:] == s for k in range(len(t)))


def words_look(pages, language, seed=0, deals=2000):
    """First words of neighbouring lines (inside a paragraph, its first line left out), against deals in the paragraph.

    Three yes/no questions for each pair: are the two words the same; are they one change apart; are they
    the same once the first sign of each is taken off (and not the same word)?
    Also the pairs of first signs that add most to the tie (seen against dealt counts).
    """
    rng = np.random.default_rng(seed)
    para, place, word = [], [], []
    n = -1
    for p in book_pages(pages, language):
        first_on_page = True
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            if l.starts_paragraph or first_on_page:
                n += 1
                k = 0
            first_on_page = False
            para.append(n)
            place.append(k)
            word.append(tuple(glyphs(l.words[0])))
            k += 1
    para, place = np.array(para), np.array(place)
    size = np.bincount(para)[para]
    a = np.flatnonzero((place >= 1) & (place + 1 < size))
    b = a + 1
    group = np.unique(para[b], return_inverse=True)[1]

    def figures(order):
        same = change = rest = 0
        for i, j in zip(a, b[order]):
            s, t = word[i], word[j]
            same += s == t
            change += one_change(s, t)
            rest += s != t and s[1:] == t[1:] and len(s) > 1
        return np.array([same, change, rest], dtype=float) / len(a)

    seen = figures(np.arange(len(a)))
    cells_seen = {}
    for i, j in zip(a, b):
        key = (word[i][0], word[j][0])
        cells_seen[key] = cells_seen.get(key, 0) + 1
    cells_dealt = {}
    got = []
    for _ in range(deals):
        order = od.deal(group, rng)
        for i in np.flatnonzero(a == b[order]):
            mates = np.flatnonzero(group == group[i])
            for j in rng.permutation(mates):
                if a[i] != b[order[j]] and a[j] != b[order[i]]:
                    order[i], order[j] = order[j], order[i]
                    break
        got.append(figures(order))
        for i, j in zip(a, b[order]):
            key = (word[i][0], word[j][0])
            cells_dealt[key] = cells_dealt.get(key, 0) + 1 / deals
    got = np.array(got)
    out = {"pairs": int(len(a))}
    for k, name in enumerate(["same word", "one change apart", "same but for the first sign"]):
        out[name] = {"seen": float(seen[k]), "dealt": float(got[:, k].mean()),
                     "in spreads": float((seen[k] - got[:, k].mean()) / max(got[:, k].std(), 1e-9)),
                     "chance": float((1 + (got[:, k] >= seen[k]).sum()) / (deals + 1))}
    table = []
    for key in set(cells_seen) | set(cells_dealt):
        s, d = cells_seen.get(key, 0), cells_dealt.get(key, 0.0)
        if s + d >= 8:
            table.append({"line above starts": key[0], "line starts": key[1], "seen": s, "dealt": round(d, 1),
                          "pull": float((s - d) / np.sqrt(d + 1))})
    table.sort(key=lambda r: -abs(r["pull"]))
    out["pairs of first signs that stand out"] = table[:12]
    return out


if __name__ == "__main__":
    path = RESULTS / f"ideas_firstsigns_{stage}.json"
    out = json.loads(path.read_text(encoding="utf-8"))
    for language in ("A", "B"):
        got = words_look(pages, language, seed=2)
        out[language]["first words of neighbouring lines"] = got
        path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
        for name in ("same word", "one change apart", "same but for the first sign"):
            v = got[name]
            print(language, name, "seen %.3f dealt %.3f (%.1f spreads, chance %.4f)" % (
                v["seen"], v["dealt"], v["in spreads"], v["chance"]), flush=True)
        for r in got["pairs of first signs that stand out"]:
            print("   ", r["line above starts"], "->", r["line starts"], r["seen"], "against", r["dealt"],
                  "pull %.1f" % r["pull"], flush=True)
