"""Follow-up 8: texts for the recipe idea. New file; nothing old is changed.

    from recipes_make import recipes, entries, EntryText
    r = recipes()                  # The Forme of Cury: one dict per medieval recipe, notes and numbers cut away
    e = entries("recipes_1390")    # any text we hold as a list of entries; an entry is a list of lines of words

How the printed edition is cut (Project Gutenberg 8102, data/raw/pg8102.txt):

- Two rolls are kept. Roll 1 is the Forme of Cury itself (about 1390): from the heading "FOR TO MAKE GRONDEN
  BENES" to the line "XPLICIT" that ends the roll. Roll 2 is the older roll the editor printed after it
  ("Ancient Cookery", 1381): from that heading to "EXPLICIT DE COQUINA".
- Left out: Gutenberg's own header and licence, the editor's preface, the roll's preamble and its table of
  contents, the memorandum, the index and glossary, the addenda and the rolls of provisions.
- Inside the rolls a block of lines with no blank line in it is one paragraph. A paragraph that starts with a
  note number, such as "[1] ...", is an editor's note and is dropped. So are the Latin "incipit" and
  "explicit" lines.
- A recipe starts at a heading: words in capitals, with the recipe's number (in roll 2 two headings are in
  small letters; a short numbered paragraph ending in a stop is taken as a heading there). The heading (title and number) is
  kept apart from the body. Where the edition prints the body on the same line as the heading, the capitals
  and the number are the heading and the rest is the body.
- In the body: note marks such as "[2]" are taken out, "&" becomes "and", capitals become small letters, the
  letter thorn is kept as a letter, and everything else that is not a letter is a gap.
- Steps: the body is cut wherever the edition has a stop, comma, colon or semicolon (the roll's own points,
  as the editor printed them). A piece longer than 12 words is cut again before each "and" that has at least
  three words in front of it. Each piece is one line.

The other texts we hold get entries the same plain way: a block of lines with no blank line in it is one
entry, cleaned as in make_compare_texts.py. For Hebrew an entry is one paragraph of the source file.
"""
import html
import json
import re
import unicodedata

from loader import ROOT
from make_compare_texts import BOOKS, body

RAW = ROOT / "data/raw"
RECIPE_FILE = RAW / "pg8102.txt"
LONG_PIECE, BEFORE_AND = 12, 3
ROLLS = [(1, r"^FOR TO MAKE GRONDEN BENES", r"^\[1\]XPLICIT"),
         (2, r"^ANCIENT COOKERY\. A\.D\. 1381", r"^EXPLICIT DE COQUINA")]
NOTE = re.compile(r"\[\d+\]")
ROMAN = re.compile(r"^[IVXLC]+$")


def clean(text):
    """Lower case, accents dropped, thorn kept, everything that is not a letter becomes a gap."""
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe")
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return "".join(ch if ch.isalpha() else " " for ch in text).split()


def blocks(lines):
    out, current = [], []
    for l in list(lines) + [""]:
        if l.strip():
            current.append(l.strip())
        elif current:
            out.append(" ".join(current))
            current = []
    return out


def split_heading(paragraph):
    """Leading words in capitals (and numbers, and note marks) are the heading. Returns (heading, rest)."""
    tokens = paragraph.split()
    n = 0
    for i, tok in enumerate(tokens):
        bare = re.sub(r"[^A-Za-zþÞ]", "", NOTE.sub("", tok))
        if bare == "" or bare.isupper():
            n = i + 1
        elif bare in ("of", "in", "de", "and") and i + 1 < len(tokens) and \
                re.sub(r"[^A-Za-z]", "", tokens[i + 1]).isupper() and n == i and i > 0:
            n = i + 1
        else:
            break
    # a body may start with a one-letter capital word ("A ...") only if more capitals came before it
    return " ".join(tokens[:n]), " ".join(tokens[n:])


def pieces(body_text):
    """The body as steps: cut at the edition's points, long pieces cut again before "and"."""
    body_text = NOTE.sub(" ", body_text).replace("&", " and ").replace("_", " ")
    out = []
    for part in re.split(r"[.,:;]", body_text):
        words = clean(part)
        if not words:
            continue
        if len(words) <= LONG_PIECE:
            out.append(words)
            continue
        current = []
        for w in words:
            if w == "and" and len(current) >= BEFORE_AND:
                out.append(current)
                current = []
            current.append(w)
        if current:
            out.append(current)
    return out


