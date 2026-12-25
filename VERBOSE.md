# A cipher with many spellings, and a number code in the book's own sign order

Follow-up 11, 25 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

**The many-spellings cipher is dead, as we built it.** Given 3,200 tries, its best version reaches 3 of the
seven hard measures in Currier A and 1 of seven in Currier B. Both halves of the open leaves agree.

**The number code in the book's own sign order does better, and is still not alive.** Its best version
reaches 5 of seven in Currier A and 4 of seven in Currier B. It always misses two things: near copies, and
the slot order itself, where it is far too tidy.

**The key under a changing-length step is mostly not hidden.** A counter key was still found in 26 of 27
made-up texts where each letter was written as 1 to 4 signs.

"Dead as we built it" is about this family of ciphers with these five rules. It cannot show that no cipher of
the kind exists.

![What each maker reaches](results/verbose.png)

How to read the picture. Left: each mark is the best frozen setting of one maker. Circles (cyan) are the
many-spellings cipher, squares (magenta) the number code. Hollow marks are the first half of the leaves,
filled marks the second half. The yellow dashed line is the book: all seven. Right: each mark is one made-up
text with a counter key. Filled means the period finder of follow-up 10 still found a key; the one hollow
triangle slipped past.

## How sure

| Statement | How sure | Why |
|---|---|---|
| The many-spellings cipher we built does not reach the book | About 9 in 10 | 800 settings a Currier language. It misses near copies, words seen once and the slot order in every frozen setting, in both halves. It cannot even reach its four fitted numbers together. |
| No many-spellings cipher of any design reaches the book | Cannot say. About 6 in 10 | Our tables are our own, not the published ones. Others tested the published cipher with its own tables and also found it short (see "What was known"). |
| The number code does better than the cipher | About 8 in 10 | 5 against 3 hard hits in A and 4 against 1 in B, the same in both halves. |
| The number code is the book's method | No. About 9 in 10 against this build | It never makes near copies. Its words are far too orderly. Its fit to the tie comes from one trick, explained below, that makes it unreadable. |
| A counter key cannot hide under a changing-length step | About 8 in 10, for counters of 2 to 8 steps | 26 of 27 found. But the signal is 10 to 30 times weaker than with one sign a letter, and one text slipped past. |
| A key picked by cards or by the last sign written | Cannot tell | These leave no period. The period finder is blind to them, as expected. |

## Words used

- *Many-spellings cipher* ("verbose homophonic"): each plain letter can be written as one of K groups of
  signs. A group is 1 to 4 signs long.
- *Rolling choice*: the rule that picks which spelling comes next. Five were tried: cards (a chance draw), a
  counter by letter, a counter by word, a counter by letter that starts again at each line, and "the last
  sign written picks", also starting fresh at each line.
- *Number code*: a code book gives every word a number. The number is written in slots that follow the
  order signs keep inside the book's words.
- *Carried number*: a longer number written as two words, never over a line end.
- *The tie*: the last sign of a word tells something about the first sign of the next. In bits.
- *Split words*: words that also stand somewhere as two neighbours.
- *Near copies*: words one sign away from one of the ten words before.
- *Slot order score*: how well unseen words fit one fixed row of signs, less how well scrambled words fit.
- *A hit*: the range of the maker's five texts overlaps the book's own range.
- *Narrow fit, wide fit*: which numbers the search was allowed to aim at (four, or six).

## What was built

Both makers were built from descriptions only. No outside program was downloaded or run.

**The many-spellings cipher** follows public summaries of the Naibbe cipher: the plain text is cut into
pieces of one or two letters, each written word is one piece, a letter has many spellings spread over
tables, and cards pick the table. We do not have its tables, so ours are drawn from runs of signs seen in
the first half of the book. Our choices: K of 2, 4 or 8; the five rolling rules; one table or separate
tables by place in the word; group lengths; look-alike spellings or not; a written word as a plain word or
as a piece of one or two letters; Latin or Italian underneath.

**The number code** is the next step named in `NUMBERS.md`. The book's own row of signs (fitted on the first
half) is cut into 3 to 6 slots. Each slot has its own digits. Every word of a real text gets K numbers.
The same five rolling rules pick which number is written. A share of the longer numbers is carried into a
second word.

All 40 frozen cipher settings read back to the plain text. All 40 frozen number-code settings use carried
numbers, and a reader cannot tell a carried number from two numbers. So the number code, as fitted, is
**not** a text that can be read back with certainty.

