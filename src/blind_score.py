"""Round 9: open the sealed key and score the blind-test answers.

    python -I src/blind_score.py
"""
import json
import sys
from collections import defaultdict
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "blind"


def p_at_least(k, n, p):
    """Chance of k or more right out of n by luck."""
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def main():
    key = json.loads((OUT / "key.json").read_text(encoding="utf-8"))
    readers = {p.stem.replace("answers_", ""): json.loads(p.read_text(encoding="utf-8"))
               for p in sorted(OUT.glob("answers_*.json"))}
    table = {}
    for test, field, chance in (("Q", "pair", 1 / 3), ("N", "source", 1 / 4)):
        groups = sorted({k[field] for k in key.values() if k["test"] == test})
        rows = {}
        for g in groups:
            ids = [i for i, k in key.items() if k["test"] == test and k[field] == g]
            row, tot_r, tot_n = {}, 0, 0
            for name, r in readers.items():
                done = [i for i in ids if i in r["answers"]]
                right = sum(r["answers"][i].strip().upper()[:1] == key[i]["answer"] for i in done)
                row[name] = [right, len(done)]
                tot_r += right
                tot_n += len(done)
            row["all readers"] = [tot_r, tot_n, round(p_at_least(tot_r, tot_n, chance), 4) if tot_n else None]
            rows[g] = row
        table[test] = {"chance": round(chance, 3), "rows": rows}
    memory = {name: {i: {"source": key[i]["source"], "said": r["answers"].get(i)}
                     for i, k in key.items() if k["test"] == "M"} for name, r in readers.items()}
    cost = {name: round(r.get("cost", 0), 2) for name, r in readers.items()}
    out = {"scores": table, "memory check": memory, "cost in dollars": cost,
           "not answered": {name: len(r.get("failed", [])) for name, r in readers.items()}}
    (OUT / "scores.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    names = list(readers)
    for test, t in table.items():
        print(f"\nTEST {test}  (chance {t['chance']})")
        print(f"{'':22}" + "".join(f"{n[:14]:>16}" for n in names) + f"{'ALL':>12}{'p':>8}")
        for g, row in t["rows"].items():
            a = row["all readers"]
            print(f"{g:22}" + "".join(f"{row[n][0]:>11}/{row[n][1]:<4}" for n in names)
                  + f"{a[0]:>7}/{a[1]:<4}{a[2]:>8}")
    print("\nMEMORY CHECK")
    for name, m in memory.items():
        for i, v in m.items():
            print(f"  {name:16} {v['source']:4} -> {v['said']}")
    print("\ncost", cost, "not answered", out["not answered"])


if __name__ == "__main__":
    main()
