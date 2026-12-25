"""Follow-up 8: hand-worked checks of the recipe cutter and the structure tests, on made-up texts."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import recipes_make as rm          # noqa: E402
import recipes_tests as rt         # noqa: E402


def made_up(n, formula, seed=1):
    """n entries of 3 lines of 4 words from a small word list; with formula, each opens "take" and closes "forth"."""
    rng = random.Random(seed)
    words = ["ab", "cd", "ef", "gh", "ij", "kl", "mn", "op", "tb", "td", "xh", "yh"]
    out = []
    for _ in range(n):
        e = [[rng.choice(words) for _ in range(4)] for _ in range(3)]
        if formula:
            e[0][0], e[-1][-1] = "take", "forth"
        out.append(e)
    return out


class Cutter(unittest.TestCase):
    def test_recipes(self):
        r = rm.recipes()
        self.assertEqual(len(r), 286)
        self.assertEqual(r[0]["title"], ["for", "to", "make", "gronden", "benes"])
        self.assertEqual(r[0]["lines"][0][:2], ["take", "benes"])
        self.assertEqual(r[0]["lines"][-1][-3:], ["hem", "with", "bacon"])
        letters = set("".join(w for x in r for line in x["lines"] for w in line))
        self.assertTrue(letters <= set("abcdefghijklmnopqrstuvwxyzþ"))

    def test_heading_on_the_same_line(self):
        self.assertEqual(rm.split_heading("PAYN PUFF [1]. XX.IX. XVI. Eodem modo fait payn puff."),
                         ("PAYN PUFF [1]. XX.IX. XVI.", "Eodem modo fait payn puff."))

    def test_steps(self):
        self.assertEqual(rm.pieces("Take benes [1]. & seeþ hem, and serue forth"),
                         [["take", "benes"], ["and", "seeþ", "hem"], ["and", "serue", "forth"]])


class Structure(unittest.TestCase):
    def test_repeat_rate(self):
        self.assertAlmostEqual(rt.repeat_rate(["a", "a", "b", "b"]), 4 / 12)

    def test_openings(self):
        got = rt.edge_test(made_up(100, True), list, "open")
        self.assertEqual(got["seen"], 1.0)
        self.assertGreater(got["above sign held"], 0.4)      # other words start with t too, but they are not "take"
        got = rt.edge_test(made_up(100, False), list, "open")
        self.assertLess(abs(got["above sign held"]), 0.05)

    def test_closings(self):
        self.assertEqual(rt.edge_test(made_up(100, True), list, "close")["seen"], 1.0)
        self.assertLess(abs(rt.edge_test(made_up(100, False), list, "close")["above sign off"]), 0.05)

    def test_order(self):
        fixed = [[["a", "b", "c", "d", "e", "f", "g"]] for _ in range(60)]
        self.assertGreater(rt.position_tie(fixed, list, "word"), 1.5)
        self.assertLess(abs(rt.position_tie(made_up(200, False), list, "word")), 0.02)

    def test_set_phrases(self):
        e = made_up(300, False)
        self.assertLess(abs(rt.runs_back(e, 3, window=500)[2]), 0.03)
        for x in e[::3]:
            x[1][:3] = ["serue", "it", "forth"]
        self.assertGreater(rt.runs_back(e, 3, window=500)[2], 0.02)


if __name__ == "__main__":
    unittest.main()
