# The plan

**Written 24 December 2026, before any analysis.** Only the loader check had been run.
Do not change a prediction or a pass mark after seeing a result. If one turns out to be wrong, leave it, add a dated
note under it, and say so in `RESULTS.md`.

## The three answers we choose between

- **Language**: real words, written in an unknown script.
- **Cipher**: a real text turned into other signs by a rule that can be undone.
- **Nonsense**: made by a rule or habit, with nothing to read.

"We cannot tell" is a proper fourth answer.

## Our guess before starting

| Outcome | Chance |
|---|---|
| We cannot tell cipher from nonsense, but learn something about the spaces | 60% |
| Nonsense fits clearly best | 25% |
| A cipher with rule-made spaces fits clearly best | 12% |
| A plain language fits best | 2% |
| A decoding idea passes the last test | 1% |

## Words used here

- **Open pages / held-back pages**: 171 pages we may study, 56 we may not (`data/holdout.json`).
- **Sign**: one written shape. `loader.glyphs()` counts `ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` as one each.
- **Fake**: a text we made, so we know what it is.
- **Twin**: the same cipher run on a plaintext whose letters were shuffled first. Same machinery, no message.
- **In range**: the manuscript's number lies inside the middle 95% of at least 100 fakes from one maker.
- **Shuffled baseline**: the same measure on the same words in random order. We subtract it, because small samples
  always show some pattern by luck.

## The held-back pages

25 whole leaves, 56 pages, about 8,700 words (22%). Chosen with seed 408 inside each section and Currier language.
Groups with fewer than 4 leaves stay open. Whole leaves, because a scribe may copy from the other side.

**Limit, stated now:** other people's papers used the whole book, and we have read them. So these pages guard against
*our* over-fitting. They are not secret from the world.

---

## Step 1. Build the measures, using fakes only

- **Question:** do our measuring tools give the right answer when we know the answer?
- **Data:** `data/controls/`, `data/compare/`. No manuscript.
- **Method:** write `src/measures.py` with the ten measures below, and a hand-worked test for each.
  Information is in bits. "Tie" means mutual information: how much one thing tells you about another.
  Subtract the mean of 100 shuffles where it says so. Skip pairs with a drawing between them (gap `-`).

| Code | Measure | Shuffle to subtract | Published value |
|---|---|---|---|
| M1 letters | h2: unsureness about the next letter, spaces counted | none | 2.11 (Takahashi copy) |
| M2 word order | tie between neighbouring words, top 2,000 words, as a share of word entropy | inside lines | 0.79% |
| M3 join | tie: last sign of a word, first sign of the next, inside a line | inside pages | about 0.20 |
| M4 line end | the M3 tie across a line end inside a paragraph, divided by M3 | inside pages | about 0 |
| M5 space rule | share of the unsureness about "space or not" removed by the two signs around the gap | none | 0.73 |
| M6 split words | share of words that also appear somewhere as two neighbours | inside pages | 0.186 |
| M7 endings | tie: last sign of a word, last sign of the next | inside pages | 0.027 |
| M8 one-offs | share of different words that appear only once | none | about 70% |
| M9 word pairs | do pairs that share a line also do so in the other half? (Zhang and Sheng 2026, section 5.1) | inside pages | 0.071 |
| M10 near copies | share of words one change away from one of the last 10 words | whole text | - |

- **What counts for language / cipher / nonsense:** nothing yet. This step tests the tools.
- **What could fool us:** a bug that helps the answer we like. Text length changes most of these numbers, so always
  compare texts with the same page and line shape.
- **Pass mark:** M1 must be the same for a text and its simple substitution (to 0.001). M2, M3, M6, M7 and M9 must
  average within 0.01 of zero over 20 fully shuffled texts.
- **Done when:** all tests pass and `src/measures.py` is committed. After that it is frozen.

## Step 2. Can the measures tell our fakes apart?

- **Question:** if we did not know what a fake was, would the ten numbers tell us?
- **Data:** all 71 control texts, plus `latin_1753_catalogue` cut into the same shape. It is a list, not prose, and
  lists may look unlike language. It fills only about two thirds of the shape, so compare it with fakes cut to the
  same length.
- **Method:** leave one source out (one book, or one seed of a nonsense maker), label it by its nearest neighbours in
  the other texts (each measure scaled by its spread, 5 neighbours), repeat for all. Then drop one measure at a time.
- **Prediction:** plain language is easy to spot. Many-signs-per-letter ciphers and nonsense get mixed up.
- **What counts:** at least 80% right in *each* of the three classes means the measures may be used to choose between
  them. Under 80% for a pair of classes means we may **not** use them to choose between that pair.
- **What could fool us:** three seeds of one maker are nearly the same text. Leaving out one seed but keeping its
  brothers makes the score too good. So also report leaving out the whole maker.
- **Done when:** a table of right and wrong labels is in `RESULTS.md`.

