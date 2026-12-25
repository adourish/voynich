"""Hand-worked checks for follow-up 5. Made-up texts only; the manuscript is not read here."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import numbers_make as nm          # noqa: E402
import numbers_tests as nt         # noqa: E402

SHAPE = [[8] * 12] * 20


class Writing(unittest.TestCase):
    def test_roman_is_additive_with_final_j(self):
        self.assertEqual(nm.roman(4), "iiij")
        self.assertEqual(nm.roman(9), "viiij")
        self.assertEqual(nm.roman(1), "j")
        self.assertEqual(nm.roman(40), "xxxx")
        self.assertEqual(nm.roman(1999), "mdcccclxxxxviiij")
        self.assertEqual(nm.roman(0), "o")

    def test_base_twenty(self):
        self.assertEqual(nm.base_digits(0), [0])
        self.assertEqual(nm.base_digits(419), [1, 0, 19])

    def test_split_keeps_the_value(self):
        halves = nm.split(nm.roman_pieces(1234))
        self.assertEqual("".join(t for t, _ in halves), "mccxxxiiij")
        self.assertEqual(sum(v for _, v in halves), 1234)
        self.assertIsNone(nm.split(nm.roman_pieces(12)))

    def test_every_kind_fills_the_shape(self):
        for kind in nm.KINDS:
            for variant in nm.VARIANTS:
                pages = nm.make(kind, variant, SHAPE, 1)
                self.assertEqual([[len(l) for l in p] for p in pages], SHAPE, (kind, variant))
                self.assertTrue(all(w for p in pages for l in p for w in l))

    def test_same_seed_same_text(self):
        self.assertEqual(nm.make("table slow", "check", SHAPE, 2), nm.make("table slow", "check", SHAPE, 2))

    def test_count_restarts_on_each_line(self):
        pages = nm.make("count ones", "line", SHAPE, 1)
        self.assertEqual(pages[3][5][:3], ["j", "ij", "iij"])

    def test_check_sign_follows_the_word_before(self):
        pages = nm.make("count ones", "check", SHAPE, 1)
        self.assertEqual(pages[0][0][:3], ["bj", "fij", "giij"])      # 0, 1 and 2 modulo 5


class Grammar(unittest.TestCase):
    def test_accepts_by_hand(self):
        row = [0, 1, 2]                                               # signs a b c in that order
        words = np.array([[0, 1, 2], [0, 0, 2], [1, 0, -1], [2, -1, -1], [0, -2, -1]])
        self.assertEqual(list(nt.accepts(row, words)), [True, True, False, True, False])
        self.assertEqual(list(nt.accepts(row, words, repeat=1)), [True, False, False, True, False])

    def test_a_sign_with_two_places(self):
        row = [0, 1, 0]
        words = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
        self.assertEqual(list(nt.accepts(row, words, repeat=1)), [True, False, False])
        self.assertEqual(list(nt.accepts(row, words, repeat=2)), [True, True, True])

    def test_roman_numerals_fit_and_scrambled_ones_do_not(self):
        spells = [tuple(nm.roman(n)) for n in range(1, 2000)]
        got = nt.slot_test(spells, splits=1)
        self.assertGreater(got["plain"]["fit"], 0.99)
        self.assertLess(got["plain"]["false scrambled"], 0.2)

    def test_scrambled_words_gain_nothing(self):
        rng = np.random.default_rng(0)
        spells = list({tuple(rng.permutation(list(nm.roman(n)))) for n in range(1, 3000)})
        got = nt.slot_test(spells, splits=1)
        self.assertLess(abs(got["plain"]["gain"]), 0.1)


class Order(unittest.TestCase):
    def test_a_count_goes_steadily_up_and_scattered_amounts_do_not(self):
        count = nt.order_folds(nt.Arrays(nm.make("count ones", "plain", SHAPE, 1)))
        self.assertGreater(count["trend"], 0.5)
        self.assertGreater(count["up"], 0.9)
        loose = nt.order_folds(nt.Arrays(nm.make("roman large", "plain", SHAPE, 1)))
        self.assertLess(abs(loose["trend"]), 0.1)
        self.assertLess(abs(loose["alike 1"]), 0.1)


class Curves(unittest.TestCase):
    def test_base_twenty_amounts_follow_the_first_digit_law(self):
        got = nt.curves(nt.Arrays(nm.make("base amounts", "plain", [[10] * 30] * 30, 1)))
        self.assertLess(got["first-sign curve, gap to Benford"], 0.06)
        self.assertGreater(got["first-sign curve, gap to flat"], 0.2)

    def test_a_roman_count_has_independent_slots(self):
        pages = [[[nm.roman(n) for n in range(1, 1000)]]]
        self.assertLess(nt.curves(nt.Arrays(pages))["slot dependence"], 0.02)


if __name__ == "__main__":
    unittest.main()
