# Results

Steps 1 to 5 of `PLAN.md`, then three follow-up checks, all on 24 December 2026. No decoding was tried.
The held-back leaves were not opened, counted or printed.

## The plain answer

- Language, cipher or nonsense? We cannot tell cipher from nonsense. It does not look like a plain language.
- Are the spaces real? The idea that a simple pen habit put them in did not pass, in the first test or in the
  follow-up. No text maker we built matches the book's spaces.
- Is decoding worth trying now? **No.** The plan's entry test for decoding was not met, and the follow-ups did
  not change that.

## Corrected after a deeper search (24 December 2026)

A search of forums, blogs and drafts (`SEARCH.md`) showed that some of what we wrote was wrong or out of date.

- **The stop at line ends is not a hint against a message.** Jäger (a draft, 8 December 2026) measured medieval verse in
  its own lines, and the tie stops at the line end there too. We had only compared with prose cut into lines.
  So hint 1 is withdrawn. It rules out text that runs on from line to line, and nothing more.
- Several people now say they can make both the tie and the stop, one of them with a cipher that can be read back. By
  their own numbers, none fits everything. We have not checked them.
- Two of the things we called new were partly done by others. See "What is new".

The tables below are unchanged.

## Follow-up 4: the tie between words, taken apart (24 December 2026)

Full write-up, tables and picture: `TIE.md`. In short:

- The tie is at least two habits. In Currier B nearly half of it is one pair: a word ending in `y`, then a
  word starting with `q`. A second group (`r` then `a`, `l` then `k` and others) looks like the inside of a
  word carrying on over a narrow space.
- It reaches one word only, is the same all along the line and on every page, and falls to a third or less
  across a drawing in the line. So it is made while writing, by what stands next to what on the page.
- `q` words look picked to follow `y`, not changed to fit. We are only a little over 6 in 10 sure.
- A copy-and-change maker and a cipher were each given the same simple change and 300 tries. Both then make
  the tie. Each still misses 8 of 12 other numbers.
- Eight claims were written before the second half of the open leaves was used. Seven held. The one that did
  not: in Currier B a fifth of the habit still showed across line ends, where we had claimed none.
- Much of this was already in print for the whole book. `TIE.md` says which parts.

## Follow-up 5: could the text be numbers? (24 December 2026)

Full write-up, tables and picture: `NUMBERS.md`. In short:

- No. Sixteen kinds of number text were poured into the book's lines. None lands as near the book as texts we
  already had, and the best matches only 2 to 4 of the ten measures.
- The signs inside words do keep an order, two to three times more than in any language text, on words the
  test had not seen. But it is a quarter of the way to Roman numerals, and rule-made nonsense does as well.
- Words do not rise or fall along a line like a count, a list or a table.
- Seven of eight claims held on the second half. The one that did not was a weak test of first signs.
- Not ruled out: a code book, numbers standing for words, in a notation we did not build.

## What changed from the first version, and why

You said yes to three follow-up checks. They were written into the plan before they were run. They are
follow-ups, not clean tests, because the ideas came from looking at the first results.

| Check | Answer | What it changes |
|---|---|---|
| 1. A cipher whose lines end at the end of a word | The leak across line ends shrinks to about a fifth, but the book is still just outside this maker's range. | Hint 1 below is much weaker. By the mark we set, it has not gone. |
| 2. Step 5 again, unsure spaces ignored, fairer line-end figure, all 15 makers fitted again | Nothing passed, in Currier A or B. | The near-miss in step 5 did not turn into a pass. |
| 3. Timm and Schinner's own program | Not run: it needs Java, which is not on this laptop. We measured the sample text the authors publish instead. | Their program gets the letters right, which our stand-in did not. It makes almost no join between words. |

Three things in the first version were wrong or too strong:

- "Copy-and-change nonsense cannot make letters as easy to guess as the book's." True of our stand-in only.
  The authors' own sample scores 2.0, the same as the book.
- "With unsure spaces ignored, one maker holds all three numbers in Currier B." After fitting again, that holds
  only with the old line-end figure, not with the fairer one.
- The fairer line-end figure we wrote into the plan has a flaw of its own (see follow-up 2). We kept the mark
  and report the corrected value beside it.

The lean moved a little: from about 6 in 10 for "no running message" to a bit over 5 in 10. That is hardly a
lean at all. With hint 1 withdrawn, we no longer lean either way.

## How sure

| Statement | How sure | Why |
|---|---|---|
| It is not a plain language, written letter for letter | Very sure, about 19 in 20 | Its letters are far easier to guess than in any of five old books, and its words join in a way none of those five do. Others found the same. |
| Cipher or nonsense | Cannot tell | Our tools failed their own entry test (step 2). They cannot spot nonsense made by a method they have not seen. |
| If we must lean | We don't | Two weak hints are left, below, and each has a way out. |
| The spaces are a simple pen habit | Not shown, twice | No text maker passed, in step 5 or in the follow-up. |

The hints we had against a running message:

1. Withdrawn. Nothing carries over a line end, and our made-up cipher of running prose did leak there. But verse in its
   own lines does not leak either, so a message in closed lines would look the same.
2. Words that are near copies of the words just before them. Only copy-and-change nonsense made these; no
   cipher of ours did. Way out: our ciphers are simple, and the hand-made Naibbe cipher is reported to make
   them too. And the authors' own program makes about twice too many.
3. Word order is weak: a quarter to a half of what the Latin book shows. Way out: it is not zero.