## How strict the test was

- **Same search for both**: 400 settings drawn by chance, then two rounds of 100 small changes around the
  20 best, for each of two fits. That is 800 settings a maker and Currier language, **3,200 in all**.
- **Fitted on the first half only.** Narrow fit: letters, signs in a word, words seen once, the tie. Wide
  fit: those four plus split words and near copies.
- **Never fitted**: word order, the tie at line ends, the space rule, endings of neighbours, pairs that come
  back, the tie two words away, the share of the tie in its biggest pair, what the whole first word adds,
  the slot order score and the period finder.
- The table of which sign follows which was **not** given to either maker. The tie had to come from the
  maker's own rule.
- The 10 best settings of each maker, fit and language were frozen. On the second half they were run once
  with new seeds, a later part of each plain text and the second half's layout.
- The marks for alive, dead and open, and our guesses, were committed before anything was run.

## Step 1. Does a changing-length step hide a key? (made-up signs only)

Latin in the many-spellings cipher, with a counter picking the spelling, on the layout of the first half.
None of the book's words or signs were used. 200 shuffles each.

| Rule | One sign a letter | 1 to 2 signs | 1 to 4 signs |
|---|---|---|---|
| Counter by letter, K of 2, 4, 8 | found 3 of 3 (143 to 359 spreads up) | found 3 of 3 | found 3 of 3 (7 to 15 spreads) |
| Counter by word, K of 2, 4, 8 | found 3 of 3 | found 3 of 3 | found 3 of 3 (119 to 128 spreads) |
| Counter by letter, fresh each line | found 3 of 3 | found 3 of 3 | found 2 of 3; **K of 2 slipped past** (3 spreads) |
| Cards, K of 4 | not flagged | - | not flagged |
| Last sign picks, K of 4 | - | - | not flagged |

- A counter by word is not hidden at all: the word is a unit the finder can count.
- A counter by letter is smeared, as `PERIOD.md` warned. The finder still flags it, but the height falls
  from hundreds of spreads to about ten, and the length it names is wrong (it names about three times K).
- So the escape is nearly closed for short counters. It stays open for a weak counter that restarts each
  line, and it was never a test of cards or last-sign rules, which have no period.
- A catch: "1 to 2 signs" came out as almost always 2 signs, because short groups block longer ones. That
  column is close to a fixed-length test.

## Step 2. Where the two makers land, second half

The best frozen setting of each maker (most hard hits; all seven measured). Each cell is the middle of five
texts, with lowest to highest in brackets. The book's brackets are its own range. **Bold** rows are the
seven hard ones.

### Currier B, second half (9,298 words)

| Number | The book | Many-spellings cipher | Number code |
|---|---|---|---|
| Setting | | counter by letter, fresh each line, 4 spellings, pieces of 1 or 2 letters | counter by letter, 4 spellings, 6 slots, carried numbers |
| Letters (M1) | 1.99 (1.96 to 2.01) | 2.16 (2.16 to 2.17) | 2.04 (2.03 to 2.05) |
| Signs in a word | 4.59 (4.52 to 4.66) | 4.28 (4.26 to 4.29) | 4.50 (4.48 to 4.52), hit |
| **The tie (M3)** | 0.249 (0.225 to 0.274) | 0.191 (0.176 to 0.197) | 0.260 (0.248 to 0.263), hit |
| **Tie across line ends, bits** | -0.004 (-0.052 to 0.044) | 0.043 (0.027 to 0.067), hit | -0.008 (-0.019 to 0.012), hit |
| **Split words (M6)** | 0.128 (0.092 to 0.164) | 0.049 (0.046 to 0.051) | 0.083 (0.055 to 0.101), hit |
| **Near copies (M10)** | 0.068 (0.056 to 0.080) | 0.003 (-0.007 to 0.006) | 0.003 (-0.002 to 0.010) |
| **Words seen once (M8)** | 70% (68% to 71%) | 37% (34% to 39%) | 75% (74% to 76%) |
| **Slot order score** | 0.27 (0.23 to 0.27) | 0.27 by one score, 0.09 to 0.13 by the folds used for the mark | 0.93 |
| **Period finder** | not flagged | flagged | not flagged, hit |
| Word order (M2) | -0.013 | 0.172 | 0.012 |
| Space rule (M5) | 0.77 | 0.57 | 0.72 |
| Endings of neighbours (M7) | 0.012 | 0.117 | 0.083 |
| Share of the tie in its biggest pair | 39% | 11% | 10% |
| What the whole first word adds | 0.081 | 0.505 | 0.013 |
| **Hard ones hit, of 7** | | **1** | **4** |
| Other never-fitted numbers hit, of 8 | | 1 | 3 |
| The ten frozen measures hit, of 10 | | 1 | 4 |

