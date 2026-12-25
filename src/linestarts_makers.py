"""Follow-up 9, part 4: four causes for the line-start habit, the smallest text for each, equal tries.

    python src/linestarts_makers.py

  W  a writer who avoids starting a line like the line above
  K  a cipher that changes its key (sign table) at each line
  C  copy-and-change where a line's first word copies a word of the line above
  R  a round: line starts follow a set order of kinds

20 settings each, drawn by chance from ranges fixed in PLAN.md ("Follow-up 9"), 3 texts a setting, on the
book's own lines (Currier A and B layouts, all open leaves). Scored on the seven numbers of
linestarts_score.py against the book. Nothing is tuned after a score.
Writes results/linestarts_makers.json.
"""
import random

import numpy as np

import controls as c
from linestarts_common import Lines, save
from linestarts_score import NAMES, book_text, scores, show
from loader import glyphs
from make_compare_texts import read

SETTINGS, SEEDS = 20, 3
STARTS = ["q", "o", "ch", "s", "d", "t", "k", "y", "sh", "p"]
ROUNDS = {"three kinds": [("d", "o"), ("q",), ("y", "ch", "sh")],
          "eight signs": [("k",), ("y",), ("d",), ("ch",), ("o",), ("q",), ("s",), ("sh",)]}


def first_sign(line):
    return glyphs(line[0])[0]


def shuffled_base(text, rng):
    """The book's lines in a random order inside each paragraph (its first line stays): no habit left."""
    out = []
    for page in text:
        new_page = []
        for para in page:
            rest = [list(l) for l in para[1:]]
            rng.shuffle(rest)
            new_page.append([list(para[0])] + rest)
        out.append(new_page)
    return out


# ---------- the four makers: each returns (pages -> paragraphs -> lines, how to cut a word into signs) ----------

def make_w(setting, text, seed):
    rng = random.Random(seed)
    out = shuffled_base(text, rng)
    for page in out:
        for para in page:
            for t in range(1, len(para)):
                above = first_sign(para[t - 1])
                if first_sign(para[t]) != above or rng.random() >= setting["chance"]:
                    continue
                if setting["how"] == "another start":
                    later = [u for u in range(t + 1, len(para)) if first_sign(para[u]) != above]
                    if later:
                        u = rng.choice(later)
                        para[t][0], para[u][0] = para[u][0], para[t][0]
                else:
                    for k in range(1, len(para[t])):
                        if glyphs(para[t][k])[0] != above:
                            para[t][0], para[t][k] = para[t][k], para[t][0]
                            break
    return out, glyphs


_plain = {}


def make_k(setting, text, seed):
    rng = random.Random(seed)
    if setting["book"] not in _plain:
        _plain[setting["book"]] = read(setting["book"])
    plain = _plain[setting["book"]]
    letters = sorted(set("".join(plain)))
    n = setting["tables"]
    key_rng = random.Random(setting["key"])
    if setting["kind"] == "shifted":
        base = letters[:]
        key_rng.shuffle(base)
        step = key_rng.randrange(1, len(letters))
        tables = [{x: base[(i + j * step) % len(base)] for i, x in enumerate(letters)} for j in range(n)]
    else:
        tables = []
        for _ in range(n):
            perm = letters[:]
            key_rng.shuffle(perm)
            tables.append(dict(zip(letters, perm)))
    at = rng.randrange(len(plain))
    out, turn, last = [], 0, None
    for page in text:
        if setting["restart"] == "page":
            turn, last = 0, None
        new_page = []
        for para in page:
            if setting["restart"] == "paragraph":
                turn, last = 0, None
            new_para = []
            for line in para:
                if setting["order"] == "in turn":
                    j = turn % n
                else:
                    j = rng.choice([x for x in range(n) if x != last])
                turn, last = turn + 1, j
                words = []
                for _ in line:
                    words.append("".join(tables[j][x] for x in plain[at % len(plain)]))
                    at += 1
                new_para.append(words)
            new_page.append(new_para)
        out.append(new_page)
    return out, list


def make_c(setting, text, seed, new=0.03, exact=0.25, above=0.4, reach=60):
    """controls.self_copy with one change: how the first word of a line is made."""
    rng = random.Random(seed)
    history = [c.invent_word(rng) for _ in range(20)]
    out = []
    for page in text:
        new_page, prev = [], None
        for para in page:
            new_para = []
            for shape_line in para:
                line = []
                for i in range(len(shape_line)):
                    if i == 0 and prev is not None and rng.random() < setting["above first"]:
                        if setting["spot"] == "first word above" or len(prev) == 1:
                            word = prev[0]
                        else:
                            word = prev[rng.randrange(1, len(prev))]
                        if rng.random() < setting["hit first"]:
                            g = glyphs(word)
                            word = rng.choice([s for s in STARTS if s != g[0]]) + "".join(g[1:])
                        elif rng.random() >= exact:
                            word = c.change_word(word, rng)
                    elif rng.random() < new:
                        word = c.invent_word(rng)
                    else:
                        if prev is not None and rng.random() < above:
                            word = prev[min(i, len(prev) - 1)]
                        else:
                            word = history[-rng.randint(1, min(reach, len(history)))]
                        if rng.random() >= exact:
                            word = c.change_word(word, rng)
                    line.append(word)
                    history.append(word)
                new_para.append(line)
                prev = line
            new_page.append(new_para)
        out.append(new_page)
    return out, glyphs


