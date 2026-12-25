# Could the text be numbers, not language?

Follow-up 5, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

No. On these tests the text does not look like numbers of any kind we built.

- We made 16 kinds of number text and poured each into the book's own lines. None lands as near the book as
  texts we already had. The best of them matches only 2 to 4 of the ten measures.
- The one thing that does look number-like is real: the signs inside a word keep an order, far more than in
  any language text we have. But it is only about a quarter of the way to Roman numerals, and rule-made
  nonsense does it as well or better. So it does not point to numbers in particular.
- Words do not rise or fall along a line the way a count, a sorted list or a table does.

One version of the idea is **not** ruled out: a code book, where each number stands for a word, written in a
way of writing numbers that we did not build. Our tests say little about that.

## How sure

| Statement | How sure | Why |
|---|---|---|
| It is not a running count, a sorted list, a table of positions or a set of accounts | About 19 in 20 | Counts and lists rise along the line two and a half to five times more steadily than the book, and tables and accounts repeat every second word, which the book does not. Both halves. |
| It is not plain amounts in Roman-style numerals | About 9 in 10 | Their letters are too easy to guess, their slots are filled far more evenly, they have no tie between words and no near copies. |
| It is not plain place-value numbers, one sign a digit | About 19 in 20 | Their letters are far too hard to guess (3.1 to 3.4 against the book's 2.0 to 2.1) and their signs keep almost no order. |
| It is not a code book of numbers for words | Cannot say. About 6 in 10 against the eight versions we built | They match words seen once and weak word order, and miss the tie, the near copies and the split words. Another notation could do better. I'm not sure how much better. |
| The order of signs inside words is real and stronger than in language | About 19 in 20 | Same result in both halves, on words the grammar had not seen, with false words counted. Others had shown the order; see "What had been done before". |

## What was done

Number texts (`src/numbers_make.py`). Eight kinds, two settings each. All settings were fixed before any
score was seen, and every kind got the same tries.

| Kind | Two settings |
|---|---|
| Roman numeral amounts | small sums (1 to 199); large ones (100 to 9,999). Medieval habits: additive (iiii, not iv) and a last j |
| A running count | by ones; by uneven steps of 1 to 9 |
| A sorted list | amounts up to 1,999; up to 199 |
| A star-position table | degrees then minutes, slow bodies; a fast moon-like body |
| Accounts with repeated units | pounds, shillings and pence with "item" and "summa"; weights with lb, oz, dr |
| A code book | each word of a real Latin text (1484) swapped for its number in a word list; list in alphabetical order, or in chance order |
| Base 20, one sign a digit | 20 signs, about the book's sign count; amounts, and the code book |
| Base 20, several signs a digit | the same numbers, each digit written as 1 to 3 signs |

Each came in six variants: plain; each line starts again; a check sign in front of each word, worked out from
the word before; the same with fresh lines; long amounts carried over into a second word; the same with fresh
lines. The check sign and the carried amount are the two natural ways a number text could tie one word to the
next. Three seeds each. That is 264 number texts for each Currier language and each half, 1,056 in all.

Beside them: the book (Currier A and B apart), six language texts, 20 ciphers of them, two kinds of
nonsense of ours, and the published copy-and-change sample. All were measured with the ten frozen measures.

Three direct tests (`src/numbers_tests.py`), each also run on languages, ciphers, nonsense and number texts:

1. *Slot grammar.* One fixed row of signs. A word fits if its signs can be read off the row from left to
   right, repeats allowed (as in iii). Roman numerals fit the row m d c l x v i j every time.
2. *Ordering.* Give each word a value from its signs. Do neighbours have like values, and do values rise along
   a line?
3. *Curves.* Do first signs follow the first-digit law for amounts (Benford's law: 1 leads far more often than
   9)? Are the slots filled evenly, as the digits of a count are?

## How the leaves were used

- The open leaves were split in two as in follow-up 4 (`data/tie_split.json`).
- Before anything was run, the plan said what result would count against the idea. That was committed.
- All exploring was on the first half. Then eight claims with pass marks went into `PLAN.md` and were committed.
- The second half was run once, with the same programs and new seeds.

To be frank about what was not fresh:

- The book's ten measures were taken on all open leaves in steps 3 to 5, and follow-up 4 used both halves. So
  the book's own ten numbers were known. Fresh on the second half: where the number texts land, and all three
  direct tests.
- The claims are about *our* number texts. A miss by our texts is not a miss by every possible number text.

## What held on the second half

Seven of eight claims held.

| Claim | Chance we gave | Result |
|---|---|---|
| 1. No number text is the nearest to the book | 60% | Held |
| 2. The best number text misses most measures | 85% | Held |
| 3. Letters sort the ways of writing numbers | 80% | Held |
| 4. No number text has the tie, the stop at line ends and the letters together | 65% | Held, narrowly |
| 5. Sign order: above language, under half of Roman numerals, not above rule-made nonsense | 70% | Held |
| 6. Neighbours do not rise like a count, a list or a table | 70% | Held |
| 7. The slots are not filled evenly | 85% | Held |
| 8. No first-digit curve | 55% | **Did not hold** in Currier B |

The miss: we claimed that some language text or cipher would be as close to the first-digit law as the book.
In Currier B none was. The book scored 0.096 (give or take 0.035); the closest of them scored 0.102. That gap
is far inside the noise. Real base-20 amounts score 0.02 to 0.03, three or four times closer than the book. So
the honest reading is: this test cannot tell the book from language, and the book is not close to real
amounts. Our claim that it would look no better than language was too firm.

## 1. Where the number texts land on the ten measures

"Distance" is how far a text is from the book over the ten measures. Each gap is counted in "spreads" (how
much that measure varies over the language texts, ciphers and nonsense). A "hit" is a gap of half a spread or
less. Both were fixed in the plan first.

| | First half | Second half |
|---|---|---|
| Nearest of the texts we already had | published copy-and-change sample, 1.95 | the same sample, 1.67 |
| Its hits out of 10 | 5 | 4.5 |
| Nearest number text | fast table, plain, 2.25 (seeds 1.96 to 3.00) | code book in base 20, 1.92 (seeds 1.89 to 1.97) |
| Its hits out of 10 | 2.8 | 2.5 |
| Most hits by any number text (mean of A and B) | 4.3 | 4.0 |

- No kind of number text is nearer than the nearest text we already had, in A or in B, in either half.
- The nearest kind changed between the halves. Tables, code books and plain amounts all sit within about 0.2
  of each other. So there is no clear winner; they are "near" only because each misses mildly on many things.
- The distance is crude. In the second half of B the German text of 1464 was "nearest" of the old texts with
  no hits at all. Read the hits and the table below, not the distance alone.

The ten measures on the second half, Currier B. Number texts show the middle of three seeds. "none" means the
text has no tie, so the share at line ends cannot be worked out.

| Text | Letters (M1) | Word order (M2) | Tie (M3) | Share left at line ends (M4) | Space rule (M5) | Split words (M6) | Endings (M7) | Seen once (M8) | Pairs come back (M9) | Near copies (M10) | Hits |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The book | 1.99 | -0.013 | 0.249 | -0.08 | 0.77 | 0.130 | 0.013 | 0.70 | 0.09 | 0.067 | |
| Roman amounts, large, plain | 1.31 | -0.002 | 0.000 | none | 0.99 | 0.001 | -0.001 | 0.59 | none | 0.001 | 3 |
| Code book, Roman, chance order | 1.33 | 0.021 | 0.001 | none | 0.99 | -0.001 | 0.000 | 0.73 | 0.14 | 0.000 | 3 |
| Code book, base 20 | 3.37 | 0.021 | 0.009 | -0.71 | 0.39 | -0.001 | 0.009 | 0.73 | 0.16 | 0.009 | 3 |
| Amounts, several signs a digit | 2.68 | 0.000 | -0.001 | none | 0.31 | -0.001 | -0.001 | 0.66 | 0.01 | 0.001 | 4 |
| Code book, several signs, carried, fresh lines | 2.62 | 0.037 | 0.063 | -0.06 | 0.39 | -0.036 | 0.071 | 0.64 | 0.22 | 0.004 | 2 to 4 |
| Roman amounts, small, carried, fresh lines | 1.46 | 0.054 | 0.209 | 0.03 | 0.70 | -0.059 | 0.071 | 0.23 | 0.13 | -0.001 | 3 |
| Fast table, carried, fresh lines | 1.35 | 0.090 | 0.312 | -0.01 | 0.68 | -0.004 | 0.105 | 0.00 | 0.34 | 0.003 | 2 |
| Count by ones, fresh lines | 1.07 | 0.919 | 0.241 | -0.02 | 1.00 | -0.418 | 0.048 | 0.06 | 0.96 | 0.026 | 4 |
| Roman amounts, small, check sign, fresh lines | 1.55 | 0.058 | 0.636 | -0.02 | 1.00 | 0.000 | 0.000 | 0.13 | 0.18 | 0.002 | 2 to 3 |
| Published copy-and-change sample | 2.03 | 0.005 | 0.019 | 1.93 | 0.66 | 0.008 | 0.019 | 0.54 | 0.11 | 0.120 | 4 |

What the table says, measure by measure:

- Letters. Roman-style writing makes letters too easy to guess (0.5 to 1.65). One sign a digit makes them
  far too hard (3.1 to 3.4). Several signs a digit lands above the book (2.5 to 2.7). The book sits between
  Roman and several-signs. None of the 16 kinds is within 0.3 of it together with the tie.
- The tie. Plain number texts have none (0.00 to 0.01). A check sign gives far too much: 0.6 to 2.3 bits
  against the book's 0.14 and 0.25. Carried amounts in Roman numerals can give about the right size (0.21),
  and with fresh lines it stops at line ends as in the book. That same text also gets the space rule nearly
  right (0.70 against 0.77). It is the only number text that gets those three hard numbers together.
- But that text fails elsewhere. Its letters are too easy (1.46), a quarter of its words are seen once
  where the book has 70%, and it has no near copies and no split words.
- Near copies. Scattered amounts and code books have none (-0.01 to 0.01 against the book's 0.07). Counts
  have far too many (0.5 to 0.96), and then their word order is far too strong.
- Split words. No number text has them. The book's 0.11 to 0.13 is matched by none (they run from -0.5 to
  0.12, and the one at 0.12 is a carried count with every other number wrong).
- Words seen once. This was listed as a point against numbers. It is not one. A code book (73 to 76%) and
  large Roman amounts (59 to 72%) both match the book's 70%.
- Word order. Scattered amounts and code books have almost none, like the book.

## 2. Do the signs keep one fixed order inside words?

The score is "gain": the share of unseen words that fit the row, less the share of scrambled words that fit,
averaged over word lengths 3 to 7. Zero means no order at all. The row is fitted on half of the different
words and scored on the other half.

| Text | First half | Second half |
|---|---|---|
| The book, Currier A | 0.21 | 0.22 |
| The book, Currier B | 0.27 | 0.27 |
| The book with signs scrambled inside each word | 0.01 | 0.00 to 0.01 |
| Six language texts | 0.03 to 0.09 | 0.01 to 0.12 |
| Ciphers of them, several signs a letter | 0.04 to 0.14 | 0.03 to 0.11 |
| Our copy-and-change nonsense | 0.03 | 0.04 to 0.08 |
| The published copy-and-change sample | 0.18 to 0.19 | 0.18 to 0.22 |
| Our table-and-card nonsense | 0.59 to 0.63 | 0.62 to 0.63 |
| Texts in Roman numerals (amounts, counts, lists, tables, code books) | 0.85 to 0.93 | 0.82 to 0.92 |
| Base 20, one sign a digit | 0.13 to 0.21 | 0.13 to 0.23 |
| Base 20, several signs a digit | 0.08 to 0.11 | 0.08 to 0.15 |

The book's range from fold to fold was 0.17 to 0.27 in each half.

- The book is about twice to three times as ordered as the most ordered language text or cipher, in both halves.
- It is about a quarter of the way from language to Roman numerals. In the book, 26% to 32% of unseen words
  fit the row and 4% to 5% of scrambled ones do. In Roman numerals 100% fit.
- Give the row five extra places (so a sign may stand in two places) and the book rises to 0.46 to 0.48.
  Languages rise too, to 0.27 at most. Roman numerals stay at 0.84 to 0.93.
- With nothing held out, the plain row covers 53% to 63% of the book's running words, and the row with extras
  81% to 85%, in both halves. That is the loose figure that a held-out test is meant to guard against.
- Rows fitted on the first half and scored only on second-half words that the first half never had: the book
  keeps 0.15 (A) and 0.19 (B). Language texts keep 0.06 and 0.09 at most.
- Nonsense made by a rule scores as high or higher. The table-and-card nonsense is built from three slots,
  so it scores 0.6. The published sample scores about what the book does. So the order shows that words are
  built to a pattern. It does not show that the pattern is a number.

A flaw to know about: in the "carried over from the first half" test, the ciphers and the base-20 texts use a
new key in the second half. A row fitted under the old key means nothing under the new one, so their carried
scores are about zero by construction. That part of claim 5 is fair only for the language texts and the book.

## 3. Do neighbours go up or down steadily?

"Trend": how well a word's place in its line follows its fitted value, first and last word of each line left
out. 0 is no link, 1 is a perfect rise. "Up": the share of neighbours where the second is higher; 0.5 means no
direction. The values were fitted on half of the pages and scored on the other half.

| Text | Trend, first half | Trend, second half | Up, second half |
|---|---|---|---|
| The book, Currier A | 0.10 (-0.03 to 0.23) | 0.21 (0.05 to 0.36) | 0.55 |
| The book, Currier B | 0.18 (0.12 to 0.24) | 0.19 (0.15 to 0.24) | 0.53 |
| Language texts, ciphers, nonsense | -0.07 to 0.04 | -0.09 to 0.04 | 0.47 to 0.53 |
| Counts and sorted lists, plain or with fresh lines | 0.49 to 1.00 | 0.51 to 1.00 | 0.76 to 1.00 |
| Accounts where each line is a new entry | 0.05 to 0.22 | 0.07 to 0.35 | 0.53 to 0.71 |
| Amounts, tables and code books, plain or with fresh lines | -0.03 to 0.04 | -0.05 to 0.03 | 0.48 to 0.52 |

The ranges for the book are the value give or take 1.96 standard errors, found by leaving out groups of pages.

- The book is nowhere near a count or a sorted list. Those rise two and a half to five times more steadily.
- The book does have a small steady drift along the line, and no language text, cipher or nonsense text of
  ours has one. This is the known habit that some signs like the start or the end of a line. It is here even
  with the first and last word left out.
- That drift is no evidence for numbers. Every comparison text was poured into the book's lines, so none of
  them could have a drift of its own. Verse or a list in its own lines might. Number texts where each line is
  a new entry show a drift of the same size or larger (up to 0.35).
- "Alike" (do neighbours have like values): the book scores 0.11 to 0.13 in A and 0.30 to 0.31 in B. Number
  texts with a check sign score about 0.5, and the plant list scores 0.5. In the book this figure mostly
  picks up the tie between the end of one word and the start of the next, which we already knew. Two words
  apart it falls to 0.05 to 0.13, where tables and accounts stay at 0.32 or more.
- This test says nothing about scattered amounts or a code book. They have no order to find, and score zero.

## 4. Quantity-like curves

| Figure | The book (second half, A and B) | Language texts and ciphers | Number texts |
|---|---|---|---|
| Gap between the first-sign curve and the first-digit law (0 = same curve) | 0.10 and 0.10 (give or take 0.03) | 0.09 to 0.17 | true base-20 amounts 0.02 to 0.03; Roman amounts 0.06 to 0.10 |
| How evenly each slot is filled (1 = fully even) | 0.47 and 0.50 | 0.40 to 0.56 | Roman-written 0.76 to 0.96 |
| How evenly last signs are used | 0.85 and 0.74 | 0.79 to 0.92 | Roman-written 0.44 to 0.64; base 20 0.95 to 0.99 |

- No first-digit curve stands out. The book is as close to it as the closest language text, and much farther
  than real amounts. (This is the claim that failed its mark in B by a hair. See above.)
- The slots are filled as unevenly as letters in a language. In a number, each slot is a digit, and digits get
  used evenly. That is a point against Roman-style numbers with slots of this simple kind.
- A fourth figure, how much one sign in a word tells about another, did not separate Roman numerals from
  language on made-up texts, so it claims nothing. It is in the results file.

## What fits the idea, and what does not

Fits:

- The signs keep an order inside words, far more than in language.
- Letters are easy to guess. The book sits between Roman numerals and several-signs-a-digit writing.
- Word order is weak, as in scattered amounts and code books.
- Many words are seen once, as in a code book or in large amounts.

Does not fit:

- No number text has near copies and weak word order together.
- No number text has split words.
- The tie needs a contrivance (carried amounts and fresh lines), and the texts that have it get the letters
  and the words seen once wrong.
- The order of signs is far weaker than in Roman numerals, and the slots are not filled evenly.
- Neighbours do not rise or fall like a count, a list or a table.
- Rule-made nonsense shows the same sign order. So the best point for the idea is not its own.

## Which kind came closest, and where it misses

There is no single winner. Three answers, depending on what "closest" means:

- *By the distance fixed in the plan:* a fast star table (first half) and a code book in base 20 (second
  half). Each hits only 2 to 3 of ten. They miss the letters, the tie, the split words and the near copies.
- *By the hard join numbers:* small Roman amounts with long ones carried into a second word and every line
  starting again. It gets the tie (0.21 against 0.25), the stop at line ends and the space rule. It misses
  letters (1.46 against 1.99), words seen once (23% against 70%), split words and near copies.
- *By hits in Currier A, second half:* a code book in several signs a digit, long numbers carried over, fresh
  lines. It hit 4 to 6 of ten there, with letters at 2.47 against 2.14 and words seen once at 63% against
  72%. Its tie is weak (0.06 against 0.14), and it misses the space rule (0.46 against 0.71), split words and
  near copies. In Currier B it hit only 2 to 4. It is the version most worth a second look.

## What had been done before

Six web searches, 24 December 2026. "Read" means opened through a reading tool that gives back a summary.

- Words as numbers is an old suggestion. Jorge Stolfi (2000) found that word lengths follow a tidy
  bell-shaped curve and wrote that the hints point to the words being "numbers" from a code book. He also
  listed problems: slow to write and read, some signs come twice in a word. He gave a toy example, not a test.
  ([his note, mirrored at voynich.nu](https://mail.voynich.nu/hist/stolfi/word-length-distr.html), read.)
- The slot order is known. Massimiliano Zattera (2022) described twelve slots. By his count 86.6% of
  running words and 51.3% of different words fit directly. His note says no natural language has such a
  structure but measures none, and it has no test on unseen words or on false words. Roman numerals come up
  only as a likeness for runs of `e` and `i`.
  ([project page](https://mzattera.github.io/v4j/005), read; the [paper](https://ceur-ws.org/Vol-3313/paper10.pdf)
  could not be read here.) A later check is said to find Stolfi's older word grammar too loose (snippet only).
- Roman numerals as a cipher base was proposed on the Voynich forum on 4 June 2026, with examples and no
  test. The replies, one of them by Stolfi, are hidden without a log-in.
  ([thread](https://www.voynich.ninja/archive/index.php/thread-5798.html), first post read.)
- Hidden numbers. Nick Pelling (2009) guessed that the common `aiin`-like groups hide Arabic numbers. No
  test. ([post](https://ciphermysteries.com/?p=1641), read.)
- Words as digits was raised by Currier in 1976 and later by Pelling (`SEARCH.md`).
- Zodiac labels as numbers were tested by Zhang and Sheng (2026) and showed no sign of it (`IMAGES.md`).

Not found, so possibly new here. I'm not sure, since six searches is a small net:

- Number texts of known kinds measured beside the book.
- The slot order scored on unseen words with false words counted, and set beside languages, Roman numerals
  and nonsense.
- A first-digit test on the book's first signs.
- A test of whether neighbours rise or fall under some ranking of the signs.

## What would settle it

1. A proper code-book test. Build number notations that have the book's own slot pattern (for example a
   mixed notation with a different sign set in each place, as in the nonsense table), write a code book of a
   real text in it, and measure that. If it still has no near copies and no split words, the code-book idea
   is in the same trouble as every cipher we tried. If it has them, it becomes the best lead we have.
2. The labels. A label stands alone, so nothing ties it to a neighbour. If labels are numbers, the same
   label values should come back across pages in a regular way. Others found no such pattern in the zodiac
   labels. The plant and jar labels have not been tested this way, as far as we found.
3. Slot evenness inside a richer grammar. Our slots are single signs. Zattera's twelve slots are groups.
   If the book's words fill his slots evenly and independently, that is what digits do. If the slots lean on
   each other the way syllable parts do, that is what words do. This needs no new data.
4. Run the published copy-and-change program (it needs Java) and score its output on the slot test with
   many seeds. One sample is thin, and it already matches the book's sign order.

## What was tried, counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` (110 to 125) | 16 |
| Kinds of number text, variants, seeds | 16, 6 (88 different texts in all), 3 for each half |
| Number texts measured with the ten measures | 1,056 |
| Comparison texts measured beside them | 132 |
| Texts put through the slot grammar | 128 |
| Texts put through the ordering test | 416 |
| Rows fitted for the slot grammar | about 700 |
| Tools changed or dropped after made-up texts showed a fault, before the book was touched | 4 |
| Claims written before the second half | 8: 7 held, 1 did not |
| Web searches | 6 |
| Times the held-back leaves were loaded | 0 |

## What failed or is weak

- Claim 8, on the first-digit curve in Currier B.
- The distance used for "nearest" is crude. One odd comparison text can stretch a spread, and a text with no
  hits can come out near.
- The carried-over slot test is empty for ciphers and base-20 texts, because their keys change between halves.
- Two settings were poorly chosen and left as they were: base-20 amounts are never long enough to be carried
  over, so that variant equals the plain one; and the uneven count runs to 25,000, which additive Roman
  numerals write as a very long row of m.
- The check sign is one design (the value of the word before, modulo 5). It gives a tie two to nine times too
  strong. A weaker check would land nearer, but we did not tune it, on purpose.
- The comparison texts are poured into the book's lines, so none has lines of its own. That is why the small
  drift along the line cannot count for anything.
- One book per language, one published nonsense sample, one Latin text for the code books.
- The first-digit test does not need to know which sign is which digit. The price is that it is weak.

## Files

| File | What it is |
|---|---|
| `src/numbers_make.py` | The number texts |
| `src/numbers_tests.py` | The slot grammar, the ordering test and the curves |
| `src/numbers_run.py` | Runs everything on one half |
| `src/numbers_plot.py` | The picture |
| `tests/test_numbers.py` | Hand-worked checks on made-up texts |
| `results/numbers_measures_*.csv` | The ten measures for every text, each half |
| `results/numbers_closest_*.csv` | Distance and hits for every text, and a summary by kind |
| `results/numbers_direct_*.json` | The three direct tests for every text, each half |
| `results/numbers.png` | The picture |

![Could the text be numbers](results/numbers.png)

How to read the picture. Each mark is one text. Stars are the book, squares are number texts, circles are
language texts, triangles are ciphers, diamonds are nonsense. Large filled marks are the second half of the
leaves; small hollow marks are the first half. Left: how strongly signs keep one order inside words. The book
sits above the languages and far below the Roman numerals; the three diamonds at 0.6 are the table-and-card
nonsense. Right: how steadily words rise along a line. Counts and sorted lists are far to the right; the book
is not.
