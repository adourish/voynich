"""Check graph.json and build the outputs from it.

    python graph/build.py           check, then write index.html, overview.png and the counts in README.md
    python graph/build.py --check   check only; ends with 1 if there is a problem

graph.json is the only file to edit by hand. Needs Python 3.9 or later. numpy places the shapes on the whole map,
and matplotlib draws the picture. Without matplotlib the picture is left as it was.
"""
import argparse
import base64
import csv
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = HERE / "parts"
KINDS = {
    "question": "Questions", "idea": "Ideas", "finding": "Findings", "test": "Tests of ours",
    "maker": "Text makers and ciphers", "source": "Sources", "page": "Pages and drawings",
    "book": "Look-alike books", "dataset": "Data", "task": "Open tasks",
}
TYPES = {
    "supports", "argues against", "tests", "found by", "explains", "looks like", "repeats", "corrects", "uses",
    "still open",
}
SURE = ["well supported", "fair", "weak", "withdrawn"]
STATUS = {"ok", "failed", "withdrawn"}
FOUND_BY = {"us", "others", "us and others", "our reading of others"}
NEEDS = {
    "question": ["answer"], "idea": ["stance", "status"], "test": ["result", "tries", "rows", "status"],
    "finding": ["sure", "status", "found_by", "person_checked"], "source": ["url", "date", "read", "source_type"],
    "maker": ["status"],
}
PRIVATE = re.compile(r"[A-Za-z]:[\\/](?!/)|/c/|\\Users\\|/home/|/Users/|localhost|@\w+\.\w+", re.I)


def load(path=HERE / "graph.json"):
    return json.loads(Path(path).read_text(encoding="utf8"))


def check(g):
    """Return a list of problems, in plain words. An empty list means the data is sound."""
    bad = []
    docs = g["about"]["documents"]
    ids = Counter(n["id"] for n in g["nodes"])
    bad += [f"two things share the id {i}" for i, c in ids.items() if c > 1]
    by = {n["id"]: n for n in g["nodes"]}
    names = Counter((n["kind"], n["name"]) for n in g["nodes"])
    bad += [f"two things of the same kind share the name {k[1]}" for k, c in names.items() if c > 1]
    for n in g["nodes"]:
        i = n["id"]
        if n["kind"] not in KINDS:
            bad.append(f"{i}: unknown kind {n['kind']}")
            continue
        for key in ["name", "text", "where"] + NEEDS.get(n["kind"], []):
            if n.get(key) in (None, "") or (key == "where" and not n[key]):
                bad.append(f"{i}: {key} is missing")
        bad += [f"{i}: unknown document {w}" for w in n.get("where") or [] if w not in docs]
        if n.get("status", "ok") not in STATUS:
            bad.append(f"{i}: unknown status {n['status']}")
        if n["kind"] == "finding":
            if n.get("sure") not in SURE:
                bad.append(f"{i}: unknown 'how sure' {n.get('sure')}")
            if (n.get("sure") == "withdrawn") != (n.get("status") == "withdrawn"):
                bad.append(f"{i}: 'sure' and 'status' do not both say withdrawn")
            if n.get("found_by") not in FOUND_BY:
                bad.append(f"{i}: unknown 'found_by' {n.get('found_by')}")
            if n.get("person_checked") not in ("no", "not known", "yes"):
                bad.append(f"{i}: unknown 'person_checked' {n.get('person_checked')}")
        if n.get("url") and not re.match(r"https?://\S+$", n["url"]):
            bad.append(f"{i}: the web address does not look right")
        if n["kind"] == "test" and n.get("tries") != len(n.get("rows", [])):
            bad.append(f"{i}: the number of tries is not the number of rows")
    seen, linked, sourced, corrected = Counter(), set(), set(), set()
    for x in g["links"]:
        where = f"{x.get('from')} - {x.get('type')} - {x.get('to')}"
        ok = True
        for end in ("from", "to"):
            if x.get(end) not in by:
                bad.append(f"link {where}: unknown id {x.get(end)}")
                ok = False
        if x.get("type") not in TYPES:
            bad.append(f"link {where}: unknown type")
        if not x.get("why"):
            bad.append(f"link {where}: the reason is missing")
        if x.get("from") == x.get("to"):
            bad.append(f"link {where}: links to itself")
        seen[(x.get("from"), x.get("type"), x.get("to"))] += 1
        linked |= {x.get("from"), x.get("to")}
        if ok and x["type"] == "found by" and by[x["to"]]["kind"] in ("source", "test"):
            sourced.add(x["from"])
        if ok and x["type"] == "corrects":
            corrected.add(x["to"])
    bad += [f"link {' - '.join(map(str, k))}: is there {c} times" for k, c in seen.items() if c > 1]
    bad += [f"{i}: has no link" for i in by if i not in linked]
    bad += [f"{i}: a finding with no source" for i, n in by.items() if n["kind"] == "finding" and i not in sourced]
    rows = Counter(r for n in g["nodes"] for r in n.get("rows", []))
    bad += [f"row {r} of the list of tries is in {c} tests" for r, c in rows.items() if c > 1]
    if rows and sorted(rows) != list(range(1, max(rows) + 1)):
        bad.append("some rows of the list of tries are in no test")
    hit = PRIVATE.search(json.dumps(g, ensure_ascii=False).replace("\\\\", "\\"))
    if hit:
        bad.append(f"something private, such as a path on a computer: {hit.group(0)}")
    return bad


