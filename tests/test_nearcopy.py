"""Checks for the near-copy test, on made-up rows so no data is loaded."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import nearcopy_run as nc


class OneEdit(unittest.TestCase):
    def test_identical_is_not_a_near_copy(self):
        self.assertIsNone(nc.one_edit(list("abcd"), list("abcd")))

    def test_substitution(self):
        self.assertEqual(nc.one_edit(list("abcd"), list("abxd")), ("sub", 2, 4))

    def test_front_and_end_substitution(self):
        self.assertEqual(nc.one_edit(list("abcd"), list("xbcd"))[1], 0)
        self.assertEqual(nc.one_edit(list("abcd"), list("abcx"))[1], 3)

    def test_insertion_and_deletion(self):
        self.assertEqual(nc.one_edit(list("abcd"), list("abxcd"))[0], "del")   # a is shorter
        self.assertEqual(nc.one_edit(list("abxcd"), list("abcd"))[0], "ins")   # a is longer

    def test_two_edits_is_none(self):
        self.assertIsNone(nc.one_edit(list("abcd"), list("abxy")))

    def test_length_gap_too_big(self):
        self.assertIsNone(nc.one_edit(list("ab"), list("abcd")))

    def test_multi_sign_glyphs(self):
        # 'ch' and 'sh' are single signs here
        self.assertEqual(nc.one_edit(["ch", "e", "d", "y"], ["sh", "e", "d", "y"]), ("sub", 0, 4))


class SlotOf(unittest.TestCase):
    def test_buckets(self):
        self.assertEqual(nc.slot_of(0, 4), "front")
        self.assertEqual(nc.slot_of(3, 4), "end")
        self.assertEqual(nc.slot_of(1, 4), "middle")
        self.assertEqual(nc.slot_of(0, 1), "front")


class Scan(unittest.TestCase):
    def test_finds_a_near_twin_above(self):
        # row 0: qokedy ; row 1: qokody (one sign different, one line up)
        lines = [[list("qokedy")], [list("qokody")]]
        den, hits, gaps, slots = nc.scan(lines)
        self.assertEqual(den, 1)      # only the row-1 word has anything above it
        self.assertEqual(hits, 1)
        self.assertEqual(gaps[1], 1)
        self.assertEqual(slots["middle"], 1)

    def test_no_twin_when_too_far(self):
        lines = [[list("qokedy")]] + [[list("aaaaaa")]] * nc.LINES_BACK + [[list("qokody")]]
        den, hits, _, _ = nc.scan(lines)
        self.assertEqual(hits, 0)     # the twin is LINES_BACK+1 lines up, out of reach

    def test_short_words_ignored(self):
        lines = [[list("ok")], [list("oky")]]   # MIN_LEN filtering still counts >=2
        den, hits, _, _ = nc.scan(lines)
        self.assertEqual(den, 1)
        self.assertEqual(hits, 1)


if __name__ == "__main__":
    unittest.main()
