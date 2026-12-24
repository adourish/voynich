"""Step 3: measure the manuscript's open pages and see where they sit among the control texts.

    python src/step3.py controls     # measure the control texts cut to the Currier A and B pages
    python src/step3.py manuscript   # the six versions and the Takahashi copy, then label them
"""
import sys

import label as lb
import measures as m
from loader import IT, ROOT, ZL, glyphs, load
from step2 import RESULTS, measure_controls

PUBLISHED = {"M1": 2.11, "M2": 0.0079, "M3": 0.20, "M4": 0.0, "M5": 0.73, "M6": 0.186, "M7": 0.027,
             "M8": 0.70, "M9": 0.071}


def paragraph_pages(pages):
    """Pages that have paragraph text: the same pages, in the same order, as the control texts."""
    return [p for p in pages if any(l.kind[0] == "P" and l.words for l in p.lines)]


def pick(pages, language):
    return [p for p in pages if language == "all" or p.language == language]


def run_controls():
    pages = paragraph_pages(load())
    for language in ("A", "B"):
        keep = [i for i, p in enumerate(pages) if p.language == language]
        rows = measure_controls(lambda control: [control[i] for i in keep if i < len(control)], language)
        lb.save_table(RESULTS / f"step3_controls_{language}.csv", rows)


def run_manuscript():
    rows = []
    for copy, path in (("ZL", ZL), ("IT", IT)):
        for commas in ("split", "join"):
            if copy == "IT" and commas == "join":
                continue                                   # the Takahashi copy marks no unsure spaces
            pages = paragraph_pages(load(path, commas=commas))
            for language in ("A", "B", "all"):
                t = m.from_manuscript(pick(pages, language), glyphs)
                row = {"copy": copy, "unsure spaces": "kept" if commas == "split" else "ignored",
                       "pages": language}
                row.update(m.measure_all(t, seed=1, parts=True))
                rows.append(row)
                print(row["copy"], row["unsure spaces"], language, t.n, "words",
                      {k: round(row[k], 3) for k in m.NAMES}, flush=True)
    lb.save_table(RESULTS / "step3_manuscript.csv", rows)
    run_label(rows)


def run_label(rows=None):
    rows = rows or lb.load_table(RESULTS / "step3_manuscript.csv")
    pools = {"all": [r for r in lb.load_table(RESULTS / "step2_measures.csv") if r["shape"] == "full"],
             "A": lb.load_table(RESULTS / "step3_controls_A.csv"),
             "B": lb.load_table(RESULTS / "step3_controls_B.csv")}
    out = []
    for row in rows:
        pool = pools[row["pages"]]
        x = lb.matrix(pool)
        spread = lb.spread_of(x)
        got, order, dist = lb.label(lb.matrix([row])[0], x, [r["class"] for r in pool], spread)
        near = [f"{pool[i]['name']} ({d:.1f})" for i, d in zip(order, dist)]
        # how far is the nearest control, against how far controls of one kind are from each other?
        print(f"\n{row['copy']} {row['unsure spaces']:7} {row['pages']:3} -> {got}; nearest: " + "; ".join(near))
        out.append({"copy": row["copy"], "unsure spaces": row["unsure spaces"], "pages": row["pages"],
                    "label": got, "nearest five (distance)": " | ".join(near)})
    lb.save_table(RESULTS / "step3_labels.csv", out)
    print("\nAgainst the published whole-book figures (ZL, unsure spaces kept, all open pages):")
    main = next(r for r in rows if r["copy"] == "ZL" and r["pages"] == "all" and r["unsure spaces"] == "kept")
    for key, value in PUBLISHED.items():
        ours = float(main[key])
        gap = "" if value == 0 else f"{100 * (ours - value) / value:+.0f}%"
        print(f"  {key:4} ours {ours:7.4f}  published {value:7.4f}  {gap}")


if __name__ == "__main__":
    {"controls": run_controls, "manuscript": run_manuscript, "label": run_label}[sys.argv[1]]()
