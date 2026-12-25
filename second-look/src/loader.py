"""Read an IVTFF transliteration file into pages, lines and words.

    from loader import load
    pages = load()                      # Zandbergen-Landini file, OPEN pages only
    for page in pages:
        for line in page.lines:
            line.words                  # list of EVA words

Held-back pages are left out unless they are asked for with a written reason,
and every such request is added to logs/heldback_access.log.

Format: https://www.voynich.nu/software/ivtt/IVTFF_format.pdf (version 2.0).
"""
import datetime
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent    # the main folder, which holds the texts
ZL = ROOT / "data/transliteration/ZL3b-n.txt"
IT = ROOT / "data/transliteration/IT2a-n.txt"
HOLDOUT = ROOT / "data/holdout.json"
ACCESS_LOG = ROOT / "logs/heldback_access.log"

SECTIONS = {"H": "herbal", "A": "astronomical", "C": "cosmological", "Z": "zodiac",
            "B": "balneological", "P": "pharmaceutical", "S": "stars", "T": "text only"}

HEADER = re.compile(r"^<(f\w+)>\s*(?:<!\s*(.*?)\s*>)?\s*$")
LOCUS = re.compile(r"^<(f\w+)\.(\w+),(.)([A-Z][a-z0-9])(?:;\w)?>\s*(.*)$")
RARE = re.compile(r"@(\d{3});")

# EVA letter groups that are usually one written sign.
GLYPH = re.compile(r"cth|ckh|cph|cfh|ch|sh|.", re.S)


@dataclass
class Line:
    page: str
    number: str
    kind: str            # P0, L0, Cc ... first letter: P paragraph, L label, C circle, R radius
    words: list
    gaps: list           # gap after each word but the last: "." sure, "," unsure, "-" drawing
    section: str
    language: str        # Currier "A", "B" or "" when the file gives none
    hand: str            # scribe 1-5 (Davis), "" if none
    starts_paragraph: bool = False
    ends_paragraph: bool = False
    hands: list = field(default_factory=list)  # one per word; differs only on f115r


@dataclass
class Page:
    name: str
    leaf: str
    quire: str
    bifolio: str
    section: str
    language: str
    hand: str
    lines: list = field(default_factory=list)

    def words(self):
        return [w for line in self.lines for w in line.words]


def leaf_of(page_name):
    """The physical sheet: f1r and f1v are leaf f1; the big foldout f85/f86/fRos is one sheet."""
    if page_name == "fRos" or re.match(r"f8[56]\D", page_name):
        return "f85-86"
    return re.match(r"f\d+", page_name).group()


def glyphs(word):
    """Split an EVA word into signs, taking ch, sh, cth, ckh, cph and cfh as one sign each."""
    return GLYPH.findall(word)


def parse_text(raw, commas="split"):
    """One line of transliteration -> (words, gaps, tags).

    tags is a list of (word index, variable, value) for text tags such as <@H=2>.
    commas: "split" treats an unsure space as a space, "join" ignores it.
    """
    text = re.sub(r"<!.*?>", "", raw)
    text = text.replace("<%>", "").replace("<$>", "")
    text = re.sub(r"<[-~]>", "-", text)
    text = re.sub(r"\[([^\]:]*)(?::[^\]]*)?\]", r"\1", text)      # first reading wins
    text = text.replace("{", "").replace("}", "")
    text = RARE.sub(lambda m: chr(0xE000 + int(m.group(1))), text)  # one rare sign = one character
    if commas == "join":
        text = text.replace(",", "")
    elif commas != "split":
        raise ValueError("commas must be 'split' or 'join'")
    words, gaps, tags = [], [], []
    current, pending = "", None
    for piece in re.findall(r"<@[A-Z]=.>|.", text):
        if piece.startswith("<@"):
            tags.append((len(words) + bool(current), piece[2], piece[4]))
        elif piece in ".,-":
            if current:
                words.append(current)
                current = ""
                pending = piece
            elif piece == "-" and words:
                pending = "-"
        elif piece.isspace():
            continue
        elif piece in "<>[]/":
            raise ValueError(f"markup not understood: {piece!r} in {raw!r}")
        else:
            if not current and words:
                gaps.append(pending or ".")
            current += piece
    if current:
        words.append(current)
    return words, gaps, tags


def parse(text, commas="split"):
    """Whole file text -> list of Page, in file order, nothing left out."""
    pages, state = [], {}
    for n, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        header = HEADER.match(raw)
        if header:
            state = dict(re.findall(r"\$([A-Z])=(\S)", header.group(2) or ""))
            name = header.group(1)
            pages.append(Page(name, leaf_of(name), state.get("Q", ""), state.get("B", ""),
                              SECTIONS.get(state.get("I"), ""), state.get("L", ""),
                              state.get("H", "").replace("@", "")))
            continue
        locus = LOCUS.match(raw)
        if not locus:
            raise ValueError(f"line {n} not understood: {raw[:80]!r}")
        page_name, number, _, kind, body = locus.groups()
        page = pages[-1]
        if page.name != page_name:
            raise ValueError(f"line {n}: {page_name} found under header {page.name}")
        words, gaps, tags = parse_text(body, commas)
        hands = []
        for i in range(len(words)):
            for at, var, value in tags:
                if at == i:
                    state[var] = value
            hands.append(state.get("H", "").replace("@", ""))
        for at, var, value in tags:            # tag after the last word
            if at >= len(words):
                state[var] = value
        page.lines.append(Line(page_name, number, kind, words, gaps, page.section, page.language,
                               hands[0] if hands else page.hand,
                               "<%>" in body, "<$>" in body, hands))
    return pages


def held_back_leaves():
    return set(json.loads(HOLDOUT.read_text(encoding="utf-8"))["leaves"])


def load(path=ZL, commas="split", which="open", reason=None, extras=False):
    """Load pages.

    which: "open" (default), "heldback" or "all". The last two need a reason, which is logged.
    extras: keep writing that is not the manuscript's own (type Lx and page f116v).
    """
    pages = parse(Path(path).read_text(encoding="latin-1"), commas)
    if not extras:
        pages = [p for p in pages if p.name != "f116v"]
        for p in pages:
            p.lines = [line for line in p.lines if line.kind != "Lx"]
    if which == "open":
        held = held_back_leaves()
        return [p for p in pages if p.leaf not in held]
    if which not in ("heldback", "all"):
        raise ValueError("which must be 'open', 'heldback' or 'all'")
    if not reason or len(reason) < 15:
        raise PermissionError("Held-back pages need a written reason. Read HANDOFF.md first.")
    ACCESS_LOG.parent.mkdir(exist_ok=True)
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    with ACCESS_LOG.open("a", encoding="utf-8", newline="\n") as log:
        log.write(f"{stamp}\t{which}\t{Path(path).name}\t{reason}\n")
    if which == "all":
        return pages
    held = held_back_leaves()
    return [p for p in pages if p.leaf in held]


def layout(pages, kinds="P"):
    """Words per line, page by page: the empty shape that control texts are poured into."""
    shape = [[len(l.words) for l in p.lines if l.kind[0] in kinds and l.words] for p in pages]
    return [page for page in shape if page]
