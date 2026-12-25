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
  2019). It is Java source and a prebuilt Java file. Java is not on this laptop, and we were told to install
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
- **Follow-up 3.** The program was not run (no Java on this laptop, nothing installed). No rebuild. The authors'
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

## Follow-up 5. Could the text be numbers?

Written 24 December 2026, before any number text was scored and before the new tests were run on the book.
Exploratory. No decoding. The held-back leaves stay shut.

**The idea.** The "words" are numbers or data, not words of a language: amounts, a count, a table, or a code
book where each number stands for a word.

- *For:* signs keep a tight order inside words (as m, d, c, l, x, v, i do in Roman numerals); letters are easy
  to guess; neighbours are often near copies (as xxi, xxii); word order is weak.
- *Against:* the tie between neighbouring words; many words seen only once; the text is in paragraphs, not tables.

**How the leaves are used.** The same split as follow-up 4 (`data/tie_split.json`). Everything is explored on the
first half. Then claims, predictions and pass marks go into this file under the heading "Follow-up 5 claims,
written before the second half was touched", that is committed, and only then is the second half run, once.

**What earlier steps already used, frankly.**

- The ten measures were taken on all open leaves in steps 3 to 5, and follow-up 4 used both halves for the
  tie. So the book's own ten numbers are not fresh in either half. What is fresh on the second half: where the
  number texts land beside it, and the three new tests (slot grammar, ordering, curves).
- While building the tools, the ten measures were run once on the first half of the book to time them. Those
  are numbers we already had. The new tests were tried on made-up and language texts only.

**The number texts** (`src/numbers_make.py`, settings fixed there before any score): eight kinds, two settings
each, so 16; six variants each (plain; each line starts again; a check sign in front of each word, worked out
from the word before; the same with each line starting again; long amounts carried over into a second word;
the same with each line starting again); three seeds each. Every kind gets the same tries. Nothing is tuned
after seeing a score. If a setting turns out badly chosen, it stays, and we say so.

**The measures.** The ten frozen ones, unchanged, on the book (Currier A and B apart) and on every text poured
into the same layout. "Nearest" is worked out one way, fixed here: each gap to the book is divided by the
spread of that measure over the language texts, ciphers and nonsense on the same layout; the distance is the
root mean square of the ten gaps; a measure a text cannot give counts as 2 spreads; a "hit" is a gap of half
a spread or less.

**The three direct tests** (`src/numbers_tests.py`, settings fixed there):

1. *Slot grammar.* One master row of signs; a word fits if its signs can be read off the row left to right
   (repeats allowed, as in iii). Fitted on half of the different words, scored on the other half, and scored
   again on false words (the same words with signs scrambled, and random words of the same lengths). The score
   is "gain": share of unseen words that fit, less the share of scrambled words that fit, averaged over word
   lengths 3 to 7 so that short words do not decide it.
2. *Ordering.* A value for each word, fitted on half of the pages and scored on the other half: are
   neighbours' values alike, and do values go steadily up along a line, more than in a shuffle?
3. *Curves.* The first-digit law on first signs; how evenly the last signs and the slots are filled.

**What would count against the idea** (written before running):

- *Measures.* No kind of number text, in any variant, lands nearer the book than the nearest language text,
  cipher or nonsense does, in both A and B. Or the best kind still misses five or more of the ten.
- *Letters.* Numbers written one sign per digit should have letters that are hard to guess. If so, plain
  place-value numbers are out, and only Roman-style or several-signs-per-digit writing stays possible.
- *The tie.* Only the check-sign and carried-over variants can tie one word to the next. If none of them has
  the tie, the stop at line ends and the letters right at the same time, the idea has no account of the tie.
- *Slot grammar.* The book's gain is inside the range of the language texts. (If instead it is above every
  language text and at least half way to Roman numerals, that fits the idea. But if rule-made nonsense scores
  as high, the slots do not point to numbers in particular.)
- *Ordering.* The book's "alike" and "trend" are no higher than the highest language or nonsense text, or
  under a quarter of the weakest ordered number text (counts, sorted lists, tables). That would rule out
  counts, lists and tables. It would say nothing about scattered amounts or a code book.
- *Curves.* First signs no closer to the first-digit law than in the language texts, and slots no more evenly
  filled than in language texts.

**Our guess before starting:** it looks like numbers, 10%; we cannot tell, 40%; the kinds of number text we
built are clearly not it, 50%. Most likely single result: the slot grammar fits the book far better than any
language (others have shown slot structure, without this comparison), the ordering test finds nothing, and no
number text matches the tie and the words seen once together.

### Follow-up 5 claims, written before the second half was touched

Written 24 December 2026 after exploring on the first half only. The programs are frozen as committed with this
text. The second half is run once: `python src/numbers_run.py check measures`, `check direct`, `check closest`.
Number texts and nonsense get new seeds (4, 5, 6); language texts are read from further on in each book.
First-half values are in square brackets. "Chance" is our guess that the claim holds.

What the first half showed, in short: no number text is nearer the book than the published copy-and-change
sample is; the book keeps its signs in order far better than any language but far worse than Roman numerals,
and rule-made nonsense does as well or better; neighbours do not rise or fall like a count or a list.

**Claim 1. No number text is the nearest.** In A and in B, the nearest number text (a kind and variant, middle
distance of its three seeds) is farther from the book than the nearest language text, cipher or nonsense.
[A: fast table, plain, 2.53 against the published sample's 2.38. B: fast table, carried over with fresh lines,
1.66 against 1.51.] *Pass:* both A and B. *Chance:* 60%. The gaps are thin, and the distance is crude.

**Claim 2. The best number text misses most measures.** The number text with the lowest distance (mean of A and
B) hits 4 or fewer of the ten on average, and no kind and variant averages more than 5 hits.
[Nearest: 2.8 hits. Most hits by any: 4.3.] *Pass:* both parts. *Chance:* 85%.

**Claim 3. Letters sort the ways of writing numbers.** In A and in B: every text written in Roman numerals (all
variants) has letters at least 0.3 easier to guess than the book's (M1 lower); every plain base-20 text has
letters at least 0.8 harder; and the plain several-signs texts (middle seed) are 0.2 or more harder.
[Book 2.17 and 2.00. Roman at most 1.65 and 1.63. Base 20 at least 3.23. Several signs 2.57 to 2.60.]
*Pass:* all three in A and B. *Chance:* 80%.

**Claim 4. No number text has the tie, the stop and the letters together.** Take the middle of the three seeds.
"Tie": M3 between half and double the book's. "Stop": M4 can be worked out and is under 0.25. "Letters": M1
within 0.3 of the book's. No kind and variant has all three in A, and none has all three in B.
[Tie and stop together: six kinds in A and five in B, all with each line starting again, most with amounts
carried over; all but one are Roman-written with letters 0.45 or more too easy. The one exception, a code book
in several signs with carried amounts and fresh lines, has letters 0.33 too hard in A and no stop in B.]
*Pass:* none in A and none in B. *Chance:* 65%.

**Claim 5. Signs in order: more than language, much less than Roman numerals, no more than rule-made nonsense.**
Gain on unseen words, plain row, word lengths 3 to 7. In A and in B:
(a) the book is above every language text and cipher [0.21 and 0.27, against at most 0.11 and 0.14];
(b) the book is under half of every Roman-written number text [which are 0.85 or more];
(c) the table-and-card nonsense is above the book [0.63 and 0.59];
(d) with rows fitted on the first half and scored on second-half words the first half never had, the book is
    still above every language text and cipher scored the same way [not run yet: there was no second text].
*Pass:* all four in A and B. *Chance:* 70%.
Also reported, no mark: the row with five extra places [book 0.46 and 0.47; languages and ciphers at most 0.27;
Roman 0.86 or more]; the published sample [0.19 and 0.18]; the book with signs scrambled inside words [0.01].

**Claim 6. Neighbours do not rise or fall like a count, a list or a table.**
(a) In A and in B the book's "trend" (edge words left out) is under half that of every count and sorted list,
    plain or with fresh lines [book 0.10 and 0.18; those texts 0.49 or more], and its "up" share is under 0.6
    where theirs is 0.7 or more [0.53 and 0.54; 0.74 or more].
(b) In A and in B the book's "alike 2" is under 0.2, and every plain table and accounts text is 0.3 or more
    [0.05 and 0.09; 0.34 or more].
(c) In B the book's trend is above zero by more than twice its standard error, and above every language text,
    cipher and nonsense text [0.18, standard error 0.03; others at most 0.03]. A is not claimed [0.10, 0.07].
*Pass:* all three. *Chance:* 70%.
Also reported, no mark: "alike 1" [book 0.13 and 0.31; five language books and their ciphers at most 0.26; the
plant list 0.54; check-sign number texts about 0.5]. It picks up the tie itself, so it is not a sign of numbers.

**Claim 7. The slots are not filled evenly.** In A and in B the book's slot evenness is no more than 0.05 outside
the range of the language texts and ciphers, and at least 0.2 under every plain Roman-written number text.
[Book 0.45 and 0.50; languages and ciphers 0.40 to 0.62; Roman-written 0.76 or more.] *Chance:* 85%.

**Claim 8. No first-digit curve.** In A and in B at least one language text or cipher has first signs as close
to the first-digit law as the book's, or closer. [Book 0.12 and 0.08; closest language or cipher 0.05 and
0.07; true base-20 amounts 0.03.] *Pass:* both. *Chance:* 55%. In B it could go either way.

**Our reading if the claims hold:** the text does not look like numbers of any kind we built. The slot order is
real but is not a mark of numbers. What stays open: a code book written in a notation we did not build.

**What was tried while exploring** (all in `TRIED.csv`): the trend and the "alike" figures were first plain
correlations; made-up texts showed that a few odd lines swamp them, so both became rank-based. The ridge was
first applied before centring and missed a plain count; it is now applied after. A "steady" figure (three
words in a row all up or all down) was dropped: a sorted list scored no better than chance on it. A fourth
curve, "slot dependence", is reported but claims nothing: it did not separate Roman numerals from language.
None of these was tried on the book before it was fixed. Known weak settings, left as they are: the base-20
amounts are never long enough to be carried over, so that variant equals the plain one; and the uneven count
runs to 25,000, which additive Roman numerals write as a very long row of m.

## Follow-up 6. Five new ideas

Written 24 December 2026, before any of the new tests was run on the book. Exploratory. No decoding. The
held-back leaves stay shut. Code: `src/ideas_*.py`. Another agent is on follow-up 5 at the same time; its
number texts are not repeated here, and its code-book result is quoted when it is in.

**How the leaves are used.** The same split as follow-ups 4 and 5 (`data/tie_split.json`). Everything is
explored on the first half. Then claims and pass marks go into this file under the heading "Follow-up 6
claims, written before the second half was touched", that is committed, and only then is the second half
run, once.

**What earlier steps already used, frankly.**

- The ten measures were taken on all open leaves in steps 3 to 5. Follow-up 4 used both halves for the tie,
  and follow-up 5 used both halves for the ten measures. So the book's ten numbers, the size of the tie and
  its stop at line ends are not fresh in either half.
- Fresh on the second half: where the new made-up texts land beside the book, the look-alike test, the filler
  scores, the stroke groupings and the other reading orders.
- Before this was written: the new code was run on a few tiny made-up inputs to see that it does not crash,
  and the layout of the first half (words per line) was counted. No score was read, and nothing new was
  measured on the book.

**Same tries for every made-up text.** Idea 1: 12 kinds (4 strengths, 3 cipher settings), 3 seeds each, on
each of the 2 Latin texts we hold. Idea 2: 4 makers, 3 seeds each, 2 Latin texts. Idea 3: 6 planting rules, 6
ciphers each. Idea 5: 10 planted orders, 3 texts each. Nothing is tuned after a score is seen. A badly chosen
setting stays, and we say so. Second-half texts get new seeds (4, 5, 6) and read each book further on.

**Allowing for five ideas.** A "hit" on the first half counts only if it would be rarer than 1 in 100 by
chance (0.05 shared among five ideas), after any sharing inside the idea, and only if it comes back on the
second half. Where no chance value can be worked out, a hit needs the pass mark in both Currier A and B.

**"Nearer to the book than what we had."** Worked out exactly as in follow-up 5: the ten frozen measures, each
gap to the book divided by the spread of that measure over the language texts, ciphers and nonsense on the
same layout; the distance is the root mean square of the ten gaps; a hit on a measure is a gap of half a
spread or less. The bar is the nearest of those comparison texts. On the first half follow-up 5 found that
to be the published copy-and-change sample (about 2.4 in A and 1.5 in B, 5 of 10 measures), with every
number text farther away. A made-up text is "nearer" only if the middle of its three seeds beats the bar in
both A and B.