> **Note, 24 December 2026, written before step 2 was run.** Three things the plan left open or got wrong.
> The marks above stay as they are.
>
> 1. *The prediction "plain language is easy to spot" cannot come true as written.* A simple substitution (one
>    letter becomes one other sign) has, by its making, the same ten numbers as its plain text: no measure knows
>    which alphabet it is looking at. Each book has one plain text and three substitution texts on the same spot,
>    so the neighbours of a plain text will mostly be labelled "cipher". We expect the language class to fail the
>    80% mark for this reason alone. We will also report plain and substitution counted as one group
>    ("readable letter for letter"), as extra information, not as a pass.
> 2. *The 15 word-shuffled texts are a fourth label, "shuffle".* They stay in the pool of neighbours. The 80% mark
>    is read on language, cipher and nonsense, as written.
> 3. *Missing numbers.* M4 is not given when M3 is under 0.005 (nothing to divide by). The distance between two
>    texts is the mean squared difference over the measures both have.
>
> Also fixed now: signs are single characters for language, cipher and shuffle texts, and `glyphs()` for nonsense.
> "Leave the whole maker out" is done for the two nonsense makers, and, as a harder extra, for each cipher kind.

> **Outcome, 24 December 2026, written after step 2.** The mark was missed for language (0 of 6) and for
> nonsense (0 of 6). Cipher was 45 of 45. The prediction was half right: nonsense was called "cipher", but so
> was plain language, for the reason given in point 1. Seen only afterwards: with three texts per nonsense
> maker and five neighbours, a nonsense text cannot win the vote once one of its brothers is taken out. The
> mark stays missed.

## Step 3. Measure the manuscript (open pages)

- **Question:** where does the book sit among the fakes?
- **Data:** open pages, paragraph text only (kinds starting with P). Six versions: Currier A, Currier B and both
  together, each with unsure spaces kept and ignored. Then the Takahashi copy as a check.
- **Method:** the ten measures. Compare with the control texts and the published values.

| Measure | Language predicts | Cipher predicts | Nonsense predicts |
|---|---|---|---|
| M1 letters | above 2.7 | near 2.1 if one letter becomes several signs | near 2.1 possible |
| M2 word order | above 2% | 1 to 2% | under 1% |
| M3 join | under 0.15 | near 0, unless spaces ignore the code | near 0 |
| M4 line end | 0.7 to 1.3 | near 1, unless each line starts afresh | near 0 only if each line starts afresh |
| M9 word pairs | above 0.13 | above 0.13 for word codes, low for letter codes | near 0 |

- **What could fool us:** A and B mixed together make false patterns, so A and B alone are the main result.
  Lists are not prose. The unsure spaces are the transcriber's opinion.
- **Pass mark:** our numbers should be within 15% of the published ones. Published ones cover the whole book, so a gap
  is not proof of a bug, but it must be explained before going on.
- **Done when:** the table is filled in, for all six versions.

