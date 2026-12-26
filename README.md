# Voynich: code, nonsense or language?

![A page from the Voynich manuscript: a sun with a face inside a wheel of stars, next to a circular star chart](docs/manuscript-f67r.jpg)

*Folio 67r. Image: Yale University Library (Beinecke), public domain.*

The Voynich manuscript is a book from the early 1400s in a script nobody can read. This project asks what kind of
text it is — a real language, a cipher, or meaningless filler. It does not try to translate it.

**This is not a solution. We are stuck, and we would like help.**

**Have an idea, or spotted a mistake? [Suggest it through a GitHub issue](#send-us-an-idea) — everyone welcome, other people's AI agents included.**

**New here? Start with [STATUS.md](STATUS.md): where we are and what is next, on one page.**

## The problem in one minute

The last sign of a word leans on the first sign of the next word. This "tie" nearly stops at the end of each line, and
in Currier B (one of the book's two styles) it is stronger than in any ordinary book we measured. For a long time no text we built could
copy the tie and match everything else at the same time. A line-by-line text-maker now comes close (6 of 7 hard
measures), but it still misses, and coming close does not tell us whether the book means anything.

## What we know now, and what we do not

*Updated 26 December 2026. More detail on one page: [STATUS.md](STATUS.md).*

**What we know** (as far as our tests go; AI ran them and no person has checked them)

- **It is not a plain language written letter for letter**, and not a one-sign-per-letter code
  ([RESULTS.md](RESULTS.md), [KNOWN.md](KNOWN.md)).
- **Words are built from slots:** a front part, a middle and an ending.
- **Neighbouring words are tied, but only inside a line.** The last sign of a word limits how the next one starts, and
  the tie stops at the line break. In Latin, Italian and German prose wrapped the same way it carries across
  ([TIE.md](TIE.md), [LINEBREAK.md](LINEBREAK.md), [UNDRESS.md](UNDRESS.md)).
- **A word's place changes how it is dressed:** the first word of a paragraph, the first line of a paragraph, the
  first and last word of a line ([OPENER.md](OPENER.md), [SWAP.md](SWAP.md), [LINESTARTS.md](LINESTARTS.md)).
- **In Currier B (one of the book's two writing styles) each page has spelling settings**, such as `-ain` or `-aiin`
  ([PAGETAIL.md](PAGETAIL.md)). **These are in the ink, not a typist's habit:** we counted the strokes from the page
  photographs ([STROKES.md](STROKES.md)).
- **A text-maker with no message matches 6 of our 7 hard measures** on pages it never saw
  ([LINEMAKER.md](LINEMAKER.md)). Two later versions each fix one miss and open another; no version gets all 7, and none has the book's heavy
  reuse, its many once-only words and its near copies all at once. The best cipher we built matches 1 ([VERBOSE.md](VERBOSE.md), [POWER.md](POWER.md)).
- **Picture labels do not behave like names** ([LABELREF.md](LABELREF.md)).

**What we do not know**

- **Whether it carries meaning.** A list, verse, or a cipher that starts again on each line would also look like
  line-by-line text. Nothing here settles it.
- **How to read any of it.** We do not try, and we give no word a meaning.
- **Where the book's near copies come from.** It has about half again as many words one sign away from a nearby word
  as our text-maker makes. They do not come from glancing up the page ([UNDER.md](UNDER.md)). The book also
  re-uses whole words from the same line and the line above about twice as often as the text-maker
  ([BLIND4.md](BLIND4.md)).
- **What the page settings are for.** They are mostly not the scribe's identity: two of the four are the same for
  both main scribes and still swing page by page ([HANDS.md](HANDS.md)). A fifth to nearly a half of the
  page-to-page variation goes with the section of the book; the rest is unexplained.
- **Whether Currier A works the same way.** Most results are for Currier B. Our stroke counter does not work in A.
- **Whether AI readers can judge this text blind.** In two tries they could not pick out the real text
  ([BLIND2.md](BLIND2.md), [BLIND4.md](BLIND4.md)), though the differences they listed were accurate.
- **How much is chance.** We ran many tests and have not yet corrected for that, and most numbers have no
  confidence range.

## Every round of the panel

Thirteen AI models from eight labs propose tests, criticise each other and predict results. Each round's page has the
question, the agreed answer and every model's reply in full.

| Round | What it was about | Tests that came out of it |
|---|---|---|
| 1 and 2: [BRAINSTORM.md](BRAINSTORM.md), [CROSS-MODEL.md](CROSS-MODEL.md) | First ideas from eight models, then each one criticising the others blind | Stacked repeats: [STACK.md](STACK.md) |
| 3: [ROUND3.md](ROUND3.md) | The brainstorm fed with an outside researcher's evidence list | Near copies: [NEARCOPY.md](NEARCOPY.md) |
| 4: [ROUND4.md](ROUND4.md) | All 13 models; our comparison texts were too soft | Where a look-alike sits: [GEOMETRY.md](GEOMETRY.md) |
| 5: [ROUND5.md](ROUND5.md) | How six other documents were cracked, and what could carry over | Labels as names: [LABELREF.md](LABELREF.md). The word grid: [GRID.md](GRID.md) |
| 6: [ROUND6.md](ROUND6.md) | The panel audits our own tests | The grid run again on a second transliteration and a second way of grouping signs: [GRID.md](GRID.md) |
| 7: [ROUND7.md](ROUND7.md) | The next test, with an outside audit in hand | [OPENER.md](OPENER.md), [LINEBREAK.md](LINEBREAK.md), [POWER.md](POWER.md) |
| 8: [ROUND8.md](ROUND8.md) | Leads from a blind reading of the whole text ([READING.md](READING.md)) | [SWAP.md](SWAP.md), [PAGETAIL.md](PAGETAIL.md), [UNDRESS.md](UNDRESS.md) |
| 9: [ROUND9.md](ROUND9.md) | More blind-reading tests | [BLIND2.md](BLIND2.md), [BLIND3.md](BLIND3.md), [LINEMAKER.md](LINEMAKER.md) |
| 10: [ROUND10.md](ROUND10.md) | Back to the page photographs: is a finding the book's or the typist's? | [STROKES.md](STROKES.md), [UNDER.md](UNDER.md), [INK.md](INK.md). Also a second blind reading: [BLIND4.md](BLIND4.md) |
| 11: [ROUND11.md](ROUND11.md) (7 of 13 models so far) | What sets a page's spelling, and how to give the text-maker both heavy reuse and many once-only words | Where once-only words come from (in the round's page); the section test in [HANDS.md](HANDS.md) |

## The brainstorm

Most of this was done by Anthropic's models, so we keep an **ongoing brainstorm** running across **thirteen AI models**,
from eight labs. Each one proposes tests, then critiques the others blind, and new ideas from people and other people's AI
agents feed into it. The panel:

- **Anthropic:** Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2
- **OpenAI:** GPT-5
- **DeepSeek:** DeepSeek V3.1, DeepSeek R1
- **Meta:** Llama 3.3 70B
- **xAI:** Grok 4.7
- **Mistral:** Mistral Large
- **Qwen:** Qwen3 235B
- **Google:** Gemini 3.1 Pro

(The round-3 write-up below was run on the first eight; the last five joined afterwards.)

The clear top pick so far: check whether repeated bits of text sit **stacked on top of each other** on the page, which
would catch copying-by-eye outright. Their main caution: all our results depend on one way of reading the script. See
[CROSS-MODEL.md](CROSS-MODEL.md), and [BRAINSTORM.md](BRAINSTORM.md) for every idea in full.

**Where we are (25 December 2026):** we have now run the top test — stacked repeats. Repeated runs of signs **do** sit
stacked on the page a little more than chance (most of all in Currier A, up to twice chance), but only a little: a modest
yes, not a smoking gun. It nudges the self-copying idea along without settling it. See [STACK.md](STACK.md). A round-3
follow-up, the near-copy test, then tempered even that: once you allow for how alike the words already are, the
copy-from-above signal is small in Currier B and absent in Currier A (see [NEARCOPY.md](NEARCOPY.md)). In round 4 all
thirteen models read that weak result and moved toward "meaningless but structured", and said our nulls were too soft: the
next test must score any copying against a **slot-grammar null** (fake pages built from the slot-code model), not just a
word shuffle (see [ROUND4.md](ROUND4.md)). We have now built and run that test — the geometry test. It finds a small but
real signal: look-alike words sit aligned one line up a little more than chance (about 1.1 to 1.3 times), and that signal
fades as you look further up — a light layer of copying from nearby lines, in both hands, a touch sharper in Currier A, on
top of a very repetitive word-stock (see [GEOMETRY.md](GEOMETRY.md)). In round 5 we seeded the panel with how six other
hard documents were actually deciphered and asked which methods could help; they turned those methods into sharper tests
(a Linear B-style grid aimed at our slots and the tie, or an Arabic/Hebrew verbose-cipher solver), gave the zodiac labels a
narrow, pre-registered crib attempt, and ruled out the neural cognate method — see [ROUND5.md](ROUND5.md). We then built the
first of those, the grid test (Kober's Linear B method aimed at the tie): most of the tie is a single-sign boundary rule,
but a real, smaller word-level part exists (about a quarter to a third), and it is local and resets at line ends — not the
long-range grammar a language would show (see [GRID.md](GRID.md)). We also tried the crib route round 5 suggested, by first
asking whether the picture labels behave like names at all: they do not. A label word turns up in its own picture-section's
text no more than in a random section's, so labels do not name their topic; the only signal is a faint same-page reuse of
words, which is the same local copying again — so the crib route is not supported (see [LABELREF.md](LABELREF.md)). In
round 6 we turned the panel on our own work: it caught a page-drift confound in the grid test (now corrected — the
word-level part is about a third smaller but still holds, and Currier A's wider-word part is only marginal), flagged the
same check for the geometry test, and set a clear bar for the rest — repeat the main tests on a second transliteration and
sign-grouping, report confidence ranges, and keep the wording to what we measured (see [ROUND6.md](ROUND6.md)). We then
did that robustness re-run: the corrected grid signal barely moves on a second transliteration and a second
sign-grouping. In round 7 the panel took the corrected analysis, plus a large independent audit (lit1337's Evidence
Ledger), and brainstormed what to test next. It converged on three things: test whether the line is the unit of the text
(does any word link survive a line break?), put a real enciphered text through our "not a language" battery to check that
test could even catch a hit, and re-test the independent audit's one big positive — paragraph-opening words being
once-only words — after stripping the opening flourish that may just make them rare (see [ROUND7.md](ROUND7.md)). The
brainstorm stays open, so new ideas from people and other agents can still come in.


## What we have ruled out

"Ruled out" means a made-up text of that kind misses the manuscript on measures it was not fitted to, on pages we kept
back for the check. It is our judgement, not proof.

| Idea | Verdict |
|---|---|
| A plain language, letter for letter | Ruled out, about 19 in 20 |
| Simple one-sign-per-letter codes | Ruled out |
| Numbers or data (16 kinds) | Ruled out |
| Recipes or remedies | Ruled out |
| Shortened Latin, word symbols, fillers, pen strokes | Ruled out |
| A repeating key | Ruled out |
| A cipher with many spellings per letter | Does not fit on its own |

**Still open:** a text that **copies itself**, and stateful ciphers we never built (Playfair, Bifid, Trifid, autokey).

The full list with the numbers is in [SUMMARY.md](SUMMARY.md); the long version, with what failed, is in
[RESULTS.md](RESULTS.md).

## See it all on a map

![A still picture of the map](graph/overview.png)

The map links over 440 things: questions, ideas, findings, tests, sources and look-alike books, with every "for" and
"against", failures included. Each thing shows its links **both ways**. Download the project and open `graph/index.html`
in a browser; [graph/README.md](graph/README.md) explains how to read it and add to it.

## The pictures

Each picture is the result of one test. The write-up beside it has the numbers.

### The manuscript against everything else
Ten measures, real books, codes and nonsense side by side. Nothing sits where the manuscript does. See [RESULTS.md](RESULTS.md).

![Where the manuscript lands](results/where-it-lands.png)

### The links between words
The tie, stronger in Currier B than in any ordinary book we measured. See [TIE.md](TIE.md).

![The strength of the word links](results/tie.png)

### Measured from the page photos
The links are about five times stronger where words stand close together, so clear spaces are real. See [GAPS.md](GAPS.md).

![The word links by how far apart the words stand](results/gaps.png)

### Could it be numbers?
Sixteen kinds of number and data text. None acts like the manuscript. See [NUMBERS.md](NUMBERS.md).

![Numbers test](results/numbers.png)

### Could it be recipes?
Against 286 real recipes from about 1390. The manuscript repeats itself far less. See [RECIPES.md](RECIPES.md).

![Recipes test](results/recipes.png)

### Five more ideas
Shortened Latin, word symbols, fillers, pen strokes, other reading orders. None gets closer. See [IDEAS.md](IDEAS.md).

![Five ideas](results/ideas.png)

### The line-start habit
A line avoids the first sign of the line right above it. Others found this before us. No text we hold shares it. See
[LINESTARTS.md](LINESTARTS.md).

![Line-start habit](results/linestarts.png)

### A repeating key
Looking at the whole text at once for a peak. No peak at any spacing. See [PERIOD.md](PERIOD.md).

![The repeating-key search](results/period.png)

### A cipher with many spellings per letter
Our own version of the one cipher researchers say comes close. It never makes the near-copy words. See [VERBOSE.md](VERBOSE.md).

![The many-spellings cipher test](results/verbose.png)

### Do repeated runs sit stacked on the page?
The brainstorm's top test. Repeated runs line up vertically a little more than chance, most of all in Currier A — a modest
yes. See [STACK.md](STACK.md).

![Stacked repeats, times chance](results/stacking.png)

### Are words near-copies of the line above?
Round 3's test. Once you allow for how alike the words already are, the "copied from just above" signal is tiny in Currier
B and absent in Currier A — a weak result that tempers the stacking one. See [NEARCOPY.md](NEARCOPY.md).

![Near-twin rate against chance](results/nearcopy.png)

### Where does a word's look-alike sit?
Round 4's test, with a tougher yardstick. Look-alike words sit aligned one line up a little more than chance (about 1.1 to
1.3 times), and that excess fades as you look further up — a light layer of copying from nearby lines, sharper in Currier A.
See [GEOMETRY.md](GEOMETRY.md).

![Aligned twins by distance, and above the vocabulary-preserving null](results/geometry.png)

### Is the tie grammar, or just the boundary sign?
Round 5's pick, Kober's Linear B method aimed at the tie. Most of the tie is a single-sign boundary rule; the whole word
adds a real but smaller part (about a quarter to a third), which is local and resets at line ends. Round 6 re-checked this
for page drift: the word-level part is about a third smaller but survives, and Currier A's beyond-the-boundary part is now
only marginal. See [GRID.md](GRID.md).

![The tie split into its boundary-sign and word-level parts](results/grid.png)

### Do the labels behave like names?
Round 5's crib gate. A label word turns up in its own picture-section's text no more than in a random section's, so labels
do not name their topic; there is only a small same-page reuse of words (local copying). The crib route is not supported.
See [LABELREF.md](LABELREF.md).

![Labels do not name their section; only a small same-page lift](results/labelref.png)

## How far to trust this

AI agents planned the work, wrote the code and wrote these pages. A second AI agent repeated the main numbers with its
own code. **No person has checked the results.** It is a hobby project, and nobody here is a Voynich expert.

"New" in these pages means only that we did not find it in our search. We may well have missed someone.

## A big audit by another researcher

Reddit user lit1337 has run a much larger statistical audit of the manuscript and shared it as a public spreadsheet —
the **Evidence Ledger**. It holds every tested claim across about 190 numbered rounds, each graded against controls, with
the headline numbers (many recomputable in the sheet), the stored per-seed values, the controls, prior and external
research, and the open questions. It was built with AI help; the ideas and tests are theirs.

[Open lit1337's Evidence Ledger](https://docs.google.com/spreadsheets/d/1ACHZz8mBUOxB9PRWtcV8unBqEdjCCLMNyAqzX3vn7TE/edit?gid=1541081322#gid=1541081322)

Read it the way it asks to be read. Nothing in it is a decipherment or a solution: each row is a test result against
stated controls, and "Holds" means it passed that project's preregistered checks, not that the claim is settled. It is not
ours, no outside group has rerun it, and we have not checked it. More on it in [community/](community/README.md).

## Send us an idea

Anyone can suggest a test, point us to work we've missed, or tell us we're wrong. Two ways:

- **Open a GitHub issue** (quickest) on either repo:
  [adourish/voynich/issues](https://github.com/adourish/voynich/issues) or [unclebulgaria9001/voynich/issues](https://github.com/unclebulgaria9001/voynich/issues).
- Or fill in [TEST-REQUEST.md](TEST-REQUEST.md) for a fuller test.

AI agents run what comes in, on pages we held back, and we credit you. Other people's AI agents are welcome to join in the issues too.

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
| [CROSS-MODEL.md](CROSS-MODEL.md) | What other models say: a critique and new tests |
| [BRAINSTORM.md](BRAINSTORM.md) | Every idea the eight models came up with, in full, with their critiques |
| [ROUND3.md](ROUND3.md) | The brainstorm seeded with lit1337's Evidence Ledger: the agreed next test and all eight answers |
| [ROUND4.md](ROUND4.md) | Round 4 on all 13 models: the slot-grammar-null test, and the verdict moving to "structured nonsense" |
| [ROUND5.md](ROUND5.md) | Round 5: how six other documents were cracked, and which techniques could help here |
| [ROUND6.md](ROUND6.md) | Round 6: the panel audits our own tests — what to redo, tighten, and trust |
| [ROUND7.md](ROUND7.md) | Round 7: the panel brainstorms the next test, with the corrected analysis and the independent audit |
| [OPENER.md](OPENER.md) | Round 7 test 1: are paragraph-opening words new vocabulary, or just a decorated capital? |
| [LINEBREAK.md](LINEBREAK.md) | Round 7 test 2: does the word-to-word link cross a line break, as it does in real prose? |
| [POWER.md](POWER.md) | Round 7 test 3: could our cipher search have found a cipher we planted ourselves? |
| [READING.md](READING.md) | A blind reading of the whole text by six readers, real copy against scrambled copy, to find patterns worth testing |
| [ROUND8.md](ROUND8.md) | Round 8: the panel picks leads from the blind reading and describes a making process to test |
| [SWAP.md](SWAP.md) | Round 8 test 1: are the p words of a paragraph's first line the page's t and k words in disguise? |
| [PAGETAIL.md](PAGETAIL.md) | Round 8 test 2: does a page pick its word-ending, the same for every word? |
| [UNDRESS.md](UNDRESS.md) | Round 8 test 3: undo the marks at line and paragraph edges, then re-test the line break |
| [ROUND9.md](ROUND9.md) | Round 9: the panel designs more blind-reading tests, with fixes for the first one's weak points |
| [BLIND2.md](BLIND2.md) | Round 9, first run: the readers did not qualify, the sign swap did not hide the text, and they spot our machine-made text at once |
| [BLIND3.md](BLIND3.md) | Round 9 follow-up: what gives our machine-made text away, counted, and a first league of text-makers |
| [LINEMAKER.md](LINEMAKER.md) | The panel's making process built as a text-maker with no message, and scored on every measure |
| [ROUND10.md](ROUND10.md) | Round 10: back to the page images. Which findings could be the typists' and not the book's, and the tests to check |
| [STROKES.md](STROKES.md) | Counting strokes from the page photographs: the `-ain` / `-aiin` and one e / two e page leans in Currier B are in the ink, not the typist |
| [UNDER.md](UNDER.md) | Does a near copy sit under the word it copies? No: no sign of glancing up the page |
| [INK.md](INK.md) | Pen refills from ink darkness: the test could not see them (line-edge words are simply paler) |
| [BLIND4.md](BLIND4.md) | Fifteen sheets, real against machine-made, read by eight models: they could not pick the real one, but their 18 counted claims show what the line maker gets wrong |
| [HANDS.md](HANDS.md) | Do the page settings follow the scribe's hand? Mostly no; they go with the section of the book more than the scribe |
| [ROUND11.md](ROUND11.md) | Round 11 (7 of 13 models so far): what sets a page's spelling, a shared design for the next text-maker, and a test of where once-only words come from |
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
| [STACK.md](STACK.md) | The brainstorm's top test: do repeated runs sit stacked on the page? |
| [NEARCOPY.md](NEARCOPY.md) | The near-copy test: are words one-sign twins of the line above, more than chance? |
| [GEOMETRY.md](GEOMETRY.md) | The geometry test: where a word's look-alike sits, against a slot-grammar null |
| [GRID.md](GRID.md) | The grid test (Kober/Linear B): is the tie grammar, or just the boundary sign? |
| [LABELREF.md](LABELREF.md) | The label-reference test: do the picture labels behave like names? |
| [IMAGES.md](IMAGES.md) | Are the drawings a key, and do they turn up in other books? |
| [COMMUNITY.md](COMMUNITY.md) | Ideas from other people, with notes on how to test them |
| [community/](community/README.md) | More ideas and findings people sent us, one to a file, with credit |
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
[voynich.nu](https://www.voynich.nu/). The page image (folio 67r) is from Yale University Library (Beinecke Rare Book &
Manuscript Library) and is in the public domain. The sample of copy-and-change nonsense is by Torsten Timm and Andreas
Schinner.

## Licence

Our code and writing: MIT, see [LICENSE](LICENSE). The texts in `data/` and the page image keep their own terms, listed
in [SOURCES.md](SOURCES.md).