**Three small new numbers** (`src/ideas_common.py`), in bits: "ends", how much "this is the last sign of its
word" tells about which sign it is; "starts", the same for the first sign; "place", the same for first,
middle, last or only sign together.

**Earlier work found (six searches, 24 December 2026).**

- Shortened Latin: we found no test with a long machine-readable shortened text. One blog made a shortened
  copy of a Latin book and compared word length only ([Edwards, May 2024](https://www.goodreads.com/author_blog_posts/24737779-voynich-reconsidered-latin-as-precursor); read through a summary tool).
  Lindemann and Bowern (in `KNOWN.md`) say changes of this kind do not bring the letters to the book's level.
- Strokes: the keeper of the typed copies has an "analytical alphabet" that orders the strokes into families
  ([voynich.nu, May 2025](https://voynich.nu/extra/sta-aaa.html); read through a summary tool, which gave
  the same split for two of the tall signs, so one line of our second mapping is a guess). We found no test
  of the tie between words at stroke level.
- Reading order: one draft compares left to right with right to left, sign by sign, and finds the book a
  little easier to guess right to left ([Parisel, September 2025](https://arxiv.org/abs/2509.10573); method
  and numbers read through a summary tool). It has no column or first-sign test. We found none elsewhere.
- Fillers: a 2001 master's paper took the tall signs out to see if they were fillers and found against it
  (search result only). We found no finder checked on planted fillers.
- Look-alike words: that similar words stand near each other is Timm's main finding (2014, 2016; in
  `KNOWN.md`). The search found no test that holds section and Currier language still (search result only).

### Idea 1. Shortened Latin

*Settings* (`src/ideas_latin.py`). Three strengths on top of plain: light (-us, -rum, -que, final m, con-,
per, pro, prae, m or n dropped before a consonant), medium (light, and et, est, non, the qu- words, -ur,
-bus, er and re left out), heavy (medium, and about fifty common words cut to two or three letters, and any
word still longer than six signs cut to three signs, a mark and its last sign). Each rule is used 9 times in
10. Each extra sign is one sign; the "9" sign stands for -us at word ends and con- at word starts, as in real
hands. With no cipher, and under the project's many-signs cipher with one or two code groups a letter. Texts:
the 1484 travel book and the 1753 plant list. The rules are from general knowledge of the handbooks; no real
shortened manuscript is copied.

*Prediction.* Shortening makes letters harder to guess, not easier, because it removes the most
predictable letters. It gives special word ends. It does little for the tie.

*Pass marks, each against plain Latin from the same book under the same cipher setting, middle of 3 seeds:*
(a) easier letters: M1 lower by 0.2 or more at some strength; (b) special word ends: "ends" at least half
way from plain Latin to the book; (c) the tie: M3 at least half the book's. Each in both A and B layouts for
the travel book. (d) nearer than what we had, as defined above.
*Our chances:* (a) 15% with no cipher; (b) 60%; (c) 15%; (d) 20%.

*What would count against it.* Letters get harder at every strength with no cipher, and the tie stays
under half the book's in every setting. Then shortening alone does not explain the two oddest facts, and
under a cipher it adds nothing the cipher did not already give.

### Idea 2. Each word is one symbol

*Settings* (`src/ideas_words.py`). Four makers, each turning every word of a Latin text into its own group of
signs. Free a1: 37 signs, the commonest words get the shortest groups (1 to 4 signs). Free a2: 20 signs,
groups of 2 to 5 by chance. Parts b1: class sign, detail, ending, all from one set of 15 signs. Parts b2:
the same with separate signs for each place in the word (38 signs). The class is found from where a word's
stem turns up in the text, as a stand-in for its subject; the detail numbers the stems of a class from the
commonest down; the ending sign comes from the Latin ending. Follow-up 5's code book (each word a number) is
the nearest thing already made, so it is quoted, not rebuilt.

*Prediction.* Free choice: letters much harder to guess than the book's (M1 above 3.5), word order as strong
as Latin's, no tie. Parts: letters easier than free choice but still harder than the book's for b1; more
near copies than a language; a small tie at best.

*Pass mark.* Nearer than what we had, as defined above. *Our chances:* free 3%, parts 25%.

*The prediction on the book itself* (`lookalike()` in `src/ideas_words.py`). If related words look alike,
words that look alike should keep to the same pages. Two different words "look alike" if one change (swap,
add or drop one sign) turns one into the other; both must be seen 3 times or more. Each such pair gets a
partner pair: the same first word with a word that is as common as the second but three or more changes
away. For every two words on one page we count how often they are a look-alike pair, and how often a partner
pair, and divide each by the same count after the words are dealt out again inside pages of the same
section, Currier language and scribe. "Quotient" is the look-alike figure over the partner figure. Closeness
is held still by doing this apart for words in the same line, 1 or 2 lines apart, 3 to 5 apart, 6 or more
apart, and on the two sides of one leaf. Ranges come from leaving out one of 20 groups of pages at a time.

Copying nearby words would also make look-alikes share a page, so the shape matters. Class signs predict a
quotient that stays up at a distance. Copying predicts one that falls off with distance.

*Pass mark for "fits class signs":* in A and in B the quotient at 6 or more lines apart is above 1 with its
range clear of 1, and its excess there is at least half the excess at 1 or 2 lines apart.
*Check on made-up texts, same test:* the parts texts should pass that mark; the published copy-and-change
sample should fail it. If they do not separate, we say the test cannot tell the two causes apart.
*What would count against it:* the far quotient is not clear of 1, or the excess falls to under half.
*Our chances:* look-alikes share pages at all, 80%; the fall-off looks like copying, 65%.

### Idea 3. Fillers

*Settings* (`src/ideas_fillers.py`). A "cut" takes out one sign everywhere, or only as first sign, or only as
last sign, or collapses its repeats. Named cuts: q anywhere; a first o; a last y; repeated e; repeated i.

*The finder.* For each cut: how much does the word that is left tell about whether something was cut from
it? 0 means nothing (filler-like), 1 means everything (a real part of the word). Words whose cut form is
seen fewer than 5 times are left out; a cut needs 30 words on each side.

*Check first, on planted fillers.* Six rules (in front of a word, after it, inside it, a sign written
double, in front depending on the word before, and one of the text's own signs re-used in front), each
planted into six ciphers of real text (Latin, Italian, German; letter for letter and many signs).
*Mark:* a rule is "found" if the true filler has the lowest score of all cuts in 5 of its 6 texts. The
finder is usable if 4 of the 6 rules are found. If not, we say so and stop: the book's scores are listed but
not read. If usable, the line between "filler-like" and "real" is set half way between the highest score of
any found filler and the lowest score of any real sign in those texts, before the book is scored.
*Our chance that it is usable:* 70%. "Double" and "re-used" are the doubtful ones.

*On the book.* A named cut is filler-like if its score is under that line in both A and B.
*Prediction:* none is (65%); q comes lowest of the five. But the published copy-and-change sample, which has
no message and so no fillers, will score about as low on the same cuts. If it does, a low score in the book
shows that words are built from parts that come and go, not that anything is a filler.

*What is left after a cut.* The ten measures on the cut text, and its distance to the nearest language text,
cipher and nonsense text, against the same for the uncut book, and against the same cut made on every other
common sign in that place. *Mark for "moves towards a language":* the distance to the nearest language text
falls by 0.3 spreads or more, by more than for any other sign in that place, in A and B.
*Prediction:* none does (75%). Cutting q takes away much of the tie in B (known from follow-up 4).
*Warning written first:* step 2 showed these measures cannot tell cipher from nonsense, so "towards cipher"
and "towards nonsense" are reported but not read as evidence.

### Idea 4. Pen strokes

*Settings* (`src/ideas_strokes.py`, where the three mappings are written out sign by sign). Map 1, "shape
parts": our own finest split (a = curve + short line, o = curve + closing curve, and so on). Map 2, "stroke
families": after the analytical alphabet named above, which keeps a, o, y, d, l and q whole. Map 3, "curve or
line, then a finish": a coarse split where n, r and s share one rising tail and y, l and m one falling tail.
For a yardstick the letters of plain Latin and Italian are split into book-hand strokes too (our own rough
table).

*What is measured.* The ten measures and the place numbers on the text written as strokes. Then the main
test: swap the last sign of a word for its last stroke and the first sign of the next word for its first
stroke. That lumps signs together, so the tie can only fall. Does it fall less than when the same signs are
lumped together by chance (2,000 chance groupings, same number and sizes of groups)? And a second look: does
the way strokes meet inside words match the way they meet across spaces better than signs do?

*Pass mark for "the join is stroke meeting stroke":* in B, for at least 2 of the 3 maps, the share of the tie
kept is above 99 in 100 chance groupings; in A the share kept is above the chance middle for those maps.
*Our chance:* 50%.
*Predictions, no mark:* letters get easier to guess per stroke in the book and in Latin alike, and the gap
between the two stays about as wide (60%); the stroke match inside and across beats the sign match by 0.1
or more in at most one map (60%).
*What would count against it:* stroke groups keep no more of the tie than chance groups do.

### Idea 5. Reading order

*Settings* (`src/ideas_order.py`, where each reading and what its shuffle holds still are written out).
Twelve other readings: words right to left; down a column counted from the left and from the right (words,
and signs); every other line; back and forth; bottom to top; the first words of the lines read down (signs,
and words); first signs of lines read down; last signs of lines read down. Two normal readings are given for
scale. Each reading is compared with 5,000 deals that keep the layout. A plain mirror reading has the very
same pairs as the normal one, so this method cannot test it; we say so and do not claim anything about it.

*Check first, on planted orders.* Latin, Italian and German poured into the layout in each of 8 hidden
orders, plus "none" (chance order) and "normal". *Mark:* each planted order is flagged by its own reading in
3 of 3 texts (chance of 0.05/12 or less), and the "none" and "normal" texts raise at most 2 false flags in
72. A reading whose planted order is not found is not read on the book.
*Our chance that all 8 are found:* 70%.

*On the book.* *Mark for a hidden order:* a reading has a chance value of 0.0004 or less on the first half
(0.05 shared among 12 readings, 2 Currier languages and 5 ideas), comes back at 0.004 or less on the second
half, and its tie above the deals is larger than that of the normal reading of the same kind.
*Predictions:* no reading beats the normal one (90%). "Down a column" may be flagged weakly, because words
are known to resemble the words above them (50%); that would be the known copying habit, not a new order.
*What would count against a hidden order:* no reading clears the mark.

> **Outcome of the follow-up 5 claims, 24 December 2026, after the one run on the second half.** Nothing above
> was changed.
>
> - Claim 1: passed. A: nearest number text 1.95 (code book in base 20) against 1.56 (published sample).
>   B: 1.73 (fast table, carried, fresh lines) against 1.60 (German 1464).
> - Claim 2: passed. The nearest number text hits 2.5 of ten; the most by any kind and variant is 4.0.
> - Claim 3: passed. Book 2.14 and 1.99. Roman-written at most 1.64 and 1.65. Base 20 at least 3.15 and 3.34.
>   Several signs 2.53 to 2.72.
> - Claim 4: passed, narrowly. None in A, none in B. In A the code book in several signs, carried, with fresh
>   lines, missed the tie mark by 0.007 bits and the letters mark by 0.03.
> - Claim 5: passed. Book 0.22 and 0.27; languages and ciphers at most 0.12 and 0.10; Roman-written at least
>   0.82; table-and-card nonsense 0.62 and 0.63. Carried rows: book 0.15 and 0.19, language texts at most 0.06
>   and 0.09. The cipher part of (d) is empty: cipher keys differ between the halves, which we had not thought of.
> - Claim 6: passed. Trend 0.21 and 0.19, counts and lists at least 0.51; "up" 0.55 and 0.53 against at least
>   0.76; "alike 2" 0.07 and 0.13 against at least 0.32; B trend 8 standard errors above zero and above every
>   other text (at most 0.04).
> - Claim 7: passed. Book 0.47 and 0.50; languages and ciphers 0.40 to 0.56; Roman-written at least 0.76.
> - Claim 8: **failed** in B. Book 0.096, closest language text or cipher 0.102. In A it held by 0.002.
>
> Seven of eight. The write-up is `NUMBERS.md`.

## Follow-up 7. The real gaps between words, measured from traced ink

Added 24 December 2026. Exploratory. No decoding. The held-back leaves are not in the data at all: they were
cut out of the map before this follow-up began, and the programs refuse the folder if one turns up.

**The question.** `TIE.md` says the tie between neighbouring words is two habits. Group 1 (`y` then `q`) is
said to sit at clear, wide spaces. Group 2 (`r` then `a`, `s` then `a`, `l` then `k`, `o` then `l`) is said to
be the inside of a word carrying on over a narrow space. Nobody here had measured a gap. This follow-up
measures them.

**The data.** Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0), snapshot of 22 November 2026.
For every word and letter it gives the traced ink, in pixels of Yale's page photographs. No photograph is
used. Most of the map is machine-placed; a person checked 385 of the words on our open leaves.

**How a gap is measured** (`src/gaps.py`). Only ink is used, never the word boxes.

- The "band" is the strip where small letters sit. A straight line is fitted through the middles of the small
  letters (`a o e c i`) of each line of text, so the band follows the slope of the line. Ink above or below
  the band (tails, loops, tall signs) does not count.
- Main width (g1): the smallest clear run between the two sides, over the rows of the band. "Closest ink at
  the same height."
- Checks: edge to edge inside the band (g2), closest ink in any direction with all the ink (g4), edge to edge
  of all the ink (g3, the crude way), the middle clear run (g1m), and g1 with stray ink counted (g1s).
- Unit: the middle height of the small letters of the line (of the page if the line has under 8 of them).
- The same is done between every two signs inside a word.

**How the halves are used.** The halves of `data/tie_split.json`. Widths were measured and explored on the
first half only (84 pages). The second half is measured and analysed once, after this section is committed,
with `python src/gaps.py check` and `python src/gaps_explore.py check`. The programs refuse the second half
until the line below is in the committed plan.

**To be frank about what was already used.**

- Follow-up 4 used both halves for the tie, the pairs and the unsure spaces. So the tie itself is not fresh on
  the second half. Only the widths are.
- Before the split was applied here, the map's word list was matched against our typed text on all open
  leaves. That used word spellings and trust labels only. No width, box or ink of the second half was read.
- Others have measured gaps before (`SEARCH.md`, section 4): two sizes of gap at about 0.25 and 1.47 letter
  heights; unsure spaces mostly narrower than word spaces; `q` words sitting close to whatever comes before.
  Where our numbers repeat those, they are checks, not new findings.

### Follow-up 7 claims, written before the second half was touched

Numbers in square brackets are what the first half showed. Ranges are the value give or take 1.96 standard
errors, leaving out one page at a time (40 groups of pages when there are more than 60). Widths are in
small-letter heights. Paragraph text only. Nothing below may be changed after the second half is run.

**Claim 1. The machine-placed ink gives the same widths as the person-checked ink.** For the same two signs,
the person-checked width less the machine's middle width is within 0.05 of zero for gaps inside words [0.00,
572 gaps] and within 0.15 of zero for gaps between words [+0.05, 268 gaps]. *Chance:* 75%.

**Claim 2. Three sizes, not two.** Middle widths: inside a word 0.15 to 0.30 [0.23]; unsure space 0.60 to
0.95 [0.77]; sure space 1.40 to 1.75 [1.57]. With the first half's cut-off of 0.71: under 6% of inside gaps
are at or over it [3.1%], under 6% of sure spaces are under it [3.0%], and 45% to 75% of unsure spaces are at
or over it [60%]. The order inside, unsure, sure also holds for g2 and g4, with ranges that do not touch.
*Chance:* 85%.

**Claim 3. The two signs say "space or no space", but not how wide.** Guessing space or no space from the two
signs alone, learned on other pages, is right 92% to 97% of the time [94.9%]. The two signs together explain
under 15% of the spread in the width of sure spaces [5.9%]. One gap is like the next gap in its line: after
taking the signs off, the correlation is over 0.15 [0.30]. *Pass:* all three. *Chance:* 80%.

**Claim 4. `y` then `q` does NOT sit at wide spaces.** In Currier B its sure spaces are narrower than sure
spaces in general [-0.18, range -0.23 to -0.12], narrower than `q` after other signs [-0.22, -0.33 to -0.12]
and narrower than `y` before other signs [-0.27, -0.35 to -0.19]. *Pass:* all three below zero, with the
whole range below zero. *Chance:* 70%. If this holds, that half of `TIE.md`'s reading is wrong.

**Claim 5. Group 2 sits at somewhat narrower spaces, but they are real spaces.** In Currier B:
(a) group 2 sure spaces are narrower than sure spaces in general, whole range below zero [-0.25, -0.31 to -0.18];
(b) the middle width of `r` then `a` and of `l` then `k` at sure spaces is at least twice the middle width of
    the same pair inside words [1.33 against 0.56; 1.10 against 0.37];
(c) under 20% of `r` then `a` and of `l` then `k` sure spaces are under 0.8 wide [7.5% and 13%].
*Pass:* all three. *Chance:* 70%. If this holds, "the inside of a word carrying on over a narrow space" is
too strong for sure spaces. It may still be fair for unsure spaces.

**Claim 6. The tie is stronger where the words stand closer.** In Currier B, the tie over the narrower half
of the sure spaces less the tie over the wider half is above zero, whole range above zero, three ways: raw
width [0.22, 0.16 to 0.27]; with each sign's usual width taken off [0.11, 0.06 to 0.17]; with the page's usual
width taken off as well [0.11, 0.06 to 0.15]. And joining the spaces narrower than 1.0 leaves a tie at least
0.03 lower than joining the same share of spaces at random [0.215 against 0.268]. Currier A: only the sign of
the raw figure is claimed [0.10]. *Pass:* all of these. *Chance:* 65%.

**Claim 7. Split words lean to narrow gaps, and width alone does not draw better word breaks.**
(a) In A and in B, neighbours at a sure space whose joined spelling is also a word are a bigger share of the
    narrowest fifth of gaps than of the widest fifth [B 5.5% against 3.0%; A 8.9% against 2.7%].
(b) In A and in B, that share at unsure spaces is at least four times the share at sure spaces [B 35.5%
    against 3.7%; A 30.2% against 4.6%].
(c) In A and in B, no measured cut-off from 0.6 to 1.5 gives fewer split words (M6) than the typist's own
    breaks with unsure spaces joined [B: lowest 0.111, against 0.050; A: 0.067 against 0.036].
*Pass:* all three. *Chance:* 60%.

**Claim 8. Joining narrow spaces does not make known longer words.** In A and in B, after joining the spaces
narrower than 1.0, the share of words (copies counted) whose spelling is seen more than once is within 0.03 of
the same share after joining as many spaces at random [B 0.722 against 0.712; A 0.636 against 0.634].
*Chance:* 75%.

**Claim 9. The scribe squeezes at the end of a line, and it does not change the above.** In A and in B the
last gap of a line (lines of 6 words or more) is narrower than the middle gaps, signs taken off, whole range
below zero [B -0.27, -0.35 to -0.19; A -0.32, -0.55 to -0.09]. With the last two gaps of every line and all
lines with a drawing left out, claim 6's second figure for Currier B is still above zero, whole range above
zero [0.14, 0.05 to 0.23]. *Pass:* both. *Chance:* 65%. Drawings: no claim. On the first half, gaps next to
a drawing were narrower in A [-0.24] and no different in B [+0.02].

**Our reading if the claims hold.** At sure spaces the "words" are whole as far as the pen shows: the gaps are
one clear size, about six times the gap inside a word, and hardly any are as narrow as an inside gap. The tie
is not two habits told apart by gap width. Both groups sit at spaces a little narrower than usual, and the
whole tie is stronger where words stand closer. Unsure spaces are a real third size, in between, and there the
two pieces often do make a known word.

**What was tried while exploring** (all in `TRIED.csv`). Six ways of measuring a width. A first variance sum
that clipped wide gaps but not overlaps, and so was swamped by a few badly placed words; widths are now kept
between -0.5 and 4. A "both signs held still" figure for single pairs: it cannot work for `y` then `q`,
because that pair is most of the `q` gaps and so sets the `q` level itself; the two one-sided comparisons
replace it. Word breaks drawn by width at nine cut-offs: they made more split words, not fewer, because a few
badly placed letters open false breaks inside words. So a second kind was added: keep the typist's breaks and
only join the narrow ones, against joining as many at random. A check that holds the page still was added
after seeing that the page explains about a seventh of the spread.

### Follow-up 6: the two checks on made-up texts (run before the book was scored)

Run once with `python src/ideas_run.py selftest`; numbers in `results/ideas_selftest.json`. No setting was
changed afterwards. One crash on tiny inputs was fixed in `src/ideas_words.py` (it cannot change a real run).

**The filler finder is usable.** The true filler had the lowest score of all cuts in 36 of 36 texts, so all
six rules are "found" (mark: 4 of 6). Scores of the true fillers: -0.01 to 0.31. Lowest score of any real
sign: 0.33. As the plan says, the line is set half way: **a cut scoring under 0.317 is filler-like.** The gap
is thin at one point (a re-used sign at 0.31, a real sign in one Italian cipher at 0.33); elsewhere real signs
score 0.57 or more.

**The reading-order method finds some planted orders and not others.**

| Planted order | Flagged by its own reading | Read on the book? |
|---|---|---|
| Down the columns | 3 of 3 texts | Yes |
| First signs of lines | 3 of 3 | Yes |
| Last signs of lines | 3 of 3 | Yes |
| Words right to left | 3 of 3, but the same reading is also flagged in all 3 texts in normal order | Only against the normal reading |
| Every other line | 2 of 3 (missed in Latin) | No |
| Bottom to top | 2 of 3 (missed in Latin) | No |
| First words of lines | 2 of 3 (missed in Latin) | No |
| Back and forth | 0 of 3 | No |

- The mark (each order found in 3 of 3) is met by four orders and missed by four. The readings that go from
  one line to the next have only about 900 pairs, and the Latin text's own normal line-to-line tie could not
  be seen either. So those four readings are listed for the book but not read.
- The false-flag mark (at most 2 in 72) is missed: "words right to left" was flagged in all 3 texts in normal
  order. That is a real tie seen from the other side (the first sign of a word and the last sign of the word
  after it), not noise. So this reading means something only if it is larger than the normal one, which the
  book's mark already asks. The chance-order texts raised 0 flags in 36.
- "Down a column, counted from the right" was not planted, so it is listed but not read.

## Follow-up 8. Does the text behave like recipes?

Written 24 December 2026, before any of the new tests was run on the book. Exploratory. No decoding. The
held-back leaves stay shut. Code: `src/recipes_make.py`, `src/recipes_tests.py`, `src/recipes_run.py`.

**The idea.** The text is a set of recipes or remedies: short closed entries that open and close with set
words ("Take ...", "... and serve it forth"), follow one order (what to take, what to do, how to serve), and
repeat set phrases and amounts.

- *For:* the last section is short paragraphs, each marked with a star, about as long as a medieval recipe.
  Lines and paragraphs behave as units. A recipe text has a strong tie between neighbouring words.
- *Against:* the book is known to have very few runs of words that come back, and weak word order.

**The recipe text.** The Forme of Cury, English cookery of about 1390, in the printed edition of 1780
(Project Gutenberg 8102). Both medieval rolls in it are used: the Forme of Cury itself (195 recipes, about
11,300 words) and the older roll printed after it (91 recipes, about 5,300 words). The editor's preface,
notes, numbers, contents table, index and other papers are cut away; `src/recipes_make.py` and `SOURCES.md`
say how. It is one book in one language, so a second kind of list is set beside it wherever the test allows:
the plant list of 1753, entry by entry.

**How the leaves are used.** The same split as follow-ups 4 to 7 (`data/tie_split.json`). Everything is
explored on the first half. Then claims and pass marks go into this file under the heading "Follow-up 8
claims, written before the second half was touched", that is committed, and only then is the second half
run, once. The comparison texts are split too: the first half of the recipes goes with the first half of the
leaves, and each other text is read further on for the second half.

**What earlier steps already used, frankly.**

- The book's ten measures were taken on all open leaves in steps 3 to 5, and follow-ups 4 to 6 used both
  halves for them. So the book's own ten numbers are not fresh in either half. Fresh: where recipes land.
- That paragraphs open with a few special signs, and that first lines of paragraphs are special, is well
  known. It is held still here (below), not counted as a finding.
- That the book has few repeated runs of words is in print (see the end of this part). So the set-phrase test
  is a repeat on our pages, with a recipe text beside it.
- Before this was written: the recipe cutter and the tests were tried on the recipes, the other comparison
  texts and made-up texts. On the book only the layout of the first half was counted (paragraphs and words
  in each section). No score was taken on the book.

**Part 1. The ten frozen measures.** Unchanged, on the book (Currier A and B apart) and on seven texts: the
recipes, the plant list and the five books. Sizes are matched: the Currier B pages are cut to 8,000 words,
so that the recipes can fill the layout in each half without using a recipe twice. Each text is measured:

- poured into the book's own lines (as every comparison text has been so far);
- in the recipes' own lines: each recipe is its own paragraph, each step its own line (a step ends where the
  edition has a point; a piece longer than 12 words is cut again before "and"). The other six texts are
  poured into that same shape, so we can see what the layout does by itself;
- the plant list also with one entry a line, and the verse also in its own verse lines.

**Part 2. In cipher.** Every one of those texts, in every layout, also (a) in the project's many-signs cipher
with one code group a letter, (b) with two code groups a letter, (c) shortened in the scribes' way (the
"medium" rules of follow-up 6, `src/ideas_latin.py`, fixed there; they are Latin rules, most of which English
scribes also used, and they do nothing to Hebrew) and then put in the cipher. Three keys each. In the
recipes' own lines the lines are fresh: every line ends where a step ends.

