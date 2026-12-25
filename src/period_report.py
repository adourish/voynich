"""Follow-up 10: read the saved scan of one half and print what matters. Nothing is measured here.

    python src/period_report.py explore
    python src/period_report.py check
"""
import json
import sys

import numpy as np

from loader import ROOT
from period_common import RESULTS

SHUFFLE_METHODS = ("comb", "pooled", "Fourier")
PEAK_MARK, ROUND_MARK, KASISKI_MARK = 0.004, 0.0125, 5.0


def offsets_z(run, stream, clock="page clock"):
    """z at every offset (near and far together) of one stream."""
    near = run["views"][f"{stream} | {clock} | near offsets"]
    far = run["views"][f"{stream} | {clock} | far offsets"]
    return np.array(near["z"] + far["z"]), len(near["z"]) + 1


def ladder(run, stream, period, clock="page clock"):
    """Mean z at the far multiples of a period: in the near half and in the far half of the offsets."""
    z, first = offsets_z(run, stream, clock)
    K = len(z)
    mult = np.array([k for k in range(period, K + 1, period) if k >= first])
    if len(mult) < 2:
        return None
    half = (first + K) / 2
    a, b = z[mult[mult <= half] - 1], z[mult[mult > half] - 1]
    return {"multiples": len(mult), "mean z, near half": float(a.mean()) if len(a) else float("nan"),
            "mean z, far half": float(b.mean()) if len(b) else float("nan"),
            "first three z": [round(float(x), 1) for x in z[mult[:3] - 1]]}


def best(run, method):
    name, v = max(((n, v) for n, v in run["views"].items() if v["method"] == method), key=lambda kv: kv[1]["best z"])
    return name, v