Against nonsense: the one published nonsense program we could measure has almost no join between
words (0.01 against the book's 0.25). Newer methods by others are said to make one. None is said to fit everything.

## The picture

![Where the manuscript lands](results/where-it-lands.png)

How to read it:

- Left to right: how hard the next letter is to guess. The book is far to the left, with the ciphers that turn
  one letter into several signs.
- Bottom to top: how much the end of one word tells you about the start of the next. The Currier B pages sit well
  above the five ordinary books, and every cipher and nonsense text with ordinary spaces. The Currier A pages only
  just do. One real text is higher than both: a Latin plant list from 1753, at 0.35. It is a list, not prose, so it was
  kept out of the five books and is not in the picture. Its tie carries on over the line end (M4 is 1.00), but we cut
  its lines ourselves, so that says nothing about how a list with real line ends would behave. We have not tested that.
- The hollow marks are our fakes with spaces put in by a pen habit. They reach the book's height or go past it.
  But they miss on other counts (step 5).
- The square with a white edge, bottom left, is the sample text from the published copy-and-change program.
  It is right under the book: the same letters, but no join.

## Step by step

### Step 1. The measuring tools: passed

Ten measures (M1 to M10), 40 tests, all on made-up texts.

- Both pass marks were met.
- The word-pair measure (M9) passed narrowly: 0.009 against a mark of 0.01. One text of this size varies by
  about 0.03, so small differences in M9 mean little.

### Step 2. The gate: failed

Could the ten numbers tell our made-up texts apart, if we hid the label? Each text was labelled by its five
nearest neighbours, with its own book or seed taken out. Rows are what a text really is.

| Really is | Called language | Called cipher | Called nonsense | Called shuffle | Right |
|---|---|---|---|---|---|
| Language (6 texts) | 0 | 6 | 0 | 0 | 0% |
| Cipher (45) | 0 | 45 | 0 | 0 | 100% |
| Nonsense (6) | 0 | 4 | 0 | 2 | 0% |
| Shuffle (15) | 0 | 0 | 0 | 15 | 100% |

The mark was 80% right for language, cipher and nonsense. Two of three failed.

Why, as far as we can see:

- Language: a simple letter-for-letter cipher has the same ten numbers as its plain text. We wrote this in the
  plan before the run. So "language" here really means "language or simple cipher", and that group is easy to
  spot: its letters are much harder to guess than the book's.
- Nonsense: our two nonsense makers are as unlike each other as they are unlike a language. There is no single
  place called "nonsense". The tools know a nonsense text only when texts by the same maker are next to it.
- The test was also badly sized, which we saw only afterwards: three texts per nonsense maker cannot win a vote
  among five neighbours once one is taken out. With three neighbours, nonsense is 6 of 6 right when its
  brothers stay in, and 0 of 6 when the whole maker is taken out. That extra look is not a pass.

What follows: the neighbour label may not be used to choose an answer for the book. Everything below rests on
single measures and on step 5, not on that label.

### Step 3. The book's numbers (open pages, paragraph text)

Main copy, unsure spaces kept as spaces.

| Measure | Currier A | Currier B | Both | Published | Our five language texts (B pages) |
|---|---|---|---|---|---|
| M1 letters: how hard the next letter is to guess | 2.17 | 2.00 | 2.11 | 2.11 | 3.02 to 3.51 |
| M2 word order | -1.4% | 0.0% | 0.7% | 0.79% | 2.6% to 9.2% |
| M3 join: end of a word and start of the next | 0.133 | 0.253 | 0.199 | about 0.20 | 0.018 to 0.126 |
| M4 line end: the same join across a line end, as a share of M3 | -0.30 | -0.07 | -0.07 | about 0 | 0.70 to 1.60 |
| M5 space rule: how far the two signs around a place tell if there is a space | 0.70 | 0.77 | 0.74 | 0.73 | 0.39 to 0.51 |
| M6 split words: words also seen as two neighbours | 0.141 | 0.169 | 0.172 | 0.186 | -0.138 to 0.006 |
| M7 endings of neighbours | 0.011 | 0.014 | 0.014 | 0.027 | 0.029 to 0.095 |
| M8 words seen once | 71% | 68% | 69% | about 70% | 51% to 69% |
| M9 word pairs that come back | 0.089 | 0.082 | 0.078 | 0.071 | 0.187 to 0.829 |
| M10 near copies of recent words | 0.074 | 0.066 | 0.089 | none | -0.002 to 0.029 |

- Pass mark (within 15% of the published figures): met for eight of nine.
- M7 is the miss, 48% lower. Our M7 has a shuffle mean taken off. Before that step it is 0.032, close to the
  published 0.027. So the gap is most likely the recipe, not a bug. We could not confirm the published recipe.
- M4 for Currier A (-0.30) is an artefact. Its shuffle moves words away from line ends. A shuffle that keeps
  words at line ends gives -0.05 for A and -0.04 for B: zero, within noise.
- Against the plan's table of predictions: M1 fits "cipher" or "nonsense", not language. M2 fits "nonsense",
  but see the second agent below: that number is soft. M3 fits none of the three as predicted. M4 fits "each
  line starts afresh". M9 sits between language and nonsense.
- The neighbour label for all nine versions was "cipher". After step 2 that means nothing: nearly everything
  is called "cipher".

### Step 4. How much could be hidden: a quarter

We hid lines of a Latin cipher in copy-and-change nonsense and asked the labels to notice.

| Share of lines that are cipher | 0% | 5% | 10% | 25% | 50% | 100% |
|---|---|---|---|---|---|---|
| Noticed, out of 20 | 0 | 4 | 10 | 20 | 20 | 20 |

- The limit is 25%, as predicted. A message in fewer than a quarter of the lines could go unseen.
- This holds only for this one cipher inside this one nonsense, where texts by the same maker were among the
  neighbours. For nonsense of an unknown kind, step 2 says we would not notice at all.

### Step 5. Did a pen habit put the spaces in? Not shown

The idea: the scribe wrote a stream of signs and left a gap wherever two shapes "looked right" apart.
We built seven text makers, gave each 500 random settings, kept the ten best, and made 100 texts from each.
Fitting never looked at M3 to M7. A maker passes if the book's M4, M6 and M7 all fall inside the middle 95%
of its 100 texts, in Currier B and again in Currier A.

Short names: V = cipher of a real text. T3 = the same cipher with the message scrambled first. N = nonsense.
"a" = the space rule learned from the open pages. "b" = a random space rule.

| Maker | What it is | B: M4 | B: M6 | B: M7 | A: M4 | A: M6 | A: M7 | Passes |
|---|---|---|---|---|---|---|---|---|
| V1 | cipher, real word spaces | out | out | out | out | out | out | no |
| V2 | cipher, a space every one or two letters | out | out | out | out | out | out | no |
| V3a | cipher stream, spaces by rule | out | out | in | out | in | out | no |
| V3b | same, random rule | out | out | out | out | out | out | no |
| V4a | cipher stream, lines cut anywhere | out | out | in | out | out | in | no |
| V4b | same, random rule | out | out | out | out | out | out | no |
| T3a | V3a with the message scrambled | in | out | in | out | in | in | no |
| T3b | V3b with the message scrambled | out | out | out | out | out | out | no |
| N1 | copy-and-change words | none | out | out | none | out | out | no |
| N3a | copy-and-change stream, spaces by rule | out | out | in | out | out | in | no |
| N3b | same, random rule | out | out | in | out | out | out | no |

No maker passed. The plan says what that means: the idea, as we built it, is wrong. Say so. We say so, with
four things you should know.

1. It was close for one maker. T3a missed only M6 in B and only M4 in A.
   - The M4 miss in A is the artefact from step 3.
   - The M6 miss in B hangs on the transcriber's unsure spaces. Without them the book's M6 in B drops from
     0.169 to 0.074, and T3a then holds all three in B. We looked at this after seeing the result, so it
     is a lead, not a pass. (Follow-up 2 tested this lead. It did not hold up.)
2. T3a has no message in it. It is common sign groups in random order, spaced by habit. So the closest fit is
   a kind of nonsense, not a cipher. But it makes no near copies (M10), and its letters are a little too hard
   to guess.
3. No maker fitted even the numbers it was allowed to fit. Ciphers could not make near copies. Our
   copy-and-change stand-in could not make letters as easy to guess as the book's (3.0 against 2.0). Both
   families are poor stand-ins, so a fail here says as much about our makers as about the book.
   (Follow-up 3: the authors' own program does get the letters right. The weakness was our stand-in.)
4. A random two-sign rule makes the join far too strong: 0.5 to 1.8, against the book's 0.13 to 0.25. The rule
   learned from the book lands near the book in B, where it is partly built in, but too high in A (0.18 to 0.83
   against 0.13). And every rule-made text has spaces that are less predictable than the book's (M5 0.2 to 0.7
   against 0.70 to 0.77). The book's spaces follow a tighter rule than ours.

How the plan's predictions did:

| Prediction | Result |
|---|---|
| V1, V2 and N1 fail | Right |
| V4 fails on M4 | Right. (Our note of 24 December, that V4 might pass after all, was wrong.) |
| V3 and N3 both reach M4 | Wrong. Neither did. Only the scrambled twin T3a did, in B. |
| M6 is the hard one; 50% that neither V3 nor N3 passes it | Neither passed it in B. V3a held it in A, with a very wide range. |

Most ranges are wide. By the plan's own rule (more than three times the gap between A and B) the M6 and M7
ranges are "weak" for nearly every maker, so an "in" on those two is weak support.

## The three follow-ups

Settings, marks and predictions are in `PLAN.md` under "Follow-ups to step 5", committed before any run.
Code: `src/followup.py`. Tables: `results/followup_ranges.csv`, `results/followup_texts.csv`,
`results/followup_settings.csv`, `results/followup_sample.csv`.

### Follow-up 1. A cipher whose lines end at the end of a word

New maker V5: the cipher stream of step 5, but a line may end only where a plain-text word ends. T5 is its
twin with the letters scrambled. Same 500 settings as V3, so only the line cut differs.

The line-end link as a share of the join, Currier B:

| Text | Middle value | Middle 95% of 100 texts |
|---|---|---|
| V3a: lines end after any letter | 0.28 | 0.16 to 0.47 |
| V5a: lines end at a word end | 0.05 | 0.005 to 0.16 |
| T5a: the same, message scrambled | 0.00 | -0.04 to 0.03 |
| The book, as the plan's figure reads it | -0.06 | |
| The book, corrected (see follow-up 2) | -0.04, give or take 0.03 | |

- Mark: hint 1 falls away if the book is inside V5a's range in B. It is not, by either reading. So by the
  mark, hint 1 stands.
- In plain words: most of the leak was the line cut, not the message. What is left is small. Hint 1 is weak.
- Currier A says the same: V5a -0.02 to 0.16, the book -0.06, give or take 0.09.
- Predictions: "V5a leaks less than V3a" was right. "The book is in V5a's range" (55%) was wrong.

### Follow-up 2. Step 5 again, unsure spaces ignored, fairer line-end figure

All eleven makers of step 5 searched again from the start against the book with unsure spaces ignored, plus
the four new ones. 6,500 settings and 1,500 texts for each of A and B, follow-up 1 included.
A maker passes if the fairer line-end figure, M6 and M7 are all in range, in B and again in A.

| Maker | B: line end | B: M6 | B: M7 | A: line end | A: M6 | A: M7 | Passes |
|---|---|---|---|---|---|---|---|
| V1 | out | out | in | out | out | out | no |
| V2 | out | out | out | out | out | out | no |
| V3a | out | in | in | out | in | in | no |
| V3b | out | in | out | out | out | out | no |
| V4a | out | out | in | out | out | in | no |
| V4b | out | in | out | out | out | out | no |
| V5a | out | out | in | out | in | out | no |
| V5b | out | in | out | out | out | out | no |
| T3a | out | in | in | out | out | in | no |
| T3b | out | out | out | out | out | out | no |
| T5a | out | out | in | out | out | in | no |
| T5b | out | out | in | out | out | in | no |
| N1 | none | out | out | none | out | out | no |
| N3a | out | out | in | out | out | in | no |
| N3b | out | out | in | out | out | out | no |

Nothing passed. The plan said beforehand what that means: the near-miss in step 5 was luck.

Three things you should know:

1. The fairer line-end figure has a flaw, seen while the runs were going. In the book, the first word of a
   paragraph is a special kind of word, and our shuffle moved such words into ordinary line starts. That pushed
   the book's figure down (B -0.08, A -0.25). The fakes have no paragraphs, so they were not pushed. A shuffle
   that swaps only among the counted line ends gives the book -0.05 in B and -0.08 in A, both within about one
   and a half of their own noise from zero.
2. With that corrected value, still nothing passes. The closest are makers with no message in them: T3a, T5a
   and N3a each hold two of three in one or both languages.
3. T3a in Currier B depends on which line-end figure is used: in range with the old one, out with the fairer
   one, out by a hair with the corrected one. All three differences are smaller than the book's own noise.
   So this test cannot settle T3a in B either way. In Currier A it misses M6 whichever is used.

Predictions: "T3a passes in B" (65%) was wrong. "Some real-message maker passes in A and B" (15%) and "N3
passes" (5%) did not happen, as expected. N1 failed, as predicted.

### Follow-up 3. Timm and Schinner's own program

- The program was not run. It is Java, Java is not on this laptop, and we installed nothing and ran no
  prebuilt file. Address, version and licence are in `SOURCES.md`.
- We did not rebuild it. The source is large, with big built-in tables, and we have only outlines of the
  method. A partial rebuild would be one more stand-in of ours.
- Instead we measured the one text the authors publish as their program's output (10,832 words, one seed,
  started from one open-page line). It is their output, not ours. It is one text, so there is no range of 100.
  We cut it into four blocks and the book's Currier B pages into six blocks of the same size.