Every text gets the same tries. Nothing is tuned after a score is seen. "Nearer to the book" is worked out as
in follow-ups 5 and 6: each gap is divided by the spread of that measure over the language texts, ciphers
and nonsense of follow-up 5 on the same layout; the distance is the root mean square of the ten gaps; a hit
is a gap of half a spread or less. The bar is the nearest of those older texts.

**Part 3. Structure tests** (`src/recipes_tests.py`, settings fixed there). An entry is a paragraph of the
book, a recipe, a plant-list entry, or a paragraph of a prose book as its edition prints it. Entries under
five words are left out everywhere. On the book: Currier A, Currier B, the star section and the plant
section, each by itself.

1. *Openings.* The chance that two entries open with the same word. The known first signs are held still in
   two ways. "Sign held": the chance left over once each opening word is swapped for a random word with the
   same first sign from elsewhere in the text. "Sign off": the first sign is taken off every word first. Also
   for the first two words.
2. *Closings.* The same for the last word, with the last sign held or taken off.
3. *A fixed order.* How much the place in the entry (fifths) tells about which word stands there, with the
   first and last word of each entry left out and a shuffle inside each entry taken off. Three kinds of
   "kind of word": the 50 commonest words as themselves; the word's last sign; its first sign. Also with the
   whole first fifth of each entry left out, because first lines are known to be special.
