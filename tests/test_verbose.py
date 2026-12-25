"""Hand-worked checks for follow-up 11 (the many-spellings cipher and the number code).
Made-up signs only; the book is not loaded."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import verbose_make as vm  # noqa: E402

SHAPE = [[7, 8, 6, 9]] * 12


def stuff():
    pools, count = vm.abstract_pools(1)
    return {"pools": pools, "sign_count": count, "row": list(vm.ABSTRACT)}


def cipher(**over):
    s = {"maker": "cipher", "index": 0, "book": "latin_1484_travel", "unit": "words", "single": 0.5, "K": 4,
         "rule": "cards", "odds": "flat", "tables": "one", "weights": [0.2, 1, 1, 1], "by_count": False,
         "family": 0.0, "key": 5}
    s.update(over)
    return s


def number(**over):
    s = {"maker": "number", "index": 0, "book": "latin_1484_travel", "K": 4, "rule": "cards", "odds": "flat",
         "order": "freq", "block": True, "slots": 4, "rich": False, "fill": "common", "endian": "small first",
         "split": 0.0, "key": 5}
    s.update(over)
    return s


class Cipher(unittest.TestCase):
    def test_reads_back_under_every_rule_and_table_plan(self):
        st = stuff()
        for unit in ("words", "pairs"):
            for tables in ("one", "position"):
                for rule in vm.RULES:
                    s = cipher(unit=unit, tables=tables, rule=rule, family=0.5)
                    key = vm.cipher_key(s, st)
                    self.assertIsNotNone(key, (unit, tables))
                    tell = {}
                    pages = vm.make_cipher(s, st, SHAPE, 3, key=key, tell=tell)
                    self.assertEqual([len(l) for p in pages for l in p], [n for p in SHAPE for n in p])
                    if tell["clashes"] == 0:
                        self.assertEqual(vm.read_cipher(pages, s, key, signs=list), tell["units"])

    def test_groups_are_one_to_four_signs_and_no_group_starts_another(self):
        key = vm.cipher_key(cipher(K=8), stuff())
        groups = [g for gs in key["tables"]["first"].values() for g in gs]
        self.assertEqual(len(groups), len(set(groups)))
        self.assertTrue(all(1 <= len(g) <= 4 for g in groups))
        for g in groups:
            for h in groups:
                self.assertFalse(g != h and h[:len(g)] == g)

    def test_counter_by_letter_goes_round(self):
        s = cipher(rule="count letter", K=4)
        st = stuff()
        key = vm.cipher_key(s, st)
        tell = {}
        pages = vm.make_cipher(s, st, SHAPE, 3, key=key, tell=tell)
        table = key["tables"]["first"]
        n = 0
        for word, plain in zip((w for p in pages for l in p for w in l), tell["units"]):
            want = "".join("".join(table[letter][(n + j) % 4]) for j, letter in enumerate(plain))
            self.assertEqual(word, want)
            n += len(plain)

    def test_line_rules_start_fresh(self):
        # the first letter of every line is written with spelling 0 under both line rules
        st = stuff()
        for rule in ("count line", "last sign"):
            s = cipher(rule=rule)
            key = vm.cipher_key(s, st)
            tell = {}
            pages = vm.make_cipher(s, st, SHAPE, 3, key=key, tell=tell)
            units, n = tell["units"], 0
            for page in pages:
                for line in page:
                    first = "".join(key["tables"]["first"][units[n][0]][0])
                    self.assertTrue(line[0].startswith(first))
                    n += len(line)

    def test_pieces_are_one_or_two_letters(self):
        st = stuff()
        tell = {}
        vm.make_cipher(cipher(unit="pairs"), st, SHAPE, 3, tell=tell)
        self.assertEqual({len(u) for u in tell["units"]}, {1, 2})


class Number(unittest.TestCase):
    def test_a_number_by_hand(self):
        digits = [[(), ("a",), ("b",)], [(), ("x",)], [(), ("m",), ("n",), ("o",)]]
        # small end first: 11 = 2 + 3 * (1 + 2 * 1) -> digits 2, 1, 1
        self.assertEqual(vm.write_number(11, digits, True), [("b",), ("x",), ("m",)])
        # big end first, so the last slot is the small one. It has 4 digits: 11 = 3 + 4 * 2.
        # The middle slot has 2: 2 = 0 + 2 * 1. The first slot gets 1. So: a, nothing, o.
        self.assertEqual(vm.write_number(11, digits, False), [("a",), ("o",)])
        with self.assertRaises(ValueError):
            vm.write_number(24, digits, True)

    def test_reads_back_and_signs_keep_the_row_order(self):
        st = stuff()
        place = {s: i for i, s in enumerate(st["row"])}
        for rule in vm.RULES:
            for block in (True, False):
                s = number(rule=rule, block=block, endian="big first" if block else "small first")
                key = vm.number_key(s, st)
                self.assertIsNotNone(key)
                tell = {}
                pages = vm.make_number(s, st, SHAPE, 3, key=key, tell=tell)
                self.assertEqual(vm.read_number(pages, s, key, signs=list), tell["units"])
                for w in (w for p in pages for l in p for w in l):
                    self.assertEqual([place[x] for x in w], sorted(place[x] for x in w))

    def test_carried_numbers_fill_the_layout_and_never_cross_a_line_end(self):
        st = stuff()
        pages = vm.make_number(number(split=0.6), st, SHAPE, 3)
        self.assertEqual([len(l) for p in pages for l in p], [n for p in SHAPE for n in p])


class Settings(unittest.TestCase):
    def test_draws_repeat_and_changes_are_small(self):
        for maker in ("cipher", "number"):
            a, b = vm.draw(maker, 7), vm.draw(maker, 7)
            self.assertEqual(a, b)
            c = vm.change(a, 900, "t")
            differ = [k for k in a if a[k] != c[k] and k != "index"]
            self.assertLessEqual(len(differ), 2)


if __name__ == "__main__":
    unittest.main()
