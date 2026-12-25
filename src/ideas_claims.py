"""Follow-up 6: read the saved numbers of one half and say, claim by claim, what they are.

    python src/ideas_claims.py explore      # the first-half values quoted in PLAN.md
    python src/ideas_claims.py check        # the second half, against the claims

It only reads results/ideas_*; it measures nothing. The claims are in PLAN.md under
"Follow-up 6 claims, written before the second half was touched".
"""
import csv
import json
import sys

import numpy as np

from ideas_common import RESULTS

LINE = 0.317
TRAVEL = "latin_1484_travel"


def rows(name):
    with open(RESULTS / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def mid(rs, key):
    return float(np.median([float(r[key]) for r in rs]))


def main(stage):
    out = {}
    yard = rows(f"ideas_yardstick_{stage}.csv")
    book = {L: next(r for r in yard if r["pages"] == L and r["group"] == "book") for L in "AB"}
    bar = {L: min((float(r["distance"]), r["name"]) for r in yard if r["pages"] == L and r["group"] != "book")
           for L in "AB"}
    print("the bar (nearest comparison text):", {L: (round(bar[L][0], 2), bar[L][1]) for L in "AB"})
    print("the book:", {L: {k: round(float(book[L][k]), 3) for k in ("M1", "M3", "M10", "ends")} for L in "AB"})

    # ----- claim 1 -----
    latin = [r for r in rows(f"ideas_latin_{stage}.csv") if r["book"] == TRAVEL]
    ok = {}
    for L in "AB":
        here = [r for r in latin if r["pages"] == L]
        cell = lambda s, c, k: mid([r for r in here if r["strength"] == s and r["cipher"] == c], k)
        plain = cell("plain", "none", "M1")
        m1 = [cell(s, "none", "M1") for s in ("light", "medium", "heavy")]
        ends = cell("heavy", "none", "ends")
        half_way = (cell("plain", "none", "ends") + float(book[L]["ends"])) / 2
        ties = [cell(s, c, "M3") for s in ("plain", "light", "medium", "heavy")
                for c in ("none", "many signs, 1 group", "many signs, 2 groups")]
        dists = [cell(s, c, "distance") for s in ("plain", "light", "medium", "heavy")
                 for c in ("none", "many signs, 1 group", "many signs, 2 groups")]
        a, b = all(x > plain for x in m1), 0.13 <= ends <= 0.25 and ends < half_way
        c_, d = max(ties) < float(book[L]["M3"]) / 2, min(dists) > bar[L][0]
        ok[L] = (a, b, c_, d)
        print(f"claim 1 {L}: (a) {a} plain {plain:.2f}, shortened {min(m1):.2f} to {max(m1):.2f} | (b) {b} ends {ends:.2f}, "
              f"plain {cell('plain', 'none', 'ends'):.2f}, half way {half_way:.2f} | (c) {c_} largest tie {max(ties):.3f} against "
              f"half the book's {float(book[L]['M3']) / 2:.3f} | (d) {d} best {min(dists):.2f} against {bar[L][0]:.2f}")
    out["claim 1"] = all(all(v) for v in ok.values())

    # ----- claim 2 -----
    words = [r for r in rows(f"ideas_words_{stage}.csv") if r["book"] == TRAVEL]
    ok = {}
    for L in "AB":
        here = [r for r in words if r["pages"] == L]
        cell = lambda mk, k: mid([r for r in here if r["maker"] == mk], k)
        a = min(cell("free a1", "M1"), cell("free a2", "M1")) >= 3.5
        b = abs(cell("parts b2", "M1") - float(book[L]["M1"])) <= 0.5 and \
            min(cell("parts b1", "M10"), cell("parts b2", "M10")) > float(book[L]["M10"])
        c_ = max(cell("parts b1", "M3"), cell("parts b2", "M3")) < 0.02
        best = min(cell(mk, "distance") for mk in ("free a1", "free a2", "parts b1", "parts b2"))
        d = best > bar[L][0]
        ok[L] = (a, b, c_, d)
        print(f"claim 2 {L}: (a) {a} free letters {cell('free a1', 'M1'):.2f}, {cell('free a2', 'M1'):.2f} | (b) {b} b2 letters "
              f"{cell('parts b2', 'M1'):.2f} (b1 {cell('parts b1', 'M1'):.2f}), near copies {cell('parts b1', 'M10'):.3f}, "
              f"{cell('parts b2', 'M10'):.3f} | (c) {c_} ties {cell('parts b1', 'M3'):.3f}, {cell('parts b2', 'M3'):.3f} "
              f"(free {cell('free a1', 'M3'):.3f}, {cell('free a2', 'M3'):.3f}) | (d) {d} best {best:.2f} against {bar[L][0]:.2f}")
    out["claim 2"] = all(all(v) for v in ok.values())

    # ----- claim 3 -----
    pages = load(f"ideas_pages_{stage}.json")
    ok = {}
    for L in "AB":
        b_ = pages[L]["bins"]
        near, far, leaf = b_["1 or 2 lines apart"], b_["6 or more lines apart"], b_["other side of the leaf"]
        a = near["low"] > 1
        share = (far["quotient"] - 1) / (near["quotient"] - 1) if near["quotient"] > 1 else float("nan")
        b = share < 0.5
        c_ = leaf["low"] <= 1 <= leaf["high"]
        fits = far["low"] > 1 and share >= 0.5
        ok[L] = (a, b, c_)
        print(f"claim 3 {L}: (a) {a} near {near['quotient']:.2f} ({near['low']:.2f} to {near['high']:.2f}) | (b) {b} far "
              f"{far['quotient']:.2f} ({far['low']:.2f} to {far['high']:.2f}), share of the near excess {share:.2f} | (c) {c_} "
              f"leaf {leaf['quotient']:.2f} ({leaf['low']:.2f} to {leaf['high']:.2f}) | same line {b_['same line']['quotient']:.2f}, "
              f"3 to 5 {b_['3 to 5 lines apart']['quotient']:.2f} | mark for class signs met: {fits}")
    look = {r["text"]: r["result"]["bins"] for r in load(f"ideas_words_lookalike_{stage}.json")}
    s = look["published copy-and-change sample"]
    d = s["6 or more lines apart"]["quotient"] < s["1 or 2 lines apart"]["quotient"] and s["6 or more lines apart"]["low"] > 1
    print(f"claim 3 (d) {d} sample near {s['1 or 2 lines apart']['quotient']:.2f}, far {s['6 or more lines apart']['quotient']:.2f} "
          f"({s['6 or more lines apart']['low']:.2f} to {s['6 or more lines apart']['high']:.2f})")
    for name in ("parts b1, latin_1484_travel", "parts b2, latin_1484_travel"):
        s = look[name]
        print(f"         {name}: near {s['1 or 2 lines apart']['quotient']:.2f}, far {s['6 or more lines apart']['quotient']:.2f} "
              f"({s['6 or more lines apart']['low']:.2f} to {s['6 or more lines apart']['high']:.2f})")
    out["claim 3"] = all(all(v) for v in ok.values()) and d

    # ----- claims 4 and 5 -----
    fill = load(f"ideas_fillers_{stage}.json")
    named = [("any", "q"), ("first", "o"), ("last", "y"), ("run", "e"), ("run", "i")]
    ok = {}
    for L in "AB":
        score = {(r["kind"], r["sign"]): r["score"] for r in fill[L]["scores"]}
        got = [score.get(k, float("nan")) for k in named]
        a = all(x > LINE for x in got[:3])
        b = all(x < LINE for x in got[3:])
        sample = {(r["kind"], r["sign"]): r["score"] for r in fill[L]["other texts"]["published copy-and-change sample"]}
        c_ = sample.get(("run", "e"), 9) < LINE and sample.get(("run", "i"), 9) < LINE
        low = min(r["score"] for name in ("plain Latin", "Latin, many-signs cipher") for r in fill[L]["other texts"][name])
        d = low > LINE
        ok[L] = (a, b, c_, d)
        under = [(r["kind"], r["sign"], round(r["score"], 2)) for r in fill[L]["scores"] if r["score"] < LINE]
        print(f"claim 4 {L}: (a) {a} q {got[0]:.2f}, first o {got[1]:.2f}, last y {got[2]:.2f} | (b) {b} repeated e {got[3]:.2f}, "
              f"repeated i {got[4]:.2f} | (c) {c_} sample {sample.get(('run', 'e'), float('nan')):.2f}, "
              f"{sample.get(('run', 'i'), float('nan')):.2f} | (d) {d} lowest in Latin and its cipher {low:.2f}")
        print(f"         all cuts under the line in {L}: {under} of {len(fill[L]['scores'])}")
    out["claim 4"] = all(all(v) for v in ok.values())
    moved = {}
    for L in "AB":
        cuts = fill[L]["cuts"]
        for r in cuts:
            if r["named"]:
                family = [x["to nearest language"] for x in cuts if x["kind"] == r["kind"] and x["sign"] != r["sign"]]
                met = r["to nearest language"] <= -0.3 and all(r["to nearest language"] < x for x in family)
                moved[(L, r["kind"], r["sign"])] = met
                print(f"claim 5 {L} {r['kind']} {r['sign']}: language {r['to nearest language']:+.2f}, cipher "
                      f"{r['to nearest cipher']:+.2f}, nonsense {r['to nearest nonsense']:+.2f}; others in its place "
                      f"{min(family):+.2f} to {max(family):+.2f}; mark met here: {met}")
    both = [k for k in named if moved.get(("A",) + k) and moved.get(("B",) + k)]
    whole, q = fill["B"]["whole"], next(r for r in fill["B"]["cuts"] if (r["kind"], r["sign"]) == ("any", "q"))
    drop = 1 - q["M3"] / whole["M3"]
    q_ok = 0.15 <= drop <= 0.40 and abs(q["M1"] - whole["M1"]) <= 0.03
    print(f"claim 5: cuts meeting the mark in A and B: {both} | q in B: tie {whole['M3']:.3f} to {q['M3']:.3f} "
          f"(down {drop:.0%}), letters {whole['M1']:.2f} to {q['M1']:.2f}: {q_ok}")
    out["claim 5"] = not both and q_ok

    # ----- claim 6 -----
    strokes = load(f"ideas_strokes_{stage}.json")
    ok = {}
    for L in "AB":
        maps = strokes[L]["maps"]
        g = {n: maps[n]["grouping"] for n in maps}
        a = all(v["chance as good"] > 0.01 for v in g.values())
        b = g["stroke families"]["share kept"] > g["shape parts"]["share kept"] > g["curve or line"]["share kept"]
        m1 = [maps[n]["M1"] for n in maps]
        latin_m1 = strokes[L][TRAVEL]["strokes"]["M1"]
        c_ = all(1.5 <= x <= 2.0 for x in m1) and abs(latin_m1 - 2.1) <= 0.25
        ok[L] = (a, b, c_)
        print(f"claim 6 {L}: (a) {a} " + ", ".join(f"{n} kept {v['share kept']:.2f}, chance {v['chance as good']:.3f}"
                                                   for n, v in g.items()) +
              f" | (b) {b} | (c) {c_} book {min(m1):.2f} to {max(m1):.2f}, Latin strokes {latin_m1:.2f} "
              f"(letters {strokes[L][TRAVEL]['letters']['M1']:.2f}), Italian {strokes[L]['italian_1350s_chronicle']['strokes']['M1']:.2f}")
        print("         match inside and across: signs %.2f; " % maps["shape parts"]["inside and across"]["signs"]["match"] +
              ", ".join(f"{n} {maps[n]['inside and across']['strokes']['match']:.2f}" for n in maps) +
              " | tie by the frozen measure: signs %.3f; " % strokes[L]["signs"]["M3"] +
              ", ".join(f"{n} {maps[n]['M3']:.3f}" for n in maps))
    out["claim 6"] = all(all(v) for v in ok.values())

    # ----- claim 7 -----
    order = load(f"ideas_order_{stage}.json")
    first = load(f"ideas_firstsigns_{stage}.json")
    oks = []
    a_all = True
    for L in "AB":
        o = order[L]
        f = o["first signs read down"]
        a = f["chance"] <= 0.004 and f["above the deals"] > o["next line"]["above the deals"]
        a_all &= a
        k1 = first[L]["first signs, 1 apart, deal holds paragraph"]
        k2 = first[L]["first signs, 2 apart, deal holds paragraph"]
        w = first[L]["first words of neighbouring lines"]
        b = k1["same sign, seen"] < k1["same sign, dealt"] and k2["tie in spreads"] < 2.5 and \
            abs(w["one change apart"]["in spreads"]) < 2.5 and abs(w["same but for the first sign"]["in spreads"]) < 2.5
        others = {r: v["chance"] for r, v in o.items()
                  if r not in ("along the line", "next line", "first signs read down")}
        c_ = min(others.values()) > 0.004
        ratio = o["words right to left"]["above the deals"] / o["along the line"]["above the deals"]
        d = ratio < 0.1
        oks += [a, b, c_, d]
        print(f"claim 7 {L}: (a) {a} first signs {f['above the deals']:.3f} bits, {f['in spreads']:.1f} spreads, chance "
              f"{f['chance']:.4f}; next line {o['next line']['above the deals']:.3f} | (b) {b} same {k1['same sign, seen']:.3f} "
              f"against {k1['same sign, dealt']:.3f} ({k1['same in spreads']:.1f}); two apart {k2['tie in spreads']:.1f} spreads; "
              f"near copies {w['one change apart']['in spreads']:.1f}, same but first sign "
              f"{w['same but for the first sign']['in spreads']:.1f} | (c) {c_} lowest other "
              f"{min(others, key=others.get)} {min(others.values()):.4f} | (d) {d} right to left "
              f"{o['words right to left']['above the deals']:.3f} against {o['along the line']['above the deals']:.3f}")
        kp = first[L]["first signs, 1 apart, deal holds paragraph and place"]
        print(f"         place held: {kp['tie above deals']:.3f} bits, {kp['tie in spreads']:.1f} spreads, chance {kp['tie chance']:.4f}; "
              f"without same-sign pairs {k1['without same, in spreads']:.1f} spreads; last signs same "
              f"{first[L]['last signs, 1 apart, deal holds paragraph']['same sign, seen']:.3f} against "
              f"{first[L]['last signs, 1 apart, deal holds paragraph']['same sign, dealt']:.3f}")
        for r, v in o.items():
            print(f"            {r:34} pairs {v['pairs']:5d} above {v['above the deals']:+.4f} spreads {v['in spreads']:+6.1f} "
                  f"chance {v['chance']:.4f}")
    out["claim 7 (a): the reading held"] = a_all
    out["claim 7"] = all(oks)
    print()
    for k, v in out.items():
        print(k, "HELD" if v else "DID NOT HOLD")
    (RESULTS / f"ideas_claims_{stage}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main(sys.argv[1])
