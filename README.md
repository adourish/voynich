# Voynich: code, nonsense or language?

The Voynich manuscript is a book from the early 1400s in a script nobody can read. This project asks what kind of
text it is. It doesn't try to translate it.

**This is not a solution.** We are stuck on one problem, and we'd like help.

![Where the manuscript lands](results/where-it-lands.png)

## Where we are (24 December 2026)

- It doesn't look like a plain language. Others found that before us.
- We can't tell a code from nonsense.
- We made many kinds of text to compare it with: codes, nonsense, numbers, recipes, shortened Latin and word symbols. None
  matches it on everything.
- We haven't tried to read it.

The full answer, with what failed, is in [RESULTS.md](RESULTS.md).

## The problem we're stuck on

The last sign of a word is tied to the first sign of the next word. The tie stops, or nearly stops, at the end of the line. In
Currier B, one of the book's two styles, it's stronger than in any of the five ordinary books we measured.

The stop isn't so strange: a December 2026 draft by Andreas Jäger found that medieval verse, kept in its own lines, does the
same. The strength of the tie is the harder part. Several people now say their methods make it, but by their own numbers
none fits everything. [SEARCH.md](SEARCH.md) lists them.

We took the tie apart in [TIE.md](TIE.md). It looks like at least two habits. One pair, a word ending in `y` and then a word
starting with `q`, makes nearly half of it in Currier B. It depends on what stands next to what on the page.

Measured on the page photos, the tie is about five times stronger where two words stand close together than where they stand far
apart. See [GAPS.md](GAPS.md).

What makes the tie so strong? If you know, or know who has already explained it, please open an issue.

## See it all on a map

[graph/overview.png](graph/overview.png) shows the main ideas, and what counts for and against each. The full map links over 440 things: questions,
ideas, findings, tests, sources and look-alike books, failures included. To use it, download the project and open
`graph/index.html` in a browser. [graph/README.md](graph/README.md) explains how to read it and add to it.

## Want us to test something?

Fill in [TEST-REQUEST.md](TEST-REQUEST.md). AI agents run the test, you get all the code and results, and we credit you.

## How far to trust this

AI agents planned the work, wrote the code and wrote these pages. A second AI agent repeated the main numbers with its
own code. **No person has checked the results.** It's a hobby project, and nobody here is a Voynich expert.

"New" in these pages means only that we didn't find it in our search. We may well have missed someone.

## Try it

You need Python 3.11 or later.

    pip install -r requirements.txt
    python -m unittest discover -s tests

All the tests should pass, in about a minute. To carry on the work, read [CONTRIBUTING.md](CONTRIBUTING.md).

## What we have tried

[SUMMARY.md](SUMMARY.md) is a plain list of every idea tested and where it stands.

## What's here

| File | What it is |
|---|---|
| [SUMMARY.md](SUMMARY.md) | Every idea tried, and where it stands |
| [RESULTS.md](RESULTS.md) | The answer, the tables, and what failed |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to continue the work, and what to try next |
| [PLAN.md](PLAN.md) | The steps, with predictions and pass marks written before each result |
| [KNOWN.md](KNOWN.md) | What others have found, with links |
| [SEARCH.md](SEARCH.md) | A deeper search on the tie between words |
| [graph/](graph/README.md) | A map of everything, linked together |
| [COMMUNITY.md](COMMUNITY.md) | Ideas from other people, with notes on how to test them |
| [GAPS.md](GAPS.md) | The real gaps between words, measured from the photos |
| [NUMBERS.md](NUMBERS.md) | Could it be numbers? |
| [RECIPES.md](RECIPES.md) | Could it be recipes? |
| [IDEAS.md](IDEAS.md) | Five more ideas: shortened Latin, word symbols, fillers, pen strokes, reading order |
| [LINESTARTS.md](LINESTARTS.md) | Why a line avoids the first sign of the line above |
| [PERIOD.md](PERIOD.md) | Looking at the whole text at once for a repeating key |
| [TIE.md](TIE.md) | What makes the tie between words |
| [IMAGES.md](IMAGES.md) | Are the drawings a key, and do they turn up in other books? |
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
