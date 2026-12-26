"""Round 8, test 3: undo the dressing by position, then ask again whether the tie crosses the line break.

Eleven of 13 panel models asked for this rewrite. The fork: most expect the word-level tie to still stop
at the line break once the dressing is gone; one (Opus 5.5) expects it to rise toward the prose level,
because the dressing was hiding the link between lines.

Rules, fixed before any measure was run. "Plain words" of a page = its paragraph words that are neither
the first word of a line nor on a paragraph's first line.
  R1  first word of a paragraph: if it starts with p, t, k or f, is not itself a plain word of the page,
      and what is left after taking that sign off IS a plain word of the page -> take the sign off.
  R2  other words on a paragraph's first line holding exactly one of p, f, cph, cfh: put t or k (cth or
      ckh) in its place if that gives a plain word of the page (the commoner one if both do).
  R3  first word of any other line: if it starts with d, y or s, is not itself a plain word of the page,
      and what is left IS a plain word of the page -> take the sign off.
  Words ending in m are left alone.
The same rules are run on a scrambled copy (each page's words dealt at random into the same lines), where
they should create nothing.

    python -I src/undress_run.py
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs
import linebreak_run as lb
import linebreak_matched as lm

SEED = 20261225
PTYPE = {"p": ("t", "k"), "f": ("t", "k"), "cph": ("cth", "ckh"), "cfh": ("cth", "ckh")}


def read(pages, lang):
    """Per page: (name, [(starts_paragraph, [sign-tuples])])"""
    out = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        lines = [(bool(l.starts_paragraph), [tuple(glyphs(w)) for w in l.words if glyphs(w)])
                 for l in p.lines if l.kind[:1] == "P"]
        lines = [(s, ws) for s, ws in lines if ws]
        if lines:
            out.append((p.name, lines))
    return out


def scramble(book, rng):
    out = []
    for name, lines in book:
        pool = [w for _s, ws in lines for w in ws]
        rng.shuffle(pool)
        it = iter(pool)
        out.append((name, [(s, [next(it) for _ in ws]) for s, ws in lines]))
    return out


def undress(book):
    done = Counter()
    out = []
    for name, lines in book:
        plain = Counter(w for s, ws in lines if not s for w in ws[1:])
        new = []
        for s, ws in lines:
            ws = list(ws)
            w = ws[0]
            if s:
                done["R1 seen"] += 1
                if len(w) > 1 and w[0] in "ptkf" and w not in plain and w[1:] in plain:
                    ws[0] = w[1:]
                    done["R1 changed"] += 1
                for i in range(1, len(ws)):
                    at = [j for j, g in enumerate(ws[i]) if g in PTYPE]
                    if len(at) != 1:
                        continue
                    done["R2 seen"] += 1
                    j = at[0]
                    cand = [ws[i][:j] + (g,) + ws[i][j + 1:] for g in PTYPE[ws[i][j]]]
                    cand = [c for c in cand if c in plain]
                    if cand:
                        ws[i] = max(cand, key=lambda c: plain[c])
                        done["R2 changed"] += 1
            else:
                done["R3 seen"] += 1
                if len(w) > 1 and w[0] in "dys" and w not in plain and w[1:] in plain:
                    ws[0] = w[1:]
                    done["R3 changed"] += 1
            new.append((s, ws))
        out.append((name, new))
    return out, dict(done)


def stock(book):
    c = Counter(w for _n, lines in book for _s, ws in lines for w in ws)
    n = sum(c.values())
    once = sum(1 for v in c.values() if v == 1)
    return {"words": n, "distinct words": len(c), "seen once": once,
            "share of distinct words seen once": round(once / len(c), 4)}


def tie(name, book, rng):
    within, cross = [], []
    for page, lines in book:
        ls = [ws for _s, ws in lines]
        within += lb.within_rows(ls, page)
        cross += lb.cross_rows(ls, page)
    return lm.compare(name, within, cross, rng)


def main():
    pages = load()
    out = {"rules": __doc__.split("Rules,")[1].split("    python")[0].strip(), "runs": []}
    for lang, label in (("B", "Currier B"), ("*", "all open pages")):
        real = read(pages, lang)
        scr = scramble(real, random.Random(SEED))
        for kind, book in (("real", real), ("scrambled", scr)):
            und, done = undress(book)
            rng = random.Random(SEED)
            r = {"group": label, "copy": kind, "rule counts": done,
                 "stock before": stock(book), "stock after": stock(und),
                 "tie before": tie(f"{label} {kind} before", book, rng),
                 "tie after": tie(f"{label} {kind} undressed", und, rng)}
            out["runs"].append(r)
            (ROOT / "results/undress.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
            print(f"\n{label} | {kind}\n  rules: {done}\n  stock before {r['stock before']}\n  stock after  {r['stock after']}", flush=True)
            for when in ("tie before", "tie after"):
                for k in ("word", "two", "sec"):
                    t = r[when][k]
                    print(f"  {when:10} {k:5} cross {t['cross']:+.4f} (z {t['cross_z']})  within at same size "
                          f"{t['within_matched_mean']:+.4f} {t['within_matched_95']}  ratio {t['ratio']}  "
                          f"at-or-below {t['share_of_within_draws_at_or_below_cross']}", flush=True)
    print("[wrote results/undress.json]")


if __name__ == "__main__":
    main()
