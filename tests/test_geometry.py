"""Checks for the geometry test, on made-up lines so no data is loaded."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import geometry_run as geo


def L(*words):
    """Build one line [(signs, start_col)] from plain strings."""
    row, col = [], 0
    for w in words:
        g = list(w)
        row.append((g, col))
        col += len(g)
    return row


class Aligned(unittest.TestCase):
    def test_aligned_one_line_up(self):
        lines = [L("qokedy"), L("qokody")]
        self.assertEqual(geo.aligned_by_gap(lines)[1], 1)

    def test_not_aligned_when_far_sideways(self):
        # twin starts at column 6, word at column 0 -> offset 6 > COL
        lines = [L("xxxxxx", "qokedy"), L("qokody")]
        self.assertEqual(geo.aligned_by_gap(lines).get(1, 0), 0)

    def test_exact_repeat_counts(self):
        lines = [L("qokedy"), L("qokedy")]
        self.assertEqual(geo.aligned_by_gap(lines)[1], 1)

    def test_two_edits_do_not_count(self):
        lines = [L("qokedy"), L("qoxxdy")]
        self.assertEqual(geo.aligned_by_gap(lines).get(1, 0), 0)


class Nulls(unittest.TestCase):
    def test_slot_null_keeps_lengths_and_columns(self):
        model = geo.positional_model_from_rows([L("qokedy", "chol"), L("daiin", "qokeey")])
        lines = [L("qokedy", "chol"), L("daiin", "qokeey")]
        out = geo.slot_null_lines(lines, model, random.Random(1))
        for orig, new in zip(lines, out):
            self.assertEqual([len(w) for w, _ in orig], [len(w) for w, _ in new])
            self.assertEqual([c for _, c in orig], [c for _, c in new])

    def test_shuffle_null_keeps_the_word_multiset_and_lengths(self):
        lines = [L("qokedy", "chol"), L("daiin", "qokeey")]
        out = geo.shuffle_null_lines(lines, random.Random(1))
        flat_in = sorted("".join(w) for row in lines for w, _ in row)
        flat_out = sorted("".join(w) for row in out for w, _ in row)
        self.assertEqual(flat_in, flat_out)
        for orig, new in zip(lines, out):
            self.assertEqual([len(w) for w, _ in orig], [len(w) for w, _ in new])


if __name__ == "__main__":
    unittest.main()
