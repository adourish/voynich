"""The only measures used for the sanity check."""
import math
from collections import Counter


def entropy(counts):
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


def letter_entropy(words):
    """(h1, h2) in bits, counting the space between words as a letter.

    h1: how hard it is to guess a letter. h2: how hard when you know the letter before it.
    """
    text = " ".join(words)
    singles, firsts, pairs = Counter(text), Counter(text[:-1]), Counter(zip(text, text[1:]))
    return entropy(singles), entropy(pairs) - entropy(firsts)