### Currier A, second half (3,308 words)

| Number | The book | Many-spellings cipher | Number code |
|---|---|---|---|
| Setting | | cards, 4 spellings, pieces of 1 or 2 letters | counter by letter, 8 spellings, 6 slots, carried numbers |
| Letters (M1) | 2.14 (2.10 to 2.18) | 2.30 (2.28 to 2.31) | 2.21 (2.20 to 2.21) |
| Signs in a word | 4.15 (4.05 to 4.25) | 4.44 (4.38 to 4.50) | 4.13 (4.00 to 4.21), hit |
| **The tie (M3)** | 0.139 (0.098 to 0.180) | 0.040 (0.031 to 0.058) | 0.139 (0.108 to 0.148), hit |
| **Tie across line ends, bits** | -0.029 (-0.094 to 0.036) | 0.032 (0.024 to 0.075), hit | -0.010 (-0.047 to 0.031), hit |
| **Split words (M6)** | 0.106 (0.026 to 0.185) | 0.039 (0.037 to 0.043), hit | 0.093 (0.081 to 0.099), hit |
| **Near copies (M10)** | 0.074 (0.062 to 0.087) | 0.000 (-0.005 to 0.005) | -0.003 (-0.013 to 0.003) |
| **Words seen once (M8)** | 72% (69% to 74%) | 66% (65% to 69%) | 73% (73% to 76%), hit |
| **Slot order score** | 0.22 (0.17 to 0.22) | 0.12 | 0.92 |
| **Period finder** | not flagged | not flagged, hit | not flagged, hit |
| **Hard ones hit, of 7** | | **3** | **5** |
| Other never-fitted numbers hit, of 8 | | 6 | 3 |
| The ten frozen measures hit, of 10 | | 4 | 5 |

Currier A has a third of the words, so the book's own ranges are wide there and hits come more easily.

### Best setting of each maker, hard ones hit of 7

| | A, narrow fit | A, wide fit | B, narrow fit | B, wide fit |
|---|---|---|---|---|
| Cipher, first half | 3 | 3 | 0 | 1 |
| Cipher, second half | 3 | 3 | 1 | 1 |
| Number code, first half | 5 | 5 | 3 | 4 |
| Number code, second half | 5 | 5 | 3 | 4 |

For scale, with the same strict rule on the second half: the published copy-and-change sample hits 3 of the
ten frozen measures in A and 1 in B, and our old one-spelling cipher hits 2 and 2. The rule is hard on
everything, because the book's own ranges are narrow.

## What the many-spellings cipher gets right, and what it misses

Right, in some settings:

- The tie stops at line ends, when the rule starts fresh each line. No table from the book was needed.
- In Currier A, split words can be reached: cutting the text into pieces of one or two letters means the
  same letters are sometimes one word and sometimes two.
- It reads back.

Misses, in every frozen setting and both halves:

- **Near copies.** 0 of 40 settings. Its texts sit at 0.00, the book at 0.07.
- **Words seen once in Currier B.** 25% to 37% against 70%. Pieces of one or two letters make too small a
  stock of words. Others report the same for the published cipher.
- **The slot order.** Mostly too loose (0.08 to 0.27 against 0.22 and 0.27). One of 40 settings hit it.
- **The four fitted numbers together.** Its best loss was 28 (B) and 10 (A), where the number code reached
  0.65 and 0.18. Letters stay too hard to guess (2.16 against 1.99).
- **The period finder, when the tie is right.** In B the settings that come nearest to the tie are
  counters, and all six scanned were flagged. The book is not flagged.
- The whole first word tells far too much about the next word's first sign (0.5 bits against 0.08), and
  the tie is spread over many sign pairs where the book has one big pair.
- The rule we expected to do best, "the last sign picks", was never among the ten best of any fit.

## What the number code gets right, and what it misses

Right, in both halves and both Currier languages:

- Letters nearly as easy to guess as the book's (2.04 against 1.99 in B).
- Word length, the size of the tie, the stop at line ends and split words, all at once, without being
  given the book's table.
- In A, also words seen once and a clean period scan.

