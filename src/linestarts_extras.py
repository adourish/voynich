"""Follow-up 9: the after-the-fact extras (PLAN.md, "extras added after the first runs"). They count for less.

    python src/linestarts_extras.py

Writes results/linestarts_extras.json.
"""
import random

import numpy as np

import linestarts_common as lc
import linestarts_makers as mk
from linestarts_common import Lines, pairs, save, short, test
from linestarts_score import NAMES, book_text, scores, show
from loader import glyphs
from make_compare_texts import read


def tight_prefix(L):
    """First sign counts as extra when the whole word is never seen away from a line start in its Currier
    language and the rest is seen at least twice. Returns (feature with the extra sign taken off, which lines)."""
    away, anywhere = {}, {}
    for i in range(L.n):
        a, w = away.setdefault(L.language[i], {}), anywhere.setdefault(L.language[i], {})
        for k, word in enumerate(L.words[i]):
            w[word] = w.get(word, 0) + 1
            if k > 0:
                a[word] = a.get(word, 0) + 1
    labels, has = [], np.zeros(L.n, dtype=bool)
    for i in range(L.n):
        word = L.words[i][0]
        rest = word[1:]
        if len(rest) >= 2 and away[L.language[i]].get(word, 0) == 0 and anywhere[L.language[i]].get(rest, 0) >= 2:
            has[i] = True
            labels.append(rest[0])
        else:
            labels.append(word[0])
    return lc.codes(labels)[0], has


def make_wr(setting, text, seed, common=None):
    rng = random.Random(seed)
    out = mk.shuffled_base(text, rng)
    if setting["round"] == "by chance":
        order = list(common)
        random.Random(setting["key"]).shuffle(order)
        kinds = [(s,) for s in order]
    else:
        kinds = mk.ROUNDS[setting["round"]]
    kind_of = {s: i for i, group in enumerate(kinds) for s in group}
    for page in out:
        for para in page:
            for t in range(1, len(para)):
                above = mk.first_sign(para[t - 1])
                k = kind_of.get(above)
                weights = []
                for u in range(t, len(para)):
                    s = mk.first_sign(para[u])
                    w = (1 - setting["avoid"]) if s == above else 1.0
                    if k is not None and kind_of.get(s) == (k + 1) % len(kinds):
                        w *= 2.0 ** setting["pull"]
                    weights.append(w)
                if sum(weights) <= 0:
                    continue
                u = t + rng.choices(range(len(weights)), weights)[0]
                para[t], para[u] = para[u], para[t]
    return out, glyphs


def make_vw(setting, text, seed):
    rng = random.Random(seed)
    if setting["book"] not in mk._plain:
        mk._plain[setting["book"]] = read(setting["book"])
    plain = mk._plain[setting["book"]]
    letters = sorted(set("".join(plain)))
    n = setting["signs a letter"]
    key = {x: [chr(0x100 + i * n + j) for j in range(n)] for i, x in enumerate(letters)}
    at = rng.randrange(len(plain))
    out = []
    for page in text:
        new_page = []
        for para in page:
            new_para, above = [], None
            for line in para:
                words = []
                for _ in line:
                    words.append([rng.choice(key[x]) for x in plain[at % len(plain)]])
                    at += 1
                first = words[0][0]
                if first == above and rng.random() < setting["chance"]:
                    letter = plain[(at - len(line)) % len(plain)][0]
                    words[0][0] = rng.choice([s for s in key[letter] if s != above])
                above = words[0][0]
                new_para.append(["".join(w) for w in words])
            new_page.append(new_para)
        out.append(new_page)
    return out, list


def draw(maker, index):
    rng = random.Random(f"linestarts-extra-{maker}-{index}")
    if maker == "WR":
        return {"avoid": round(rng.uniform(0.1, 1.0), 2), "pull": round(rng.uniform(0.0, 2.0), 2),
                "round": rng.choice(["three kinds", "eight signs", "by chance"]), "key": rng.randrange(10 ** 6)}
    return {"signs a letter": rng.randint(2, 4), "chance": round(rng.uniform(0.1, 1.0), 2),
            "book": rng.choice(["latin_1484_travel", "italian_1350s_chronicle"])}


