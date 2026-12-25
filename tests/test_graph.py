"""Checks on the map in graph/. Run from the repository folder:  python -m unittest tests.test_graph"""
import copy
import json
import re
import sys
import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRAPH = ROOT / "graph"
sys.path.insert(0, str(GRAPH))

import build  # noqa: E402

try:
    import numpy  # noqa: F401
except ImportError:
    numpy = None


class Data(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = build.load()
        cls.by = {n["id"]: n for n in cls.g["nodes"]}

    def broken(self, change):
        g = copy.deepcopy(self.g)
        change(g)
        return " | ".join(build.check(g))

    def test_the_data_is_sound(self):
        self.assertEqual(build.check(self.g), [])

    def test_every_kind_is_there(self):
        self.assertEqual({n["kind"] for n in self.g["nodes"]}, set(build.KINDS))

    def test_every_kind_of_link_is_there(self):
        self.assertEqual({x["type"] for x in self.g["links"]}, build.TYPES)

    def test_unknown_id_is_caught(self):
        self.assertIn("unknown id nowhere", self.broken(lambda g: g["links"][0].update({"to": "nowhere"})))

    def test_orphan_is_caught(self):
        self.assertIn("new: has no link", self.broken(lambda g: g["nodes"].append(
            {"id": "new", "kind": "page", "name": "n", "text": "t", "where": ["PLAN.md"]})))

    def test_missing_source_is_caught(self):
        def change(g):
            g["links"] = [x for x in g["links"] if not (x["from"] == "f-letters" and x["type"] == "found by")]
        self.assertIn("f-letters: a finding with no source", self.broken(change))

    def test_double_link_is_caught(self):
        self.assertIn("is there 2 times", self.broken(lambda g: g["links"].append(dict(g["links"][0]))))

    def test_missing_reason_is_caught(self):
        self.assertIn("the reason is missing", self.broken(lambda g: g["links"][0].update({"why": ""})))

    def test_a_path_on_a_computer_is_caught(self):
        self.assertIn("private", self.broken(lambda g: g["nodes"][0].update({"text": "see C:" + "\\" + "work"})))

    def test_a_row_counted_twice_is_caught(self):
        def change(g):
            t = [n for n in g["nodes"] if n["kind"] == "test" and n["rows"]]
            t[0]["rows"].append(t[1]["rows"][0])
            t[0]["tries"] += 1
        self.assertIn("is in 2 tests", self.broken(change))

    def test_withdrawn_findings_say_what_replaced_them(self):
        corrected = {x["to"] for x in self.g["links"] if x["type"] == "corrects"}
        for n in self.g["nodes"]:
            if n["kind"] == "finding" and n["sure"] == "withdrawn":
                self.assertIn(n["id"], corrected, n["id"])

    def test_disagreements_are_marked_and_linked(self):
        for i in ("f-lineend-fifth", "f-lineend-second", "f-picked", "f-flex"):
            self.assertTrue(self.by[i].get("unsettled"), i)
        links = {(x["from"], x["type"], x["to"]) for x in self.g["links"]}
        self.assertIn(("f-lineend-fifth", "corrects", "f-lineend-gone"), links)
        self.assertIn(("f-lineend-second", "argues against", "f-lineend-fifth"), links)
        self.assertIn(("f-flex", "argues against", "f-picked"), links)

    def test_numbers_idea_is_marked_untested(self):
        self.assertTrue(self.by["i-numbers"].get("untested"))

    def test_held_back_pages_are_marked(self):
        held = json.loads((ROOT / "data" / "holdout.json").read_text(encoding="utf8"))["pages"]
        for n in self.g["nodes"]:
            if n["kind"] == "page":
                m = re.match(r"Pages? (f\d+[rv]\d?)", n["name"])
                if m:
                    self.assertEqual(bool(n.get("held_back")), m[1] in held, n["name"])


class Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = build.load()
        cls.html = (GRAPH / "index.html").read_text(encoding="utf8")
        cls.data = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', cls.html, re.S)[1])

    def test_the_page_holds_the_same_data(self):
        self.assertEqual(self.data["nodes"], self.g["nodes"], "run python graph/build.py")
        self.assertEqual(self.data["links"], self.g["links"], "run python graph/build.py")
        self.assertEqual(set(self.data["positions"]), {n["id"] for n in self.g["nodes"]})

    def test_the_page_was_built_from_the_parts(self):
        for name in ("page.js", "page.css", "styleguide.css"):
            self.assertIn((GRAPH / "parts" / name).read_text(encoding="utf8"), self.html, "run python graph/build.py")

    def test_the_page_asks_for_no_other_file(self):
        found = []

        class Look(HTMLParser):
            def handle_starttag(self, tag, attrs):
                a = dict(attrs)
                if tag in ("script", "img", "iframe", "source", "video", "audio") and "src" in a:
                    found.append(a["src"])
                if tag == "link":
                    found.append(a["href"])
        Look().feed(self.html)
        self.assertEqual([f for f in found if not f.startswith("data:")], [])
        self.assertNotRegex(self.html, r"@import|fetch\(|XMLHttpRequest|url\((?!data:)")
        self.assertIn("default-src 'none'", self.html)

    def test_nothing_private_in_what_is_published(self):
        for name in ("index.html", "graph.json", "README.md", "build.py", "parts/page.js", "parts/page.css",
                     "parts/page.html", "parts/styleguide.css"):
            text = (GRAPH / name).read_text(encoding="utf8")
            self.assertNotRegex(text, r"(?i)\b[a-z]:\\(users|projects)|/c/projects|laptop|the owner", name)

    def test_counts_in_the_readme(self):
        self.assertIn(build.counts_text(self.g), (GRAPH / "README.md").read_text(encoding="utf8"))

    def test_the_picture_is_there(self):
        self.assertEqual((GRAPH / "overview.png").read_bytes()[:4], b"\x89PNG")

    @unittest.skipUnless(numpy, "needs numpy")
    def test_shapes_do_not_sit_on_each_other(self):
        spots = Counter(map(tuple, self.data["positions"].values()))
        self.assertEqual([s for s, c in spots.items() if c > 1], [])


if __name__ == "__main__":
    unittest.main()