**Why, and why it is weaker than it looks.** The tie and the split words both come from carried numbers.
When a number is cut in two, the first word ends in an early slot and the second starts in a later slot. So
the join between them is just the inside of a word carried over a space, and the whole number also turns
up elsewhere uncut. That is one mechanism giving three numbers. It is the same idea as the second of the
two habits in `TIE.md`, the one that the measured gaps of `GAPS.md` did **not** support for clear spaces.
And it makes the text unreadable: nothing marks a carried number.

Misses, in every frozen setting and both halves:

- **Near copies.** 0 of 40 settings. This was the test `NUMBERS.md` set: "if it still has no near copies ...
  the code-book idea is in the same trouble as every cipher we tried". It still has none.
- **The slot order.** 0.91 to 0.95 against 0.22 and 0.27. A number written in fixed slots is as orderly as
  Roman numerals. The book is only a quarter of the way there.
- **Words seen once in B**: its settings give either 60% to 63% or 74% to 76%, against the book's 70%. None
  of the ranges meet the book's.
- **The share of the tie in its biggest pair**: 10% to 24% against the book's 39%. The book's `y` then `q`
  has no match.
- 9 of 12 scanned number-code texts were flagged by the period finder on the second half, because the
  rules that fit best are counters.

## What held on the second half

All seven claims held.

| Claim | Our guess | Result |
|---|---|---|
| 1. The cipher's best setting misses 3 or more of the seven, both languages, both fits | 85% | Held. Best: 3 of 7 (A), 1 of 7 (B) |
| 2. No setting of either maker makes near copies | 90% | Held. 0 of 80 |
| 3. No number-code setting hits the slot order; at most 3 of 40 cipher settings do | 80% | Held. 0 and 1 |
| 4. All 20 cipher settings miss words seen once in B | 90% | Held |
| 5. The number code's best has 2 or more hard hits more than the cipher's best | 60% | Held. 5 against 3 (A), 4 against 1 (B) |
| 6. The number code's best misses 2 or more of the seven | 90% | Held. Misses 2 (A) and 3 (B) |
| 7. The number code keeps 3 or more of its 4 fitted numbers | 65% | Held. 3 of 4 in A and in B |

Our guesses before any run: cipher alive 8%, open 42%, dead 50%. It came out dead as built. We gave only 15%
to "the number code does better"; it did. We gave 60% to a counter slipping past the period finder at 1 to
4 signs; one of nine did. We gave 70% to some setting hitting the tie and its stop at line ends without the
book's table; the number code did in both languages, the cipher did not.

To be frank about freshness:

- Both halves of the open leaves had been measured many times. The book's ten numbers, the tie and its
  parts, the slot order and the period result were known for both halves.
- So the second half was fresh for one thing only: where these two makers land. Its job was to catch
  settings that fitted the first half by luck. None did; the hit counts barely moved.
- The sign runs and the sign order were taken from the first half of the book. So easy letters and some
  slot order were put in, not explained. That is the same for both makers.

## What was known before

Two web searches and five pages read, 25 December 2026. "Read" means opened through a reading tool that
gives back a summary.

