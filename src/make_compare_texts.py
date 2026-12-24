"""Clean the raw downloads into plain word lists: data/compare/<name>.txt, wrapped for reading.

<name>.txt        the comparison text, about as long as the manuscript (38,000 words or all there is)
<name>.train.txt  the rest of the same book, for teaching a solver what the language looks like
"""
import html
import json
import re
import textwrap
import unicodedata

from loader import ROOT

RAW, OUT = ROOT / "data/raw", ROOT / "data/compare"
LENGTH = 38000

# name: (file, first line of the body, first line after the body)
BOOKS = {
    "latin_1484_travel": ("pg58528.txt", r"^EVAGATORIUM hoc DUAS", r"^\*\*\* END OF"),
    "italian_1350s_chronicle": ("pg69898.txt", r"^LIBRO PRIMO", r"^TAVOLA DEI CAPITOLI"),
    "german_1464_building": ("pg48689.txt", r"^\[1\^b\] Umb sant Endres", r"^WORTVERZEICHNIS"),
    "finnish_1849_verse": ("pg7000.txt", r"^  Mieleni minun tekevi,", r"^\*\*\* END OF"),
    "latin_1753_catalogue": ("pg20771.txt", r"^\[_Indica\._\]", r"SOURCES$"),
}


def letters_only(text):
    """Lower case, accents dropped, everything that is not a letter becomes a gap."""
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe")
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return "".join(c if c.isalpha() else " " for c in text).split()


def body(lines, first, last):
    start = next(i for i, l in enumerate(lines) if re.search(first, l))
    end = next(i for i, l in enumerate(lines) if i > start and re.search(last, l))
    return lines[start:end]


def gutenberg(name):
    file, first, last = BOOKS[name]
    text = "\n".join(body((RAW / file).read_text(encoding="utf-8-sig").splitlines(), first, last))
    if name != "latin_1753_catalogue":                 # there, brackets hold plant names
        text = re.sub(r"\[[^\]]*\]", " ", text)        # editor's notes and page numbers
        text = re.sub(r"^\s*(CAP|LIBRO|CAPITOLO)\b.*$", " ", text, flags=re.M)
    text = re.sub(r"[-¬]\n\s*", "", text)          # words split over a line end
    text = re.sub(r"['’]", " ", text)
    text = re.sub(r"\b[IVXLCDM]+\b", " ", text)           # Roman numerals (capitals only: "il" is a word)
    return [w for w in letters_only(text) if w.isascii()]


def hebrew():
    chapters = json.loads((RAW / "sefaria_guide_ibn_tibbon.json").read_text(encoding="utf-8"))

    def flat(x):
        return x if isinstance(x, str) else " ".join(flat(y) for y in x)
    text = html.unescape(re.sub(r"<[^>]+>", " ", " ".join(flat(c) for c in chapters.values())))
    text = re.sub(r"[\"'׳״“”‘’]", "", text)
    text = re.sub(r"\([^)]*\)", " ", text)               # Bible references
    return [w for w in letters_only(text) if all("א" <= c <= "ת" for c in w)]


def write(path, words):
    path.write_text(textwrap.fill(" ".join(words), 100, break_long_words=False) + "\n",
                    encoding="utf-8", newline="\n")


def read(name):
    return (OUT / f"{name}.txt").read_text(encoding="utf-8").split()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name in [*BOOKS, "hebrew_1204_philosophy"]:
        words = hebrew() if name.startswith("hebrew") else gutenberg(name)
        test, rest = words[:LENGTH], words[LENGTH:LENGTH + 120000]
        write(OUT / f"{name}.txt", test)
        if rest:
            write(OUT / f"{name}.train.txt", rest)
        print(f"{name:26} {len(test):6} words, {len(set(test)):6} different, "
              f"{len(set(''.join(test))):3} letters, {len(rest):6} kept for training")
        print("    ", " ".join(test[:14]), "...", " ".join(test[-10:]))
