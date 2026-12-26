"""Checks for the grid re-check, on made-up rows so nothing is loaded."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import grid_recheck_run as gr


def row(w, f, page="p", pos=0, rep=False):
    return {"w": tuple(w), "l1": tuple(w)[-1], "l2": tuple(w)[-2:], "f": f,
            "page": page, "pos": pos, "rep": rep}


class Extra(unittest.TestCase):
    def test_word_adds_nothing_when_last_sign_explains_all(self):
        # F depends only on the last sign; the rest of the word is noise.
        rows = [row("qa", "x"), row("za", "x"), row("qb", "y"), row("zb", "y")]
        self.assertAlmostEqual(gr.extra(rows, "word"), 0.0, places=9)

    def test_word_adds_when_whole_word_matters(self):
        # Same last sign, but the whole word fixes F -> extra must be positive.
        rows = [row("qa", "x"), row("za", "y"), row("qa", "x"), row("za", "y")]
        self.assertGreater(gr.extra(rows, "word"), 0.0)


class GroupKey(unittest.TestCase):
    def test_schemes_add_the_right_context(self):
        r = row("qa", "x", page="f1", pos=2)   # last sign "a"
        self.assertEqual(gr.group_key(r, "corpus", "l1"), ("a",))
        self.assertEqual(gr.group_key(r, "page", "l1"), ("a", "f1"))
        self.assertEqual(gr.group_key(r, "pos", "l1"), ("a", 2))
        self.assertEqual(gr.group_key(r, "pagepos", "l1"), ("a", "f1", 2))


class Null(unittest.TestCase):
    def test_genuine_within_page_signal_survives_within_page_null(self):
        # Inside EACH page the whole word fixes F (same last sign "a"). A within-page
        # shuffle breaks word->F, so the observed sits above the within-page null.
        rows = ([row("qa", "x", "p1"), row("za", "y", "p1")] * 20
                + [row("qa", "x", "p2"), row("za", "y", "p2")] * 20)
        rng = random.Random(0)
        obs = gr.extra(rows, "word")
        nulls = [gr.null_extra(rows, "word", "page", rng) for _ in range(80)]
        self.assertGreater(obs, sum(nulls) / len(nulls) + 0.05)

    def test_page_drift_is_caught_by_within_page_null(self):
        # Here the WORD only tells you the page, and the page fixes F; the word adds
        # nothing within a page. Corpus null sees a (spurious) signal; within-page null does not.
        rows = ([row("qa", "x", "p1"), row("ra", "x", "p1")] * 20
                + [row("sa", "y", "p2"), row("ta", "y", "p2")] * 20)
        rng = random.Random(0)
        obs = gr.extra(rows, "word")
        corpus = [gr.null_extra(rows, "word", "corpus", rng) for _ in range(80)]
        page = [gr.null_extra(rows, "word", "page", rng) for _ in range(80)]
        # corpus null: observed stands well above (the confound shows as "signal")
        self.assertGreater(obs, sum(corpus) / len(corpus) + 0.1)
        # within-page null: observed is NOT above it (the page-drift signal is removed)
        self.assertAlmostEqual(obs, sum(page) / len(page), places=6)


if __name__ == "__main__":
    unittest.main()