def recipes():
    """Every recipe of both rolls, in order: {"roll", "title": [words], "lines": [[words], ...]}."""
    lines = RECIPE_FILE.read_text(encoding="utf-8-sig").splitlines()
    out = []
    for roll, first, last in ROLLS:
        start = next(i for i, l in enumerate(lines) if re.search(first, l))
        end = next(i for i, l in enumerate(lines) if i > start and re.search(last, l))
        current = None
        for para in blocks(lines[start:end]):
            if re.match(r"\[\d+\]", para) or re.search(r"incipi|^EXPLICIT|^ANCIENT COOKERY", para):
                continue
            heading, rest = split_heading(para)
            if roll == 2 and re.match(r"[IVXLC]+\. ", para) and len(para.split()) <= 14 and "." in para[-4:]:
                heading, rest = para, ""                  # a numbered heading printed in small letters
            if heading and (len(re.sub(r"[^A-Z]", "", heading)) > 1 or not rest):
                title = [w for w in clean(NOTE.sub(" ", heading)) if not ROMAN.match(w.upper())]
                current = {"roll": roll, "title": title, "lines": []}
                out.append(current)
            else:
                rest = para
            if rest and current is not None:
                current["lines"] += pieces(rest)
    return [r for r in out if r["lines"]]


# ---------- every text we hold, as entries ----------

def gutenberg_entries(name):
    file, first, last = BOOKS[name]
    lines = body((RAW / file).read_text(encoding="utf-8-sig").splitlines(), first, last)
    out = []
    for para in blocks(lines) if name != "finnish_1849_verse" else verse_blocks(lines):
        if isinstance(para, list):
            out.append(para)
            continue
        text = para
        if name != "latin_1753_catalogue":
            text = re.sub(r"\[[^\]]*\]", " ", text)
            text = re.sub(r"^\s*(CAP|LIBRO|CAPITOLO)\b.*$", " ", text)
        text = re.sub(r"[-¬] ", "", text)                      # words split over a line end (lines are joined)
        text = re.sub(r"['’]", " ", text)
        text = re.sub(r"\b[IVXLCDM]+\b", " ", text)
        words = [w for w in clean(text) if w.isascii()]
        if words:
            out.append([words])
    return out


def verse_blocks(lines):
    """Finnish verse: a block of printed verse lines is one entry, each verse line one line."""
    out, current = [], []
    for l in list(lines) + [""]:
        words = [w for w in clean(l.replace("'", " ")) if w.isascii()] if l.startswith("  ") else []
        if words:
            current.append(words)
        elif current and not l.strip():
            out.append(current)
            current = []
    return out


def hebrew_entries():
    chapters = json.loads((RAW / "sefaria_guide_ibn_tibbon.json").read_text(encoding="utf-8"))
    out = []

    def walk(x):
        if isinstance(x, str):
            text = html.unescape(re.sub(r"<[^>]+>", " ", x))
            text = re.sub(r"[\"'׳״“”‘’]", "", text)
            text = re.sub(r"\([^)]*\)", " ", text)
            words = [w for w in clean(text) if all("א" <= ch <= "ת" for ch in w)]
            if words:
                out.append([words])
        else:
            for y in x:
                walk(y)
    for chapter in chapters.values():
        walk(chapter)
    return out


TEXTS = ["recipes_1390", "recipes_1381", "latin_1753_catalogue", "latin_1484_travel", "italian_1350s_chronicle",
         "german_1464_building", "hebrew_1204_philosophy", "finnish_1849_verse"]
KIND = {"recipes_1390": "recipes", "recipes_1381": "recipes", "latin_1753_catalogue": "list"}


def entries(name, titles=False):
    """A text as entries: a list of entries, each a list of lines, each a list of words."""
    if name.startswith("recipes"):
        roll = 1 if name == "recipes_1390" else 2
        return [([r["title"]] if titles and r["title"] else []) + r["lines"] for r in recipes() if r["roll"] == roll]
    if name == "hebrew_1204_philosophy":
        return hebrew_entries()
    return gutenberg_entries(name)


if __name__ == "__main__":
    import statistics
    for name in TEXTS:
        e = entries(name)
        sizes = [sum(map(len, x)) for x in e]
        print(f"{name:26} {len(e):5} entries, {sum(sizes):7} words, middle entry {statistics.median(sizes):6.0f} words, "
              f"{sum(len(x) for x in e):6} lines")
