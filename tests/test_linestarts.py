"""Hand-worked checks for the follow-up 9 tools. Made-up inputs only; the manuscript is not read."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import linestarts_common as lc


def text(paragraphs):
    """One page; each paragraph a string of first letters, one line a letter."""
    return [[[[ch + "x"] for ch in p] for p in paragraphs]]


class Tools(unittest.TestCase):
    def test_pairs_leave_out_the_first_line(self):
        L = lc.Lines(text=text(["abcd", "ab"]), signs=list)
        a, b = lc.pairs(L)
        self.assertEqual(list(a), [1, 2])
        self.assertEqual(list(b), [2, 3])

    def test_expected_by_formula(self):
        # lines 1..4 of the paragraph start a a b b: two random different lines match with chance 2*(2*1)/(4*3) = 1/3
        L = lc.Lines(text=text(["zaabb"]), signs=list)
        f = L.feature("first sign")[0]
        a, b = lc.pairs(L)
        e = lc.expect_same(f, L.para, a, b)
        self.assertTrue(np.allclose(e, 1 / 3))

    def test_two_groups(self):
        L = lc.Lines(text=text(["zaabb"]), signs=list)
        f = L.feature("first sign")[0]
        a, b = lc.pairs(L)
        group = np.array([0, 0, 0, 1, 1])            # a a | b b
        e = lc.expect_same(f, group, a, b)
        self.assertTrue(np.allclose(e, [1.0, 0.0, 1.0]))

    def test_shuffle_matches_formula(self):
        rng = np.random.default_rng(0)
        paras = ["z" + "".join(rng.choice(list("aaabbc"), size=7)) for _ in range(60)]
        L = lc.Lines(text=text(paras), signs=list)
        f = L.feature("first sign")[0]
        r = lc.test(L, f, shuffles=1500)
        self.assertAlmostEqual(r["expected"], r["shuffled mean"], delta=0.004)
        self.assertLess(abs(r["in spreads"]), 3.5)

    def test_planted_habit_is_found(self):
        rng = np.random.default_rng(1)
        paras = []
        for _ in range(150):
            s = "z"
            for _ in range(7):
                ch = rng.choice(list("aabbc"))
                while ch == s[-1]:
                    ch = rng.choice(list("aabbc"))
                s += ch
            paras.append(s)
        L = lc.Lines(text=text(paras), signs=list)
        r = lc.test(L, L.feature("first sign")[0], shuffles=300)
        self.assertEqual(r["seen"], 0.0)
        self.assertLess(r["chance of so few"], 0.01)

    def test_mi(self):
        a = np.array([0, 0, 1, 1])
        self.assertAlmostEqual(lc.mi(a, a), 1.0)
        self.assertAlmostEqual(lc.mi(a, np.array([0, 1, 0, 1])), 0.0)


if __name__ == "__main__":
    unittest.main()
