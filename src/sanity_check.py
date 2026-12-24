"""Does the loader give the published totals? The only numbers taken from the manuscript so far."""
from basic_stats import letter_entropy
from loader import IT, ZL, load

WHY = "sanity check of the loader against published whole-book totals"

# (what, published, allowed difference, source)
PUBLISHED = {
    "ZL loci": (5385, 0, "voynich.nu/transcr.html table 9"),
    "ZL words, unsure spaces ignored": (36278, 40, "voynich.nu/transcr.html table 9"),
    "IT loci": (5215, 0, "voynich.nu/transcr.html table 9"),
    "IT words": (37919, 40, "voynich.nu/transcr.html table 9"),
    "IT different words": (8172, 100, "Lindemann and Bowern 2020, appendix A"),
    "IT letter predictability h2": (2.114, 0.07, "Lindemann and Bowern 2020, appendix A"),
    "same, writing sh as c'h like them": (2.114, 0.02, "same; their section 3.1.1"),
}


def measure():
    zl = load(ZL, commas="join", which="all", reason=WHY, extras=True)
    it = load(IT, commas="join", which="all", reason=WHY, extras=True)
    it_words = [w for p in it for w in p.words()]
    return {
        "ZL loci": sum(len(p.lines) for p in zl),
        "ZL words, unsure spaces ignored": sum(len(p.words()) for p in zl),
        "IT loci": sum(len(p.lines) for p in it),
        "IT words": len(it_words),
        "IT different words": len(set(it_words)),
        "IT letter predictability h2": round(letter_entropy(it_words)[1], 3),
        "same, writing sh as c'h like them":
            round(letter_entropy([w.replace("sh", "c'h") for w in it_words])[1], 3),
    }


if __name__ == "__main__":
    good = True
    for name, value in measure().items():
        target, slack, source = PUBLISHED[name]
        ok = abs(value - target) <= slack
        good &= ok
        print(f"{'ok ' if ok else 'BAD'}  {name:34} ours {value:>8}  published {target:>8}  ({source})")
    raise SystemExit(0 if good else 1)