def report(which):
    data = json.loads((ROOT / "work" / f"period_{which}.json").read_text(encoding="utf-8"))
    out = {"half": which, "runs": {}, "layers": {}}
    for key, run in data["runs"].items():
        row = {"pages": run["pages"], "words": run["words"], "signs": run["signs"], "shuffles": run["shuffles"],
               "tested": run["tested in all"]}
        print(f"\n== {key}: {run['pages']} pages, {run['words']} words, {run['signs']} signs, "
              f"{run['shuffles']} shuffles, {run['tested in all']} things scanned")
        for method in ("near offsets", "far offsets") + SHUFFLE_METHODS:
            m = run["methods"][method]
            name, v = best(run, method)
            row[method] = {"chance": m["chance"], "biggest z": m["biggest z"], "shuffle 95% mark": m["shuffle 95% mark"],
                           "view": name, "at": v["best"]}
            flag = " <-- PEAK" if method in SHUFFLE_METHODS and m["chance"] <= PEAK_MARK else ""
            print(f"  {method:12s} chance {m['chance']:.4f}  biggest z {m['biggest z']:6.2f} (95% of shuffles under "
                  f"{m['shuffle 95% mark']:.2f})  {name} = {v['best']}{flag}")
        k = run["Kasiski"]
        row["Kasiski"] = {n: {"repeats": v["repeats"], "best": v["best"], "z": v["best z"]} for n, v in k.items()}
        print("  Kasiski      " + "; ".join(f"{n}: {v['repeats']:.0f} repeats, best {v['best']} z {v['best z']:.1f}"
                                            for n, v in k.items()))
        # every view that reaches the mark on its own, with its ladder
        row["views at the mark"] = {}
        for name, v in run["views"].items():
            if v["method"] in SHUFFLE_METHODS + ("far offsets",) and v["chance in this view"] <= PEAK_MARK:
                stream = name.split(" | ")[0]
                extra = ""
                lad = None
                if v["method"] == "comb":
                    clock = name.split(" | ")[1]
                    lad = ladder(run, stream, int(v["best"]), clock)
                    extra = f" ladder {lad}"
                    if "height above shuffles" in v:
                        i = v["labels"].index(v["best"])
                        h, se = v["height above shuffles"][i], v["height se (leave one page out)"][i]
                        extra += f" height {100 * h:.3f} points ({100 * (h - 1.96 * se):.3f} to {100 * (h + 1.96 * se):.3f})"
                        lad = dict(lad or {}, height=h, low=h - 1.96 * se, high=h + 1.96 * se)
                top = sorted(zip(v["z"], v["labels"]), reverse=True)[:5]
                row["views at the mark"][name] = {"best": v["best"], "z": v["best z"], "chance": v["chance in this view"],
                                                  "value": v["best value"], "shuffle mean": v["best shuffle mean"],
                                                  "shuffle spread": v["best shuffle spread"], "ladder": lad,
                                                  "top five": [(l, round(z, 1)) for z, l in top]}
                print(f"    at the mark: {name} = {v['best']} z {v['best z']:.1f} chance {v['chance in this view']:.4f} "
                      f"value {v['best value']:.5f} shuffles {v['best shuffle mean']:.5f} +- {v['best shuffle spread']:.5f}"
                      f" top {[(l, round(z, 1)) for z, l in top]}{extra}")
        # described: the near offsets
        for stream in ("signs", "whole word", "first sign of word", "last sign of word", "word length"):
            v = run["views"][f"{stream} | page clock | near offsets"]
            show = [(l, round(z, 1)) for l, z in zip(v["labels"], v["z"])][:8]
            row.setdefault("near", {})[stream] = {"z": v["z"], "value": v["value"], "shuffle mean": v["shuffle mean"],
                                                  "shuffle spread": v["shuffle spread"]}
            print(f"    near, {stream}: {show}")
        out["runs"][key] = row
    for key, lay in data["layers"].items():
        print(f"\n== lines, pages, gatherings: {key}")
        row = {"families": lay["families"], "gathering": lay["gathering"], "lines": {}, "unit": lay["detail"]["line as a unit"]}
        for fam, v in lay["families"].items():
            mark = " <-- ROUND" if fam.startswith("round") and v["chance"] <= ROUND_MARK else ""
            print(f"  {fam:28s} best {v['best']} z {v['best z']:.2f} chance {v['chance']:.4f}; lowest {v['lowest']} "
                  f"z {v['lowest z']:.2f} chance {v['chance of the lowest']:.4f}{mark}")
        for name, d in lay["detail"]["lines"].items():
            rate, mean, se = np.array(d["rate by lines apart"]), np.array(d["shuffle mean"]), np.array(d["se of rate less shuffle (leave one page out)"])
            row["lines"][name] = {"rate": rate.tolist(), "shuffle mean": mean.tolist(), "se": se.tolist(), "z": d["z by lines apart"],
                                  "comb z": d["comb z"]}
            print(f"    {name:24s} rate less shuffle, in points, 1 to 5 lines apart: "
                  + ", ".join(f"{100 * (r - m):+.2f} ({100 * (r - m - 1.96 * s):+.2f} to {100 * (r - m + 1.96 * s):+.2f})"
                              for r, m, s in zip(rate[:5], mean[:5], se[:5]))
                  + f" | shuffle level {100 * mean[0]:.2f} | round z {[round(x, 1) for x in d['comb z']]}")
        for name, d in lay["detail"]["line as a unit"].items():
            print(f"    line as a unit, {name}: same line {100 * d['same line']:.3f}, other lines {100 * d['other lines of the page']:.3f}, "
                  f"difference {100 * d['same line less other lines']:.3f} against shuffles {100 * d['shuffle mean']:.3f} "
                  f"+- {100 * d['shuffle spread']:.3f} (z {d['z']:.1f})")
        for name, d in lay["detail"]["pages"].items():
            print(f"    pages, {name}: round z {[round(x, 1) for x in d['comb z']]} for {d['comb periods']}; pairs {[int(x) for x in d['pairs of pages by distance']]}")
        row["pages"] = {n: {"comb z": d["comb z"], "periods": d["comb periods"], "pairs": d["pairs of pages by distance"],
                            "z by distance": d["z by distance"]} for n, d in lay["detail"]["pages"].items()}
        for name, g in lay["gathering"].items():
            print(f"    gathering, {name}: {g['same gathering less other gathering']:.5f} ({g['low']:.5f} to {g['high']:.5f}), "
                  f"{g['matched pairs']:.0f} matched pairs, usual rate {g['usual match rate between pages of a section']:.5f}")
        out["layers"][key] = row
    (RESULTS / f"period_{which}_summary.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


if __name__ == "__main__":
    report(sys.argv[1])