def warnings(g):
    """Things worth a look that do not stop the build."""
    out = []
    tried = HERE.parent / "TRIED.csv"
    if tried.exists():
        with tried.open(encoding="utf8", newline="") as f:
            total = sum(1 for _ in csv.DictReader(f))
        have = sum(len(n.get("rows", [])) for n in g["nodes"])
        if total != have:
            out.append(f"TRIED.csv has {total} rows, the map covers {have}")
    for name, path in g["about"]["documents"].items():
        if path and not (HERE / path).exists():
            out.append(f"the document {name} is not there")
    return out


def positions(g, rounds=700):
    """Place every thing so that linked things are near each other. Same data, same picture."""
    import numpy as np
    ids = [n["id"] for n in g["nodes"]]
    at = {i: k for k, i in enumerate(ids)}
    rng = np.random.default_rng(408)
    pos = rng.normal(size=(len(ids), 2)) * 200
    pos[at["q-main"]] = 0
    a = np.array([at[x["from"]] for x in g["links"]])
    b = np.array([at[x["to"]] for x in g["links"]])
    degree = np.bincount(np.concatenate([a, b]), minlength=len(ids))
    pull = 1 / np.sqrt(np.minimum(degree[a], degree[b]))
    for step in range(rounds):
        gap = pos[:, None] - pos[None]
        d2 = (gap ** 2).sum(-1) + 25
        move = (gap * (3200 / d2)[..., None]).sum(1)
        near = d2 < 34 ** 2
        move += (gap * (near * 1.5)[..., None]).sum(1)
        span = pos[b] - pos[a]
        force = span * (0.14 * pull)[:, None]
        np.add.at(move, a, force)
        np.add.at(move, b, -force)
        move -= pos * 0.022
        size = np.sqrt((move ** 2).sum(1, keepdims=True)) + 1e-9
        limit = 30 * (1 - step / rounds) + 0.5
        pos += move / size * np.minimum(size, limit)
    pos -= pos.mean(0)
    return {i: [int(round(x)), int(round(y))] for i, (x, y) in zip(ids, pos.tolist())}


