"""Follow-up 8: read the results of one half and say, claim by claim, what the numbers are and whether the
marks written in PLAN.md are met. It only reads results files; it measures nothing.

    python src/recipes_claims.py check
"""
import csv
import json
import sys

from loader import ROOT

PARTS = ["book, Currier A", "book, Currier B", "book, star section", "book, plant section"]
OTHERS = ["latin_1753_catalogue", "latin_1484_travel", "italian_1350s_chronicle", "german_1464_building",
          "hebrew_1204_philosophy", "finnish_1849_verse"]
ONE_GROUP = ["plain", "cipher, 1 group a letter", "shortened, then cipher"]


def middle(values):
    v = sorted(values)
    return v[len(v) // 2]


def main(stage):
    with open(ROOT / f"results/recipes_measures_{stage}.csv", encoding="utf-8", newline="") as f:
        meas = list(csv.DictReader(f))
    struct = json.loads((ROOT / f"results/recipes_structure_{stage}.json").read_text(encoding="utf-8"))
    plain = {r["name"]: r for r in struct if r["treatment"] == "plain"}
    out = {}

    # claims 1 to 3: the ten measures
    c1, c2, c3 = True, True, True
    for language in ("A", "B"):
        here = [r for r in meas if r["pages"] == language]
        book = here[0]
        bar = float(here[1]["distance"])
        cells = {}
        for r in here[2:]:
            if r["source"] == "recipes":
                cells.setdefault((r["layout"], r["treatment"]), []).append(r)
        mid = {}
        for key, rows in cells.items():
            d = [float(r["distance"]) for r in rows]
            mid[key] = rows[d.index(middle(d))]
        best = min(mid, key=lambda k: float(mid[k]["distance"]))
        print(f"claim 1, {language}: nearest recipe text {best} {float(mid[best]['distance']):.2f} (hits {mid[best]['hits']}); "
              f"bar {here[1]['source']} {bar:.2f} (hits {here[1]['hits']})")
        c1 &= float(mid[best]["distance"]) > bar
        for (layout, treatment), r in sorted(mid.items()):
            if treatment not in ONE_GROUP:
                continue
            gaps = (float(r["M2"]) - float(book["M2"]), float(r["M9"]) - float(book["M9"]),
                    float(book["M8"]) - float(r["M8"]))
            ok = gaps[0] >= 0.05 and gaps[1] >= 0.2 and gaps[2] >= 0.10
            c2 &= ok
            print(f"claim 2, {language}, {layout}, {treatment}: word order +{gaps[0]:.3f}, pairs +{gaps[1]:.3f}, "
                  f"seen once -{gaps[2]:.3f} -> {'ok' if ok else 'MISS'}")
        own, poured = mid[("the recipes' own lines", "plain")], mid[("the book's lines", "plain")]
        coded = mid[("the recipes' own lines", "cipher, 1 group a letter")]
        ok = (float(own["M3"]) >= float(book["M3"]) and float(own["M4"]) < 0.25 and float(poured["M4"]) > 0.5
              and float(coded["M3"]) >= float(book["M3"]) / 2 and float(coded["M4"]) < 0.25)
        c3 &= ok
        print(f"claim 3, {language}: book tie {float(book['M3']):.3f}; plain own lines tie {float(own['M3']):.3f} share left "
              f"{float(own['M4']):.2f}; poured share left {float(poured['M4']):.2f}; one-group cipher own lines tie "
              f"{float(coded['M3']):.3f} share left {float(coded['M4']):.2f} -> {'ok' if ok else 'MISS'}")
    out["1"], out["2"], out["3"] = c1, c2, c3

    def clear(v):
        return v[0] - 1.96 * v[1] > 0

    rec = plain["recipes"]
    # claim 4
    seen = [plain[p]["open 1: seen"][0] for p in PARTS]
    held = [plain[p]["open 1: above sign held"] for p in PARTS]
    higher = sum(plain[o]["open 1: seen"][0] > max(seen) for o in OTHERS)
    out["4"] = (all(s < 0.01 for s in seen) and all(not clear(h) and h[0] < 0.01 for h in held)
                and rec["open 1: seen"][0] >= 0.2 and rec["open 1: above sign held"][0] >= 0.1 and higher >= 4)
    print("claim 4: book seen", [round(s, 4) for s in seen], "held", [(round(h[0], 4), round(1.96 * h[1], 4)) for h in held],
          "recipes", round(rec["open 1: seen"][0], 3), round(rec["open 1: above sign held"][0], 3),
          "others seen", [round(plain[o]["open 1: seen"][0], 4) for o in OTHERS], "higher than the book:", higher)
    # claim 5
    held = [plain[p]["close 1: above sign held"] for p in PARTS]
    out["5"] = all(not clear(h) and h[0] < 0.02 for h in held) and rec["close 1: above sign held"][0] >= 0.05
    print("claim 5: book", [(round(h[0], 4), round(1.96 * h[1], 4)) for h in held], "recipes",
          round(rec["close 1: above sign held"][0], 3), "others",
          [round(plain[o]["close 1: above sign held"][0], 4) for o in OTHERS])
    # claim 6
    word = [plain[p]["order: word"] for p in PARTS]
    first = [plain[p]["order: first"] for p in PARTS]
    later = [plain[p]["order, first fifth left out: first"] for p in PARTS]
    a = all(w[0] < 0.02 and w[0] < rec["order: word"][0] / 4 for w in word)
    b = sum(clear(f) for f in first) >= 3
    c = all(x[0] < rec["order, first fifth left out: first"][0] / 2 for x in later)
    out["6"] = a and b and c
    print("claim 6a: book", [(round(w[0], 4), round(1.96 * w[1], 4)) for w in word], "recipes", round(rec["order: word"][0], 3),
          "others", [round(plain[o]["order: word"][0], 4) for o in OTHERS], "->", a)
    print("claim 6b: book first signs", [(round(w[0], 4), round(1.96 * w[1], 4)) for w in first], "recipes",
          round(rec["order: first"][0], 3), "others", [round(plain[o]["order: first"][0], 4) for o in OTHERS], "->", b)
    print("claim 6c: book, first fifth left out", [(round(w[0], 4), round(1.96 * w[1], 4)) for w in later], "recipes",
          round(rec["order, first fifth left out: first"][0], 3), "->", c)
    # claim 7
    runs = [plain[p]["runs of 3 come back"] for p in PARTS]
    two = [r for r in struct if r["name"] == "recipes" and r["treatment"] == "cipher, 2 groups a letter"]
    out["7"] = (all(r[0] < 0.01 for r in runs) and rec["runs of 3 come back"][0] >= 0.1
                and all(r["runs of 3 come back"][0] < 0.01 for r in two)
                and all(r["open 1: seen"][0] >= 0.02 and r["open 1: seen"][0] > max(seen) for r in two))
    print("claim 7: book", [(round(r[0], 4), round(1.96 * r[1], 4)) for r in runs], "recipes", round(rec["runs of 3 come back"][0], 3),
          "others", [round(plain[o]["runs of 3 come back"][0], 4) for o in OTHERS],
          "two-groups recipes runs", [round(r["runs of 3 come back"][0], 4) for r in two],
          "two-groups recipes openings", [round(r["open 1: seen"][0], 4) for r in two])
    # claim 8
    star, plant = plain["book, star section"], plain["book, plant section"]
    inside, big = 0, False
    for key in ("open 1: above sign held", "close 1: above sign held", "order: word", "order: first", "runs of 3 come back"):
        gap = star[key][0] - plant[key][0]
        joint = 1.96 * (star[key][1] ** 2 + plant[key][1] ** 2) ** 0.5
        inside += abs(gap) <= joint
        big |= gap > rec[key][0] / 4
        print(f"claim 8: {key}: star {star[key][0]:+.4f}, plant {plant[key][0]:+.4f}, gap {gap:+.4f}, range +-{joint:.4f}")
    out["8"] = inside >= 4 and not big
    for k, v in out.items():
        print(f"Claim {k}: {'held' if v else 'DID NOT HOLD'}")
    sizes = {n: (plain[n]["entries"], plain[n]["words"], plain[n]["middle entry, words"]) for n in plain}
    print("entries, words, middle entry:", sizes)


if __name__ == "__main__":
    main(sys.argv[1])
