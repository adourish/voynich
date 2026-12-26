"""Round 8, test 1: are the p and f words of a paragraph's first line the page's t and k words in disguise?

A blind reader claimed that the first line of a paragraph is packed with p/f words that look like the
page's ordinary t/k words with p put in their place (qopchedy for qotchedy / qokchedy). Ten of 13 panel
models picked this as the lead to test.

For every word with exactly one p-type sign (p, f, cph, cfh) we put t or k (cth or ckh) in its place and
ask whether either result is a word found on the SAME PAGE in body lines (paragraph lines that are not a
paragraph's first line). The first word of every line is left out everywhere, since it has its own dressing.

Comparisons, fixed before the run:
  first line      : p/f words on paragraph-first lines            (the claim)
  body lines      : p/f words on other lines                      (is it tied to the first line?)
  other page      : first-line p/f words looked up on a random other page of the same Currier language
  other sign      : p/f swapped to d, l, r or s instead of t/k    (is t/k special?)
  deleted         : p/f simply removed                            (is p added, not swapped?)
  t/k twins       : body t/k words with t<->k swapped             (the ordinary twin rate on a page)
Also: tall signs per word on first lines and on body lines, to see whether p replaces t/k or is added.

    python -I src/swap_run.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs

SEED = 20261225
PTYPE = {"p": ("t", "k"), "f": ("t", "k"), "cph": ("cth", "ckh"), "cfh": ("cth", "ckh")}
TK = {"t": "k", "k": "t", "cth": "ckh", "ckh": "cth"}
OTHER = ("d", "l", "r", "s")
DRAWS = 200


def page_data(pages, lang):
    out = []
    for p in pages:
        if lang != "*" and p.language != lang:
            continue
        first, body = [], []
        for line in p.lines:
            if line.kind[:1] != "P" or len(line.words) < 2:
                continue
            words = [tuple(glyphs(w)) for w in line.words[1:] if glyphs(w)]
            (first if line.starts_paragraph else body).extend(words)
        if first and body:
            out.append({"name": p.name, "first": first, "body": body, "vocab": set(body)})
    return out


def one_p(word):
    at = [i for i, g in enumerate(word) if g in PTYPE]
    return at[0] if len(at) == 1 else None


def swaps(word, i, to):
    return [word[:i] + (g,) + word[i + 1:] for g in to]


def rate(hits, n):
    return round(hits / n, 4) if n else None


def analyse(name, pages, lang, rng):
    data = page_data(pages, lang)
    n_first = n_body = 0
    hit = {k: 0 for k in ("first", "body", "other page", "other sign", "deleted")}
    twin_n = twin_hit = 0
    tall = {"first": [0, 0, 0], "body": [0, 0, 0]}          # words, p-type signs, t/k-type signs
    for d in data:
        for where in ("first", "body"):
            for w in d[where]:
                tall[where][0] += 1
                tall[where][1] += sum(g in PTYPE for g in w)
                tall[where][2] += sum(g in TK for g in w)
        others = [o for o in data if o is not d]
        for w in d["first"]:
            i = one_p(w)
            if i is None:
                continue
            n_first += 1
            cand = swaps(w, i, PTYPE[w[i]])
            hit["first"] += any(c in d["vocab"] for c in cand)
            hit["other page"] += sum(any(c in rng.choice(others)["vocab"] for c in cand)
                                     for _ in range(DRAWS)) / DRAWS
            hit["other sign"] += sum((w[:i] + (g,) + w[i + 1:]) in d["vocab"] for g in OTHER) / len(OTHER)
            hit["deleted"] += (w[:i] + w[i + 1:]) in d["vocab"]
        for w in d["body"]:
            i = one_p(w)
            if i is not None:
                n_body += 1
                vocab = d["vocab"]
                hit["body"] += any(c in vocab for c in swaps(w, i, PTYPE[w[i]]))
            at = [j for j, g in enumerate(w) if g in TK]
            if len(at) == 1 and one_p(w) is None and not any(g in PTYPE for g in w):
                twin_n += 1
                twin_hit += (w[:at[0]] + (TK[w[at[0]]],) + w[at[0] + 1:]) in d["vocab"]
    per = lambda t: {"p-type per word": round(t[1] / t[0], 4), "t/k-type per word": round(t[2] / t[0], 4),
                     "all tall per word": round((t[1] + t[2]) / t[0], 4)}
    return {"group": name, "pages": len(data),
            "first-line p/f words": n_first, "body-line p/f words": n_body,
            "swap to t/k found on same page: first line": rate(hit["first"], n_first),
            "swap to t/k found on same page: body lines": rate(hit["body"], n_body),
            "first-line swap looked up on a random other page": rate(hit["other page"], n_first),
            "first-line swap to d/l/r/s (per sign)": rate(hit["other sign"], n_first),
            "first-line p/f deleted": rate(hit["deleted"], n_first),
            "body t/k words: twin with the other of t/k on same page": rate(twin_hit, twin_n),
            "tall signs, first lines": per(tall["first"]), "tall signs, body lines": per(tall["body"])}


def main():
    pages = load()
    rng = random.Random(SEED)
    out = [analyse("Currier B", pages, "B", rng), analyse("Currier A", pages, "A", rng),
           analyse("all open pages", pages, "*", rng)]
    (ROOT / "results/swap.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for g in out:
        print(f"\n{g['group']}  ({g['pages']} pages)")
        for k, v in g.items():
            if k not in ("group", "pages"):
                print(f"   {k}: {v}")
    print("\n[wrote results/swap.json]")


if __name__ == "__main__":
    main()