| Measure | Sample (middle of 4 blocks) | Book, Currier B (6 blocks) | Fits |
|---|---|---|---|
| M1 letters | 1.98 | 1.77 to 2.07 | yes |
| M3 join | 0.008 | 0.225 to 0.283 | no |
| Line end | not meaningful: there is no join to take a share of | -0.31 to 0.14 | no |
| M5 space rule | 0.67 | 0.76 to 0.81 | no |
| M6 split words | 0.024 | 0.045 to 0.122 | no |
| M7 endings | 0.013 | 0.004 to 0.027 | yes |
| M8 words seen once | 59% | 67% to 72% | no |
| M10 near copies | 0.106 | 0.046 to 0.062 | no |

- Mark: fit on line end, M6 and M7. It fits on M7 only. It fails, as predicted.
- What it shows: copy-and-change, done the authors' way, makes letters as easy to guess as the book's and
  spaces that are nearly as rule-bound. Our stand-in did neither (3.8 and 0.06). So step 5 was unfair to
  copy-and-change on those two counts.
- What it does not do: it makes no join between words, it makes about twice too many near copies, and too few
  one-off words. With unsure spaces ignored it does fit M6 (book 0.015 to 0.039).
- Predictions: "fails the mark because the join is near zero" and "fits on M1" were right. "Fits on M10" was
  wrong.
