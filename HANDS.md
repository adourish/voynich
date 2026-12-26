# Do the page spelling settings follow the scribe's hand?

Exploratory. No decoding. Open pages only, Currier B (one of the book's two writing styles).

## The short answer

**Mostly no. They follow the section of the book more than the scribe.** Two of the four settings (`-ain` or `-aiin`, and k or t) have nothing to do with which scribe wrote
the page. Pages by the same scribe differ from each other as much as pages by different scribes. One setting (one e
or two) is partly a scribe's habit, and one (ch or sh) a little.

So a page's settings are mostly something that changes from page to page inside one scribe's work. They are not
simply "who held the pen".

## Why this was checked

[PAGETAIL.md](PAGETAIL.md) found that each Currier B page leans one way on four two-way choices.
[STROKES.md](STROKES.md) showed the lean is in the ink, and that pages with narrower letters use more of the long
forms. That pointed at a scribe's habit. The transliteration carries a hand for every page, from published
handwriting research that tells five scribes apart, so the idea can be tested.

## What was measured

Currier B pages with 15 or more cases of a choice. Hands in Currier B: hand 2 (36 pages), hand 3 (23), hand 5 (5),
hand 4 (1).

1. Of all the page-to-page variation in a setting, what share lies between hands? Compared with hands dealt at
   random among the same pages, 2,000 times.
2. Inside one hand, do pages still differ more than the mix of word stems and chance would give?

Program: `src/hands_run.py`. Numbers: `results/hands.json`.

## What came out

| Setting | Share of page variation between hands | If hands were dealt at random | Chance of that | Hand 2 rate | Hand 3 rate |
|---|---|---|---|---|---|
| `-ain` / `-aiin` | 2% | 5% | 0.63 | 62% `-aiin` | 62% `-aiin` |
| k / t | 3% | 5% | 0.68 | 34% t | 33% t |
| ch / sh | 19% | 6% | 0.01 | 38% sh | 28% sh |
| one e / two e | 41% | 5% | 0.0005 | 29% two e | 45% two e |

**Inside one hand, pages still differ a great deal:**

| Setting | Hand 2: spread of page rates, against expected | Hand 3: spread, against expected |
|---|---|---|
| `-ain` / `-aiin` | 0.25 against 0.11 (z 22) | 0.16 against 0.07 (z 19) |
| k / t | 0.13 against 0.07 (z 16) | 0.07 against 0.05 (z 5) |
| ch / sh | 0.10 against 0.06 (z 8) | 0.12 against 0.05 (z 19) |
| one e / two e | 0.10 against 0.05 (z 12) | 0.09 against 0.09 (z -0.5) |

The one exception is in the last row. Hand 3 uses two e much more than hand 2, and inside hand 3 the pages do not
differ beyond chance. For that scribe, "two e" looks like a steady personal habit. For hand 2 it still moves page
by page.

## A follow-up: the two sides of a leaf (27 December 2026)

If a setting is held for a stretch of writing, pages written close together should share it. We compared page rates
for three kinds of pair in Currier B (`src/leaf_run.py`, `results/leaf.json`).

| Setting | Two sides of one leaf | Back of one leaf and front of the next | Two pages apart |
|---|---|---|---|
| `-ain` / `-aiin` | r 0.66 (25 pairs) | r 0.56 (17) | r 0.23 (38) |
| one e / two e | r 0.56 (24) | r 0.37 (18) | r 0.21 (36) |
| k / t | r 0.52 (34) | r 0.18 (21) | r 0.17 (47) |
| ch / sh | r 0.66 (34) | r 0.50 (21) | r 0.31 (47) |

All four same-leaf links are well clear of chance (shuffled pages reach them at most 3 times in 2,000). In all four
the two sides of a leaf agree most, and the likeness fades as pages get further apart.

**Reading.** A page's settings are not drawn fresh for each page. They hold over a short stretch and drift. That is
what you would expect if a setting belongs to a sitting of writing, or to a stretch of whatever was being copied.

**Cautions.** With 17 to 34 pairs, the gap between "same leaf" and "next leaf" is not itself clear of chance for any
one setting; the pattern is that all four point the same way. Pages on held-back leaves are missing, so a few "next"
pairs skip a leaf. Today's page order is the bound order, which may not be the order of writing.

## A correction: it is largely the section of the book (27 December 2026)

The leaf result above was published before this check, and this check weakens it. The book falls into sections by
its pictures (herbal, balneological, stars and so on), and each section is a run of neighbouring pages. So pages
near each other are mostly in the same section. Program: `src/section_run.py`, numbers: `results/section.json`.

| Setting | Share of page variation between sections | If sections were dealt at random | Chance of that | Between hands (same pages, same sum) |
|---|---|---|---|---|
| `-ain` / `-aiin` | 32% | 8% | 0.0015 | 6% |
| one e / two e | 46% | 8% | 0.0005 | 38% |
| k / t | 22% | 6% | 0.0045 | 6% |
| ch / sh | 37% | 6% | 0.0005 | 11% |

Section means, as the share of the second form: `-aiin` is 76% in the herbal pages, 48% in the balneological pages
and 62% in the stars pages. Two e is 21%, 30% and 43%. sh is 25%, 43% and 26%.

**With each section's mean taken out, the leaf link mostly goes:**

| Setting | Two sides of one leaf | Back of one leaf and front of the next |
|---|---|---|
| `-ain` / `-aiin` | r 0.24 (chance 0.13) | r 0.42 (0.06) |
| one e / two e | r 0.17 (0.21) | r -0.16 (0.70) |
| k / t | r 0.24 (0.08) | r 0.24 (0.16) |
| ch / sh | r 0.52 (0.002) | r -0.02 (0.52) |

Only ch / sh keeps a clear same-leaf link once section is allowed for.

**So the better summary is:**

- A good part of a page's settings (a fifth to nearly a half) goes with the **section of the book** it is in. That is
  far more than goes with the scribe for three of the four settings.
- Most of the rest (half to four fifths) still varies page by page inside a section, and we do not know why.
- "Settings hold over a leaf and drift" was too strong. Outside ch / sh, the leaf agreement is mostly the section.

Why sections differ is open. Sections have different pictures and may have different subject matter, different
sources, or have been written at different times. Nothing here says which. The shares in this table weight every
page equally, so they differ a little from the hand table above, which weights pages by their word count.

## What this means

- The page settings are **not** just scribe identity. For `-ain` / `-aiin` and k / t the two main Currier B scribes
  have the same overall rate and the same large page-to-page swing.
- A fifth to nearly a half of the variation goes with the section of the book (see the correction above).
- Something sets the rest page by page, for each scribe. A source text copied page by page with its own
  spelling, a habit that drifts through a writing session, or a deliberate choice per page would all fit. This test
  cannot tell them apart.
- The earlier lead (narrower letters go with more long forms) is not explained by hand either, since the main hands
  share the same `-aiin` rate. It may be about how cramped a given page is.

## Limits

- The hand labels are one scholar's published judgement; other scholars count the scribes differently.
- Hands 4 and 5 have too few Currier B pages to say anything.
- Hand and section of the book overlap (a hand tends to write whole sections), so "between hands" also holds some
  "between sections".
- One transliteration. Many tests have been run in this project and no correction for that is made here.

## Sources and credit

- **Hand of each page:** the five-scribe study by Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital
  Paleography and the Voynich Manuscript", *Manuscript Studies* 5(1), 2020, as carried in the transliteration file.
- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **Currier's two "languages":** Prescott Currier's 1976 observations, described at https://www.voynich.nu .
- Full list: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
