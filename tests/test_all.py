"""Run from the repository folder:  python -m unittest discover -s tests"""
import itertools
import random
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import controls as c  # noqa: E402
import loader  # noqa: E402
import make_holdout  # noqa: E402
from basic_stats import letter_entropy  # noqa: E402

SAMPLE = """#=IVTFF Eva- 2.0 M 5
# a comment
<f1r>      <! $Q=A $P=A $B=1 $I=H $L=A $H=1>
# another
<f1r.1,@P0>   <%>abc.de,f<->gh<! note>.[i:o]p
<f1r.2,+P0>   {c'h}x.@254;y<$>
<f1r.3,@Lx>   zz
<f2r>      <! $Q=A $P=C $B=2 $I=S $L=B $H=@>
<f2r.1,@P0>   <%><@H=2>aa.bb<~>cc
<f2r.2,+P0>   dd.<@H=3>ee<$>
<f2r.3,+Cc>   ff
"""
PLAIN = "the cat sat on the mat and the dog ran to the old barn by the sea".split()
SHAPE = [[4, 3], [5, 4]]


class Loader(unittest.TestCase):
    def setUp(self):
        self.pages = loader.parse(SAMPLE)

    def test_pages_and_labels(self):
        self.assertEqual([p.name for p in self.pages], ["f1r", "f2r"])
        p = self.pages[0]
        self.assertEqual((p.section, p.language, p.hand, p.leaf), ("herbal", "A", "1", "f1"))

    def test_words_gaps_and_markup(self):
        line = self.pages[0].lines[0]
        self.assertEqual(line.words, ["abc", "de", "f", "gh", "ip"])
        self.assertEqual(line.gaps, [".", ",", "-", "."])
        self.assertTrue(line.starts_paragraph and not line.ends_paragraph)
        second = self.pages[0].lines[1]
        self.assertEqual(second.words, ["c'hx", chr(0xE000 + 254) + "y"])
        self.assertTrue(second.ends_paragraph)

    def test_unsure_spaces_can_be_joined(self):
        line = loader.parse(SAMPLE, commas="join")[0].lines[0]
        self.assertEqual(line.words[:2], ["abc", "def"])
        self.assertEqual(len(line.gaps), len(line.words) - 1)

    def test_scribe_change_inside_a_page(self):
        a, b, last = self.pages[1].lines
        self.assertEqual(a.hands, ["2", "2", "2"])
        self.assertEqual(b.hands, ["2", "3"])
        self.assertEqual(last.hand, "3")
        self.assertEqual(self.pages[1].hand, "")

    def test_bad_input_stops(self):
        with self.assertRaises(ValueError):
            loader.parse(SAMPLE + "<f9r.1,@P0> aa\n")
        with self.assertRaises(ValueError):
            loader.parse(SAMPLE + "nonsense line\n")

    def test_signs(self):
        self.assertEqual(loader.glyphs("qockheeshcthy"), ["q", "o", "ckh", "e", "e", "sh", "cth", "y"])

    def test_leaves(self):
        self.assertEqual([loader.leaf_of(p) for p in ("f1r", "f102v2", "fRos", "f86v4", "f85r1")],
                         ["f1", "f102", "f85-86", "f85-86", "f85-86"])

    def test_real_file_shape(self):
        pages = loader.parse(loader.ZL.read_text(encoding="latin-1"))
        self.assertEqual(len(pages), 227)
        for p in pages:
            for line in p.lines:
                self.assertEqual(len(line.gaps), max(0, len(line.words) - 1))
                self.assertFalse(any(set(w) & set("<>[]{}.,-/ ") for w in line.words), line)


class HeldBack(unittest.TestCase):
    def test_locked_without_a_reason(self):
        for which in ("heldback", "all"):
            with self.assertRaises(PermissionError):
                loader.load(which=which)

    def test_open_pages_hold_none(self):
        held = loader.held_back_leaves()
        self.assertFalse(held & {p.leaf for p in loader.load()})

    def test_choice_can_be_repeated(self):
        pages = loader.parse(loader.ZL.read_text(encoding="latin-1"))
        self.assertEqual(set(make_holdout.choose(pages)[0]), loader.held_back_leaves())
        self.assertNotEqual(set(make_holdout.choose(pages, seed=1)[0]), loader.held_back_leaves())


class Entropy(unittest.TestCase):
    def test_known_answers(self):
        h1, h2 = letter_entropy(["abababab"])
        self.assertAlmostEqual(h1, 1.0)
        self.assertAlmostEqual(h2, 0.0)              # fully predictable
        words = ["".join(p) for p in itertools.product("abcd", repeat=6)]
        self.assertAlmostEqual(letter_entropy(["".join(words)])[1], 2.0, places=2)


