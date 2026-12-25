"""Follow-up 10: the period scan on the book. One half at a time.

    python src/period_book.py explore      # the first half of the open leaves
    python src/period_book.py check        # the second half; only once the claims are committed in PLAN.md

For each Currier language the same runs are made:
  main            signs, words dealt inside the line, 1,000 shuffles
  letters         the same with every typed letter as its own sign
  in the page     signs, words dealt inside the page among the same kind of place, 400 shuffles
  no first words  signs, the first word of every paragraph blanked, 400 shuffles
  no star pages   signs, the star section left out, 400 shuffles (only where there are such pages)
and the line, page and gathering views (1,000 shuffles; once more without the star pages).

Everything is saved in work/period_<half>.json (big, not kept in git); period_report.py makes the short
results/period_<half>_summary.json from it. The held-back leaves are never loaded.
"""
import sys
import time

from loader import glyphs
from loader import ROOT
from period_common import RESULTS, Coded, book_text, letters, load_half, save_json, scan, summary
from period_layers import layers

RUNS = [("main", glyphs, "line", False, (), 1000),
        ("letters", letters, "line", False, (), 1000),
        ("in the page", glyphs, "page", False, (), 400),
        ("no first words", glyphs, "line", True, (), 400),
        ("no star pages", glyphs, "line", False, ("stars",), 400)]


def run(which, reason=None, shuffles=None):
    pages = load_half(which, reason)
    out = {"half": which, "runs": {}, "layers": {}}
    seed = 100 if which == "explore" else 200
    for language in "AB":
        for name, signs, null, mask, drop, S in RUNS:
            text = book_text(pages, language, drop)
            if drop and len(text) == len(book_text(pages, language)):
                continue
            seed += 1
            t = time.time()
            r = scan(Coded(text, signs, mask_first=mask), shuffles=shuffles or S, seed=seed, null=null,
                     note=f"{which}, Currier {language}, {name}")
            out["runs"][f"{language} | {name}"] = r
            print(f"Currier {language} | {name} ({time.time() - t:.0f}s)\n{summary(r, top=8)}", flush=True)
        for name, drop in (("all", ()), ("no star pages", ("stars",))):
            text = book_text(pages, language, drop)
            if drop and len(text) == len(book_text(pages, language)):
                continue
            seed += 1
            got = layers(text, glyphs, shuffles=shuffles or 1000, seed=seed)
            out["layers"][f"{language} | {name}"] = got
            print(f"Currier {language} | lines, pages, gatherings | {name}")
            for fam, v in got["families"].items():
                print(f"    {fam:28s} best {v['best']:50s} z {v['best z']:6.2f} chance {v['chance']:.4f}   "
                      f"lowest {v['lowest']} z {v['lowest z']:.2f} chance {v['chance of the lowest']:.4f}")
            print("    gathering:", {k: (round(v["same gathering less other gathering"], 5), round(v["low"], 5),
                                         round(v["high"], 5), v["matched pairs"]) for k, v in got["gathering"].items()},
                  flush=True)
    save_json(ROOT / "work" / f"period_{which}.json", out)      # big; the short form is made by period_report.py
    return out


if __name__ == "__main__":
    which = sys.argv[1]
    quick = int(sys.argv[2]) if len(sys.argv) > 2 else None
    run(which, "Follow-up 10: the committed claims are checked once on the second half" if which == "check" else None,
        shuffles=quick)