4. *Set phrases.* The share of runs of three words seen again within the next 1,500 words, less the same
   share when the words are shuffled.

Ranges: each number give or take 1.96 standard errors, found by leaving out a tenth of the entries (or an
eighth of the pages) at a time; for cipher texts the lowest and highest of three keys.

"Repeated amounts" has no test of its own: without reading the text an amount cannot be told from any other
repeated word. It is covered only as far as set phrases cover it.

**What would count against the idea** (written before running):

- *Measures.* In no layout and no cipher do the recipes land nearer the book than the nearest of the five
  books treated the same way; or the best recipe text is still farther than the nearest text we already had.
- *Openings and closings.* With the edge sign held, the book's paragraphs open and close alike no more than
  the paragraphs of the prose books do, or under a quarter as much as the recipes do. One of the two failing
  is a point against; both failing is a clear miss.
- *Order.* The place in the paragraph tells no more about the word than in the prose books, or under a
  quarter of what it tells in the recipes.
- *Set phrases.* Runs of three words come back no more than in the prose books, and under a quarter as much
  as in the recipes. This is expected. It counts fully against plain recipes. It counts against recipes in a
  cipher only if the recipes in the two-groups cipher still beat the book.
- *The last section.* The star paragraphs are no higher than the plant section on openings, closings and
  order (the gap is inside its range). Then nothing here marks the last section out as recipes.

**What would count for it:** the book above every prose book and at least half way to the recipes on
openings and closings with the sign held, and on order, in both Currier languages, with the star section
clearly above the plant section.

**Our guess before starting:** it looks like recipes, 7%; some recipe-like structure in the star section but
no fit overall, 25%; we cannot tell, 23%; clearly not like these recipes, 45%. Most likely single result: the
book's paragraphs open alike mostly because of the known first signs, close alike a little, keep some order
by place (first lines), and have almost no set phrases, where recipes have very many.

**Earlier work found (four searches, 24 December 2026; search summaries only, no page opened).**