def words_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def page(g):
    data = {**g, "positions": positions(g), "tries_total": sum(len(n.get("rows", [])) for n in g["nodes"])}
    data["about"] = {**g["about"], "date_words": words_date(g["about"]["date"])}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    fonts = ""
    for weight, name in ((400, "386222"), (700, "a0b5f6")):
        raw = base64.b64encode((PARTS / f"atkinson-hyperlegible-latin-{name}.woff2").read_bytes()).decode()
        fonts += ("@font-face{font-family:'Atkinson Hyperlegible';font-weight:%d;font-display:swap;"
                  "src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (weight, raw))
    read = lambda name: (PARTS / name).read_text(encoding="utf8")
    icons = json.dumps(json.loads(read("icons.json")), separators=(",", ":")).replace("</", "<\\/")
    html = read("page.html")
    for key, value in {"FONTS": fonts, "STYLEGUIDE": read("styleguide.css"), "CSS": read("page.css"), "DATA": text,
                       "ICONS": f"var ICONS = {icons};", "JS": read("page.js")}.items():
        slot = "/*{{%s}}*/" % key
        assert html.count(slot) == 1, key
        html = html.replace(slot, value)
    return html


def tally(g):
    """For each idea on the start page: how many findings count for and against it (withdrawn ones left out)."""
    by = {n["id"]: n for n in g["nodes"]}
    out = {i: [0, 0] for i, n in by.items() if n["kind"] == "idea"}
    for x in g["links"]:
        n = by[x["from"]]
        if x["to"] in out and n["kind"] == "finding" and n["sure"] != "withdrawn":
            if x["type"] == "supports":
                out[x["to"]][0] += 1
            elif x["type"] == "argues against":
                out[x["to"]][1] += 1
    return out


def counts_text(g):
    kinds = Counter(n["kind"] for n in g["nodes"])
    sure = Counter(n["sure"] for n in g["nodes"] if n["kind"] == "finding")
    types = Counter(x["type"] for x in g["links"])
    failed = sum(n.get("status") == "failed" for n in g["nodes"])
    lines = ["| What | How many |", "|---|---|"]
    lines += [f"| {word} | {kinds[k]} |" for k, word in KINDS.items()]
    lines += [f"| **All things** | **{len(g['nodes'])}** |", f"| **All links** | **{len(g['links'])}** |", ""]
    lines += ["Findings: " + ", ".join(f"{sure[s]} {s}" for s in SURE) + f". Failed ideas, tests and text makers: {failed}.", ""]
    lines += ["Links: " + ", ".join(f"{c} \"{t}\"" for t, c in types.most_common()) + "."]
    return "\n".join(lines)


def readme(g, path=HERE / "README.md"):
    text = path.read_text(encoding="utf8")
    new, n = re.subn(r"(<!-- counts -->\n).*?(<!-- end counts -->)", lambda m: m[1] + counts_text(g) + "\n" + m[2], text, flags=re.S)
    assert n == 1, "README.md has lost its counts marks"
    path.write_text(new, encoding="utf8", newline="\n")


def picture(g, path=HERE / "overview.png"):
    """The still picture. 1080 pixels wide, with words big enough to read when a phone shows it at a third of that."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib import font_manager
        from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
    except ImportError:
        print("matplotlib is not here, so overview.png was left as it was")
        return False
    have = {f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams["font.family"] = next(f for f in ("Atkinson Hyperlegible", "Verdana", "DejaVu Sans") if f in have or f == "DejaVu Sans")
    ink, dim, cyan, magenta, paper, panel = "#161823", "#50525a", "#007a80", "#b0177a", "#ffffff", "#f4f6f7"
    width = 1080
    by = {n["id"]: n for n in g["nodes"]}
    ideas = sorted((n for n in g["nodes"] if n.get("overview")), key=lambda n: n["overview"])
    count = tally(g)
    probe = plt.figure(figsize=(1, 1), dpi=100)
    draw = probe.canvas.get_renderer()

    def wide(text, size, weight):
        t = probe.text(0, 0, text, fontsize=size * 0.72, fontweight=weight)
        w = t.get_window_extent(draw).width
        t.remove()
        return w

    def wrap(text, size, room, weight="normal"):
        lines, line = [], ""
        for word in text.split():
            trial = (line + " " + word).strip()
            if line and wide(trial, size, weight) > room:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + [line]

    todo, y = [], 40                                     # (kind, x, y, ...), y grows downward

    def put(text, x, size, room, colour=ink, weight="normal", lead=1.28):
        nonlocal y
        for line in wrap(text, size, room, weight):
            todo.append(("text", x, y, line, size, colour, weight))
            y += size * lead

    put("What kind of text is the Voynich manuscript?", 40, 56, 1000, weight="bold")
    y += 10
    put("Not solved. We cannot tell a cipher from nonsense, and we do not lean either way.", 40, 38, 1000)
    y += 24
    spine = y
    for n in ideas:
        top = y
        y += 22
        put(n["name"], 104, 42, 910, weight="bold")
        put(n["stance"], 104, 34, 910, colour=dim)
        y += 8
        for word, colour, text, k in (("For", cyan, n["short_for"], 0), ("Against", magenta, n["short_against"], 1)):
            total = count[n["id"]][k]
            label = f"{word}: {total}"
            todo.append(("text", 104, y, label, 36, colour, "bold"))
            for j in range(total):
                todo.append(("dot" if k else "square", 350 + j * 30, y + 21, colour))
            y += 48
            put(text, 104, 36, 910)
            y += 8
        y += 14
        todo.insert(0, ("box", 78, top, 962, y - top, bool(n.get("status") == "failed" or n.get("untested"))))
        todo.insert(0, ("branch", 50, top + 46))
        last, y = top + 46, y + 22
    todo.insert(0, ("spine", 50, spine - 10, last))
    y += 4
    put("Squares and rings count findings, not how strong they are. A dashed box is an idea that failed our test or that nobody here has tested.", 40, 32, 1000, colour=dim)
    y += 6
    put(f"AI did this work. No person has checked it. {words_date(g['about']['date'])}.", 40, 32, 1000, colour=dim, weight="bold")
    height = int(y + 30)
    plt.close(probe)
    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100, facecolor=paper)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.axis("off")
    for item in todo:
        what, x, top = item[:3]
        if what == "text":
            ax.text(x, top, item[3], fontsize=item[4] * 0.72, color=item[5], fontweight=item[6], va="top")
        elif what == "square":
            ax.add_patch(Rectangle((x, top - 10), 20, 20, color=item[3]))
        elif what == "dot":
            ax.add_patch(Circle((x + 10, top), 9, fill=False, lw=3, ec=item[3]))
        elif what == "box":
            ax.add_patch(FancyBboxPatch((x + 10, top + 10), item[3] - 20, item[4] - 20, boxstyle="round,pad=10", fc=panel,
                                        ec=dim, lw=2, ls="--" if item[5] else "-"))
        elif what == "branch":
            ax.plot([x, 78], [top, top], color=dim, lw=3)
        elif what == "spine":
            ax.plot([x, x], [top, item[3]], color=dim, lw=3)
    fig.savefig(path, dpi=100, metadata={"Software": None})
    plt.close(fig)
    return True


def main():
    ask = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ask.add_argument("--check", action="store_true", help="check the data only")
    args = ask.parse_args()
    g = load()
    bad = check(g)
    for line in bad:
        print("Problem:", line)
    for line in warnings(g):
        print("Look at this:", line)
    if bad:
        return 1
    print(f"The data is sound: {len(g['nodes'])} things, {len(g['links'])} links.")
    if not args.check:
        (HERE / "index.html").write_text(page(g), encoding="utf8", newline="\n")
        readme(g)
        picture(g)
        print("Built index.html, overview.png and the counts in README.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