- Limits: one seed, one setting, a text made to look like one part of the book.

### What the second look at the follow-ups found

A separate agent, not told these results, answered the same three questions with its own code (`check2/`,
560 fakes).

It agreed on all three:

- Line ends at word ends remove most of the leak, with no overlap between the two kinds of cipher. The book
  sits just below its Latin range and fits once the book's own noise is allowed for.
- With unsure spaces ignored, none of its five kinds of fake holds the book on all three numbers, in A or B.
- The sample matches the book on letters, endings and the line-end link, and clearly not on the join, the
  space rule, split words, words seen once and near copies.

Where it differed or went further:

| Point | What it said | Where that leaves us |
|---|---|---|
| Language | With Italian as the plain text, lines ending at word ends still leak (0.05 to 0.13 of the join). The last letter of an Italian word and the first of the next go together. | We did not split our V5 texts by language. So "the leak goes away" holds for Latin-like text, not for every language. Hint 1 keeps a little weight for Italian-like plain text. Not settled. |
| "Share of the join" | Not a like-for-like number: every cipher fake has a join 2 to 5 times the book's. | Agreed. In plain bits, V5a's leak is about 0.025 and the book's is -0.01, give or take 0.007. That gap looks bigger than the share does. It is why we call hint 1 weak, not gone. |
| The book's line-end value | -0.04 of the join in B, with a shuffle like our corrected one. | Same as our corrected value. It did not use the flawed figure. |
| Endings | The book's M7 is at or below the bottom of every kind of fake it made. | Ours are in range for many makers, but with wide ranges. Its makers are simpler than ours. Not settled. |

