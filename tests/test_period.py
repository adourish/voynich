"""Hand-worked checks for follow-up 10 (the period finder). Made-up inputs only; the book is not loaded."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import period_common as pc  # noqa: E402
from period_layers import _anywhere, _same_place  # noqa: E402


def page(lines, name="f1r", flags=None):
    flags = flags or [False] * len(lines)
    return {"name": name, "ordinal": pc.ordinal(name), "leaf": name[:-1], "quire": "A", "bifolio": "1",
            "section": "herbal", "lines": [(l.split(), f) for l, f in zip(lines, flags)]}


class Counting(unittest.TestCase):
    def test_matches_by_hand(self):
        # a b a b a : offset 1 never matches, offset 2 matches 3 times, offset 4 once
        s = np.array([0, 1, 0, 1, 0, -1, -1, -1, -1])
        total, per_page, _ = pc.count_matches(s, 4, starts=np.array([0]))
        self.assertEqual(total.tolist(), [0, 3, 0, 1])
        self.assertEqual(per_page.tolist(), [[0, 3, 0, 1]])

    def test_blanks_match_nothing_and_pages_do_not_mix(self):
        s = np.array([5, 5, -1, -1, 5, 5, -1, -1])
        total, per_page, _ = pc.count_matches(s, 2, starts=np.array([0, 4]))
        self.assertEqual(total.tolist(), [2, 0])           # one match on each page, none across the pad
        pairs, _, _ = pc.count_pairs(s, 2, np.array([0, 4]))
        self.assertEqual(pairs.tolist(), [[1, 0], [1, 0]])

    def test_ordinal(self):
        self.assertEqual(pc.ordinal("f1r"), 2)
        self.assertEqual(pc.ordinal("f1v"), 3)
        self.assertEqual(pc.ordinal("f85r2"), 170)

    def test_comb(self):
        matches = np.array([0., 6, 0, 6, 0, 6])
        pairs = np.full(6, 10.)
        got = pc.comb(matches, pairs, pc.comb_masks(6, [2, 3]))
        self.assertAlmostEqual(got[0], 0.6)                 # all matches sit on multiples of 2
        self.assertAlmostEqual(got[1], 6 / 20 - 12 / 40)    # none of that for 3
        got = pc.comb(matches, pairs, pc.comb_masks(6, [2]), first=3)
        self.assertAlmostEqual(got[0], 12 / 20 - 0)

    def test_pooled_columns(self):
        # a b a b a b : two columns, each all one symbol
        s = np.array([0, 1, 0, 1, 0, 1])
        got = pc.pooled(s, np.arange(6), [2, 3], 2)
        self.assertAlmostEqual(got[0], 1.0)
        self.assertAlmostEqual(got[1], 0.0)                 # columns of 3 hold two different symbols each

    def test_runs(self):
        s = np.array([1, 2, 3, -1, 1, 2, 3])
        r = pc.runs(s, 2, 10)
        self.assertEqual(r[0], r[4])
        self.assertEqual(r[1], r[5])
        self.assertEqual(r[2], -1)                          # touches the blank
        self.assertEqual(r[-1], -1)

    def test_standardise_judges_a_shuffle_like_the_data(self):
        rng = np.random.default_rng(0)
        x = rng.normal(size=(50, 3))
        z, z_i, mean, sd = pc.standardise(x[0], x[1:])
        again, _, _, _ = pc.standardise(x[1], np.delete(x[1:], 0, axis=0))
        _, z_all, _, _ = pc.standardise(x[0], x[1:])
        self.assertTrue(np.allclose(z_all[0], again))


class Coding(unittest.TestCase):
    def setUp(self):
        self.text = [page(["pab cd ee fg hi", "ab ab"], flags=[True, False]), page(["x y z w v"], "f1v")]

    def test_streams(self):
        c = pc.Coded(self.text, signs=pc.letters, mask_first=True)
        s, lines, pos_line, pos_page = c.sign_stream(c.order_base())
        self.assertEqual(s[:3].tolist(), [-1, -1, -1])      # the paragraph's first word is blanked
        self.assertEqual(int(lines[11]), 1)                 # 11 letters in line one, then line two
        self.assertEqual(int(pos_line[11]), 0)
        self.assertEqual(int(pos_page[11]), 11)
        first = c.word_stream(c.order_base(), "first sign of word")
        self.assertEqual(first[0], -1)
        self.assertEqual(first[5], first[6])                # ab ab

    def test_shuffles_keep_the_layout(self):
        c = pc.Coded(self.text, signs=pc.letters)
        rng = np.random.default_rng(3)
        for _ in range(20):
            o = c.order_in_line(rng)
            self.assertEqual(o[0], 0)                       # first word of the line stays
            self.assertEqual(o[4], 4)                       # last word stays
            self.assertEqual(sorted(o[:5]), [0, 1, 2, 3, 4])
            o = c.order_in_page(rng)
            self.assertEqual(sorted(o[:7]), list(range(7)))  # words stay on their page
            self.assertIn(o[0], (0, 5))                     # line-first words trade only with line-first words

    def test_finds_a_planted_period(self):
        rng = np.random.default_rng(5)
        alphabet = list("abcdefgh")
        words, n = [], 0
        tabs = [dict(zip(alphabet, rng.permutation(alphabet))) for _ in range(5)]
        lines = []
        for _ in range(60):
            line = []
            for _ in range(8):
                w = "".join(rng.choice(alphabet[:3], size=rng.integers(2, 6)))
                line.append("".join(tabs[(n + i) % 5][ch] for i, ch in enumerate(w)))
                n += len(w)
            lines.append(" ".join(line))
        text = [page(lines[:30]), page(lines[30:], "f1v")]
        r = pc.scan(pc.Coded(text, signs=pc.letters), shuffles=30, seed=1)
        self.assertEqual(r["views"]["signs | page clock | comb"]["best"] % 5, 0)
        self.assertGreater(r["views"]["signs | page clock | comb"]["best z"], 8)


class Layers(unittest.TestCase):
    def test_pair_tables(self):
        num, den = _same_place([[1, 2, 3], [1, 9, 3, 4]])
        self.assertEqual(num[0, 1], 2)
        self.assertEqual(den[0, 1], 3)
        num, den = _anywhere([["a", "a", "b"], ["a", "c"]])
        self.assertEqual(num[0, 1], 2)                      # two a's against one a
        self.assertEqual(den[0, 1], 6)


if __name__ == "__main__":
    unittest.main()
