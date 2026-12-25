"""Hand-worked checks for the follow-up 6 tools. Made-up inputs only; the manuscript is not read."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import ideas_fillers as fl
import ideas_latin as la
import ideas_order as od
import ideas_strokes as st
import ideas_words as wd
from ideas_common import place_numbers
from loader import glyphs


class Latin(unittest.TestCase):
    def always(self):
        la.KEEP, old = 1.1, la.KEEP
        self.addCleanup(setattr, la, "KEEP", old)
        return random.Random(0)

    def test_light(self):
        rng = self.always()
        self.assertEqual(la.light("dominus", rng), "domin9")
        self.assertEqual(la.light("duarum", rng), "dua4")
        self.assertEqual(la.light("continet", rng), "9tinet")
        self.assertEqual(la.light("partes", rng), "Ptes")
        self.assertEqual(la.light("cursum", rng), "cursu~")
        self.assertEqual(la.light("sunt", rng), "su~t")
        self.assertEqual(la.light("totque", rng), "totq;")

    def test_medium_and_heavy(self):
        rng = self.always()
        self.assertEqual(la.medium("et", rng), "7")
        self.assertEqual(la.medium("est", rng), "E")
        self.assertEqual(la.medium("dicitur", rng), "dicit2")
        self.assertEqual(la.heavy("dominus", rng), "dn9")
        self.assertEqual(la.heavy("hierosolymitana", rng), "hie'a")

    def test_plain_is_untouched(self):
        self.assertEqual(la.shorten(["dominus", "et"], "plain", 1), ["dominus", "et"])


class Words(unittest.TestCase):
    def test_each_word_keeps_one_group(self):
        words = ["rosa", "rosae", "rosam", "stella", "stellae", "et", "in", "rosa", "et"] * 40
        for maker in wd.MAKERS:
            out = wd.make(maker, words, 1)
            code = {}
            for w, g in zip(words, out):
                self.assertEqual(code.setdefault(w, g), g)

    def test_parts_share_stem_code(self):
        words = ["rosa", "rosae", "rosam", "stella", "stellae", "et", "in", "rosa", "et"] * 40
        out = dict(zip(words, wd.parts(words, "b2", 1)))
        self.assertEqual(out["rosa"][:-1], out["rosam"][:-1])
        self.assertNotEqual(out["rosa"], out["rosam"])

    def test_cut(self):
        self.assertEqual(wd.cut("duarum"), ("du", "arum"))
        self.assertEqual(wd.cut("et"), ("et", ""))

    def test_lookalike_sees_planted_pages(self):
        # the words abc and abd share pages; abc and xyz (as common) do not
        rng = random.Random(1)
        pages = []
        for p in range(40):
            pool = ["abc", "abd"] * 6 if p % 2 == 0 else ["xyz", "uvw"] * 6
            lines = []
            for _ in range(12):
                lines.append([rng.choice(pool + ["mmm", "nnn", "ooo", "ppp"]) for _ in range(6)])
            pages.append((p, 0, lines))
        got = wd.lookalike(pages, list, shuffles=30)
        self.assertGreater(got["bins"]["6 or more lines apart"]["look-alike ratio"], 1.3)


class Fillers(unittest.TestCase):
    def test_cut(self):
        w = tuple(glyphs("qokeeedy"))
        self.assertEqual("".join(fl.cut(w, "any", "q")), "okeeedy")
        self.assertEqual("".join(fl.cut(w, "run", "e")), "qokedy")
        self.assertEqual("".join(fl.cut(w, "last", "y")), "qokeeed")
        self.assertEqual(fl.cut(w, "first", "o"), w)

    def test_planted_front_filler_is_found(self):
        rng = random.Random(2)
        stems = ["".join(rng.choice("abcdefgh") for _ in range(rng.randint(2, 5))) for _ in range(60)]
        text = [[[rng.choice(stems) for _ in range(8)] for _ in range(20)] for _ in range(10)]
        planted, truth = fl.plant(text, "front", 1)
        scores = fl.all_scores(planted)
        self.assertEqual(fl.rank_of(scores, truth)[0], 1)


class Strokes(unittest.TestCase):
    def test_maps(self):
        self.assertEqual(st.to_strokes([[["daiin"]]], st.MAP1, glyphs), [[["clciiiib"]]])
        self.assertEqual(st.to_strokes([[["daiin"]]], st.MAP2, glyphs), [[["DAiiib"]]])
        self.assertEqual(st.to_strokes([[["chol"]]], st.MAP3, glyphs), [[["cccoij"]]])

    def test_grouping_keeps_a_stroke_made_tie(self):
        # the tie is between "ends in a rising flick (r or s)" and "starts with a curve (a, o, e)"
        rng = random.Random(3)
        last, first = [], []
        for _ in range(4000):
            if rng.random() < 0.5:
                last.append(rng.choice("rs"))
                first.append(rng.choice("aoe") if rng.random() < 0.8 else rng.choice("qk"))
            else:
                last.append(rng.choice("yl"))
                first.append(rng.choice("qk") if rng.random() < 0.8 else rng.choice("aoe"))
        got = st.grouping_test(last, first, st.MAP1, tries=300)
        self.assertGreater(got["share kept"], 0.9)
        self.assertLess(got["chance as good"], 0.05)


class Order(unittest.TestCase):
    def test_planted_columns(self):
        rng = random.Random(4)
        words, w = [], "ab"
        for _ in range(6000):                      # each word starts with the sign the last one ended in
            w = w[-1] + rng.choice("abcdefgh")
            words.append(w)
        shape = [[8] * 20] * 12
        lay = od.Layout(od.plant(words, shape, "columns", 1))
        self.assertLess(lay.test("down a column, from left: signs", deals=200)["chance"], 0.01)
        self.assertGreater(lay.test("words right to left", deals=200)["chance"], 0.01)


class Place(unittest.TestCase):
    def test_ends(self):
        got = place_numbers([[["ab", "cb", "ab", "cb"]]])
        self.assertAlmostEqual(got["ends"], 1.0)          # b is always last and nothing else is


if __name__ == "__main__":
    unittest.main()
