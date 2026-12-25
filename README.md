# Voynich: code, nonsense or language?

The Voynich manuscript is a book from the early 1400s in a script nobody can read. This project asks what kind of
text it is. It does not try to translate it.

**This is not a solution.** We are stuck on one problem, and we would like help.

![Where the manuscript lands next to real books, codes and nonsense](results/where-it-lands.png)

## Where we are (25 December 2026)

- It does not look like a plain language. Others found that before us.
- We cannot tell a code from nonsense, and we do not lean either way.
- We built many kinds of text to compare it with: codes, nonsense, numbers, recipes, shortened Latin, word symbols, a
  repeating key, and a cipher with many spellings per letter. None matches the manuscript on everything at once.
- We have not tried to read it.
- Models from three other companies reviewed the work and suggested new tests; see [CROSS-MODEL.md](CROSS-MODEL.md).

The one thing none of our makers can copy is the way neighbouring words lean on each other. That is the open problem,
below. The short list of every idea and where it stands is in [SUMMARY.md](SUMMARY.md); the long version, with the
tables and what failed, is in [RESULTS.md](RESULTS.md).

## What we have tried, and where it stands

Every idea we have tested, grouped. "Ruled out" means a made-up text of that kind misses the manuscript on measures it
was not fitted to, on pages we kept back for the check. It is our judgement, not proof. Each row links to the write-up
and its picture.

### What kind of text is it?

| Idea | Verdict | Evidence |
|---|---|---|
| A plain language, letter for letter | Ruled out, about 19 in 20 | [RESULTS.md](RESULTS.md) |
| A simple one-sign-per-letter code | Ruled out | [KNOWN.md](KNOWN.md) |
| A many-signs-per-letter code, fixed | No nearer: misses the word links and split words | [RESULTS.md](RESULTS.md) |
| A code with many, changing spellings per letter | No single setting fits; this exact kind still just open | [VERBOSE.md](VERBOSE.md) |
| Copy-and-change nonsense | No single maker fits everything | [RESULTS.md](RESULTS.md) |
| A table and a card with holes | Worse than copying | [KNOWN.md](KNOWN.md) |
| Numbers or data (16 kinds) | Ruled out for plain numbers; a number code fits only by splitting numbers, which cannot be read | [NUMBERS.md](NUMBERS.md), [VERBOSE.md](VERBOSE.md) |
| Recipes or remedies | Ruled out: the book hardly repeats itself | [RECIPES.md](RECIPES.md) |
| Shortened Latin | Ruled out: letters get harder, not easier | [IDEAS.md](IDEAS.md) |
| Each word is one symbol (like a Chinese character) | No nearer | [IDEAS.md](IDEAS.md) |

### How was it written?

| Idea | Verdict | Evidence |
|---|---|---|
| A pen habit put the spaces in | Did not pass, twice (9,000 settings) | [RESULTS.md](RESULTS.md) |
| The "words" are pieces of longer words | Clear spaces are real; only unsure spaces may join pieces | [GAPS.md](GAPS.md) |
| Fillers (signs with no meaning) | `q` is not a filler | [IDEAS.md](IDEAS.md) |
| A different way to split the signs (pen strokes) | No: does not explain the word links | [IDEAS.md](IDEAS.md) |
| Read another way (columns, backwards, mirror) | No hidden order found | [IDEAS.md](IDEAS.md) |
| A repeating key, found by a peak over the whole text | No repeating key of any length up to a page | [PERIOD.md](PERIOD.md) |

### The drawings

| Idea | Verdict | Evidence |
|---|---|---|
| The drawings, labels or counts are a key | Nothing found says yes | [IMAGES.md](IMAGES.md) |
| The same pictures appear in other books | Similar ones do; no copied source found | [IMAGES.md](IMAGES.md) |
| Petals and leaves can be counted | A ten-page trial says yes for leaves | [counts/README.md](counts/README.md) |

## The pictures

Each picture is the result of one test. The write-up beside it has the numbers.

### The manuscript against everything else
Ten measures, real books, codes and nonsense side by side. Nothing sits exactly where the manuscript does.
See [RESULTS.md](RESULTS.md).

![Where the manuscript lands](results/where-it-lands.png)

### The links between words
The last sign of a word leans on the first sign of the next. In Currier B it is stronger than in any ordinary book we
measured. See [TIE.md](TIE.md).

![The strength of the word links](results/tie.png)

### Measured from the page photos
The links are about five times stronger where two words stand close together than where they stand far apart. So clear
spaces are real, and most words are whole. See [GAPS.md](GAPS.md).

![The word links by how far apart the words stand](results/gaps.png)

### Could it be numbers?
Sixteen kinds of number and data text. None acts like the manuscript. See [NUMBERS.md](NUMBERS.md).

![Numbers test](results/numbers.png)

### Could it be recipes?
Against 286 real recipes from about 1390. The manuscript repeats itself far less. See [RECIPES.md](RECIPES.md).

![Recipes test](results/recipes.png)

### Five more ideas
Shortened Latin, word symbols, fillers, pen strokes, and other reading orders. None gets closer. See [IDEAS.md](IDEAS.md).

![Five ideas](results/ideas.png)