def run():
    L = Lines()
    first = L.feature("first sign")[0]
    out = {}
    fp, has = tight_prefix(L)
    o = out["tighter rule for an extra sign in front"] = {}
    for lang in ("A", "B"):
        keep = L.language == lang
        o[lang] = {"share of lines with an extra sign by this rule": float(has[keep & (L.place >= 1)].mean()),
                   "first sign taken off where it counts as extra": test(L, fp, keep=keep),
                   "lower line has one": test(L, first, keep=keep, select=has, shuffles=0),
                   "lower line has none": test(L, first, keep=keep, select=~has, shuffles=0),
                   "no line with one": test(L, first, keep=keep & ~has)}
        for k, v in o[lang].items():
            print(lang, k, v if isinstance(v, float) else short(v), flush=True)

    Lj = Lines(commas="join")
    fj = Lj.feature("first sign")[0]
    x0, y, u, _ = lc.map_geometry(Lj)
    dy = np.full(Lj.n, np.nan)
    dx = np.full(Lj.n, np.nan)
    same = np.r_[False, Lj.para[1:] == Lj.para[:-1]]
    dy[1:] = (y[1:] - y[:-1]) / u[1:]
    dx[1:] = np.abs(x0[1:] - x0[:-1]) / u[1:]
    dy[~same | (Lj.place < 2)] = np.nan
    dx[~same | (Lj.place < 2)] = np.nan
    with np.errstate(invalid="ignore"):
        ok = ~np.isnan(dy) & (dy > 0)
    close = np.zeros(Lj.n, dtype=bool)
    lined = np.zeros(Lj.n, dtype=bool)
    for p in np.unique(Lj.page[ok]):
        idx = np.flatnonzero(ok & (Lj.page == p))
        close[idx] = dy[idx] <= np.median(dy[idx])
        lined[idx] = dx[idx] <= np.median(dx[idx])
    o = out["closeness and lining up, middle value taken page by page"] = {}
    for lang in ("A", "B"):
        keep = Lj.language == lang
        o[lang] = {"lines close": test(Lj, fj, keep=keep, select=ok & close, shuffles=0),
                   "lines far apart": test(Lj, fj, keep=keep, select=ok & ~close, shuffles=0),
                   "starts lined up": test(Lj, fj, keep=keep, select=ok & lined, shuffles=0),
                   "starts shifted": test(Lj, fj, keep=keep, select=ok & ~lined, shuffles=0)}
        for k, v in o[lang].items():
            print(lang, k, short(v), flush=True)
    save("linestarts_extras.json", out)

    book = {lang: scores(L, L.language == lang, shuffles=1000, ranges=True) for lang in ("A", "B")}
    texts = {lang: book_text(L, lang) for lang in ("A", "B")}
    common = {}
    for lang in ("A", "B"):
        firsts = [mk.first_sign(l) for page in texts[lang] for para in page for l in para[1:]]
        common[lang] = [s for s, _ in __import__("collections").Counter(firsts).most_common(8)]
    out["makers"] = {}
    for maker, fn, label in (("WR", make_wr, "WR, a writer with two habits"),
                             ("VW", make_vw, "VW, a real cipher whose clerk avoids repeats")):
        rows = []
        for index in range(mk.SETTINGS):
            setting = draw(maker, index)
            per = {}
            for lang in ("A", "B"):
                got = []
                for seed in range(mk.SEEDS):
                    kw = {"common": common[lang]} if maker == "WR" else {}
                    text, signs = fn(setting, texts[lang], 1000 * index + seed, **kw)
                    got.append(scores(Lines(text=text, signs=signs), shuffles=100, seed=seed))
                mean = {k: float(np.mean([g[k] for g in got])) for k in NAMES + ["seen", "expected"]}
                g = mk.gaps(mean, book[lang])
                per[lang] = {"scores": mean, "gaps": g, "distance on six": mk.distance(g, NAMES[:6]),
                             "distance on seven": mk.distance(g, NAMES),
                             "hits of seven": int(sum(abs(g[k]) <= 1 for k in NAMES)),
                             "missed": " ".join(k for k in NAMES if abs(g[k]) > 1)}
            row = {"setting": setting, "A": per["A"], "B": per["B"],
                   "distance on six": float(np.mean([per[x]["distance on six"] for x in "AB"])),
                   "distance on seven": float(np.mean([per[x]["distance on seven"] for x in "AB"]))}
            rows.append(row)
        rows.sort(key=lambda r: r["distance on seven"])
        d6 = np.array([r["distance on six"] for r in rows])
        d7 = np.array([r["distance on seven"] for r in rows])
        out["makers"][maker] = {"label": label, "settings": rows,
                                "distance on six: best, middle, worst": [float(d6.min()), float(np.median(d6)), float(d6.max())],
                                "distance on seven: best, middle, worst": [float(d7.min()), float(np.median(d7)), float(d7.max())],
                                "settings that hit all seven in both languages": int(sum(r["A"]["hits of seven"] == 7 and r["B"]["hits of seven"] == 7 for r in rows))}
        print("==", label, "six", out["makers"][maker]["distance on six: best, middle, worst"], "seven",
              out["makers"][maker]["distance on seven: best, middle, worst"], "all seven:",
              out["makers"][maker]["settings that hit all seven in both languages"])
        for r in rows[:3] + rows[-1:]:
            print("  ", {k: v for k, v in r["setting"].items() if k != "key"}, "six %.2f seven %.2f" % (r["distance on six"], r["distance on seven"]))
            for lang in "AB":
                print("      ", lang, show(r[lang]["scores"]), "| hits", r[lang]["hits of seven"], "missed", r[lang]["missed"],
                      "seen %.3f exp %.3f" % (r[lang]["scores"]["seen"], r[lang]["scores"]["expected"]), flush=True)
        save("linestarts_extras.json", out)


if __name__ == "__main__":
    run()