## What the second agent found (steps 1 to 5)

A second agent, not told our results, repeated nine measures with its own code and then tried to break them.
Its code and output are in `check/`.

It agreed with us on:

- Every number, to about 0.01.
- The join inside lines is real and sturdy. It stays between 0.21 and 0.28 in Currier B whatever is changed:
  the other transliteration, unsure spaces ignored, two other ways of cutting words into signs, each section,
  each scribe, the first and last word of each line left out, equal sample sizes. It is weaker in Currier A
  (about 0.13) in every cut. Mixing A and B makes nothing new.
- The join is gone across line ends (-0.02 to -0.01, inside noise of about 0.02).
- Its own small version of step 5 (8 kinds of fake, 20 each) found the same as ours: no kind matched the split
  words, and cipher streams made the join 2 to 6 times too strong.

It disagreed with us, or went further, on:

| Point | What it said | Settled by looking |
|---|---|---|
| M2 word order | Our figure for the book (about 0%) is an artefact of the count. Counted another way the book shows some word order. | It was right. With the 200 commonest words, and a shuffle that leaves line-first and line-last words in place, the book gives 1.1% to 2.2%. Latin gives 4.2%, a shuffled text 0.2%. So word order is weak, not absent. The plan's M2 undersold it. |
| M6 split words | Half of it comes from the unsure spaces. | It was right, and our own table showed it (B: 0.169 with them, 0.074 without). M6 is the softest of the join numbers. This matters for step 5, above. |
| Line cuts | Cutting lines anywhere brings the line-end link back. | It was right, and our own V4 showed the same. Our note written before step 5 had guessed the opposite. |
| The control texts | Weak as a yardstick: one book per language; the many-signs cipher keeps the plain text's spaces; no control has line habits; the nonsense makers are simple stand-ins. | Agreed. Nothing to settle. It is a limit on every comparison here. |

It also saw that the book repeats a word straight after itself about as often as chance would (1.0%), where
the language texts avoid doing so (0.1% against 0.6% by chance).

## What is new, and what others already found

"New" means only: we found nobody who did it in our search (`KNOWN.md`). See also `SEARCH.md`.

Already known, and repeated here on pages we chose:

- Letters far too easy to guess for a plain language (Lindemann and Bowern 2020).
- The join between words, its stop at the line end, and spaces that the two signs nearly give away
  (Zhang and Sheng 2026; Rozanova and Temerev 2026).
- Lines behave as units (Currier 1976; Kummervold 2026).
- Near copies of recent words (Timm and Schinner 2019; Chunaev 2026).
- No text maker fits everything (Parisel 2026, and others).
- Tools like these cannot settle cipher against nonsense (Zhang and Sheng 2026).

New here, as far as we found:

- The same space rule tried on a many-signs cipher and on nonsense side by side. It does not pass for either. Others had
  already tried such rules on nonsense and on plain Latin and Italian.
- A cipher of running text leaks a link across line ends (0.00 to 0.61 of the in-line join in B), and its scrambled twin
  does not (-0.11 to 0.00). That running text leaks was already known; the scrambled twin is the part we did not find.
  It shows whether text runs on over the line, not whether there is a message.

Not new after all: the split-words number hangs partly on the unsure spaces. Others found it falls by about a third; we
found about half. And our "a random space rule makes the join too strong" depends on the rule.

New in the follow-ups, as far as we found:

- How much of the line-end leak is the line cut: about four fifths, for Latin-like text.
- The published copy-and-change sample measured on the join numbers beside the book: right letters, no join.

## What we tried, counted