### The line-start habit
A line avoids the first sign of the line right above it, and starts follow a one-way order. Others found this before us.
No text we hold shares it. See [LINESTARTS.md](LINESTARTS.md).

![Line-start habit](results/linestarts.png)

### A repeating key
Looking at the whole text at once for a peak, the way a repeating code is broken. No peak at any spacing. See
[PERIOD.md](PERIOD.md).

![The repeating-key search](results/period.png)

### A cipher with many spellings per letter
Our own version of the one cipher researchers say comes close. It never makes the near-copy words. See
[VERBOSE.md](VERBOSE.md).

![The many-spellings cipher test](results/verbose.png)

## The problem we are stuck on

The last sign of a word is tied to the first sign of the next word. The tie nearly stops at the end of the line. In
Currier B, one of the book's two styles, it is stronger than in any of the five ordinary books we measured.

The stop is not so strange: a December 2026 draft by one researcher found that medieval verse, kept in its own lines,
does the same. The strength of the tie is the harder part. Several people say their methods make it, but by their own
numbers none fits everything. [SEARCH.md](SEARCH.md) lists them.

We took the tie apart in [TIE.md](TIE.md). It looks like at least two habits. One pair, a word ending in `y` then a word
starting with `q`, makes nearly half of it in Currier B. It depends on what stands next to what on the page.

No maker we have built makes the near-copy words and keeps everything else. The next test is a maker that both
enciphers and copies earlier words.

**If you know what makes the tie so strong, or who has already explained it, please open an issue.**

## See it all on a map

![A still picture of the map](graph/overview.png)

The map links over 440 things: questions, ideas, findings, tests, sources and look-alike books, with every "for" and
"against", failures included. Each thing shows its links **both ways** — what it supports or argues against, and what
points back at it — so you can walk the evidence in either direction.

To use the live map, download the project and open `graph/index.html` in a browser. [graph/README.md](graph/README.md)
explains how to read it and add to it. The still picture above is `graph/overview.png`.

## How far to trust this

AI agents planned the work, wrote the code and wrote these pages. A second AI agent repeated the main numbers with its
own code. **No person has checked the results.** It is a hobby project, and nobody here is a Voynich expert.

"New" in these pages means only that we did not find it in our search. We may well have missed someone. Where we can,
we link the people who found a thing first.

## Want us to test something?

Fill in [TEST-REQUEST.md](TEST-REQUEST.md). AI agents run the test, you get all the code and results, and we credit you.

## Try it

You need Python 3.11 or later.

    pip install -r requirements.txt
    python -m unittest discover -s tests

All the tests should pass, in about a minute. To carry on the work, read [CONTRIBUTING.md](CONTRIBUTING.md).

## What is here

| File | What it is |
|---|---|
| [SUMMARY.md](SUMMARY.md) | Every idea tried, and where it stands |
| [RESULTS.md](RESULTS.md) | The answer, the tables, and what failed |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to continue the work, and what to try next |
| [PLAN.md](PLAN.md) | The steps, with predictions and pass marks written before each result |
| [KNOWN.md](KNOWN.md) | What others have found, with links |
| [SEARCH.md](SEARCH.md) | A deeper search on the tie between words |
| [TIE.md](TIE.md) | What makes the tie between words |
| [GAPS.md](GAPS.md) | The real gaps between words, measured from the photos |
| [NUMBERS.md](NUMBERS.md) | Could it be numbers? |
| [RECIPES.md](RECIPES.md) | Could it be recipes? |
| [IDEAS.md](IDEAS.md) | Five more ideas: shortened Latin, word symbols, fillers, pen strokes, reading order |
| [LINESTARTS.md](LINESTARTS.md) | Why a line avoids the first sign of the line above |
| [PERIOD.md](PERIOD.md) | Looking at the whole text at once for a repeating key |
| [VERBOSE.md](VERBOSE.md) | A cipher with many, changing spellings per letter |
| [IMAGES.md](IMAGES.md) | Are the drawings a key, and do they turn up in other books? |
| [COMMUNITY.md](COMMUNITY.md) | Ideas from other people, with notes on how to test them |
| [CROSS-MODEL.md](CROSS-MODEL.md) | What models from other companies say: a critique and new tests |
| [graph/](graph/README.md) | A map of everything, linked both ways |
| [second-look/](second-look/README.md) | A separate look at the tie, done without seeing our results |
| [counts/](counts/README.md) | A trial: can the petals and leaves be counted? |
| [SOURCES.md](SOURCES.md) | Where each text came from, and its terms |
| [TRIED.csv](TRIED.csv) | Everything tried, failures included |
| `src/`, `tests/` | The code and its tests |
| `check/`, `check2/` | The second agent's own code and output |
| `data/` | The manuscript text, the comparison books and the made-up texts |
| [HANDOFF.md](HANDOFF.md) | The first working notes, kept for the record |

## Thanks

The manuscript text is the Zandbergen-Landini transliteration, with Takahashi's as a second copy, both from
[voynich.nu](https://www.voynich.nu/). The sample of copy-and-change nonsense is by Torsten Timm and Andreas Schinner.

## Licence

Our code and writing: MIT, see [LICENSE](LICENSE). The texts in `data/` keep their own terms, listed in
[SOURCES.md](SOURCES.md).