| Work | What it says | Read |
|---|---|---|
| [Greshko, the Naibbe cipher, 2025](https://doi.org/10.1080/01611194.2025.2566408) | A many-spellings cipher of Latin or Italian that copies many of the book's numbers. The author calls it a proof of idea, not the method, and names gaps in Currier B. | Paper not read (blocked). [Project page](https://github.com/greshko/naibbe-cipher) and a [news summary](https://www.sci.news/othersciences/linguistics/voynich-manuscript-cipher-14466.html) read; neither gives the workings. |
| [A forum thread on it](https://www.voynich.ninja/archive/index.php/thread-5081-2.html) | The workings we built from: pieces of one or two letters (about 47% single), six tables in shares of about 5:2:2:2:1:1, cards pick the table, about 18 spellings a letter. Critics there: its tables were fitted to the book, only about 29% of its words are real book words, and it has no long-range or place-in-line effects. | Read |
| [Zhang and Sheng, 2026](https://arxiv.org/abs/2610.34499) | They tested the published Naibbe tables as their "Cipher-N", with an equal search of 4,000 runs a maker. It covered 12 to 14 of 22 fitted numbers and only 4 to 6 of 15 held-out ones. Their "two-key nomenclator" writes common words as whole code words and spells the rest; it passes their held-out check only if the scribe miscopied 37% to 56% of the words, and their solver rules it out in 14 of 16 languages, leaving Arabic and Hebrew. | Summary, and about the first half of the full text |
| Rozanova and Temerev, 2026 (see `KNOWN.md`) | Naibbe text has almost no tie between words: 0.006 to 0.009 bits against 0.197. | Earlier, in part |
| The line-reset Naibbe variant (see `SEARCH.md`) | A public code page claims a tie of 0.260 and 0.002 across lines with "the last sign picks the next table". Its own maker reports too few split words. | Earlier, first post only |

So our result for the cipher repeats what is in print: a many-spellings cipher falls short on held-out
numbers. What may be new here, and I'm not sure, since two searches is a small net:

- The number code written in the book's own slot order, with carried numbers, set beside the cipher under
  the same search.
- A counter key under a changing-length step, put through a period finder at several K and lengths.
- Near copies as the one number that neither a many-spellings cipher nor a slot number code makes.

We did not build the two-key nomenclator. It is the one cipher idea in print that still stands, and only
for two languages we have no solver for.

## What this cannot tell

- Our tables are not the Naibbe tables. A hand-tuned table can do things a chance-drawn one cannot.
- The cipher with 8 spellings a letter was searched less than the rest: 206 of the 256 cipher settings that
  could not be built had K of 8, because the stock of sign runs ran out. The published cipher has about
  18 spellings a letter, so the nearest thing to it is the part we covered worst.
- 800 settings is a small search next to the size of the space. A different rule (for example one that
  copies part of the last word) is not covered. That would be a mix of cipher and copying.
- One typed copy. Latin and Italian only. One book of each.
- The hit rule is strict and a little rough: five texts, lowest to highest, against the book's range.
- The slot order mark used fold ranges. By the plain score, 5 of 20 cipher settings in B would hit on the
  second half, none of them among the three best. The cipher's best would gain one hit at most.
- The period finder was run on three settings a cell, not all ten.
- Pairs that come back (M9) could not be worked out for some small Currier A texts.

## Counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` (307 to 324) | 18 |
| Settings tried, each maker and Currier language | 800; 3,200 in all |
| Settings where the maker could not make a text | cipher 116 (B) and 140 (A); number code 22 and 14 |
| Frozen settings measured in full, each half | 80, five texts each: 400 texts a half |
| Period scans | 30 on made-up texts, 24 on each half |
| Claims written before the second half | 7: all held |
| Web searches | 2 of the 4 allowed |
| Times the second half was run | once for each Currier language |
| Times the held-back leaves were loaded | 0 |

## What failed or is weak

- The first start of the search had a lone `h` in the sign row, which would have let number words be read
  back wrongly. It was stopped before any score was looked at and started again.
- By a slip, a second search ran beside the first for a few minutes. Its output was thrown away and
  written again by the proper run.
- The "1 to 2 signs" column of step 1 is nearly a fixed-length test.
- The cipher never reached its fitted numbers, so its misses on the never-fitted ones are not a fine test.
  They say "far away", not "close but wrong".

## The single best next step

Test near copies head on. It is the one number that both makers miss completely, and that copy-and-change
nonsense overshoots (0.11 to 0.12 against the book's 0.07). Give the best number code and the best cipher
one extra rule each, the same for both: now and then, write the next word by changing one sign of a word
from the last ten. Then see, with the same search and the same held-out scoring, how much copying has to
be mixed in before the book is reached, and whether the text can still be read back at that level. If it
takes more copying than a readable text can bear, the cipher idea is closed for good. If a little is
enough, that mix is the best lead the project has.

## Files

| File | What it is |
|---|---|
| `src/verbose_make.py` | The two makers, the rolling rules, reading back |
| `src/verbose_run.py` | Step 1, the search, the full measuring of a half, hits and misses |
| `src/verbose_plot.py` | The picture |
| `tests/test_verbose.py` | Hand-worked checks on made-up signs |
| `results/verbose_keys.json` | Step 1 |
| `results/verbose_search_A.json`, `results/verbose_search_B.json` | The search: best settings and losses |
| `results/verbose_tries_A.csv`, `results/verbose_tries_B.csv` | Every one of the 3,200 settings |
| `results/verbose_full_explore_*.json`, `results/verbose_full_check_*.json` | Every number for the frozen settings, each half |
| `results/verbose_hits_explore.json`, `results/verbose_hits_check.json` | Hits and misses |
| `results/verbose.png` | The picture |