| What | Count |
|---|---|
| Rows in `TRIED.csv` | 90 |
| Measures built, and tests | 10 and 40 |
| Control texts measured (step 2, then again cut to A and B pages) | 143, then 142 |
| Ways of labelling tried in step 2 (3 planned, 10 with one measure dropped, 4 extra) | 17 |
| Versions of the book measured | 9 |
| Hidden-message fakes (step 4) | 120 |
| Settings tried in step 5 (112 could not make a text) | 9,000 |
| Texts made and fully measured in step 5 | 2,200 |
| Settings tried in the follow-ups (178 could not make a text) | 13,000 |
| Texts made and fully measured in the follow-ups | 3,800 |
| Second agent: setups and fakes, first look | about 60 and 160 |
| Second agent: fakes, second look | 560 |
| Decoding ideas tried | 0 |
| Times the held-back leaves were loaded in these steps (the log's 7 entries are from the setup) | 0 |

`src/sanity_check.py` was not run in these steps, because it counts the whole book, held-back leaves included.
The step 5 run for Currier A went on beside the run for Currier B, as a second small process, to save an hour.
The follow-up runs did the same: never more than two small processes at once.

## What failed

- The gate (step 2), for language and for nonsense.
- The M7 match with the published figure.
- M4 as a measure for Currier A: its shuffle is unfair to short texts.
- M2 as a measure: it changes sign with the way it is counted.
- Every text maker in step 5, and every one again in follow-up 2.
- The fairer line-end figure written into the plan for the follow-ups: it has a flaw of its own.
- Running Timm and Schinner's program: not possible here without installing Java.
- Three follow-up predictions: that the book would be in V5a's range, that T3a would pass in B, and that the
  published sample would fit on near copies.
- Two of our own guesses written into the plan on 24 December (that V4 might pass M4; that V3 and N3 would
  reach M4).
- The fit itself: no maker matched the book on the four numbers it was fitted to.

## What we could not have seen

- A message in fewer than a quarter of the lines (step 4), and that only inside nonsense of a known kind.
- Any cipher that works on whole words or whole lines. Our ciphers work letter by letter.
- Anything that depends on the pages we held back, on labels, or on text outside paragraphs.
- Whether one book per language is fair to that language.

## Which opening guesses were right

| Guess in the plan | Chance given | What happened |
|---|---|---|
| We cannot tell cipher from nonsense, but learn something about the spaces | 60% | This one. |
| Nonsense fits clearly best | 25% | No. A slight lean at most. |
| A cipher with rule-made spaces fits clearly best | 12% | No. |
| A plain language fits best | 2% | No. |
| A decoding idea passes the last test | 1% | Not tried. |

## Is decoding worth trying?

Not on this evidence.

- The plan allows step 6 (try to read it, ignoring the spaces) only if the cipher stream V3 passed step 5,
  alone or together with N3. It did not. A follow-up cannot change that, and we wrote so before running them.
- In the follow-up no real-message maker passed either. So there is also no new reason to ask for step 6.
- The makers that come closest have no message in them.

If you want to go on, these would tell the most:

1. Run the authors' program itself, with Java, on a machine where installing it is fine. One sample is thin.
2. Give the published copy-and-change text a join: is there a simple change to their method that makes the
   end of one word depend on the start of the next? That is the gap in every nonsense method.
3. Build the line-end figure once more, with paragraph-first words kept apart, and write it into the plan
   before it is used.

## Appendix: the full step 5 tables

The book's value, then the middle 95% of each maker's 100 texts. "(in)" means the book's value is inside.
"not given" means the join was too weak to work M4 out. Files: `results/step5_ranges.csv`,
`results/step5_texts.csv`, `results/step5_settings.csv`.

**Currier B**

| Maker | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| the book | 1.995 | -0.000 | 0.253 | -0.065 | 0.771 | 0.169 | 0.014 | 0.682 | 0.082 | 0.066 |
| V1 | 2.453 to 3.075 | 0.021 to 0.053 | 0.039 to 0.067 | 0.487 to 1.244 | 0.353 to 0.431 | -0.001 to -0.000 | 0.016 to 0.029 | 0.624 to 0.756 (in) | 0.143 to 0.257 | 0.014 to 0.030 |
| V2 | 1.820 to 2.301 (in) | 0.037 to 0.190 | 0.031 to 0.397 (in) | 0.476 to 1.149 | 0.492 to 0.753 | -0.000 to 0.004 | 0.029 to 0.396 | 0.347 to 0.704 (in) | 0.129 to 0.606 | -0.001 to 0.017 |
| V3a | 2.076 to 2.491 | 0.027 to 0.102 | 0.280 to 0.696 | 0.004 to 0.605 | 0.277 to 0.537 | -0.134 to 0.118 | 0.011 to 0.076 (in) | 0.539 to 0.757 (in) | 0.064 to 0.303 (in) | -0.002 to 0.012 |
| V3b | 2.226 to 2.734 | 0.062 to 0.219 | 1.054 to 1.655 | 0.039 to 0.201 | 0.354 to 0.606 | -0.167 to 0.085 | 0.068 to 0.358 | 0.565 to 0.788 (in) | 0.112 to 0.361 | 0.000 to 0.013 |
| V4a | 1.890 to 2.835 (in) | 0.019 to 0.110 | 0.225 to 0.935 (in) | 1.269 to 4.937 | 0.391 to 0.685 | -0.230 to 0.037 | 0.010 to 0.070 (in) | 0.581 to 0.808 (in) | 0.082 to 0.333 (in) | -0.002 to 0.011 |
| V4b | 2.249 to 2.747 | 0.031 to 0.153 | 0.779 to 1.636 | 0.452 to 0.999 | 0.311 to 0.594 | -0.077 to 0.056 | 0.023 to 0.308 | 0.513 to 0.788 (in) | 0.088 to 0.280 | -0.003 to 0.013 |
| T3a | 2.082 to 2.509 | 0.000 to 0.031 | 0.174 to 0.644 (in) | -0.106 to 0.003 (in) | 0.280 to 0.528 | -0.129 to 0.078 | 0.005 to 0.064 (in) | 0.616 to 0.857 (in) | -0.033 to 0.090 (in) | -0.004 to 0.005 |
| T3b | 2.272 to 2.794 | 0.025 to 0.133 | 0.868 to 1.585 | -0.050 to 0.007 | 0.364 to 0.611 | -0.199 to 0.039 | 0.020 to 0.319 | 0.677 to 0.880 (in) | 0.036 to 0.229 (in) | -0.002 to 0.007 |
| N1 | 3.044 to 3.520 | -0.004 to 0.005 (in) | -0.003 to 0.003 | not given | 0.027 to 0.099 | -0.013 to 0.013 | -0.002 to 0.006 | 0.432 to 0.845 (in) | -0.120 to 0.135 (in) | 0.047 to 0.087 (in) |
| N3a | 3.089 to 3.327 | 0.003 to 0.038 | 0.154 to 0.365 (in) | 0.025 to 0.576 | 0.296 to 0.503 | -0.105 to 0.012 | 0.006 to 0.041 (in) | 0.784 to 0.870 | -0.091 to 0.163 (in) | 0.050 to 0.087 (in) |
| N3b | 3.042 to 3.376 | 0.010 to 0.077 | 0.477 to 1.024 | -0.003 to 0.270 | 0.218 to 0.611 | -0.105 to 0.011 | 0.012 to 0.127 (in) | 0.738 to 0.883 | -0.167 to 0.240 (in) | 0.054 to 0.097 (in) |

**Currier A**

| Maker | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| the book | 2.168 | -0.014 | 0.133 | -0.297 | 0.704 | 0.141 | 0.011 | 0.711 | 0.089 | 0.074 |
| V1 | 2.460 to 3.181 | 0.009 to 0.035 | 0.048 to 0.075 | 0.502 to 1.621 | 0.357 to 0.428 | -0.000 to 0.000 | 0.015 to 0.033 | 0.659 to 0.795 (in) | 0.143 to 0.329 | 0.012 to 0.028 |
| V2 | 1.818 to 2.405 (in) | 0.030 to 0.187 | 0.062 to 0.403 (in) | 0.473 to 1.329 | 0.486 to 0.760 (in) | -0.000 to 0.014 | 0.025 to 0.399 | 0.300 to 0.723 (in) | 0.101 to 0.609 | -0.006 to 0.021 |
| V3a | 1.874 to 2.826 (in) | 0.013 to 0.118 | 0.376 to 0.828 | -0.006 to 0.539 | 0.268 to 0.606 | -0.027 to 0.219 (in) | 0.014 to 0.128 | 0.565 to 0.828 (in) | -0.036 to 0.336 (in) | -0.005 to 0.012 |
| V3b | 2.235 to 2.736 | 0.023 to 0.103 | 1.055 to 1.808 | 0.019 to 0.199 | 0.341 to 0.607 | -0.131 to 0.097 | 0.035 to 0.334 | 0.662 to 0.805 (in) | 0.079 to 0.378 (in) | -0.002 to 0.013 |
| V4a | 2.385 to 3.036 | -0.002 to 0.024 | 0.214 to 0.731 | 0.701 to 3.684 | 0.269 to 0.539 | -0.050 to 0.042 | 0.008 to 0.054 (in) | 0.711 to 0.864 (in) | -0.029 to 0.333 (in) | -0.004 to 0.012 |
| V4b | 2.318 to 2.857 | 0.012 to 0.113 | 0.782 to 1.711 | 0.411 to 1.000 | 0.197 to 0.596 | -0.098 to 0.012 | 0.040 to 0.244 | 0.570 to 0.837 (in) | 0.074 to 0.365 (in) | -0.005 to 0.014 |
| T3a | 1.914 to 2.898 (in) | 0.004 to 0.035 | 0.206 to 0.712 | -0.176 to 0.085 | 0.266 to 0.577 | -0.067 to 0.163 (in) | 0.007 to 0.058 (in) | 0.740 to 0.873 | -0.115 to 0.298 (in) | -0.007 to 0.006 |
| T3b | 2.268 to 2.795 | 0.008 to 0.083 | 0.863 to 1.800 | -0.043 to 0.024 | 0.329 to 0.606 | -0.158 to 0.056 | 0.013 to 0.304 | 0.750 to 0.869 | 0.029 to 0.297 (in) | -0.005 to 0.007 |
| N1 | 3.097 to 3.479 | -0.005 to 0.004 | -0.005 to 0.006 | not given | 0.045 to 0.142 | -0.028 to 0.016 | -0.005 to 0.006 | 0.428 to 0.847 (in) | -0.222 to 0.209 (in) | 0.045 to 0.098 (in) |
| N3a | 2.968 to 3.293 | 0.000 to 0.041 | 0.176 to 0.491 | -0.004 to 0.614 | 0.164 to 0.449 | -0.052 to 0.045 | 0.011 to 0.072 (in) | 0.746 to 0.859 | -0.158 to 0.381 (in) | 0.045 to 0.107 (in) |
| N3b | 2.928 to 3.357 | 0.003 to 0.078 | 0.473 to 1.064 | -0.025 to 0.314 | 0.230 to 0.611 | -0.080 to 0.014 | 0.011 to 0.153 | 0.714 to 0.901 | -0.248 to 0.444 (in) | 0.050 to 0.092 (in) |

## Follow-up 7: the real gaps between words, measured (24 December 2026)

Full write-up, tables and picture: `GAPS.md`. Gap widths were measured from Ryan Allen's Voynich glyph map,
ryanallen.com/voynich (CC BY 4.0). In short:

- There are three sizes of gap: about 0.2 of a small-letter height inside a word, about 0.8 at an unsure
  space and about 1.6 at a sure space. Sure spaces are real: only about 3 in 100 are as narrow as an inside gap.
- Follow-up 4's reading of the tie as two habits, one at wide gaps and one at narrow gaps, did not hold.
  `y` then `q` sits at spaces a little narrower than usual, not wider. The second group (`r` then `a` and
  others) sits at real spaces, two and a half to four times the same pair's inside gap.
- What the widths show instead: the whole tie is stronger where two words stand closer (Currier B: about
  0.40 bits across the narrowest fifth of sure spaces, about 0.07 across the widest).
- "A word carrying on over a space" fits the unsure spaces only. They are a middle size, and there the two
  pieces joined are also a word about 4 times in 10.
- The scribe squeezes the last gap of a line by about a fifth. It does not change the above.
- Nine claims were written before the second half was measured. Eight held. The one that did not: in
  Currier A one wide cut-off gave fewer split words than the typist's breaks.
- The map is mostly machine-placed. Person-checked and machine-placed ink gave the same widths, but no
  photograph was used. `GAPS.md` lists ten places a person should check by eye.

## Follow-up 8: does the text behave like recipes? (24 December 2026)

Full write-up, tables and picture: `RECIPES.md`. In short:

- No. A medieval cookery book (The Forme of Cury, about 1390) was set beside the book, plain and in cipher.
- Recipes open and close with the same few words, repeat set phrases and keep one order. The book's
  paragraphs do none of these: with the known first signs held still, paragraph-first words repeat less than
  chance, and runs of three words almost never come back.
- The star paragraphs of the last section are no more recipe-like than the plant section.
- Two things fit: a paragraph is about as long as a recipe, and recipes with one step a line have a tie
  between words that stops at the line end.
- Five of eight claims held on the second half. The three misses were narrow or about a badly made mark; one
  of them shows a small order by place inside paragraphs that the first half had understated.
- Not ruled out: recipes in a cipher that gives every word many spellings. The tests are blind there.

## Follow-up 6: five new ideas (shortened Latin, word symbols, fillers, pen strokes, reading order)

Full write-up: `IDEAS.md`. Picture: `results/ideas.png`. Plan and claims: `PLAN.md`, "Follow-up 6".

- None of the five ideas brings a made-up text nearer to the book than the nearest text we already had.
- Shortened Latin makes the letters harder to guess, not easier, and gives no tie between words.
- A text with one group of signs for each word, built from parts, gets easy letters and near copies, but no
  tie. So near copies are not a sign of nonsense on their own.
- q, a first o and a last y do not behave like fillers. Repeated e and i do, but they do so in meaningless
  copied text as well.
- Splitting signs into pen strokes does not describe the tie between words better than chance groupings do.
- New, and it held on the second half: a line tends not to start with the sign that starts the line above
  (3% to 12% of lines, where chance gives 11% to 15%). No order was found down the columns or in the last
  signs of lines.
- Five of seven claims held on the second half. The two misses: look-alike words in Currier A did not fade
  with distance as claimed, and a small tie showed up for words read right to left in Currier B.

## Follow-up 9: what makes a line avoid the first sign of the line above (24 December 2026)

Full write-up: `LINESTARTS.md`. Picture: `results/linestarts.png`. Plan and kill marks: `PLAN.md`,
"Follow-up 9". Who found the habit first: `LINESTARTS-SEARCH.md`.

- The habit is not new. It was described on a forum in August 2024 and measured by several projects in late
  2026. The line above in follow-up 6 that calls it new is out of date.
- This was not a clean test of whether it exists: both halves of the open leaves had been used already.
- It survived the attempts to kill it. All open leaves: lines start like the line right above 6.0% of the
  time in Currier A where 13.4% is expected, and 10.7% in Currier B where 16.0% is expected. Paragraph-first
  lines, tall signs, drawings, labels, short lines, the way signs are cut, the second typed copy, single
  pages and scribes do not explain it. It is weak in the star pages.
- One kill mark was met by the letter, by a check that turned out badly made. `LINESTARTS.md` says why we
  set it aside.
- It is two habits: the start of the line above is avoided (`o` and `q` most, `s` not at all), and starts
  follow a one-way order (`o` or `d`, then `q`, then `ch` or `sh`). Only the first sign and only the line
  right above. Words above each other in mid-line are not avoided.
- No text we hold shows it: not the published copy-and-change sample, verse, recipes, the plant list or our
  own makers.
- On code against nonsense it says little. It speaks against a cipher that changes its key at each line and
  against line starts copied from the line above. A real cipher whose clerk avoids repeats makes it as well
  as a plain writer does.

## Follow-up 10: is there a repeating period? (25 December 2026)

Full write-up: `PERIOD.md`. Picture: `results/period.png`. Plan and claims: `PLAN.md`, "Follow-up 10".

- No. The whole text was set against shifted copies of itself, the way a repeating-key cipher is broken.
  No period showed: not in signs, single letters or words, not by the line, not by the page.
- The finder was built on made-up texts first. It found every planted key and gave its length, and left
  prose alone. It also flags verse and copying from the line above, so a flag alone would not mean a key.
- Ruled out: a repeating key of 2 to 120 signs or 2 to 40 words that changes a few percent of the signs or
  more, and a table that comes round after 2 to 5 lines or 2 to 6 pages.
- Not ruled out: a key under a step that writes letters as a varying number of signs, a key longer than a
  page, a very weak key. Gatherings could not be tested properly.
- Next-door lines are a little more alike and this fades with distance, which fits copying or drift, not
  a key that restarts each line.
- Four of six claims held on the second half. The two misses were side claims (gatherings in Currier A,
  and a hump at one line's length).

## Follow-up 11: a many-spellings cipher, and a number code in the book's sign order (25 December 2026)

Full write-up: `VERBOSE.md`. Picture: `results/verbose.png`. Plan and claims: `PLAN.md`, "Follow-up 11".

- The many-spellings cipher (each letter written as one of 2 to 8 groups of 1 to 4 signs, picked by a
  rolling rule) is dead as we built it. With 800 settings a Currier language, its best reaches 3 of the
  seven hard measures in Currier A and 1 of seven in Currier B, in both halves.
- A number code written in the book's own sign order does better: 5 of seven in A, 4 of seven in B. It
  gets the tie, its stop at line ends and split words together, but only by cutting numbers in two, which
  makes the text unreadable. Its words are far too orderly (0.92 against the book's 0.27).
- Neither maker makes near copies: 0 of 80 frozen settings, both halves.
- A counter key was still found in 26 of 27 made-up texts where each letter was a changing number of
  signs. So that escape from follow-up 10 is nearly closed for short counters.
- All seven claims held on the second half. Both makers had the same search: 3,200 settings in all.
- Others had already found the published cipher of this kind short on held-out numbers.
