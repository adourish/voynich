"""Half 1: controls.
A) Within-line and within-page shuffle nulls for the dot-gap tie (kills composition stories:
   page, hand, topic, position all preserved at the chosen level).
B) Line-edge sign distributions: first sign at line start vs mid-line; last sign at line end
   vs mid-line (KL, top movers). Also paragraph-start/end vs other lines.
"""
import math
import random
from collections import Counter, defaultdict

import loader
from common import load_half, lang_lines
from mi import mi_bits


def shuffle_null(lines, level, reps=100, seed=31):
    """Shuffle word order within each line/page, recompute dot+comma boundary MI."""
    rng = random.Random(seed)
    g = loader.glyphs
    obs_pairs = []
    units = defaultdict(list)
    for p, ln in lines:
        for k in range(len(ln.words) - 1):
            if ln.gaps[k] in ".,":
                obs_pairs.append((g(ln.words[k])[-1], g(ln.words[k + 1])[0]))
        key = ln.page if level == "page" else id(ln)
        units[key].append(ln)
    obs = mi_bits(obs_pairs)
    vals = []
    for _ in range(reps):
        pairs = []
        for key, lns in units.items():
            pool = [w for ln in lns for w in ln.words]
            rng.shuffle(pool)
            i = 0
            for ln in lns:
                ws = pool[i:i + len(ln.words)]
                i += len(ln.words)
                gl = [g(w) for w in ws]
                for k in range(len(ws) - 1):
                    if ln.gaps[k] in ".,":
                        pairs.append((gl[k][-1], gl[k + 1][0]))
        vals.append(mi_bits(pairs))
    nm = sum(vals) / reps
    nsd = (sum((v - nm) ** 2 for v in vals) / (reps - 1)) ** 0.5
    return obs, nm, nsd


def edge_dists(lines, tag):
    g = loader.glyphs
    first = {"start": Counter(), "mid": Counter()}
    last = {"end": Counter(), "mid": Counter()}
    for p, ln in lines:
        n = len(ln.words)
        for k, w in enumerate(ln.words):
            gs = g(w)
            first["start" if k == 0 else "mid"][gs[0]] += 1
            last["end" if k == n - 1 else "mid"][gs[-1]] += 1

    def kl(c1, c2):
        n1, n2 = sum(c1.values()), sum(c2.values())
        keys = set(c1) | set(c2)
        v = len(keys)
        return sum((c1[k] + 0.5) / (n1 + v / 2) * math.log2(((c1[k] + 0.5) / (n1 + v / 2)) / ((c2[k] + 0.5) / (n2 + v / 2))) for k in keys)

    k1 = kl(first["start"], first["mid"])
    k2 = kl(last["end"], last["mid"])
    print(f"  {tag}: KL(first@linestart || first@mid)={k1:.3f} bits; KL(last@lineend || last@mid)={k2:.3f} bits")
    for name, d in (("first@start", first["start"]), ("first@mid", first["mid"]),
                    ("last@end", last["end"]), ("last@mid", last["mid"])):
        n = sum(d.values())
        top = " ".join(f"{k}:{100*c/n:.0f}%" for k, c in d.most_common(6))
        print(f"    {name:12} n={n:5d}  {top}")


def main():
    pages = load_half(1)
    for lang in ("A", "B"):
        lines = lang_lines(pages, lang)
        print(f"=== Currier {lang} ===")
        for level in ("line", "page"):
            obs, nm, nsd = shuffle_null(lines, level, reps=60)
            print(f"  shuffle-within-{level} null: obs MI={obs:.4f} null={nm:.4f}+-{nsd:.4f} excess={obs-nm:.4f}")
        edge_dists(lines, f"Currier {lang}")


if __name__ == "__main__":
    main()