> **Note, 24 December 2026, written before step 3 was run.**
>
> 1. Step 2 failed its mark for language and for nonsense. So the neighbour label of the manuscript is reported
>    as a description only. It may not be used to choose between the three answers.
> 2. The control texts are cut to the same pages (all open, Currier A only, Currier B only) before comparing.
> 3. "Within 15%" cannot be worked out for M4, whose published value is about 0. We read it as: between -0.15
>    and +0.15.
> 4. Our M2 is our own recipe (the source's recipe was not read), and the published figures cover the whole book
>    and all kinds of text, not paragraph text on the open pages. Gaps are expected for M2 and M8. A gap in M1,
>    M3, M5, M6, M7 or M9 needs an explanation.
> 5. M1 counts EVA letters, as the published figure does. The other measures count signs (`glyphs()`).

> **Outcome, 24 December 2026, written after step 3.** Eight of nine published figures were matched within 15%.
> M7 was 48% lower; before its shuffle mean is taken off it is 0.032 against the published 0.027, so the recipe
> is the likely cause. M4 was inside -0.15 to +0.15 for B and for all pages, and outside for A (-0.30); a
> shuffle that keeps words at line ends gives -0.05 for A. The second agent later showed that M2 changes sign
> with the way it is counted, so the M2 row of the prediction table should not be leaned on.

## Step 4. How much could be hidden from us?

- **Question:** if there *were* a message, would we notice?
- **Data:** self-copying nonsense, with a real Latin passage enciphered into part of it.
- **Method:** replace 5, 10, 25, 50 and 100% of the lines with a many-signs-per-letter cipher of Latin. 20 fakes each.
  Run step 2's labelling.
- **Prediction:** under 25% goes unnoticed.
- **What counts:** the smallest share found at least 16 times out of 20 is our limit. Any "no message" claim must
  say "no message larger than this".
- **What could fool us:** using signs in the message that the nonsense never uses. Use the same sign set for both.
- **Done when:** the limit is in `RESULTS.md`.

> **Note, 24 December 2026, written before step 4 was run.**
>
> 1. Step 2 showed the labels only know a nonsense text when texts by the *same maker* are among the neighbours.
>    Here they are (three self-copied texts are in the pool), so the step can still be run. But its limit will
>    hold only for "a cipher hidden in this one kind of nonsense". Say so.
> 2. "Found" means: the label is anything but "nonsense".
> 3. Added: 20 texts with 0% cipher, to see how often plain nonsense is "found" by mistake. If more than 4 of
>    these 20 are "found", the step has no power and no limit is given.
> 4. Lines to replace are picked at random over the whole text. Every sign is one character in these texts, for
>    the nonsense part too, so that both parts are split the same way. New seeds are used (101 to 120), not the
>    three in the pool. The cipher is `controls.verbose` on the Latin travel text, one key per fake.

## Step 5. The main question: did a habit put the spaces in?

- **Question:** can one simple space rule explain the joins (M3 to M7), and does it work better on a cipher or on
  nonsense?
- **The idea.** Suppose the scribe wrote a stream of signs and left a gap wherever two shapes "looked right" apart.
  Many gaps would then fall *inside* the code for one letter. That ties the two sides of a gap together. If the
  scribe never split a letter's code over two lines, the tie would stop at the line end. That is what the book shows.
  But nonsense copied as a stream, with the same gap rule, might show it too.
- **Data:** open pages for fitting. Plaintexts: Latin, Italian, German, Hebrew. Finnish is the decoy.
- **Method:** seven text makers, same effort each: 500 random settings, keep the 10 best, 10 seeds of each = 100 texts.
  - Fit only on M1, M8, M10 and average word length. **M3 to M7 are never used for fitting.**
  - Code groups are drawn from the 1 to 3 sign pieces common on the open pages, the same pool for every maker.
  - The space rule is a table: the chance of a gap between each pair of signs. Use it two ways. (a) learned from the
    open pages, the same table for all makers; (b) random tables from `controls.space_table`. In (a) M3 and M5 are
    partly built in, so **M4, M6 and M7 are the fair test**.

| Maker | Text | Spaces | Lines |
|---|---|---|---|
| V1 | many-signs cipher | where the real words end | - |
| V2 | many-signs cipher | after every one or two letters (like Naibbe) | - |
| V3 | many-signs cipher | by the rule | end only where a letter's code ends |
| V4 | many-signs cipher | by the rule | may cut a letter's code |
| T3 | twin of V3, no message | by the rule | as V3 |
| N1 | self-copied words | the copied words | - |
| N3 | self-copied stream | by the rule | each line starts afresh |

- **Pass mark for a maker:** M4, M6 and M7 all in range, in Currier B, and again in Currier A. M3 and M5 as well under (b).
- **What each result would mean:**
  - V3 passes, N3 fails: the first clear point for a cipher. T3 should pass with V3. That is fine: it shows these
    measures see the *method*, not the message.
  - N3 passes, V3 fails: a point for nonsense.
  - Both pass: the gaps are a pen habit and the "words" are not words. It does not settle cipher or nonsense, but it
    means every word-based decoding starts from a mistake. Go to step 6 ignoring spaces.
  - Neither passes: the idea is wrong. Say so.
- **Prediction:** V1, V2 and N1 fail. V4 fails on M4. V3 and N3 both reach M4. M6 is the hard one: 50% that neither
  passes it.
- **What could fool us:** giving one maker more tries than another; judging by M3 when the table came from the book;
  makers whose texts vary so wildly that anything is "in range". So also report how wide each range is, and call a pass
  weak if it is more than three times as wide as the gap between the A and B values.
- **Done when:** a 7 by 10 table for A and for B, with ranges, is in `RESULTS.md`.

> **Note, 24 December 2026, written before step 5 was run.** How the open points were filled in
> (`src/step5.py`). Predictions and marks stay as they are.
>
> 1. *The pool:* every single sign seen 100 times or more in open paragraph text, plus the 50 most common
>    two-sign and the 50 most common three-sign pieces inside words. The same pool for every maker, for A and B.
> 2. *Cipher key:* each plaintext letter gets 1 to 3 code groups from the pool, none the start of another, so
>    the text can be read back without spaces. A setting is: book, number of groups, how long the groups tend
>    to be, and the key itself.
> 3. *Lines for stream makers:* each line gets about as many signs as the manuscript line in the same place.
>    V3, T3 and N3 end a line only at the end of a code group or copied unit. V4 cuts anywhere.
> 4. *N3:* self-copied units (as N1's words) written as one stream, then spaced by the rule, line by line.
> 5. *The twin T3* takes V3's ten best settings and shuffles the plaintext letters. It has no search of its
>    own, because a twin must share the machinery. So there are 9 searches of 500 settings for each of A and B.
> 6. *Learned table (a):* one for A and one for B, each from its own open pages; the same table for all makers.
>    Pairs seen fewer than 5 times get the overall gap chance. *Random tables (b):* `controls.space_table`,
>    with the share of "breaking" pairs between 0.1 and 0.5 as part of the setting.
> 7. *Fit:* the sum, over M1, M8, M10 and mean word length, of the squared gap to the manuscript's value, each
>    gap counted in tenths of that value. While searching, M10's shuffle mean uses 10 shuffles, not 100, to
>    save time. The 100 final texts get the full measures.
> 8. *Seeds:* each of the 10 seeds takes another passage of the book and new random draws; the key stays.
> 9. *A known weakness of M4, found in step 3:* its shuffle moves words away from line ends, which pushed the
>    Currier A value to -0.30 when a fairer shuffle gives about 0. The fakes get the same treatment, so the
>    comparison is like for like, but an M4 pass or fail in Currier A is weak. We also expect now, before the
>    run, that V4 may pass M4 after all: any gap rule that picks pairs makes a tie inside lines, and a line
>    cut that ignores the rule makes none. If so, the prediction "V4 fails on M4" was wrong.
> 10. The manuscript's own values are the main copy with unsure spaces kept (step 3).
> 11. The fakes have no drawings and no paragraph breaks. Every line end inside a page counts for M4.

> **Outcome, 24 December 2026, written after step 5.** No maker passed, in A or in B. Predictions: "V1, V2 and
> N1 fail" was right. "V4 fails on M4" was right, and the guess in point 9 above was wrong. "V3 and N3 both
> reach M4" was wrong: only the twin T3a did, in B. On M6, neither V3 nor N3 passed in B. Looked at only after
> the result, and so not a pass: with unsure spaces ignored, T3a holds M4, M6 and M7 in B.

## Step 6. Try to read it, ignoring the spaces

Only do this if V3 passed step 5, or if both V3 and N3 did.

- **Question:** does a solver that can read our own V3 ciphers find anything in the book?
- **Data:** `*.train.txt` to learn each language; V3 fakes to test the solver; then open pages.
- **Method:** the solver looks for groups of signs and gives each a letter, so that letters follow each other as in the
  language. Same time limit for every language and every text. First on fakes, then the book.
- **Gate:** it must get at least 70% of the letters right on V3 fakes of the same length, in a language, before that
  language may be tried on the book. If not, that language is "not tested", never "ruled out".
- **What counts for a cipher:** the book scores better than all 100 twins and all 100 N3 texts, in one language, on open
  lines the solver did not learn from (every fifth line).
- **What counts against:** the solver reads the fakes, and the book scores like twins and nonsense.
- **What could fool us:** Finnish. If the decoy scores as well as the others, the test is broken: stop. A solver always
  finds *something* that looks a bit like language.
- **Done when:** a table of language by text type, with the number of runs.

## Step 7. Give any single decoding idea a fair trial

- **Question:** does this exact idea beat luck?
- **Data:** open pages only.
- **Method:** before running, write one row in `TRIED.csv` with the full rule: which signs give which letters, what is
  done with spaces, which language, and how much choice the reader has. The rule must be a program. If a person must
  choose between readings, it is not a rule.
  - Make the key on the pages of one half of the open leaves, score it on the other half.
  - Score: how well a letter model of the language guesses the output, in bits per letter.
  - Run the *whole search* again on 200 fakes: page-shuffled book, letter-shuffled book, self-copied, twins.
- **Pass mark to earn the last test:** better than all 200 fakes, in Currier A and in B (or in one, if that was written
  down first), with at least 6 out of 10 words found in a word list of the language's own time.
- **What could fool us:** too much freedom (shuffled letters, dropped vowels, "abbreviations"). Every free choice must
  also be given to the fakes.
- **Done when:** every idea tried has a row, pass or fail.

## Step 8. The last test, on the held-back pages

One go per idea. No second try.

- **Before opening:** commit the frozen program and key, `measures.py`, and the number of rows in `TRIED.csv` (call it N).
- **Method:** `load(which="heldback", reason="final test of idea ...")`. The access goes into the log by itself. Run the
  frozen program. Run it on at least 1,000 fakes with the held-back shape.
- **An idea is believed only if all four hold:**
  1. The share of fakes that score as well is at most 0.01 divided by N. With more than 10 ideas, make more fakes.
  2. It passes in both Currier languages, or in the one named before.
  3. The same whole search, run on 20 made-up books, finds nothing as good.
  4. It gives running sense across at least three different sections without changing the rule.
- **Also do here:** check the step 5 result once on the held-back pages. It holds if the winning maker is still in
  range on M4, M6 and M7 for the B pages.
- **What could fool us:** peeking. If anyone looked at these pages while building an idea, the test is void for it.
- **Done when:** the result is written down, whatever it is.

## Step 9. Write it up

`RESULTS.md`: the answer in the first line; what was tried and how many times; what failed; what we could not have
seen (step 4); which of our guesses at the top were wrong. **Done when** a person with no background can read it once.

---

## Follow-ups to step 5

**Written 24 December 2026, evening, after steps 1 to 5 and before any of these runs.** The three ideas came from
looking at the step 5 results. So these are follow-ups, not clean tests: a pass here is a lead, never a result.
Nothing above is changed. If a prediction or mark below turns out wrong, it stays and gets a dated note.

Code: `src/followup.py`. Same limits as before: open pages only, no decoding.

**Two things used by all three.**

- *The fairer line-end figure, M4f.* As M4, but its shuffle moves words only between places of the same kind
  (line-first, line-last, middle, alone in the line) on the same page. M3, in the bottom of the ratio, is as
  frozen. `measures.py` is not touched; every text gets both M4 and M4f.
- *In range* means what it meant in step 5: the book's number lies inside the middle 95% of a maker's 100 texts.

### Follow-up 1. A cipher whose lines end at the end of a word

- **Question:** hint 1 in `RESULTS.md` says a cipher with a real message leaks a link across line ends, and the
  book does not. Does that leak go away if the scribe ends every line at the end of a plain-text word?
- **Makers:** V5 is V3 with one change: a line ends only at the end of a plain-text word (a word is added to a
  line if that brings the line nearer the manuscript line's length in signs). T5 is its twin: letters shuffled
  over the whole text, word lengths kept. V5a and T5a use the learned space table, V5b and T5b random tables.
  V5 uses the very same 500 settings as V3, number for number, so only the line cut differs. Ten best by fit,
  ten seeds each, 100 texts. The twins take their cipher's ten best settings.
- **Book:** as in step 5 (main copy, unsure spaces kept), Currier B and A.
- **Mark:** hint 1 falls away if the book's line-end figure is in range for V5a in Currier B. We read M4 and
  M4f. If they disagree, M4f decides, because step 3 showed M4's shuffle is unfair. Currier A is reported too.
- **Predictions:** V5a's middle line-end figure is below V3a's (85%). The book is in V5a's range in B, so hint 1
  falls away (55%). T5 looks like T3.
- **What could fool us:** V5's lines are a little less even in length than V3's.

### Follow-up 2. Step 5 again, unsure spaces ignored, fairer line-end figure

- **Question:** T3a missed step 5 only on two soft spots. Does anything pass when both are removed?
- **Book:** main copy with unsure spaces ignored (`commas="join"`). Shapes, the pool, the learned space tables
  and the fitting targets are all taken again from that version.
- **Makers:** all eleven of step 5, searched again from the start (500 settings, ten best, ten seeds, 100
  texts; twins take their cipher's ten best), plus V5a, V5b, T5a, T5b. Fitting as in step 5 (M1, M8, M10, word
  length; never M3 to M7).
- **Mark for a maker:** M4f, M6 and M7 all in range, in Currier B and again in Currier A. One hundred texts a
  maker, so the mark can be met.
- **What each result would mean:**
  - Only twins pass: the closest fit is still text with no message in it. A lead for nonsense, not proof.
  - A real-message maker (V1 to V5) passes: a lead for a cipher, and a reason to ask for step 6.
  - Nothing passes: the near-miss in step 5 was luck.
- **Step 6:** the plan's rule is "only if V3 passed step 5, or both V3 and N3 did". Step 5 is done and V3 did
  not pass. A follow-up cannot change that. If V3 or V5 passes here, we say so and ask; we do not start step 6.
- **Predictions:** T3a passes in B (65%). T3a passes in B and A (40%). Some real-message maker passes in B and
  A (15%). N3a or N3b passes in B and A (5%). N1 fails.
- **What could fool us:** we chose this version because T3a looked good in it. Fifteen makers and two languages
  give many chances for one lucky pass. A pass with a range more than three times the gap between the A and B
  values is weak, as in step 5.

### Follow-up 3. Timm and Schinner's own program

- **What we found before any run:** the authors publish their program at
  https://github.com/TorstenTimm/SelfCitationTextgenerator (MIT licence; commit `a6ede22` of 29 November
  2019). It is Java source and a prebuilt Java file. Java was not installed, and we chose to install
  nothing and run no prebuilt files. So **the program itself was not run.**
- **Rebuild:** not done. The source is about 400,000 characters with large built-in tables, and we have only
  outlines of the method, not the full paper. A partial rebuild would be one more stand-in of ours.
- **What we do instead:** the authors publish one text that their program made, with the settings in its first
  lines (1,200 lines, 10,832 words, seed 19, started from one open-page line, f103v). We measure that text. It
  is their output, not our rebuild. It is one text, so there is no range of 100.
- **Method:** cut the sample into blocks of 10 pages (29 lines a page, their setting; at least 2,500 words).
  Cut the book's open Currier B pages, in order, into blocks of at least 2,500 words; the same for A. Measure
  every block with the ten measures and M4f.
- **Mark:** on a measure, the sample "fits" if the middle value of its blocks lies between the lowest and the
  highest of the book's B blocks (unsure spaces kept; "ignored" is reported beside it). The sample passes if it
  fits on M4f, M6 and M7. About four sample blocks and seven book blocks, so the mark can be met.
- **Predictions:** it fails the mark, because its join (M3) is near zero (80%). It fits on M1, the letters
  (60%), and on M10, near copies (50%).
- **What could fool us:** one seed, one setting, and a text made to look like quire 20. Small blocks are noisy,
  which makes "fits" easy. A miss on a measure counts for more than a fit.

> **Note, 24 December 2026, written during the runs.** Follow-up 1 was finished, follow-up 3 was finished and
> follow-up 2 was about two thirds done when this was seen. *M4f has a flaw.* In the book, the first word of a
> paragraph is a special kind of word, and a line end before a new paragraph is not counted. The M4f shuffle
> still swaps those paragraph-first words into ordinary line starts. That pushes the book's M4f down (B: -0.06
> kept, -0.08 ignored; A: -0.15 and -0.25). The fakes have no paragraphs, so their M4f is not pushed. A shuffle
> that swaps only among the counted line ends gives the book -0.04 in B and -0.06 to -0.08 in A, each within
> about one and a half of its own noise from zero. The marks stay as written and are read with M4f. Beside
> them we report what the book's corrected value would change, clearly marked as found after the fact.

### The second look

A separate agent, not told the results, checks the main finding of each follow-up with its own code.

### What happened (note added 24 December 2026, after the runs; no mark above was changed)

- **Follow-up 1.** V5a's line-end figure in Currier B: middle 0.05, range 0.005 to 0.16 (V3a: 0.28). The book
  (-0.06, or -0.04 corrected) is outside. By the mark, hint 1 does not fall away. It is much weaker.
  Prediction "V5a below V3a": right. Prediction "the book is in V5a's range" (55%): wrong.
- **Follow-up 2.** No maker held the fairer line-end figure, M6 and M7 together, in B or in A. With the book's
  corrected line-end value, still none. Predictions: "T3a passes in B" (65%) wrong; "T3a passes in both" (40%)
  wrong; "a real-message maker passes both" (15%) did not happen; "N3 passes" (5%) did not happen; N1 failed
  as predicted.
- **Follow-up 3.** The program was not run (no Java, nothing installed). No rebuild. The authors'
  published sample text was measured in blocks instead. It fails the mark, because its join is near zero
  (0.008), as predicted. It fits on M1, as predicted. It does not fit on M10 (prediction, 50%: wrong).
- **Second look.** A separate agent agreed on all three with its own code (`check2/`). It added that Italian
  plain text still leaks across line ends cut at word ends. Details in `RESULTS.md`.
- **Step 6.** Not earned. The rule in step 5 stands, and no real-message maker passed the follow-up either.

---

## Follow-up 4. Taking the join apart

**Started 24 December 2026, late evening.** Exploratory. No decoding. Code: `src/tie.py`, `src/tie_explore.py`
and later files whose names start with `tie_`. `measures.py` is not touched.

**How the leaves are used.** The open leaves were split in two by page labels only (section and Currier
language), seed 20261224, list in `data/tie_split.json`. One half is for exploring. The other half is touched
only after the claims are written here and committed; the loader refuses it before that. To be frank: the
overall size of the join, and its stop at line ends, were already measured on all open leaves in steps 3 to 5.
So the second half is fresh only for the finer questions asked here. The held-back leaves are never loaded.

### Part written first: a cipher of verse in its own lines

Written before this test was run. The plain (not enciphered) verse and plant list were being measured at the
time, and their numbers had not been looked at.

- **Question:** if a message sits in closed lines, such as verse, does a many-signs cipher of it still leak a
  link across line ends?
- **Text:** the Finnish verse of 1849 from `data/raw/pg7000.txt`, in its printed verse lines, first 40,000 words.
- **Cipher:** `controls.verbose`, two code groups per letter, 20 keys (seeds 1 to 20). Three versions for each key:
  1. *Own lines:* the verse lines as printed.
  2. *Arbitrary cuts:* the same words in the same order, with the same line lengths dealt out in random order,
     so line ends fall anywhere.
  3. *Scrambled:* all letters of the plain text shuffled over the whole text first (word lengths and lines
     kept), then the same cipher.
- **Measure:** the tie between the last sign of a word and the first sign of the next, inside lines (second
  words re-dealt inside blocks of 40 lines) and across line ends (line-end pairs re-dealt inside the same
  blocks). The *leak share* is the second divided by the first.
- **Pass mark:** "closed lines stop the leak under a cipher" holds if, over the 20 keys, the middle leak share
  for own lines is under 0.25, the middle leak share for arbitrary cuts is over 0.5, and own lines is below
  arbitrary cuts for at least 18 of the 20 keys.
- **Void if:** the middle tie inside lines is under 0.01 bits for the enciphered verse. Then there is nothing
  to leak and the test says nothing.
- **Scrambled:** expected to have no tie inside lines at all (under 0.005), so no share is worked out.
- **Prediction:** the mark is met (65%). The main way to miss: this verse repeats a line's thought in the next
  line, which may tie neighbouring lines together.
- **What could fool us:** one poem in one language. Its plain letters have only a weak tie to start with.

> **Outcome of the verse cipher test, 24 December 2026.** The mark was met. Tie inside lines of the enciphered
> verse: middle 0.013 bits (above the 0.01 "void" line, but only just). Leak share with own lines: middle 0.05.
> With arbitrary cuts: middle 0.96. Own lines leaked less for 19 of 20 keys. Scrambled: no tie anywhere.
> To be frank: the tie to leak is small here, so this is a clean but thin result.

### Follow-up 4 claims, written before the second half was touched

Written 24 December 2026 after exploring on the first half (36 Currier B pages with 9,416 words; 44 Currier A
pages with 4,919 words). The numbers in brackets are what the first half showed. Each claim is checked on the
second half with the same programs, unchanged: `src/tie_explore.py check`, `src/tie_more.py mix check`,
`src/tie_more.py inside check`, `src/tie_makers.py check`. Ranges are the value give or take 1.96 standard
errors, found by leaving out one page at a time. Nothing below may be changed after the second half is run.

Several of these are already in print for the whole book (see `SEARCH.md`): that y then q is about half the
tie, that the tie reaches only the next word, that place in the line explains little, that it stops at line
ends and perhaps at drawings. For those, the check is whether *our* numbers hold on leaves we had not used for
this question. They are not new claims.

**Claim 1. Several habits, two big ones.** In Currier B:
(a) y then q is the biggest single pair and carries 30% to 60% of the tie [44%];
(b) r then a is the second biggest [27%];
(c) at least three "habit axes" stand above the shuffle [4];
(d) with the five heaviest signs dropped one after another, some tie is left: its range stays above zero
    [0.066, range 0.053 to 0.079].
In Currier A: (e) y then q carries under 30% [20%]. *Pass:* all five. *Chance we give it:* 60%.

**Claim 2. The last sign and the first sign carry nearly all of it, and it reaches one word only.**
(a) In B and in A, what the whole first word adds beyond its last sign is under 40% of the tie
    [B 0.061 of 0.262; A 0.057 of 0.133: note A is at 43%, so we expect A may fail];
(b) in B, the same for what the rest of the second word adds beyond its first sign [0.038];
(c) in B and in A, the tie two words away is under 0.02 bits [0.008; 0.009], and three words away its range
    holds zero.
*Pass:* (a) in B, (b), and (c). *Chance:* 75%.

**Claim 3. The tie stops at a drawing, as at a line end, and is stronger at unsure spaces.**
"Habit score": how much of the sure-space habit (learned on other pages) shows across a kind of gap.
(a) In B, the score across drawings is under half of the score for sure spaces in the same lines
    [0.08, range 0.01 to 0.20, against 0.46, range 0.35 to 0.54; only 120 pairs];
(b) in A, the same [0.04 against 0.16; 202 pairs];
(c) in B and in A, the range of the score across line ends holds zero [-0.03; 0.02];
(d) in B and in A, the score across unsure spaces is above the score across sure spaces, and their ranges do
    not overlap [B 0.92 against 0.46; A 0.62 against 0.18];
(e) in B and in A, words just after a drawing look partly like line-first words: their mean "start" score
    lies between that of middle words and that of line-first words [B 0.09 between -1.32 and 1.57].
*Pass:* (a), (c) and (d). (b) and (e) are reported. *Chance:* 55%, because drawing gaps are few.

**Claim 4. Words are chosen to fit, not changed to fit, as far as this test can see.**
The test and what each cause gives are described at the top of `src/tie_more.py`. For y then q in B:
(a) the two crude change rules (first sign swapped for q; q put in front of any word) give a changed share
    under 0.15, below the lowest of the eight made texts in which words really were changed that way
    [0.01 and 0.05, against 0.41 and 0.34];
(b) the fine rule (q put in front of a word that starts with o) gives a changed share below the lowest of the
    eight changed texts [0.25 against 0.34], and inside the lowest-to-highest span of the eight chosen texts
    [0.19 to 0.33].
*Pass:* (a) and (b). *Chance:* (a) 90%, (b) 50%. If (b) fails we say "cannot tell chosen from changed for the
one realistic rule", which is nearly what the first half already says: its range (0.23 to 0.39) reaches the
changed texts.
Also reported, no mark: the same for r then a, n then ch, n then o, l then k, and for the first word of the pair.

**Claim 5. It is not place in the line, page, scribe or drift.** In B and in A the tie moves by less than 0.02
bits whether the shuffle holds still nothing, the page, the page and the place counted from the line start, or
the page and the place counted from the line end; and by less than 0.03 when it holds the line still
[B 0.264, 0.262, 0.261, 0.262, 0.251]. Every section and scribe with 800 pairs or more has a tie whose range
is above zero. *Pass:* all. *Chance:* 85%.

**Claim 6. Two kinds of pair.** In B, taking "liked inside words" to mean above 0 in the inside-word table:
y then q, n then ch and n then o are not liked inside words; r then a, l then k, s then a and o then l are
[-4.5, -5.9, -4.9; 0.7, 1.7, 2.3, 2.2]. And over all pairs, the inside-word liking across sure spaces is above
zero with its range clear of zero, and higher still across unsure spaces [0.69; 1.90]. *Pass:* all.
*Chance:* 70%.

**Claim 7. The edge sign is most of the story in the book, and a small part of it in real text.** No second
half is needed for the real texts; the book's side is claim 2. Stated here so it cannot be reshaped: at the
book's size, the whole second word adds 0.31 (verse) and 0.85 (plant list) bits beyond its first sign, and the
whole first word adds 0.55 and 0.62 beyond its last sign. In the book's first half these are 0.02 and 0.06.
*Pass:* in the second half of B both stay under 0.15.  *Chance:* 90%.

**Claim 8. Neither maker gets everything.** The two makers are described at the top of `src/tie_makers.py`.
Both had 300 settings; the ten best of each are frozen in `results/tie_makers_search.json`. On the second
half's shape and numbers:
(a) the copy-and-change maker C has the join in range and letters within 0.05 of the book's [2.02 against
    2.00], and the tie across its line ends is under 0.03 bits;
