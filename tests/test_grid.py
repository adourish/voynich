"""Checks for the grid test, on made-up data so nothing is loaded."""
import math
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import grid_run as gr


class MI(unittest.TestCase):
    def test_independent_is_zero(self):
        pairs = [("a", "x"), ("a", "y"), ("b", "x"), ("b", "y")]
        self.assertAlmostEqual(gr.mi(pairs), 0.0, places=9)

    def test_perfect_link_is_one_bit(self):
        pairs = [("a", "x"), ("a", "x"), ("b", "y"), ("b", "y")]
        self.assertAlmostEqual(gr.mi(pairs), 1.0, places=9)


class ExtraBits(unittest.TestCase):
    def test_last_sign_explains_all(self):
        # F depends only on the last sign; whole word adds nothing in the population.
        T = [(("q", "a"), "a", "x"), (("z", "a"), "a", "x"),
             (("q", "b"), "b", "y"), (("z", "b"), "b", "y")]
        extra, iwf, ilf = gr.extra_bits(T)
        self.assertAlmostEqual(iwf, ilf, places=9)
        self.assertAlmostEqual(extra, 0.0, places=9)

    def test_whole_word_adds_information(self):
        # Same last sign, but the stem decides F -> the whole word carries extra info.
        T = [(("q", "a"), "a", "x"), (("z", "a"), "a", "y"),
             (("q", "a"), "a", "x"), (("z", "a"), "a", "y")]
        extra, iwf, ilf = gr.extra_bits(T)
        self.assertAlmostEqual(ilf, 0.0, places=9)   # last sign 'a' says nothing about F
        self.assertGreater(extra, 0.5)               # the word does


class PermNull(unittest.TestCase):
    def test_null_keeps_last_sign_to_first_link(self):
        T = [(("q", "a"), "a", "x"), (("z", "a"), "a", "y"),
             (("q", "b"), "b", "y"), (("z", "b"), "b", "x")]
        rng = random.Random(0)
        # I(L;F) must be unchanged by the permutation (it only reshuffles F within an L-group).
        _, _, ilf_before = gr.extra_bits(T)
        gr.perm_null(T, rng)
        _, _, ilf_after = gr.extra_bits(T)
        self.assertAlmostEqual(ilf_before, ilf_after, places=9)


if __name__ == "__main__":
    unittest.main()
