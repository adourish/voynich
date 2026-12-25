"""Checks for the label-reference test, on made-up vocabs so nothing is loaded."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import labelref_run as lr


class Match(unittest.TestCase):
    def setUp(self):
        self.vocab = {("a", "b", "c"), ("x", "y")}
        self.vbl = lr.by_len(self.vocab)

    def test_exact(self):
        self.assertEqual(lr.match(("a", "b", "c"), self.vocab, self.vbl), (True, True))

    def test_one_sign_sub_is_near_not_exact(self):
        self.assertEqual(lr.match(("a", "b", "z"), self.vocab, self.vbl), (False, True))

    def test_one_sign_insert_is_near(self):
        self.assertEqual(lr.match(("a", "b", "c", "d"), self.vocab, self.vbl), (False, True))

    def test_far_word_is_no_match(self):
        self.assertEqual(lr.match(("q", "q", "q", "q"), self.vocab, self.vbl), (False, False))


class Rate(unittest.TestCase):
    def test_rate_counts_exact_and_near(self):
        table = {"sec": {("a",): (True, True), ("b",): (False, True), ("c",): (False, False)}}
        tokens = [(("a",), "sec"), (("b",), "sec"), (("c",), "sec"), (("c",), "sec")]
        ex, nr = lr.rate(tokens, table)
        self.assertAlmostEqual(ex, 0.25)   # one exact of four
        self.assertAlmostEqual(nr, 0.50)   # exact + near = two of four


class PermuteTest(unittest.TestCase):
    def test_true_tie_beats_null(self):
        # Two sections; each label word is in its OWN section's vocab only -> obs rate 1.0,
        # null (random section) rate ~0.5. Should come back well above null.
        table = {
            "s1": {("a",): (True, True), ("b",): (False, False)},
            "s2": {("a",): (False, False), ("b",): (True, True)},
        }
        tokens = [(("a",), "s1"), (("b",), "s2")] * 20
        keys_for = lambda w, k: ["s1", "s2"]
        lr.SHUF = 500
        out = lr.permute_test(tokens, keys_for, table, random.Random(1))
        self.assertAlmostEqual(out["exact"]["observed"], 1.0)
        self.assertLess(out["exact"]["null_mean"], 0.75)
        self.assertGreater(out["exact"]["z"], 3)

    def test_no_tie_matches_null(self):
        # Each word is in BOTH sections -> own vs random section makes no difference.
        table = {
            "s1": {("a",): (True, True), ("b",): (True, True)},
            "s2": {("a",): (True, True), ("b",): (True, True)},
        }
        tokens = [(("a",), "s1"), (("b",), "s2")] * 20
        keys_for = lambda w, k: ["s1", "s2"]
        lr.SHUF = 500
        out = lr.permute_test(tokens, keys_for, table, random.Random(2))
        self.assertAlmostEqual(out["exact"]["observed"], out["exact"]["null_mean"], places=9)


if __name__ == "__main__":
    unittest.main()
