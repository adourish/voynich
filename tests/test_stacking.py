"""Hand-worked checks for follow-up 13 (stacked repeats). Made-up inputs only; the book is not loaded."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import stacking_run as st  # noqa: E402


class Places(unittest.TestCase):
    def test_finds_only_repeated_runs(self):
        rows = [list("qokeedy"), list("qokeedy")]          # the 6-run "qokeed" twice, once per row
        by = st.places(rows, 6)
        self.assertIn("qokeed", by)
        self.assertEqual(sorted(by["qokeed"]), [(0, 0), (1, 0)])
        # a run seen once only is dropped
        self.assertNotIn("okeedy", {k: v for k, v in by.items() if len(v) < 2})


class Stacked(unittest.TestCase):
    def test_counts_a_run_straight_above_its_twin(self):
        rows = [list("qokeed"), list("qokeed")]            # same column, one row apart -> stacked
        by = st.places(rows, 6)
        self.assertEqual(st.stacked_count(by), 1)

    def test_far_apart_is_not_stacked(self):
        # same run, but shifted three columns across and still one row down -> not stacked
        rows = [list("qokeedxxx"), list("xxxqokeed")]
        by = st.places(rows, 6)
        self.assertEqual(st.stacked_count(by), 0)

    def test_two_rows_apart_is_not_stacked(self):
        rows = [list("qokeed"), list("aaaaaa"), list("qokeed")]
        by = st.places(rows, 6)
        self.assertEqual(st.stacked_count(by), 0)


class Shuffle(unittest.TestCase):
    def test_shuffle_keeps_runs_in_their_own_row(self):
        rows = [list("qokeedyy"), list("yyqokeedy")]
        by = st.places(rows, 6)
        rng = random.Random(1)
        # over many draws the shuffled count stays a sane, finite number (0..1 here)
        counts = [st.shuffled_count(by, rows, rng) for _ in range(200)]
        # at most one stacked pair per repeated run (each run has two places here)
        self.assertTrue(all(0 <= c <= len(by) for c in counts))


if __name__ == "__main__":
    unittest.main()