class Ciphers(unittest.TestCase):
    def test_substitution(self):
        out, key = c.substitution(PLAIN, 1)
        self.assertEqual(c.decode_substitution(out, key), PLAIN)
        self.assertNotEqual(out, PLAIN)
        for a, b in zip(letter_entropy(out), letter_entropy(PLAIN)):
            self.assertAlmostEqual(a, b)             # renaming letters cannot change predictability

    def test_homophonic(self):
        out, key = c.homophonic(PLAIN, 1, signs_total=30)
        self.assertEqual(c.decode_homophonic(out, key), PLAIN)
        self.assertGreater(len({w for w, p in zip(out, PLAIN) if p == "the"}), 1)
        self.assertGreater(len(key["t"]), len(key["y"]))

    def test_verbose(self):
        for variants in (1, 2):
            out, key = c.verbose(PLAIN, 1, variants)
            self.assertEqual(c.decode_verbose(out, key), PLAIN)
            groups = [g for gs in key.values() for g in gs]
            self.assertFalse(any(a != b and b.startswith(a) for a in groups for b in groups))
        self.assertGreater(len("".join(out)), len("".join(PLAIN)))

    def test_same_seed_same_text(self):
        for make in (c.substitution, c.homophonic, c.verbose):
            self.assertEqual(make(PLAIN, 5), make(PLAIN, 5))
            self.assertNotEqual(make(PLAIN, 5)[0], make(PLAIN, 6)[0])


class Spaces(unittest.TestCase):
    def test_exact_rule(self):
        always = {("b", "a"): 1.0, ("a", "b"): 0.0, ("a", "a"): 0.0, ("b", "b"): 0.0}
        self.assertEqual(c.respace([["aab", "ab"], ["b", "ba"]], always, 1), [["aab", "ab"], ["bb", "a"]])

    def test_letters_survive_and_lines_stay_apart(self):
        lines = [["hello", "there"], ["qoke", "dy"]]
        out = c.respace(lines, c.space_table(1), 1)
        self.assertEqual(["".join(l) for l in out], ["".join(l) for l in lines])


class Nonsense(unittest.TestCase):
    def test_shape_and_seed(self):
        for make in (c.self_copy, c.table_grille):
            self.assertEqual(c.shape_of(make(SHAPE, 3)), SHAPE)
            self.assertEqual(make(SHAPE, 3), make(SHAPE, 3))
            self.assertNotEqual(make(SHAPE, 3), make(SHAPE, 4))

    def test_pure_copying_invents_nothing(self):
        text = c.self_copy([[10] * 30], 1, new=0, exact=1)
        self.assertLessEqual(len(set(c.flat(text))), 20)

    def test_change_is_one_step(self):
        rng = random.Random(1)
        for _ in range(300):
            self.assertLessEqual(abs(len(c.change_word("qokedy", rng)) - 6), 1)

    def test_grille_by_hand(self):
        table = [["a", "b", "c", "d", "e", "f"], ["g", "h", "i", "j", "k", "l"]]
        self.assertEqual(c.table_grille([[4]], 1, table, [(0, 1, 0)]), [[["ahc", "dkf", "gbi", "jel"]]])


class Shuffles(unittest.TestCase):
    def setUp(self):
        self.pages = c.pour(PLAIN, SHAPE)

    def test_what_moves_and_what_stays(self):
        same = Counter(c.flat(self.pages))
        for make in (c.shuffle_all, c.shuffle_in_page, c.shuffle_in_line):
            out = make(self.pages, 2)
            self.assertEqual(Counter(c.flat(out)), same)
            self.assertEqual(c.shape_of(out), c.shape_of(self.pages))
        for a, b in zip(c.shuffle_in_page(self.pages, 2), self.pages):
            self.assertEqual(Counter(c.flat([a])), Counter(c.flat([b])))
        for a, b in zip(c.shuffle_in_line(self.pages, 2), self.pages):
            self.assertEqual([sorted(x) for x in a], [sorted(x) for x in b])
        for a, b in zip(c.flat(c.shuffle_letters(self.pages, 2)), c.flat(self.pages)):
            self.assertEqual(sorted(a), sorted(b))

    def test_pour_stops_when_words_run_out(self):
        self.assertEqual(c.pour(["a", "b", "c"], [[2, 2], [2]]), [[["a", "b"], ["c"]]])


if __name__ == "__main__":
    unittest.main()