def make_r(setting, text, seed, common=None):
    rng = random.Random(seed)
    out = shuffled_base(text, rng)
    if setting["round"] == "by chance":
        order = list(common)
        random.Random(setting["key"]).shuffle(order)
        kinds = [(s,) for s in order]
    else:
        kinds = ROUNDS[setting["round"]]
    kind_of = {s: i for i, group in enumerate(kinds) for s in group}
    for page in out:
        for para in page:
            for t in range(1, len(para)):
                k = kind_of.get(first_sign(para[t - 1]))
                if k is None or rng.random() >= setting["chance"]:
                    continue
                want = (k + 1) % len(kinds)
                if kind_of.get(first_sign(para[t])) == want:
                    continue
                later = [u for u in range(t + 1, len(para)) if kind_of.get(first_sign(para[u])) == want]
                if later:
                    u = rng.choice(later)
                    para[t], para[u] = para[u], para[t]
    return out, glyphs


def draw(maker, index):
    rng = random.Random(f"linestarts-{maker}-{index}")
    if maker == "W":
        return {"chance": round(rng.uniform(0.1, 1.0), 2), "how": rng.choice(["another start", "swap in the line"])}
    if maker == "K":
        return {"tables": rng.randint(2, 8), "order": rng.choice(["in turn", "by chance"]),
                "restart": rng.choice(["page", "paragraph", "never"]), "kind": rng.choice(["unrelated", "shifted"]),
                "book": rng.choice(["latin_1484_travel", "italian_1350s_chronicle"]), "key": rng.randrange(10 ** 6)}
    if maker == "C":
        return {"above first": round(rng.uniform(0.2, 1.0), 2), "hit first": round(rng.uniform(0.0, 1.0), 2),
                "spot": rng.choice(["first word above", "another word above"])}
    return {"chance": round(rng.uniform(0.1, 1.0), 2), "round": rng.choice(["three kinds", "eight signs", "by chance"]),
            "key": rng.randrange(10 ** 6)}


MAKE = {"W": make_w, "K": make_k, "C": make_c, "R": make_r}
LABEL = {"W": "W, a writer who avoids", "K": "K, a key for each line", "C": "C, copying from the line above",
         "R": "R, a round"}


def gaps(got, book):
    """Each number's gap to the book, in units of the book's own range (1.96 standard errors)."""
    out = {}
    for k in NAMES:
        lo, hi = book["ranges"][k]
        out[k] = (got[k] - book[k]) / ((hi - lo) / 2)
    return out


def distance(g, names):
    return float(np.sqrt(np.mean([g[k] ** 2 for k in names])))


def run():
    L = Lines()
    out = {"book": {}, "makers": {}}
    texts, common = {}, {}
    for lang in ("A", "B"):
        keep = L.language == lang
        out["book"][lang] = scores(L, keep, shuffles=1000, ranges=True)
        print("book", lang, show(out["book"][lang]))
        print("     ranges", {k: [round(x, 3) for x in v] for k, v in out["book"][lang]["ranges"].items()}, flush=True)
        texts[lang] = book_text(L, lang)
        first = [first_sign(l) for page in texts[lang] for para in page for l in para[1:]]
        common[lang] = [s for s, _ in __import__("collections").Counter(first).most_common(8)]
    save("linestarts_makers.json", out)
    for maker in ("W", "K", "C", "R"):
        rows = []
        for index in range(SETTINGS):
            setting = draw(maker, index)
            per_lang, mean_scores = {}, {}
            for lang in ("A", "B"):
                got = []
                for seed in range(SEEDS):
                    kw = {"common": common[lang]} if maker == "R" else {}
                    text, signs = MAKE[maker](setting, texts[lang], 1000 * index + seed, **kw)
                    Lm = Lines(text=text, signs=signs)
                    got.append(scores(Lm, shuffles=100, seed=seed))
                mean = {k: float(np.mean([g[k] for g in got])) for k in NAMES}
                mean["seen"] = float(np.mean([g["seen"] for g in got]))
                mean["expected"] = float(np.mean([g["expected"] for g in got]))
                g = gaps(mean, out["book"][lang])
                per_lang[lang] = {"scores": mean, "gaps": g, "distance on six": distance(g, NAMES[:6]),
                                  "distance on seven": distance(g, NAMES),
                                  "hits of seven": int(sum(abs(g[k]) <= 1 for k in NAMES)),
                                  "missed": " ".join(k for k in NAMES if abs(g[k]) > 1)}
            row = {"setting": setting, "A": per_lang["A"], "B": per_lang["B"],
                   "distance on six": float(np.mean([per_lang[x]["distance on six"] for x in "AB"])),
                   "distance on seven": float(np.mean([per_lang[x]["distance on seven"] for x in "AB"]))}
            rows.append(row)
            print(maker, index, setting, "six %.2f seven %.2f" % (row["distance on six"], row["distance on seven"]))
            for lang in "AB":
                print("      ", lang, show(per_lang[lang]["scores"]), "| hits", per_lang[lang]["hits of seven"],
                      "missed", per_lang[lang]["missed"], flush=True)
        d6 = np.array([r["distance on six"] for r in rows])
        d7 = np.array([r["distance on seven"] for r in rows])
        best = rows[int(np.argmin(d7))]
        out["makers"][maker] = {
            "label": LABEL[maker], "settings": rows,
            "distance on six: best, middle, worst": [float(d6.min()), float(np.median(d6)), float(d6.max())],
            "distance on seven: best, middle, worst": [float(d7.min()), float(np.median(d7)), float(d7.max())],
            "best setting on seven": best["setting"], "best setting on six": rows[int(np.argmin(d6))]["setting"],
            "best on seven, hits of seven (A, B)": [best["A"]["hits of seven"], best["B"]["hits of seven"]]}
        print("==", LABEL[maker], "six", out["makers"][maker]["distance on six: best, middle, worst"],
              "seven", out["makers"][maker]["distance on seven: best, middle, worst"], "best", best["setting"], flush=True)
        save("linestarts_makers.json", out)


if __name__ == "__main__":
    run()