- The last section is called the "recipes" section because of its starred short paragraphs
  ([voynich.nu, quire 20](https://voynich.nu/q20/)). Tiltman studied it, and Petersen wrote each paragraph on
  one line to look for a shared structure.
- Stolfi compared the starred paragraphs, entry by entry, with a Chinese book of remedies: 328 entries of
  about 32 words against 357 of about 36
  ([Note 061](https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/061/Note-061.txt),
  [Note 077](https://ic.unicamp.br/~stolfi/voynich/Notes/063/077/Note-077.txt)). He also notes that where a
  paragraph breaks in that section is often unsure
  ([Note 086](https://ic.unicamp.br/~stolfi/voynich/Notes/086/model-report.html)).
- A 2026 draft counts four-word runs that come back in three or more paragraphs: none in the book, 54 in a
  Latin cookery book, 213 in English recipes of the 1300s ([arXiv 2609.20835](https://arxiv.org/pdf/2609.20835)).
  So the set-phrase result is already reported, with a recipe text.
- Timm counts only 35 runs of three or more words that come three times or more
  ([arXiv 1407.6639](https://arxiv.org/pdf/1407.6639)).
- Paragraphs open with a few tall signs (Tiltman; a 2022 paper measures it by scribe,
  [CEUR 3313, paper 12 or 13](https://ceur-ws.org/Vol-3313/paper13.pdf)), words in first lines are longer
  (Timm), and signs drift down a paragraph (Feaster 2022).
- Not found: openings and closings scored with the first sign held still, or a place-in-paragraph test, set
  beside a medieval recipe text and a list. Four searches is a small net.

### Follow-up 8 claims, written before the second half was touched

Written 24 December 2026 after exploring on the first half only. The programs are frozen as committed with
this text. The second half is run once: `python src/recipes_run.py check structure` and `check measures`.
Cipher keys are new (4, 5, 6). The prose books and the plant list are read further on. The recipes of the
second half are the rest of the Forme of Cury and the whole older roll, which spells differently and opens
its recipes with "nym" and "tak" as well as "take". First-half values are in square brackets. "Chance" is
our guess that the claim holds. "The four parts of the book" are Currier A, Currier B, the star section and
the plant section. "Clear of zero" means the value less 1.96 standard errors is above zero.

What the first half showed, in short: the book's paragraphs do not open or close with set words at all once
the known first signs are held still, runs of three words almost never come back, and place in the paragraph
tells nothing about the word. Recipes do all three very strongly. On the ten measures the recipes are no
nearer the book than the texts we had. Two things fit: a paragraph is about as long as a recipe, and recipes
in their own lines have a tie between neighbours that stops at line ends.

**Claim 1. No recipe text is the nearest.** In A and in B, the nearest recipe text (any layout, any cipher;
middle distance of its three keys) is farther from the book than the nearest text we already had.
[A: 2.61, two-groups cipher in own lines, against the published sample's 2.38. B: 1.71 against 1.54.]
*Pass:* both A and B. *Chance:* 65%. The gap in B is thin and the distance is crude.

**Claim 2. Recipes miss on word order, on pairs that come back and on words seen once.** For the recipes plain,
in the one-group cipher and shortened then in cipher, in both layouts, in A and in B (middle key): word order
(M2) is at least 0.05 above the book's [0.11 to 0.14 against -0.02]; word pairs that come back (M9) at least
0.2 above [0.39 to 0.69 against 0.06 and 0.10]; words seen once (M8) at least 0.10 below [0.51 to 0.53
against 0.72 and 0.69]. *Pass:* all three, in every one of those 12 texts. *Chance:* 70%.

**Claim 3. What recipes do get: the tie, and its stop when each step is a line.** Plain recipes in their own
lines have a tie (M3) at least as large as the book's and a share left at line ends (M4) under 0.25
[0.43 and -0.03 in A; 0.43 and 0.04 in B]. The same recipes poured into the book's lines leave a share over
0.5 [1.08; 0.74]. In the one-group cipher in own lines the tie is at least half the book's and the share
left is under 0.25 [0.20 and -0.04; 0.19 and 0.00]. *Pass:* all, in A and B. *Chance:* 75%.

**Claim 4. No set openings.** In each of the four parts of the book: the chance that two paragraphs open with
the same word is under 0.01 [0.001 to 0.002]; and with the first sign held it is not clear of zero and under
0.01 [-0.015 to -0.001]. For the recipes the chance is 0.2 or more and, sign held, 0.1 or more [0.92; 0.71].
At least four of the six other texts (five books and the plant list) have a higher chance than every part of
the book [all six: 0.012 to 0.163]. *Pass:* all. *Chance:* 75%.

**Claim 5. No set closings.** In each of the four parts, the chance that two paragraphs close with the same
word, last sign held, is not clear of zero and under 0.02 [-0.002 to 0.005]. For the recipes it is 0.05 or
more [0.23]. *Pass:* all. *Chance:* 80%.

**Claim 6. No fixed order of words by place; a small drift of first signs.**
(a) In each of the four parts, "order" for the 50 commonest words is under 0.02 and under a quarter of the
    recipes' [0.004 to 0.007 against 0.104].
(b) The first-sign order is clear of zero in at least three of the four parts [all four: 0.010 to 0.020]. This
    is the known habit of first lines, not a finding.
(c) With the first fifth of each paragraph left out, the first-sign order is under half of the recipes' in
    each part [0.003 to 0.010 against 0.028].
*Pass:* all three. *Chance:* 65%.

**Claim 7. No set phrases, and what a cipher could hide.** In each of the four parts, runs of three words come
back less than 0.01 more often than in a shuffle [0.001 to 0.002]. Plain recipes: 0.1 or more [0.205]. Recipes
in the two-groups cipher: under 0.01 too [0.001], so this test cannot speak against recipes in such a cipher.
But the openings still can: in the two-groups cipher the recipes' chance of a shared opening word is 0.02 or
more for each key, and above every part of the book [0.054 to 0.063 against 0.002]. *Pass:* all. *Chance:* 75%.

**Claim 8. The star section is no more recipe-like than the plant section.** Five numbers: openings with the
sign held, closings with the sign held, order for the commonest words, order for first signs, runs of three.
For at least four of the five the star section less the plant section is inside 1.96 joint standard errors
of zero, and for none is the star section higher by more than a quarter of the recipes' value.
[All five inside: -0.009, -0.004, +0.002, -0.007, 0.000.] *Pass:* both parts. *Chance:* 75%.

**Our reading if the claims hold:** the book does not behave like these recipes or like the plant list. Its
entries have the size of recipes and nothing else of them that we can measure. A cipher that gives a word
many spellings would hide set phrases, but would have to hide the opening word too, and two spellings a
letter do not manage that.

**What was tried while exploring** (all in `TRIED.csv`): the cutter was changed twice before any score: two
headings in small letters in the older roll were at first read as recipe text, and "an" was at first taken
as "and" when cutting long steps. The structure tests were run on shuffled recipes 30 times to see that they
give zero; openings come out 0.003 high, which is far below anything claimed. Nothing was changed after a
score on the book was seen. Known weak points, left as they are: the Finnish verse has only 27 long entries
in each half; the prose books' paragraphs are the printed edition's, headings and all; the "order" test
mixes place in the paragraph with place in the line for the book.

### Follow-up 6 claims, written before the second half was touched

Written 24 December 2026 after exploring on the first half only. The programs are frozen as committed with
this text. The second half is run once: `python src/ideas_run.py check latin`, then `words`, `pages`,
`fillers`, `strokes`, `order`, and `python src/ideas_firstsigns.py check`. Made-up texts get new seeds (4, 5,
6) and read each book further on. First-half values are in square brackets, Currier A first, then B.
"Chance" is our guess that the claim holds.

**What changed while exploring, frankly** (all in `TRIED.csv`):

- One maker (free a2) ran for ever: it asked for more two-sign groups than exist. It now draws another length
  when one is full. No score had been seen.
- The q cut was skipped in Currier A because q is rare there. Named cuts are now always made.
- The stroke test first took a textbook small-sample term off each tie. With many rare signs that took off
  too much and gave "shares kept" above 1, which cannot be. It now takes off the mean of re-dealt copies.
- The reading-order deals could pair a line with itself, which made every line-to-line test too hard to pass.
  That was seen because two readings came out far *below* their deals. Fixed, and the planted-order check was
  run again: the same four orders found, the same four not, so the table above stands.
- After that fix one reading was flagged (first signs of lines). A closer look at it was added
  (`src/ideas_firstsigns.py`). It is exploring, on the first half only.

**Claim 1. Shortened Latin does not get easier letters, special word ends or the tie.** For the 1484 travel
book, in the A and B layouts, middle of three seeds:
(a) with no cipher, every strength has letters harder to guess than plain Latin [plain 3.33; 3.38 to 3.47];
(b) "ends" for the heavy strength with no cipher is 0.13 to 0.25, under half way to the book [0.18, 0.19;
    plain 0.10; the book 0.50, 0.53];
(c) the tie is under half the book's in all 12 kinds [largest 0.058 against the book's 0.127; 0.038 against 0.260];
(d) no kind is nearer the book than the nearest comparison text [best 2.65 against 2.38; 1.64 against 1.51].
*Pass:* all four in A and B. *Chance:* 70%. (c) is tight in A.

**Claim 2. A word-for-symbol text does not come nearer either.** For the travel book, A and B layouts:
(a) both free-choice makers have letters at 3.5 or more [3.85 to 4.04];
(b) parts b2 has letters within 0.5 of the book's [2.42 against 2.17; 2.43 against 2.00], and both parts
    makers have more near copies than the book [0.13 to 0.16 and 0.11 to 0.13, against 0.072 and 0.063];
(c) both parts makers have a tie under 0.02 [0.007 to 0.009];
(d) no maker is nearer the book than the nearest comparison text [best 2.72 against 2.38; 1.67 against 1.51].
*Pass:* all four. *Chance:* 80%.

**Claim 3. Look-alike words share pages, but mostly when they are close together.** In A and in B:
(a) at 1 or 2 lines apart the quotient is above 1 with its range clear of 1 [1.30 (1.17 to 1.43); 1.21
    (1.11 to 1.32)];
(b) at 6 or more lines apart the excess is under half of that [1.06, a fifth; 1.09, two fifths];
(c) on the other side of the leaf the range includes 1 [1.03 (0.94 to 1.12); 1.00 (0.93 to 1.07)].
So the mark for "fits class signs" is not met. Also (d): the published copy-and-change sample again has a
lower quotient at 6 or more lines than at 1 or 2, with its range there clear of 1 [1.59, then 1.25 (1.12 to
1.38)]. *Pass:* all four. *Chance:* 60%. B is close to the half-way line.
To be frank about the check on made-up texts: our class-sign texts were flat, as they should be [1.25 near,
1.14 far], but their far range did not clear 1 [0.98 to 1.30]. By our own rule the test is too weak to rule
class signs out. It can say the book's pattern has the shape that copying gives.

**Claim 4. Repeats of e and i behave like fillers; q, a first o and a last y do not.** The line is 0.317. In A
and in B:
(a) q, a first o and a last y score above the line [0.50, 0.46; 0.49, 0.56; 0.70, 0.83];
(b) repeated e and repeated i score under it [0.20, 0.26; 0.19, 0.11];
(c) in the published copy-and-change sample, which has no message, repeated e and repeated i also score
    under it [0.09 to 0.12];
(d) plain Latin and its many-signs cipher have no cut under the line [lowest 0.57].
*Pass:* all four. *Chance:* 65%. Repeated e in B is near the line.
*Our reading if it holds:* a low score does not show a filler. It shows that the book's words, like the
copying sample's, come in pairs that differ only by a repeat. A language or a simple cipher of one does not
do that.

**Claim 5. Nothing moves towards a language when a named sign is cut.** No named cut meets the mark (nearest
language text closer by 0.3 spreads or more, and by more than for every other sign in that place) in both A
and B [a first o and a last y meet it in B only; they move just as far towards the ciphers and the
nonsense]. And cutting q lowers the tie in B by 15% to 40% [0.256 to 0.193, a quarter] while the letters
stay within 0.03 [2.00 to 1.99]. *Pass:* both. *Chance:* 80%.

**Claim 6. The join between words is not better described as stroke meeting stroke.** In A and in B:
(a) no map keeps more of the tie than 99 in 100 chance groupings [nearest: stroke families, beaten by 28 and
    25 in 1,000];
(b) the share kept is highest for stroke families, then shape parts, then curve or line [0.92, 0.57, 0.32;
    0.94, 0.64, 0.45];
(c) per stroke the book's letters are at 1.5 to 2.0 for every map, and plain Latin split into strokes is
    within 0.25 of 2.1 [book 1.65 to 1.93 and 1.56 to 1.76; Latin 2.10 and 2.08].
*Pass:* all three. *Chance:* 70%.
Reported, no mark: the match between inside-word and across-space pairs, signs against strokes [signs 0.61
and 0.53; shape parts 0.80 and 0.62; stroke families 0.62 and 0.66; curve or line 0.41 and 0.48].

**Claim 7. One reading shows order: the first signs of the lines, read down. It looks like a habit.**
(a) It comes back in A and in B at a chance of 0.004 or less, with a tie above the deals larger than the
    normal line-to-line reading's [0.131 bits, 6.2 spreads; 0.094 bits, 5.8 spreads; both 1 in 5,000].
(b) In A and in B a line starts with the same sign as the line above less often than after dealing [7.9%
    against 13.8%; 12.1% against 15.3%]; there is no tie two lines apart (under 2.5 spreads) [-0.3; 0.1];
    and the first words of neighbouring lines are not near copies more often than after dealing (within 2.5
    spreads) [0.0; 0.3].
(c) No other counted reading reaches a chance of 0.004 in A or B [lowest: words right to left, 0.022 and 0.050].
(d) "Words right to left" stands above its deals by under a tenth of what the normal reading does [0.009
    against 0.127; 0.003 against 0.258]. In Latin, Italian and German in normal order it is 0.4 to 1.1 times.
*Pass:* (a) alone decides whether the reading "held"; all four for the claim. *Chance:* (a) 65%; all four 45%.
*Our reading if it holds:* the scribe avoided starting a line with the sign that starts the line above. That
is a tie about a fifth as strong as a real text spelt down the margin gave in the planted check (0.45 to
0.74 bits). It reaches one line only. We cannot rule out a hidden text spelt with a many-signs cipher, and
say so.

## Follow-up 9. What makes a line avoid the first sign of the line above?

Written 24 December 2026, before any of the new checks was run. Exploratory. No decoding. The held-back
leaves stay shut. Code: `src/linestarts_*.py`, all new files. Write-up: `LINESTARTS.md`.

**The finding being followed up** (follow-up 6, `IDEAS.md`): a line tends not to start with the sign that
starts the line above. Seen 8% against 14% dealt (Currier A) and 12% against 15% (Currier B) on the first
half; 3% against 11% and 9% against 15% on the second half.

**Frankly: this is not a clean test of whether it exists.** Both halves of the open leaves have been used for
it. Everything here is run on all open leaves together, with each half shown beside it. Whatever comes out
is a description and an attempt to break the finding, not a fresh confirmation. A clean test would need the
held-back leaves, and they are not touched here.

**Words used.** A "pair" is a line and the line right below it in the same paragraph. The paragraph's first
line is left out, as before, because it is a special line. "Seen" is the share of pairs where both lines
start with the same sign. "Expected" is that share worked out with no habit between the lines. "Shortfall"
is expected less seen, in points of a percent. "Ratio" is seen divided by expected; 1.00 means no habit.
Ranges: give or take 1.96 standard errors, found by leaving out one page at a time; for a comparison with
shuffles, the band that holds 95 of 100 shuffles. Each shuffle count is 2,000.

### Part 1. Try to kill it

The expected rate is worked out in four ways that do not lean on each other:

1. *Shuffle inside the paragraph.* The lines of a paragraph (its first line stays) are put in a random
   order. The exact answer is also worked out with a formula, to check the shuffle program.
2. *Other paragraphs, same place.* The lower line of each pair is swapped for a line from anywhere in the
   same Currier language that stands at the same place: same section, same count from the paragraph's top
   (1, 2, 3, 4 to 5, 6 to 9, 10 or more) and the same yes or no for "last line of its paragraph". This holds
   still how signs are used from top to bottom. It drops what one paragraph has in common, so it should give
   a lower expected rate and is the harder test.
3. *No shuffle at all.* The seen rate one line apart is set beside the seen rate two, three and four lines
   apart in the same paragraphs.
4. *Small shuffle.* Lines are shuffled only inside blocks of four neighbouring lines of a paragraph. This
   holds still any slow change down the paragraph or the page.

Is the program fooling us? Before the book is scored, the whole program is run on made-up first signs with
no habit between lines: (a) signs drawn by place in the paragraph only; (b) signs drawn with each paragraph
having its own favourites; (c) two kinds of line taking turns, as a split line would give; (d) a planted
habit, to see that it is found. 200 texts of each kind on the book's own layout.

Dull causes, each tested by taking it away and measuring again (Currier A and B apart):

| Dull cause | The check |
|---|---|
| Paragraph-first lines and tall signs | Also leave out the second line of each paragraph; leave out every pair where either line starts with a tall sign (k, t, p, f and their bench forms); break a paragraph at every line that starts with p or f, in case a paragraph mark is missing; leave out the last line of each paragraph |
| The shuffle | Ways 1 to 4 above, and the made-up texts |
| Lines split by drawings | Leave out pairs where either line has a drawing in it; use only pages with no such line; with the glyph map, keep only pairs whose starts stand under each other (see part 2) |
| Labels or titles in the text | Keep only plain paragraph lines (type P0 that carry on from the line before), and break the paragraph wherever another type of line stood |
| Page and paragraph lengths | The result for paragraphs of 3 to 5, 6 to 9, and 10 or more lines; and for the top, middle and bottom third of the page |
| How signs are cut | The first typed character alone (so ch, sh and the bench forms of tall signs all count as their first stroke); tall signs lumped into one; ch and sh lumped into one |
| The typed copy | The same on the second typed copy (Takahashi), with the same paragraphs |
| A few pages or one scribe | Each scribe and each section alone; the share of pages with a shortfall; the result with the five pages that add most taken out |
| Choices made while searching | Counted, below and in the write-up |

**What would count as killed** (fixed now):

- K1. With any one dull cause taken away, the shortfall is gone in both Currier languages: its range holds
  zero in both, or it falls under a third of the plain shortfall in both. Gone in one language only counts
  as "weakened there".
- K2. The made-up texts with no habit (kinds a and b) show, on average, half the book's shortfall or more, or
  flag a habit more than 1 time in 10 at the 1-in-20 mark. Then the program makes it.
- K3. Ways 1, 2 and 4 disagree with each other by more than the shortfall itself, or way 2 or way 4 leaves a
  range that holds zero in both Currier languages.
- K4. The second typed copy shows under half the shortfall in both Currier languages.
- K5. With the five pages that add most taken out, the range holds zero in both Currier languages; or only
  one scribe shows it.
- K6. The rate two lines apart is as low as the rate one line apart (ranges overlap and both are under the
  expected rate), and three lines apart is low again: then it is two kinds of line taking turns, a matter of
  layout, not a habit of looking at the line above.

If none of these is met we say "it survived these checks", and no more than that.

**Choices already made before this follow-up** (to be counted in the write-up): follow-up 6 tried 12 readings
in each Currier language on the first half; one stood out; the closer look then chose to leave the
paragraph's first line out, to shuffle inside paragraphs, to count "same sign" beside the tie in bits, and
to look 1, 2 and 3 lines apart. The claim was then written down and held on the second half. Every check
run here is counted as well.

### Part 2. Describe it

All on the open leaves together, Currier A and B apart, halves beside each other.

- *Which signs.* For each common first sign: how often it follows itself, seen against expected. For each
  pair of different signs: seen against shuffled, and whether both halves agree in direction.
- *How much of the line start.* The same test for: the first two signs; the whole first word; the second
  sign alone; the first sign with look-alike signs lumped (families fixed here: k t p f; ch sh; the four
  bench forms of tall signs; o a y; d s; l r; q alone); and, among pairs with different signs, whether signs
  of one family follow each other less than shuffled.
- *A first sign put in front?* Line-first words often look like a usual word with one more sign in front.
  The test is run apart for lines whose first word, with its first sign taken off, is a word seen elsewhere
  in the same Currier language, and for the other lines.
- *Closeness and lining up.* From the glyph map (Ryan Allen, CC BY 4.0, held-back leaves already cut out):
  where each line's first word starts, and how far below the line above it stands, in small-letter heights.
  Pairs are cut at the middle value into "close" and "far apart", and into "starts lined up" and "starts
  shifted", and the ratio is given for each.
- *Other places.* The same test for the last sign of lines; the first sign of the second word; the first
  sign of the last word; and for words that stand above each other in mid-line, by count from the left and,
  with the map, by which word really stands above (most overlap sideways). For mid-line words the shuffle
  is inside the lower line (first and last word stay).
- *Near copies.* Is the first word of a line the same as, or one change away from, a word of the line
  above? Counted apart for the first word above ("the same spot") and for the other words above, each
  against lines shuffled inside the paragraph. The same for the second word of the line, for scale.

### Part 3. Texts whose own lines we hold

The same test (way 1, way 3), first letter or first sign of each line:

| Text | Lines | Are the line ends original? |
|---|---|---|
| The published copy-and-change sample | Its own 1,200 lines. It marks no paragraphs, so a new paragraph is taken to start after a line under 40 characters; also run as one block with way 4 | Yes, the program's own |
| Finnish verse | Verse lines, a block of verse is a paragraph | Yes |
| Recipes, one step a line | Follow-up 8's cut at the edition's points | No: ours, from the printed points |
| Plant list by entry | One entry a line, ten entries a paragraph | The entries are original; lines inside an entry are not used |
| Our own makers | Fresh lines on the book's layout: the copy maker and table maker of step 2, and the two tie makers of follow-up 4 (their 10 kept settings each) | Fresh |
| Prose books poured into the book's lines | For scale only | No |

**Predictions.** None of them shows a shortfall. Verse, recipes and the plant list start neighbouring lines
alike more than chance (ratio above 1). Our step-2 copy maker copies the word above, so it is above 1 too.
The published sample and the tie makers sit near 1. If that is right, the habit is a mark that every maker
of the text must match, and none we hold does.

### Part 4. Code against nonsense

Three causes, the smallest text for each, all on the book's own lines (Currier A and B layouts):

- *W, a writer who avoids looking repetitive.* The book's own lines, put in a random order inside each
  paragraph so no habit is left. Then, going down, where a line would start like the line above, the writer
  with a set chance changes the start: either takes the first word of a later line of the paragraph, or
  swaps the line's first word with a later word of the same line. Knobs: the chance, and which of the two.
- *K, a cipher that changes its key at each line.* A Latin or Italian book in the book's lines; each line is
  written with one of a small set of sign tables. Knobs: how many tables (2 to 8), taken in turn or by
  chance but never the same twice running, starting again at each page, each paragraph or never, tables
  unrelated or shifted copies of one table, and which book.
- *C, copying from the line above.* A copy-and-change text where the first word of a line is, with a set
  chance, a changed copy of a word in the line above. Knobs: that chance, the chance that the change falls
  on the first sign, and whether the word copied is the first word above or another one.

Equal tries: 20 settings for each, drawn by chance from these ranges with a fixed seed, 3 texts for each
setting. Nothing is tuned after a score.

Scored against the book on six numbers: the ratio one line apart (s1), two lines apart (s2) and three
lines apart (s3); the tie in bits among pairs with different signs, above shuffles (s4); how much more often
than shuffled the first words are the same or one change apart, in points (s5); and the ratio for the first
sign of the second words (s6). Each gap is divided by the book's own range (1.96 standard errors); a gap of
1 or less is a hit; the distance is the root mean square of the six. Reported for each cause: its best
setting, and the middle and spread over all 20.

**What each predicts** (written before looking; s1 and s5 on the book are already known from follow-up 6,
s2 and s3 partly, s4 and s6 are not):

| | s1, one line | s2, two lines | s3, three lines | s4, other pairs | s5, first words alike | s6, second words |
|---|---|---|---|---|---|---|
| W, writer avoids | Anything from 1 down, by the knob | A little above 1 (about 1.1 to 1.2), because the sign two lines up is free again | About 1 | About 0 | About 0 | About 1 |
| K, key by line | Under 1 only with few tables | Not 1: far above 1 with two tables, under 1 with tables in turn, a peak where the same table comes back | Not 1 | May be above 0 with shifted tables | About 0 | Under 1, like s1: the whole line changes, not only its start |
| C, copy from above | Under 1 only if the change falls on the first sign; otherwise above 1 | Unsure | About 1 | About 0 | Well above 0: the rest of the word is still the copy | About 1 |

For code against nonsense, each result would say:

- W fits best: little. A cipher clerk and a writer of nonsense can both dislike starting two lines alike. It
  would say one thing: the first sign of a line was partly free to choose, so it is not fully fixed by a
  message. A code can leave that freedom (several signs for one letter, signs that mean nothing, or the
  choice of where to break the line), so it does not rule a code out.
- K fits best: that would point to a code, and would be the most interesting result.
- C fits best: that would point to copy-and-change writing, which follow-up 4 could not tell from a cipher
  that looks at what was just written.
- None fits: the habit is a mark we cannot yet make.

**Our guess before starting.** The finding survives the kill checks: 70%. It is killed or cut to under half
by a dull cause: 30% (most likely by lines split by drawings in Currier A, or by the harder expected rate of
way 2). If it survives: W fits best 60%, K 15%, C 5%, none 20%. Closeness and lining up: a little stronger
where lines stand close and starts line up, 55%. Most likely single result: it survives, it is only the
first sign, mid-line words above each other are alike more often than chance (not less), no text we hold
shows it, and it says nothing clear on code against nonsense.

### Follow-up 9, extras added 24 December 2026, late (before any check was run on the book)

The search (`LINESTARTS-SEARCH.md`) shows the habit is **not new**: described on a forum in August 2024 and
measured by at least five projects in November and December 2026, with rates close to ours and a reach of
one line. So the weight moves from "does it exist" to "what makes it". Part 4 gets the most care. These
extras come from that search. None of the code had been run on the book when they were written.

More dull causes, same kill marks as K1:

| Dull cause | The check |
|---|---|
| Two kinds of line taking turns | Besides K6: leave out short lines (the last line of each paragraph, and any line with under half the middle word count of its paragraph), and measure again |
| Only `o` and `q` doing the work | The figure sign by sign; again with every pair left out where either line starts with `q`; the same for `o`; the same for both |
| Lines that break only between words | Prose books poured into the book's lines (part 3) show what line breaks between words give with no habit. Others report 0.87 to 0.94 for this; that is their number |
| An extra sign in front of the first word | Part 2 already splits the lines by it. Added: the same test with the first sign taken off wherever the rest is a known word, so those lines are compared by the sign that would have come first |
| One section carrying it | Each section alone (already planned), with the star pages named. Others report them weak |

If the shortfall is gone without `o` and `q` in both Currier languages, we do not call it killed. We call it
"a rule about `o` and `q`, not a general habit", and say so.

Added to part 2: *one-way order.* Others report that `o` then `q` is common and `q` then `o` is not. For each
two different signs x and y: how often x stands above y against y above x. One number sums it up, "one-way
share": of all pairs with two different signs, the share that go in the commoner direction of their two
signs, less the same share after shuffling inside the paragraph.

Added to part 4, because a plain wish to avoid repeats cannot make a one-way order:

- A seventh score, s7: the one-way share above shuffles. The distance is reported on the six numbers as
  planned and on all seven.
- A fourth cause, *R, a round*: the writer goes through line starts in a set order, as one of the other
  projects suggests ("a procedure that moves on each line"). Smallest text: the book's lines shuffled inside
  each paragraph as for W; then, going down, with a set chance the writer takes for the next line a later
  line of the paragraph whose first sign is the next kind in the round after the kind above. Knobs: the
  chance; the round (three taken from what others report, not from our counts: `d o`, then `q`, then
  `y ch sh`; or `k y d ch o q s sh` one by one; or a round of the eight commonest first signs in an order
  drawn by chance). The same 20 settings and 3 texts as the others.

| | s1 | s2 | s3 | s4 | s5 | s6 | s7, one-way |
|---|---|---|---|---|---|---|---|
| W, writer avoids | by the knob | a little above 1 | about 1 | about 0 | about 0 | about 1 | about 0 |
| K, key by line | under 1 with few tables | not 1 | not 1 | maybe above 0 | about 0 | under 1 | about 0 with unrelated tables; above 0 with tables in turn |
| C, copy from above | under 1 only if the change hits the first sign | unsure | about 1 | about 0 | well above 0 | about 1 | about 0 |
| R, a round | under 1 | under 1 for a long round, above 1 for a round of two or three kinds | not 1 | well above 0 | about 0 | about 1 | well above 0 |

What R would say on code against nonsense if it fits best: a set order of line starts is a procedure. It
could be a key that moves on with each line (code), or a writer's routine for filling the margin
(nonsense or not). By itself it would not settle it; what would help is whether the rest of the line changes
with the kind of line start. So one more number is taken for the book only, not scored: how much the first
sign of the line tells about the signs of the other words of that line, above a shuffle of first words
among lines of the same paragraph.

Our guess, updated: W fits best 40%, R 25%, K 10%, C 5%, none 20%.

Numbers reported by others are quoted as theirs and are not rerun.

### Follow-up 9, extras added after the first runs (24 December 2026, night)

Written after parts 1 to 4 had been run once and their numbers seen. So these are after-the-fact checks.
They are marked as such in the write-up and count for less.

- *The "extra sign in front" check was badly made.* It took a first sign as "extra" when the rest of the word
  is a word seen anywhere in the same Currier language. That turned out true for 74% (A) and 80% (B) of all
  lines, so the check was nearly the same as testing the second sign. By the letter of mark K1 it was met
  (the range held zero in both languages), and we report that. A tighter rule is tried once: the first sign
  counts as extra only when the whole word is never seen away from a line start in that Currier language and
  the rest is seen at least twice. Same test, same mark.
- *Closeness and lining up, inside each page.* The first cut (one middle value for all of a Currier language)
  mixes sections that differ in both layout and strength. Run once more with the middle value taken page by
  page.
- *Two more makers, same 20 settings and 3 texts each, same scores.* None of the four fits all seven numbers:
  W makes the rate and the reach but no one-way order; R makes the order but not the rate. So:
  - *WR, a writer with two habits*: from the lines of the paragraph not yet used, the next line is drawn with
    weights: times (1 less `avoid`) if it starts like the line above, times 2 to the power `pull` if its
    start is the next kind in the round. Knobs: `avoid` 0.1 to 1, `pull` 0 to 2, the round as for R.
  - *VW, a real cipher whose clerk avoids repeats*: a Latin or Italian book in the book's lines, each letter
    with 2 to 4 signs of its own. For the first letter of a line the clerk, with a set chance, takes another
    of that letter's signs if the first choice would repeat the sign above. The message can still be read
    back. Knobs: signs a letter, the chance, the book.
  Prediction: WR can hit all seven with some setting. VW behaves like W (rate and reach yes, order no). If
  both are right, the habit can be made as well by a cipher clerk as by a writer of nonsense, and the scores
  cannot tell them apart.

## Follow-up 10. Is there a repeating period in the text?

Written 24 to 25 December 2026, before any of it was run on the book. Exploratory. No decoding. The held-back
leaves stay shut. Code: `src/period_*.py`, all new files. Write-up: `PERIOD.md`.

**The question.** A repeating-key cipher is broken by looking at the whole text at once: the text matches a
shifted copy of itself best when the shift is a whole number of key lengths. If the writer of the book changed
a key, a table or any other state on a cycle (every N signs, every N words, every line, every page, every
gathering of leaves), the same thing should show here as a peak. Is there one?

This is the classical method only: counting matches at each shift (the "index of coincidence", also called
autocorrelation), a Fourier transform (a way to find regular beats) of that curve, and the Kasiski idea
(note the gaps between repeated runs of signs). No quantum computer is used or claimed. The shared idea is
only "one peak over all the data".

**Words used.**

- *Stream*: the text read one way, as a row of symbols. Five streams: every sign; the first sign of each
  word; the last sign of each word; the whole word; the word's length. Each is taken twice: with `ch`, `sh`
  and the tall bench signs as one sign each, and with every typed letter alone.
- *Offset*: how far a copy of the stream is shifted, in signs or in words.
- *Match rate*: the share of places where the stream and its shifted copy show the same symbol.
- *Clock*: which pairs of places are compared. "Page clock": any two places on one page, up to 400 signs or
  120 words apart. "Line clock": two places in one line, up to 60 signs or 12 words apart. Pairs never cross
  from one page to the next, because the leaves of a half do not follow each other in the book.
- *Near and far*: offsets under 21 signs or 5 words (page clock), under 11 signs or 3 words (line clock), are
  "near". They hold what next-door words do to each other (the tie, the twin words), which is already known
  and is not a period. They are shown but kept out of the period tests.
- *Comb*: for a trial period N, the match rate at the far offsets that are multiples of N, less the match
  rate at the other far offsets. A true period N gives a positive comb at N. Trial periods: 2 to 120 signs
  and 2 to 40 words (page clock), 2 to 20 signs and 2 to 5 words (line clock).
- *Pooled columns*: the classical column test. The stream is dealt into N columns by its place counted from
  the start of the line, or of the page, and the match rate inside the columns is taken. This also finds a
  key that starts afresh at each line or page.
- *Fourier view*: the far part of the match-rate curve is turned into strengths of regular beats, so a
  period that is not a whole number can show.
- *Kasiski count*: runs of 4 signs, 7 signs or 2 words that come back on the same page; is the gap between
  the two places a multiple of N more often than its share? A run that carries on is counted once.
- *Lines, pages, gatherings*: two lines of a page d lines apart (1 to 10) are compared five ways (signs
  anywhere in the line; words anywhere; the sign at the same place; the first sign of the word at the same
  word place, line-first words left out because they are follow-up 9's subject; the whole word at the same
  word place). A round of N lines (2 to 5) gives a positive comb over d. Pages are compared by their signs
  and by their words, by distance in pages of the whole book (rounds of 2 to 6) and in leaves (rounds of 2
  to 4). For gatherings: are two pages of one gathering more alike than two pages of different gatherings
  about as many leaves apart, inside one section?
- *Shuffles that keep the layout.* "In the line": the words of each line are dealt out again inside the
  line; its first and last word stay. "In the page": words are dealt among the same kind of place (line-first,
  line-last, middle) inside the page. For lines: the lines of a page are dealt out again, paragraph-first
  lines stay. For pages: leaves trade places with leaves of the same section and size, and a leaf's two sides
  may swap. A key that steps on with each sign or word cannot survive the first two.
- *z*: how many shuffle spreads a number stands above the shuffle mean. *Chance*: the share of shuffles whose
  biggest z, over everything scanned by that method, is as big as the book's biggest. This is how the count
  of periods and offsets scanned is allowed for: the book's best peak is set against each shuffle's best
  peak, not against one fixed offset.

**What each idea predicts** (fixed now, before looking):

| | Comb in the line (line clock) | Comb over the page (page clock) | Pooled columns | Kasiski gaps | Lines d apart | Pages |
|---|---|---|---|---|---|---|
| Code, key steps with each sign and comes round after N | Peak at N and its multiples if N is under about 20 | Peak at N and all its multiples, as high far out as close by | Peak at N from the page start only if the key starts afresh there | Multiples of N | Nothing special | Nothing |
| Code, key steps with each word | The same, in the word streams | The same, in the word streams | The same | Multiples of N words | Nothing special | Nothing |
| Code, key starts afresh each line | Peak at N | Weak or none | Strong, from the line start | Weak | The same place in two lines matches, **however far apart the lines are** | Nothing |
| Code, a table for each line or page on a round of N | Nothing | Nothing | Nothing | Nothing | Lines N apart more alike than lines N-1 or N+1 apart; lines far more alike inside than between | Pages N apart more alike |
| A keyed step followed by a step that writes a letter as a varying number of signs | Nothing in signs (the period is no longer a fixed number of signs). A key that steps by the word still shows in the word streams | | | | | |
| Nonsense by copying nearby words | Nothing | At most a hump near one line's length that fades at two and three lines | Something from the line start if copies keep their place in the line | No multiples | Lines next to each other more alike, **fading with distance** | Nothing regular |
| Plain language in prose | Nothing | Nothing | Nothing | Nothing | Next-door lines share a few words | Nothing regular |
| Plain language in verse | Maybe | A beat at the verse line's length | Maybe | Maybe | - | - |

**What would count against a repeating key:**

- No comb, pooled column, Fourier beat or Kasiski count reaches the mark in any stream, while step 1 shows
  that a key of that kind and strength would have been found. Then we say "no key of at least that strength",
  not "no key".
- A peak only at near offsets (next-door words), or only at about one line's length and fading with the
  number of lines: that is a habit of looking at what was just written, not a key.
- A peak whose period differs between the two halves, or between the two ways of cutting signs, or that goes
  away when paragraph-first words or the star pages are left out.
- A match between lines that fades with distance (copying) instead of staying flat (a key that restarts).

What would count **for** one: the same period N in both halves, with peaks at N, 2N, 3N that do not fade,
seen by at least two of the four methods, in both shuffles, with and without paragraph-first words.

**Our guess before looking.** No period: 85%. A hump at about one line's length or a place-in-the-line
effect in the pooled columns (line-shaped, not a key): 50%. Next-door lines more alike than far ones: 80%.
A round of lines, pages or gatherings: under 5% each. A true repeating key: under 3%.

**What earlier steps already used** (frankly). Both halves of the open leaves have been measured many times,
but never for this. Things already known that touch it: the tie reaches one word and is nearly gone two
words away (follow-up 4); it does not depend on place in the line (follow-up 4); look-alike words are
commoner in the same and next-door lines and fade with distance (follow-up 6); first signs of lines avoid
the first sign of the line above and show nothing two lines apart (follow-ups 6 and 9); no order was found
reading down columns (follow-up 6). So "near" effects and "next-door lines" are not fresh. The comb, the
pooled columns, the Fourier view, the Kasiski count and the rounds of lines and pages have not been run on
either half before.

### Follow-up 10, step 1: the finder on made-up texts (run before the book)

All on the layout of the first half's Currier B pages (36 pages, 9,416 words); only the layout of the book
was used, none of its words. 200 shuffles each. A text is "flagged" when the comb, the pooled columns or the
Fourier view has a chance of 0.0125 or less. Numbers: `results/period_fakes.json`, `results/period_fakes_weak.json`.

| Made-up text | Flagged? | What the finder said |
|---|---|---|
| Latin, key steps with each sign, length 3, 7, 12, 31 | 4 of 4 | The planted length each time (comb z 110 to 169) |
| The same, key afresh each line, length 7 | yes | 7, mostly by the columns from the line start (z 293) |
| Key steps with each word, length 2 and 5 | 2 of 2 | 2 and 5 (z 105, 141) |
| Weak keys (only the 3 commonest letters change), by sign and by word | 2 of 2 | 7 and 5 |
| Key by sign, then each letter written as 1 to 3 signs | yes, but **wrong** | Said 11, not 7 (z 9.5). The period is smeared, as predicted |
| Key by word, then each letter written as 1 to 3 signs | yes | 5 |
| A table for each line on a round of 2 or 3 (also weak) | 3 of 3 by the round-of-lines test (z 49 to 59) | 2, 3, 2. The sign streams show nothing, as predicted |
| A table for each line, no round | not as a round | Lines far more alike inside than between (z 195) |
| A table for each page on a round of 2 or 4 (also weak) | 6 of 6 at chance 0.02 or less, on the A and B layouts | 2, 4, 2 |
| A table for each gathering (A layout) | not as a round | Same gathering more alike by 0.037 (0.030 to 0.044); every other text had a range holding zero |
| Plain Latin, plain Italian, shuffled Latin, six one-table ciphers of Latin | 0 of 9 | - |
| Plain Finnish verse | **yes** | A beat near 19 to 20 signs. Verse has a real beat. Not a key |
| Our nonsense by copying, 3 texts | **yes**, 3 of 3 | 11 to 12 words in the page; 5 from the line start. It copies from the same place in the line above. Lines one apart very alike (z 68 to 75), fading |
| Our nonsense by table and card, 3 texts | **yes**, 3 of 3 | Its table really does come round (every 13 words) |
| The published copy-and-change sample | no | - |

What step 1 shows:

- The finder finds every planted key, by sign or by word, and gives the right length. It does not flag prose
  or one-table ciphers. So it works, and step 2 goes ahead.
- **A flag is not a key.** Verse, a table that comes round and copying from the line above are flagged too.
  The shape of the peak has to tell them apart (see the marks).
- **Blind spot, as predicted:** a key that steps by the letter, followed by a step that writes each letter as
  a varying number of signs, is flagged but its length is not found.
- **How weak a key is still found** (alphabets differing in one letter only): by sign, found when that letter
  is 3% of the text or more (comb height 0.09 points of match rate, z 5), missed at 1.4%. By word, found at
  12%, 8% and 3%, missed at 6% and 1.4%. So "a few percent of the signs" is the floor.
- The Kasiski count, judged by plain odds, flagged two texts with no period (z 3.9 and 4.4). So it is used
  only as support, and only from z 5 up.
- Rounds of pages: texts with no round reached a chance as low as 0.04. Gatherings can only be tested in
  Currier A (in Currier B a section is nearly one gathering).

### Follow-up 10, step 2: how the book is scored, and the marks (fixed before the book is run)

Runs, for Currier A and B apart, paragraph text only, first half of the open leaves:

- main: signs, shuffle in the line, 1,000 shuffles;
- letters: every typed letter its own sign, 1,000 shuffles;
- shuffle in the page, 400; paragraph-first words blanked, 400; star pages left out, 400;
- lines, pages, gatherings: 1,000 shuffles; once more without the star pages.

Counted: one run scans about 2,500 offsets and periods in 26 views, plus about 280 Kasiski periods.

Marks:

- **A peak**: the comb, the pooled columns or the Fourier view of the main run or the letters run has a
  chance of 0.004 or less (0.05 shared among 3 methods, 2 Currier languages, 2 ways of cutting). Kasiski
  from z 5 counts as support only.
- **A round of lines or pages**: chance 0.0125 or less in its family (0.05 among 2 families, 2 languages).
- **A peak is read as key-like only if all of these hold**: the same period (or a multiple) is the top
  answer of at least two methods; its ladder does not fade (the mean z at its multiples in the far half of
  the offsets is at least half the mean z in the near half, and at least 2); it is still the top answer of
  its view with z 3 or more under the in-page shuffle, without paragraph-first words and without the star
  pages; and it comes back on the second half.
- **It is read as line-shaped** if it sits in the columns from the line start, or at about one line's
  length, and the match between lines fades with the number of lines apart.
- **No peak**: we say "no repeating key that changes a few percent of the signs or more, with a period of 2
  to 120 signs or 2 to 40 words, or a round of 2 to 5 lines or 2 to 6 pages", and we name the blind spot.
- "Near" offsets, "lines apart" and "line as a unit" are described, not tested: texts with no period show
  them too.

### Follow-up 10: what the first half showed, and the claims for the second half

Follow-up 10 claims, written before the second half was touched. 25 December 2026. Numbers:
`results/period_explore_summary.json`. First half: Currier A 44 pages, 4,919 words, 20,556 signs; Currier B
36 pages, 9,416 words, 43,760 signs.

What the first half showed:

- **No peak.** Chance that shuffles do as well, main run: comb 0.62 (A), 0.42 (B); Fourier 0.58, 0.52; pooled
  columns 0.049, 0.013. Letters run: comb 0.54, 0.38; Fourier 0.56, 0.35; pooled 0.067, 0.21. The mark was
  0.004. The biggest comb stood 2.7 to 3.0 spreads up where 95 of 100 shuffles reach 3.7. Kasiski: biggest z
  3.1 (mark 5).
- The nearest miss: in Currier B the first signs of words, dealt into 2 columns from the line start (z 4.8,
  a difference of 0.05 points of match rate). It is line-shaped, tiny, and absent in the letters run.
- **No round of lines** (chance 0.44 A, 0.99 B) **and no round of pages** (0.42, 0.75).
- Described: lines next to each other are more alike, and in Currier B this fades with distance ("signs
  anywhere", in points above shuffles, 1 to 5 lines apart: 0.34, 0.22, 0.17, 0.11, 0.08). In Currier A only
  one line apart stands out (0.21). Under the in-page shuffle Currier B shows a hump in the last signs of
  words at 9 to 10 words, one line's length.
- Gatherings, Currier A only: pages of the same gathering match a little more in their signs, 0.0064
  (0.0023 to 0.0105) on a usual rate of 0.083. In Currier B there are too few pairs to say.

Claims for the second half, each with its mark:

1. *No peak.* In the main run and the letters run, for Currier A and B, the comb, the pooled columns and the
   Fourier view all stay above a chance of 0.004, and no Kasiski z reaches 5. Fails if any does.
2. *No round.* Rounds of lines and rounds of pages stay above a chance of 0.0125 in A and in B.
3. *Next-door lines are more alike, fading in B.* "Signs anywhere", one line apart, less the shuffle mean,
   has a range above zero in A and in B; and in B the value one line apart is above the value four lines
   apart. (Not fresh: follow-up 6 saw look-alike words fade the same way.)
4. *The near miss does not grow into a peak.* The B columns of 2 from the line start (first sign of word)
   stay above a chance of 0.004 as a method. If the same view again stands 3 spreads or more up we say
   "a small place-in-the-line effect, twice seen", no more. Our guess that it is 3 or more again: 40%.
5. *Gatherings in A.* Same gathering less other gathering, signs: range above zero again. Our guess: 50%.
   Found after looking, with no mark set before; it counts for little either way.
6. *One line's length in B under the in-page shuffle.* The best far offset of "last sign of word" is 8 to
   11 words, with z 3 or more. Our guess: 60%.

If claims 1 and 2 hold we say: no repeating key that changes a few percent of the signs or more, with a period
of 2 to 120 signs or 2 to 40 words, and no round of 2 to 5 lines or 2 to 6 pages; with the blind spot named.

## Follow-up 11. A cipher with many spellings of changing length, and a number code in the book's own sign order

Written 25 December 2026, before any of it was run on the book. Exploratory. No decoding. The held-back
leaves stay shut. Code: `src/verbose_*.py`, all new files. Write-up: `VERBOSE.md`.

**The question.** Our earlier ciphers wrote each letter as one fixed small group of signs. Two ideas were
left open by `PERIOD.md` and `NUMBERS.md`:

1. A *many-spellings cipher* ("verbose homophonic"): each plain letter can be written as one of K groups of
   signs, a group is 1 to 4 signs long, and a state that changes through the text picks which group is used.
2. A *number code in the book's own sign order*: each plain word is swapped for a number from a code book,
   and the number is written in slots that follow the order signs keep inside the book's words.

Does either reach the book on the ten frozen measures and the hard ones at the same time?

**Built from descriptions only.** The many-spellings cipher follows what is published about the Naibbe
cipher (Greshko 2025), as read in public summaries: the plain text is cut into pieces of one or two letters,
each written word is one such piece, a letter has about 18 spellings spread over six tables used in shares
of about 5:2:2:2:1:1, and playing cards pick the table. We do not have its tables. Its program was not
downloaded or run. The line-reset version is from the one-line public description in `SEARCH.md`: the last
sign written picks the next table, and it starts again at each line.

**The two makers** (`src/verbose_make.py`). Both take a real text (Latin 1484 or Italian 1350s) and the
book's layout.

*Many-spellings cipher.* Its choices:

- What a written word is: a plain word, or a piece of one or two plain letters (the published way).
- K, the number of spellings a letter has: 2, 4 or 8.
- The rule for the rolling choice, five of them:
  1. *cards*: a fresh chance draw for each letter (the published way), even or uneven shares;
  2. *counter by letter*: spelling 1, 2, ... K, 1, 2, ... never starting again (a hidden repeating key);
  3. *counter by word*: the same, stepping once a word;
  4. *counter by letter, starting again at each line*;
  5. *last sign*: the last sign written picks the spelling; each line starts fresh.
- One table for every place in the word, or separate tables for the first, middle and last letter of a word
  (for pieces: a lone letter, the first of two, the second of two).
- How long the groups are (weights for 1, 2, 3 and 4 signs), and whether a letter's spellings are look-alikes
  that differ by one sign.
- The groups are runs of signs taken from the first half of the book (runs seen at word starts, word ends,
  anywhere, or as whole short words). No group is the start of another in the same table, so the text can
  be read back; a test checks that.

*Number code.* Its choices:

- The code book: every different word of the plain text gets K numbers (K is 2, 4 or 8), listed by how common
  the word is, by the alphabet, or by chance; a word's K numbers are next to each other or far apart.
- The notation: the book's own sign order (the one row of signs fitted in follow-up 5, on the first half)
  is cut into 3 to 6 slots. Each slot has its own digits: nothing (for zero), each of its signs, and if
  needed doubled signs and two signs in row order. A number is its digits written slot after slot.
- Which end of the row holds the small digits, and which digit strings stand for the low digits.
- The same five rolling rules pick which of the word's K numbers is written.
- *Fresh lines and carried numbers*: a share of the longer numbers is written as two words, cut between
  slots, and never over a line end.

**Same search for both.** For each maker and each Currier language: 400 settings drawn by chance, then two
rounds of 100 small changes around the 20 best, for each of two ways of fitting. That is 800 settings a maker
and language, 3,200 in all, every one counted. No setting is added by hand afterwards. If a maker needs a
design change after its first run, the other gets the same number of fresh tries, and both are in `TRIED.csv`.

**Fitted and held out.** Fitting uses the first half only.

- *Narrow fit*: letters (M1), signs in a word, words seen once (M8) and the tie (M3). Four numbers.
- *Wide fit*: those four plus split words (M6) and near copies (M10). Six numbers.
- Never fitted: word order (M2), share of the tie left at line ends (M4), the space rule (M5), endings of
  neighbours (M7), pairs that come back (M9), the tie across line ends in bits, the tie two words away, the
  share of the tie in its biggest pair, what the whole first word adds, the slot order score and the period
  finder. The table of which sign follows which across a space is **not** given to either maker (follow-up
  4 gave it; here the tie has to come from the maker's own rule).
- The loss is the sum of squared gaps, each gap divided by a fixed scale: letters 0.1, signs in a word 0.4,
  seen once 0.07, tie 0.03, split words 0.03, near copies 0.015.
- Put in, not explained, and said so: the sign runs and the sign order come from the first half of the
  book. So easy letters and some slot order are partly built in for both makers.

**Scoring.** For each maker, fit and language the 10 best settings are frozen. Each makes 5 texts with new
seeds. On the second half the same frozen settings, sign runs and sign order are used with the second
half's layout, new seeds and a later part of each plain text.

- *A hit*: the range of the maker's 5 texts (lowest to highest) overlaps the book's own range (its value
  give or take 1.96 standard errors, found by leaving out one eighth of the pages at a time).
- *The seven hard ones*: the tie; the tie across line ends (bits); split words; near copies; words seen
  once; the slot order score (one text a setting; the book's range is its lowest to highest fold); and the
  period finder (200 shuffles on one text of each of the 3 best settings; a hit means not flagged, as the
  book was not; flagged means comb, columns or Fourier view at a chance of 0.0125 or less, the mark used for
  made-up texts in follow-up 10).
- Also counted: hits among the ten frozen measures, and hits among the never-fitted ones.

**The key under a changing-length step** (made-up texts first, no book words). `PERIOD.md` warned that a
key could hide under a step that writes letters as a varying number of signs. Test: Latin in the
many-spellings cipher with the three counter rules, K of 2, 4 and 8, and groups of exactly 1 sign, 1 to 2
signs and 1 to 4 signs, with made-up signs, on the first half's layout. Is each flagged by the follow-up 10
finder? The cards rule and the last-sign rule are run too; they have no period, so the finder should pass
them, and then the period test says nothing about them either way.

**What would make us call the many-spellings cipher alive, dead or still open** (fixed now):

- **Alive**: on the second half, in at least one Currier language, some frozen setting hits all seven hard
  ones at once, misses at most 2 of the other never-fitted numbers, and reads back. We would then say
  "alive on our tests", not "this is the method".
- **Dead, as we built it**: on the second half, in both Currier languages and under both fits, the best
  frozen setting still misses 3 or more of the seven hard ones. That is a statement about this family with
  these rules and 3,200 tries. It cannot show that no cipher of the kind exists.
- **Still open**: anything between. For example 5 or 6 of the seven, or all seven only when four of them
  were fitted and most never-fitted numbers are missed.
- **The number code does better** if its best setting has 2 or more hard hits more than the cipher's best
  in both Currier languages on the second half. It does worse if it has 2 or more fewer. Otherwise "about
  the same".
- **The key escape**: closed for counters if every counter text with groups of 1 to 4 signs is flagged;
  still open if some are not flagged.

**Our guess before running.** Cipher alive 8%, still open 42%, dead as built 50%. Number code better than
the cipher 15%, about the same 45%, worse 40%. At least one counter text with groups of 1 to 4 signs slips
past the period finder: 60% (most likely at K of 8). A setting that hits the tie and its stop at line ends
together without being given the book's table: 70% (the last-sign rule should do it). Split words and near
copies hit together when not fitted: 15%.

**What earlier steps already used** (frankly). Both halves of the open leaves have been measured many
times. The book's ten numbers, the tie and its parts, the slot order score and the period result are known
for both halves (steps 3 to 5, follow-ups 4, 5 and 10). So the second half is not fresh about the book.
It is fresh for one thing: where these two makers land. Its job here is to guard against settings that fit
the first half by luck. Earlier results about this kind of cipher: our one-spelling and two-spelling
ciphers missed the letters and the words seen once (step 5, follow-ups 4 and 8); the cipher of follow-up 4
was given the book's own table for the tie and still missed 8 of 12 other numbers. Others have tested the
published Naibbe cipher itself with its own tables and an equal search (Zhang and Sheng 2026: 4 to 6 of
their 15 held-out numbers). So a miss here would repeat what is in print; a pass would be news.

### Follow-up 11 claims, written before the second half was touched

25 December 2026. Numbers: `results/verbose_keys.json`, `results/verbose_search_*.json`,
`results/verbose_full_explore_*.json`, `results/verbose_hits_explore.json`.

What the first half showed:

- **Step 1, made-up signs.** 26 of 27 counter keys were still flagged when each letter was written as a
  changing number of signs. With groups of 1 to 4 signs the comb stood only 7 to 15 spreads up (143 to 388
  with one sign a letter), and one text slipped past: counter by letter, fresh each line, 2 spellings. The
  cards rule and the last-sign rule were not flagged, as expected.
- **The search.** 800 settings a maker and language. The cipher could not build its tables for 116 (B) and
  140 (A) of them, the number code for 22 and 14. Best loss, narrow fit: cipher 28.1 (B) and 10.4 (A);
  number code 0.65 and 0.18. So the cipher does not even reach the four fitted numbers together.
- **Hard ones, best frozen setting with all seven measured.** Cipher: 3 of 7 in Currier A (both fits), 0 and
  1 of 7 in B. Number code: 5 of 7 in A (both fits), 3 and 4 of 7 in B.
- **Near copies** are missed by all 80 frozen settings: every text lies between -0.012 and 0.015, the book
  at 0.064 (B) and 0.072 (A).
- **Slot order.** The number code is far too orderly: 0.91 to 0.94 against the book's 0.27 (B) and 0.21 (A).
  The cipher is mostly too loose: 0.06 to 0.26.
- **Words seen once.** The cipher in B has 27% to 38% against the book's 68%.
- **Period finder.** 9 of 12 scanned cipher texts and 9 of 12 number-code texts were flagged, the book was
  not. The rules that fit best are counters, and the finder sees them.
- One fix before any score was seen: a lone `c` or `h` was left out of the sign row, and the search started
  again from the beginning. One slip: for a short time a second search ran beside the first by mistake; its
  output was thrown away and written again by the proper run.

Claims for the second half, each with its mark. The frozen settings, sign runs and sign order are those of
the first half; the layout, seeds and plain text are new.

1. *The cipher is dead as built.* In both Currier languages and under both fits, the best frozen cipher
   setting (among the three with all seven measured) misses 3 or more of the seven hard ones. Our guess: 85%.
2. *Nobody makes near copies.* No frozen setting of either maker hits near copies (M10), in A or in B.
   Our guess: 90%.
3. *The slot order is missed from both sides.* No number-code setting hits it (all too orderly), and at
   most 3 of the 40 cipher settings do. Our guess: 80%.
4. *The cipher has too few words seen once in B.* All 20 frozen cipher settings miss M8 in B. Our guess: 90%.
5. *The number code does better than the cipher.* Its best setting has 2 or more hard hits more than the
   cipher's best, in A and in B. Our guess: 60%.
6. *The number code is not alive either.* Its best setting misses 2 or more of the seven in A and in B.
   Our guess: 90%.
7. *The number code keeps its fitted numbers.* Under the narrow fit, its first-ranked setting hits at least
   3 of the 4 fitted numbers in A and in B. Our guess: 65%.

If claim 1 holds we say "dead as we built it, with 3,200 tries"; if it fails by one hit we say "still open".

### Follow-up 11, the second half (run once, 25 December 2026)

All seven claims held. Numbers: `results/verbose_full_check_*.json`, `results/verbose_hits_check.json`.
Write-up: `VERBOSE.md`.

- Claim 1 held: the cipher's best frozen setting reaches 3 of 7 hard ones in A and 1 of 7 in B. By the mark
  set before running, the many-spellings cipher is **dead as we built it**.
- Claims 2 to 4 held: near copies 0 of 80 settings; slot order hit by 0 of 40 number-code and 1 of 40 cipher
  settings; words seen once missed by all 20 cipher settings in B.
- Claims 5 to 7 held: the number code does better (5 against 3 in A, 4 against 1 in B), is not alive
  (misses 2 and 3 of the seven), and keeps 3 of its 4 fitted numbers.
- The key escape: 26 of 27 counter texts were flagged, so by the mark it is "still open" by one text (a
  counter of 2 that starts again each line, under groups of 1 to 4 signs).
- Seen after the run and marked as such: all 40 frozen number-code settings use carried numbers, so none
  reads back with certainty; and the cipher with 8 spellings was searched less, because 206 of its 256
  failed settings had 8 spellings.