(b) C misses at least six of the twelve scored numbers [it missed ten on the first half; among them split
    words, the space rule, words seen once, near copies, and the inside-word liking];
(c) the cipher maker V does not get letters as easy to guess as the book's: its whole range is above the
    book's value by 0.2 or more [2.38 to 2.80 against 2.00];
(d) V leaks across line ends: its middle value is above 0.03 bits [0.087];
(e) V misses at least six of the twelve.
*Pass:* all five. *Chance:* 80%.
A known soft spot, seen on the first half: the book's own line-end value is a little below zero (-0.02, give or
take 0.03), which puts it just outside C's narrow range. So "in range" is also reported with the book's own
noise allowed for.

**What was tried while exploring, and will not be run again on the second half:** a page-bootstrap error range
(dropped: it pushes every tie upward); a first test of chosen-against-changed built on what the rest of the
word knows (dropped: made texts showed it cannot tell the two apart); a first inside-word table that divided
by the wrong totals (replaced). All are in `TRIED.csv`.

> **Outcome of the claims, 24 December 2026, after the one run on the second half.** Nothing above was changed.
>
> - Claim 1: passed. y then q 44%, r then a 23% and second, 4 axes, 0.079 left (0.063 to 0.095); A 18%.
> - Claim 2: passed. Whole first word adds 31% of the tie in B (and 23% in A, which we had expected to fail);
>   rest of the second word 21%; two words away 0.008 in B and -0.010 in A; three words away holds zero.
> - Claim 3: **failed.** Part (c): in B the habit score across line ends was 0.09 (0.02 to 0.16), not zero.
>   Parts (a) and (d) held: drawings 0.16 against 0.47 for sure spaces in the same lines; unsure spaces 0.82
>   against 0.44 in B and 0.74 against 0.19 in A. The reported parts (b) and (e) also held.
> - Claim 4: passed. Crude rules 0.00 and 0.02, against 0.38 and 0.32 at the lowest. Fine rule 0.27, below the
>   lowest changed text (0.36) and inside the chosen span (0.19 to 0.31). Its range, 0.22 to 0.46, again
>   reaches the changed texts, so this is a lean and not a settled point.
> - Claim 5: passed. B 0.253, 0.251, 0.249, 0.250, line 0.241. A 0.150, 0.144, 0.139, 0.143, line 0.132.
> - Claim 6: passed. y then q -6.1, n then ch -9.5, n then o -4.4; r then a 0.9, l then k 1.6, s then a 2.2,
>   o then l 2.3; sure spaces 0.41 (0.28 to 0.53), unsure 1.66.
> - Claim 7: passed. 0.036 and 0.079, both under 0.15.
> - Claim 8: passed. C: join in range, letters 0.03 above the book at its middle (0.054 at the top of its
>   range), line-end tie 0.002, 8 of 12 missed. V: letters 0.40 or more above, leak 0.085, 8 of 12 missed.
>
> Seven of eight. The write-up is `TIE.md`.
