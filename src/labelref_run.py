"""Follow-up 17: the label-reference test (brainstorm round 5, step 2, the crib gate).

Round 5's panel wanted to try the zodiac/diagram labels as a crib (a known word that
unlocks the cipher). But a crib only makes sense if the labels REFER to something -- if a
label word is tied to the thing it sits on. This test asks the prior question: do labels
behave like names?

A label names a thing in a picture (a nymph, a star, a plant part, a jar). If labels carry
meaning, a label word should turn up in the text that goes with its own picture -- the running
text and ring text of its own page, and of its own picture-section -- more than in text picked
at random. If labels are just more of the same filler, they will appear everywhere at the base
rate, and matching them to their OWN page or section will be no better than matching them to a
random other one.

  label line   : a line whose kind starts with "L".
  context text : every other line (paragraph P, circle C, radius R) -- the writing that goes
                 with the pictures, not the labels themselves.

Two levels, each with a permutation null:
  SECTION : does a label word appear in its own picture-section's context vocabulary more than
            chance?  Null: shuffle which section each label belongs to (keeps the label word
            list and each section's context fixed, breaks the label->section tie).
  PAGE    : does a label word appear in its own page's context vocabulary more than chance?
            Null: shuffle labels across pages WITHIN the same section (so the base rate per
            section is held fixed). Only labels on pages that have context text are used.

Matching is by exact EVA word, and also allowing a one-sign difference (a near match), since a
cipher or a loose speller might not repeat a name letter-for-letter. Held-back leaves are never
read. The word x context match is computed once per (unique label word, context) pair, so the
permutation null is only table lookups.

    python src/labelref_run.py        # writes results/labelref.json, prints a summary
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load
from nearcopy_run import one_edit

RESULTS = ROOT / "results"
SHUF = 2000
SEED = 20261225
LABEL = "L"                       # line kinds that are labels
CONTEXT = ("P", "C", "R")        # line kinds that are context text


def words_of(page, kinds):
    """Glyph-tuples of every word on `page` whose line kind starts with one of `kinds`."""
    out = []
    for line in page.lines:
        if line.kind and line.kind[0] in kinds:
            for w in line.words:
                g = glyphs(w)
                if g:
                    out.append(tuple(g))
    return out


def match(word, vocab, vbl):
    """(exact, near): is `word` in `vocab` exactly / within one sign of a vocab word?"""
    if word in vocab:
        return True, True
    for dl in (0, -1, 1):
        for cand in vbl.get(len(word) + dl, ()):
            if one_edit(word, cand):
                return False, True
    return False, False


def by_len(vocab):
    out = defaultdict(list)
    for w in vocab:
        out[len(w)].append(w)
    return out


def build_table(contexts, label_words):
    """table[key][word] = (exact, near) for every context key and unique label word."""
    table = {}
    for key, vocab in contexts.items():
        vbl = by_len(vocab)
        table[key] = {w: match(w, vocab, vbl) for w in label_words}
    return table


def rate(tokens, table):
    """(exact rate, near rate) over tokens, each a (word, context key)."""
    ex = nr = 0
    for w, key in tokens:
        e, n = table[key][w]
        ex += e
        nr += n
    n = len(tokens)
    return (ex / n if n else 0.0), (nr / n if n else 0.0)


def permute_test(tokens, keys_for, table, rng):
    """Observed rates vs a permutation null that reassigns each token's context key."""
    obs_ex, obs_nr = rate(tokens, table)
    words = [w for w, _k in tokens]
    choices = [keys_for(w, k) for w, k in tokens]   # allowed keys per token (list)
    null_ex, null_nr = [], []
    for _ in range(SHUF):
        shuffled = [(w, rng.choice(ch)) for w, ch in zip(words, choices)]
        e, n = rate(shuffled, table)
        null_ex.append(e)
        null_nr.append(n)
    return _summary(len(tokens), obs_ex, obs_nr, null_ex, null_nr)


def section_test(pages, rng):
    ctx = defaultdict(set)
    for p in pages:
        ctx[p.section] |= set(words_of(p, CONTEXT))
    ctx = {s: v for s, v in ctx.items() if v}            # sections with context text
    tokens = [(w, p.section) for p in pages for w in words_of(p, (LABEL,)) if p.section in ctx]
    label_words = {w for w, _s in tokens}
    table = build_table(ctx, label_words)
    sections = list(ctx)
    return permute_test(tokens, lambda w, k: sections, table, rng)


def page_test(pages, rng):
    ctx, page_section = {}, {}
    for p in pages:
        v = set(words_of(p, CONTEXT))
        if v:
            ctx[p.name] = v
            page_section[p.name] = p.section
    tokens = [(w, p.name) for p in pages if p.name in ctx for w in words_of(p, (LABEL,))]
    label_words = {w for w, _k in tokens}
    table = build_table(ctx, label_words)
    pages_by_sec = defaultdict(list)
    for name, sec in page_section.items():
        pages_by_sec[sec].append(name)
    keys_for = lambda w, name: pages_by_sec[page_section[name]]
    return permute_test(tokens, keys_for, table, rng)


def _summary(n_tokens, obs_ex, obs_nr, null_ex, null_nr):
    def stat(obs, null):
        m = sum(null) / len(null)
        sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
        ge = sum(1 for x in null if x >= obs)
        return {
            "observed": round(obs, 4),
            "null_mean": round(m, 4),
            "above_null": round(obs - m, 4),
            "ratio": round(obs / m, 2) if m else None,
            "z": round((obs - m) / sd, 2) if sd else None,
            "p": (ge + 1) / (len(null) + 1),
        }
    return {"label_tokens": n_tokens, "exact": stat(obs_ex, null_ex), "near": stat(obs_nr, null_nr)}


def analyse(pages, name, rng):
    return {"group": name, "section": section_test(pages, rng), "page": page_test(pages, rng)}


def main():
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    out = {
        "settings": {"shuffles": SHUF, "seed": SEED,
                     "label_kinds": LABEL, "context_kinds": list(CONTEXT),
                     "match": "exact EVA word, and within one sign"},
        "groups": [
            analyse(pages, "all open pages", random.Random(SEED)),
            analyse(B, "Currier B", random.Random(SEED + 1)),
            analyse(A, "Currier A", random.Random(SEED + 2)),
        ],
    }
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "labelref.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    print("Label-reference test  (does a label word turn up in its own picture's text more than chance?)\n")
    for g in out["groups"]:
        print(g["group"])
        for level in ("section", "page"):
            s = g[level]
            for kind in ("exact", "near"):
                d = s[kind]
                print(f"  {level:7s} {kind:5s}: {d['observed']:.3f} vs null {d['null_mean']:.3f} "
                      f"({d['ratio']}x)  z {d['z']}  p {d['p']:.4f}  (n={s['label_tokens']})")
        print()


if __name__ == "__main__":
    main()
