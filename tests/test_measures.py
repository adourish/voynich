"""Hand-worked checks of the ten measures, on made-up texts only. No manuscript is read here.

Run from the repository folder:  python -m unittest discover -s tests
"""
import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import controls as c  # noqa: E402
import measures as m  # noqa: E402
from loader import glyphs  # noqa: E402
from make_controls import read_control  # noqa: E402


def text(*pages, signs=list):
    return m.from_words([[line.split() for line in page] for page in pages], signs)


class ByHand(unittest.TestCase):
    def test_m1_letters(self):
        # "ab ab": pairs ab, b_, _a, ab -> 1.5 bits; first letters a, b, _, a -> 1.5 bits
        self.assertAlmostEqual(text(["ab ab"]).m1(), 0.0)
        # "aa ab": pairs aa, a_, _a, ab -> 2 bits; first letters a, a, _, a -> 0.811 bits
        self.assertAlmostEqual(text(["aa ab"]).m1(), 2 - 0.8112781, places=6)

    def test_m2_word_order(self):
        # x always before y, p always before q: the pair is one fair coin, so the tie is 1 bit.
        # The four words are equally common: 2 bits. Share 0.5.
        t = text(["x y", "p q", "x y", "p q"])
        self.assertAlmostEqual(t.raw_m2(t.word), 0.5)

    def test_m3_join_and_m7_endings(self):
        # endings a, a, b, b meet starts a, a, b, b: 1 bit. Endings a,a,b,b meet endings b,b,a,a: 1 bit.
        t = text(["ka ab", "ka ab", "kb ba", "kb ba"])
        self.assertAlmostEqual(t.raw_m3(t.word), 1.0)
        self.assertAlmostEqual(t.raw_m7(t.word), 1.0)
        # no tie at all: every ending meets every start equally often
        t = text(["ka ab", "ka ba", "kb ab", "kb ba"])
        self.assertAlmostEqual(t.raw_m3(t.word), 0.0)

    def test_m3_skips_drawings_and_line_ends(self):
        rows = [(0, ["ka", "ab", "kb"], [".", "-"], True), (0, ["ba", "ka"], ["."], False)]
        t = m.Text(rows)
        self.assertEqual(t.link.tolist(), [True, False, False, True, False])
        self.assertEqual(t.eol.tolist(), [False, False, True, False, False])

    def test_m4_line_end(self):
        # two pages; inside each page line 1 ends in a and line 2 starts with a, or b and b: 1 bit
        t = text(["ka kx", "ab kb", "kb ky", "ba ka"], ["ka kx", "ab kb", "kb ky", "ba ka"])
        # line ends in pages: x|a, b|k, y|b -- per page 3 line ends
        self.assertEqual(int(t.eol.sum()), 6)
        last = [t.spell[w][-1] for w in t.word[t.eol]]
        self.assertEqual(last, ["x", "b", "y"] * 2)
        # endings x, b, y meet starts a, k, b: each ending names its start: log2(3) bits
        self.assertAlmostEqual(t.raw_m4(t.word), math.log2(3))

    def test_m4_stops_at_a_new_paragraph_and_at_a_page_end(self):
        rows = [(0, ["aa", "bb"], None, True), (0, ["cc"], None, True), (1, ["dd"], None, False)]
        self.assertEqual(int(m.Text(rows).eol.sum()), 0)

    def test_m5_space_rule(self):
        # "ab ab": a|b is never a space (twice), b|a always is (once): the signs tell everything
        self.assertAlmostEqual(text(["ab ab"]).m5(), 1.0)
        # "aa aa": a|a is a space once in three, and the signs tell nothing
        self.assertAlmostEqual(text(["aa aa"]).m5(), 0.0)

    def test_m6_split_words(self):
        # "abc" also stands as "ab" + "c": one word in three
        t = text(["ab c abc"])
        self.assertAlmostEqual(t.raw_m6(t.word), 1 / 3)
        # not when a line end lies between the halves
        t = text(["ab", "c abc"])
        self.assertAlmostEqual(t.raw_m6(t.word), 0.0)

    def test_m8_one_offs(self):
        self.assertAlmostEqual(text(["a a b c"]).m8(), 2 / 3)

    def test_m10_near_copies(self):
        # abd: one swap from abc. xyz: nothing. abc: abd is near (the same word does not count).
        # ab: one sign dropped from abc. First word: nothing before it. 3 in 5.
        t = text(["abc abd xyz abc ab"])
        self.assertAlmostEqual(t.raw_m10(t.word), 3 / 5)

    def test_m10_uses_signs_not_letters_and_looks_ten_back(self):
        # with ch as one sign, "chy" to "shy" is one change; letter by letter "chy" to "sy" is two
        t = text(["chy shy"], signs=glyphs)
        self.assertAlmostEqual(t.raw_m10(t.word), 0.5)
        t = text(["chy sy"])
        self.assertAlmostEqual(t.raw_m10(t.word), 0.0)
        far = "abc " + " ".join(["zzzzz"] * 10) + " abd"
        self.assertAlmostEqual(text([far]).raw_m10(text([far]).word), 0.0)
        near = "abc " + " ".join(["zzzzz"] * 9) + " abd"
        self.assertAlmostEqual(text([near]).raw_m10(text([near]).word), 1 / 11)

    def test_m9_pieces(self):
        # the rank correlation by hand: same order 1, opposite order -1
        self.assertAlmostEqual(m.rank_correlation(np.array([1., 2., 5.]), np.array([3., 4., 9.])), 1.0)
        self.assertAlmostEqual(m.rank_correlation(np.array([1., 2., 5.]), np.array([9., 4., 3.])), -1.0)
        # two words on every line of two lines: the pair is counted once per line, in the right half
        t = text(["x y x", "y x"])
        k = t._m9_setup()[0]
        counts = t._m9_counts(t.word)
        self.assertEqual(counts[0].sum(), 2)
        self.assertEqual(counts[1].sum(), 0)
        self.assertEqual(k, 2)

    def test_m9_finds_a_planted_habit(self):
        # 60 words in 6 groups of 10; in the planted text every line draws from one group only
        rng = np.random.default_rng(5)
        # spellings like "aacc": no two become the same when one sign is dropped from each
        words = ["abcdefgh"[i // 8] * 2 + "stuvwxyz"[i % 8] * 2 for i in range(60)]

        def book(planted):
            pages = []
            for _ in range(40):
                page = []
                for _ in range(20):
                    pool = 10 * rng.integers(6) + np.arange(10) if planted else np.arange(60)
                    page.append([words[p] for p in rng.choice(pool, 6, replace=False)])
                pages.append(page)
            return m.from_words(pages)
        self.assertGreater(book(True).m9(rng, 20), 0.25)   # about 0.34: most pairs are plain noise
        self.assertLess(abs(book(False).m9(rng, 20)), 0.1)

    def test_keep_ends_shuffle(self):
        t = text(["a b c d", "e f g h"], ["i j k l"])
        s = t.shuffle_page_keep_ends(np.random.default_rng(1))
        got = [t.vocab[i] for i in s]
        self.assertEqual([got[i] for i in (0, 3, 4, 7, 8, 11)], list("adehil"))
        self.assertEqual(sorted(got[:8]), list("abcdefgh"))
        self.assertEqual(sorted(got[8:]), list("ijkl"))


class PassMarks(unittest.TestCase):
    """The two pass marks of PLAN.md step 1."""

    def test_m1_same_after_simple_substitution(self):
        for book in ("latin_1484_travel", "hebrew_1204_philosophy"):
            plain = m.from_words(read_control(f"{book}.plain")).m1()
            coded = m.from_words(read_control(f"{book}.substitution.1")).m1()
            self.assertAlmostEqual(plain, coded, delta=0.001)

    def test_shuffled_texts_average_zero(self):
        pages = read_control("latin_1484_travel.plain")
        sums = dict.fromkeys(("M2", "M3", "M6", "M7", "M9"), 0.0)
        for seed in range(20):
            got = m.measure_all(m.from_words(c.shuffle_all(pages, seed)), n=100, seed=seed)
            for key in sums:
                sums[key] += got[key] / 20
        print("\nmean over 20 fully shuffled texts:", {k: round(v, 4) for k, v in sums.items()})
        for key, value in sums.items():
            self.assertLess(abs(value), 0.01, key)


if __name__ == "__main__":
    unittest.main()
