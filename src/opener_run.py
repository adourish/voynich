"""Round 7, test 1: is the paragraph-opener once-only (hapax) effect content or decoration?

lit1337's audit found a paragraph's first word is a once-only word far more often than a
within-page shuffle predicts (0.508 vs 0.149, z +27.9). The panel's shared worry: opener words
often carry an extra opening gallows flourish, so they may be rare only because of that mark.

We (a) replicate the hapax effect against a within-page shuffle null, then (b) strip the opening
sign and ask whether the residue is an attested word elsewhere in the same hand's corpus. If
stripped openers become attested at the rate of matched random words, the effect is ornamentation;
if they stay rare/unattested well above that, openers are a genuine new-word class.

    python -I src/opener_run.py
"""
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import load, glyphs, ZL, IT

ROOT = Path(__file__).resolve().parent.parent
SEED = 20261225
SHUF = 2000
GALLOWS = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}


def hand_of(line, page):
    return line.language or page.language or ""


def collect(pages):
    """Per hand: corpus word list, and per page (openers, all P-words)."""
    data = {"B": {"corpus": [], "pages": []},
            "A": {"corpus": [], "pages": []},
            "all": {"corpus": [], "pages": []}}
    for p in pages:
        bucket = {"B": {"open": [], "words": []}, "A": {"open": [], "words": []},
                  "all": {"open": [], "words": []}}
        for line in p.lines:
            if line.kind[:1] != "P" or not line.words:
                continue
            h = hand_of(line, p)
            targets = ["all"] + ([h] if h in ("A", "B") else [])
            for t in targets:
                bucket[t]["words"].extend(line.words)
                if line.starts_paragraph:
                    bucket[t]["open"].append(line.words[0])
        for t in data:
            if bucket[t]["open"]:
                data[t]["corpus"].extend(bucket[t]["words"])
                data[t]["pages"].append((bucket[t]["open"], bucket[t]["words"]))
    return data


def strip_first(word):
    g = glyphs(word)
    return "".join(g[1:]) if len(g) > 1 else ""


def strip_gallows(word):
    g = glyphs(word)
    if g and g[0] in GALLOWS:
        return "".join(g[1:])
    return None  # no leading gallows


def hapax_share(tokens, counts):
    if not tokens:
        return 0.0
    return sum(1 for w in tokens if counts.get(w, 0) == 1) / len(tokens)


def run_hand(name, d, rng):
    corpus = d["corpus"]
    counts = {}
    for w in corpus:
        counts[w] = counts.get(w, 0) + 1
    types = set(corpus)
    openers = [w for (opn, _) in d["pages"] for w in opn]
    n_open = len(openers)

    obs = hapax_share(openers, counts)
    # within-page shuffle null: same count of random P-words per page
    null = []
    for _ in range(SHUF):
        picked = []
        for opn, words in d["pages"]:
            picked.extend(rng.sample(words, len(opn)) if len(words) >= len(opn) else words)
        null.append(hapax_share(picked, counts))
    mu, sd = statistics.mean(null), (statistics.pstdev(null) or 1e-9)
    z = (obs - mu) / sd

    # --- strip test ---
    # share of openers that start with a gallows flourish, vs non-openers
    opener_gallows = sum(1 for w in openers if glyphs(w) and glyphs(w)[0] in GALLOWS) / n_open
    nonop = [w for (opn, words) in d["pages"] for w in words]  # includes openers; fine as baseline
    nonop_gallows = sum(1 for w in nonop if glyphs(w) and glyphs(w)[0] in GALLOWS) / len(nonop)

    # strip first glyph; is the residue an attested word elsewhere?
    stripped = [strip_first(w) for w in openers]
    attested = sum(1 for s in stripped if s and s in types) / n_open
    # once-only share AFTER stripping (residue hapax-or-absent in corpus by type count)
    hapax_after = sum(1 for s in stripped if counts.get(s, 0) <= 1) / n_open

    # matched null: same first-glyph strip on random words matched by glyph-length
    from collections import defaultdict
    bylen = defaultdict(list)
    for w in corpus:
        bylen[len(glyphs(w))].append(w)
    matched_att = []
    for _ in range(200):
        picks = []
        for w in openers:
            pool = bylen.get(len(glyphs(w)), [])
            picks.append(rng.choice(pool) if pool else w)
        s = [strip_first(w) for w in picks]
        matched_att.append(sum(1 for x in s if x and x in types) / n_open)
    matched_mu = statistics.mean(matched_att)
    matched_sd = statistics.pstdev(matched_att) or 1e-9
    strip_z = (attested - matched_mu) / matched_sd  # openers vs matched-length random words

    # gallows-only strip (only openers that start with a gallows)
    g_res = [strip_gallows(w) for w in openers]
    have_g = [r for r in g_res if r is not None]
    g_attested = (sum(1 for r in have_g if r and r in types) / len(have_g)) if have_g else 0.0

    return {
        "hand": name, "n_openers": n_open, "corpus_tokens": len(corpus),
        "hapax_share_obs": round(obs, 4), "null_mean": round(mu, 4), "null_sd": round(sd, 4),
        "z": round(z, 2),
        "opener_starts_gallows": round(opener_gallows, 3),
        "corpus_starts_gallows": round(nonop_gallows, 3),
        "strip1_residue_attested": round(attested, 3),
        "matched_strip1_attested": round(matched_mu, 3),
        "matched_strip1_sd": round(matched_sd, 4),
        "strip_vs_matched_z": round(strip_z, 2),
        "hapax_share_after_strip1": round(hapax_after, 4),
        "gallows_strip_residue_attested": round(g_attested, 3),
        "n_openers_with_gallows": len(have_g),
    }


def main():
    out = {}
    for tag, path in (("ZL", ZL), ("IT", IT)):
        rng = random.Random(SEED)
        data = collect(load(path=path))
        rows = [run_hand(h, data[h], rng) for h in ("B", "A", "all")]
        out[tag] = rows
        print(f"\n=== {tag} ===")
        for r in rows:
            print(f"{r['hand']:>3}  n_open={r['n_openers']:<5} "
                  f"hapax {r['hapax_share_obs']:.3f} vs null {r['null_mean']:.3f} (z {r['z']})")
            print(f"      openers start with gallows {r['opener_starts_gallows']:.2f} "
                  f"(corpus {r['corpus_starts_gallows']:.2f})")
            print(f"      strip 1 sign -> residue attested {r['strip1_residue_attested']:.2f} "
                  f"(matched words {r['matched_strip1_attested']:.2f}, z {r['strip_vs_matched_z']}); "
                  f"once-only after strip {r['hapax_share_after_strip1']:.3f}")
            print(f"      gallows-strip residue attested {r['gallows_strip_residue_attested']:.2f} "
                  f"(of {r['n_openers_with_gallows']} gallows-initial openers)")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/opener.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("\n[wrote results/opener.json]")


if __name__ == "__main__":
    main()
