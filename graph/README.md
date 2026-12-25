# A map of what we know about the Voynich manuscript

The Voynich manuscript is a book from the early 1400s in a script nobody can read. This folder holds a linked map of
the questions, the ideas about it, what was measured, who measured it, and what is still to be done.

**It is not solved.** We cannot tell a cipher (a real text turned into other signs by a rule) from nonsense, and we do
not lean either way. AI did this work, and no person has checked it.

<img src="overview.png" width="420" alt="The main question, ten ideas, and what counts for and against each">

## Open it

Open `index.html` in a browser. It is one file, needs no internet and sends nothing anywhere. It works on a phone.

- **Start** shows the main question and ten ideas. Press one to open it.
- **Map** shows one thing and everything it links to. Press a neighbour to move there. "Whole map" shows it all at once.
- **List** holds the same things in words, with search and filters. "Write it all out" shows every detail and link.
- **Settings** has colours, text size and spacing.

## How to read it

Each thing has a shape. A question is a circle, an idea a six-sided block, a finding a diamond. The start page has the
full key.

How sure a finding is:

| Word | What it means |
|---|---|
| Well supported | Seen in more than one check, or by more than one group |
| Fair | One decent measurement, or one source |
| Weak | A hint, a rough check, or a source we hardly read |
| Withdrawn | We or its author no longer stand by it. It stays on the map, clearly marked |

These ratings are our own judgement. Researchers' findings are given as they reported them. We did not rerun their
numbers. Where we counted the same thing ourselves, that is a finding of its own, linked with "repeats".

"For" and "against" count findings. They do not show how strong each one is.

"Unsettled" means that two answers stand side by side. Two examples: whether anything of the tie between words crosses a
line end, and whether words are picked or changed to fit.

## What is in it

<!-- counts -->
| What | How many |
|---|---|
| Questions | 12 |
| Ideas | 25 |
| Findings | 164 |
| Tests of ours | 25 |
| Text makers and ciphers | 28 |
| Sources | 94 |
| Pages and drawings | 37 |
| Look-alike books | 19 |
| Data | 21 |
| Open tasks | 21 |
| **All things** | **446** |
| **All links** | **835** |

Findings: 34 well supported, 95 fair, 25 weak, 10 withdrawn. Failed ideas, tests and text makers: 25.

Links: 287 "found by", 148 "uses", 106 "explains", 81 "argues against", 75 "tests", 51 "supports", 30 "repeats", 21 "still open", 20 "looks like", 16 "corrects".
<!-- end counts -->

Pages kept back for the last test: the map names the drawing on them, and never their words.

## How to add to it

1. Edit `graph.json`. It is the only file to change by hand. Each thing and each link is on its own line.
2. Give a new thing an `id`, a `kind`, a short `name`, one plain sentence as `text`, and `where` it is written down.
3. Link it. A link has `from`, `type`, `to`, and a short `why`. Read it as a sentence: *finding* supports *idea*.
4. A finding also needs `sure`, `status`, `found_by`, `person_checked`, and a "found by" link to a source or a test.
5. When something turns out wrong, don't delete it. Mark it `withdrawn` and link the new finding to it with "corrects".
6. Run these from the repository folder:

       python graph/build.py
       python -m unittest tests.test_graph

`build.py` stops if an id is unknown, a thing has no link, a finding has no source, or a link is there twice. If all is
well it writes `index.html`, `overview.png` and the counts above. It needs numpy, and matplotlib for the picture.

The kinds of link are: supports, argues against, tests, found by, explains, looks like, repeats, corrects, uses, and
still open.

## Files

| File | What it is |
|---|---|
| `graph.json` | The map itself |
| `build.py` | Checks the map and builds the rest |
| `index.html`, `overview.png` | Built. Do not edit |
| `parts/` | The page's layout, style, icons and typeface |

The typeface is Atkinson Hyperlegible (SIL Open Font License, `parts/OFL.txt`). The icons are from Lucide (ISC licence,
`parts/LICENSE-lucide.txt`).
