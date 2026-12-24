"""Choose the held-back leaves. Run once, before any analysis. Uses page labels, never the words.

Whole leaves are held back, not single pages, because the scribe may copy from the facing side.
"""
import json
import random
from collections import Counter, defaultdict

from loader import HOLDOUT, ZL, parse

SEED = 408
SHARE = 0.25
GROUPS = {"astronomical": "sky", "cosmological": "sky", "zodiac": "sky"}
MIN_LEAVES = 4      # smaller groups stay open: holding one back would empty them


def choose(pages, seed=SEED, share=SHARE):
    by_leaf = defaultdict(list)
    for p in pages:
        if p.name != "f116v":
            by_leaf[p.leaf].append((GROUPS.get(p.section, p.section), p.language or "none"))
    groups = defaultdict(list)
    for leaf, labels in by_leaf.items():
        groups[Counter(labels).most_common(1)[0][0]].append(leaf)
    rng = random.Random(seed)
    held, table = [], []
    for key in sorted(groups):
        leaves = groups[key]
        k = round(len(leaves) * share) if len(leaves) >= MIN_LEAVES else 0
        chosen = rng.sample(leaves, k)
        held += chosen
        table.append({"section": key[0], "language": key[1], "leaves": len(leaves), "held_back": k})
    order = {leaf: i for i, leaf in enumerate(by_leaf)}
    return sorted(held, key=order.get), table


if __name__ == "__main__":
    if HOLDOUT.exists():
        raise SystemExit("data/holdout.json already exists. It must not be chosen again.")
    pages = parse(ZL.read_text(encoding="latin-1"))
    leaves, table = choose(pages)
    HOLDOUT.write_text(json.dumps({
        "seed": SEED, "share": SHARE, "unit": "leaf (both sides, all foldout panels)",
        "leaves": leaves, "pages": [p.name for p in pages if p.leaf in leaves],
        "groups": table}, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(leaves)
    for row in table:
        print(row)
