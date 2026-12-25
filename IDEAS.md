# Five new ideas, tested

Follow-up 6, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

None of the five ideas brings a made-up text nearer to the book than what we already had.

**Corrected the same night:** we first called the habit below new. It isn't. It was described on the Voynich Ninja forum in August 2024,
and at least five projects measured it in late 2026. See [LINESTARTS-SEARCH.md](LINESTARTS-SEARCH.md).

One thing we weren't looking for turned up, and it held on the second half: **a line tends not to start with the sign that
starts the line above it.** It is a small, steady habit. We read it as a habit of the eye, not as a hidden
message. We are not sure.

| Idea | One-line answer | Held on the second half? |
|---|---|---|
| 1. Shortened Latin | No. Letters get harder to guess, not easier. It gives some special word ends and no tie. | Yes |
| 2. Each word is one symbol | No nearer. Built from parts it gets easy letters and near copies, but no tie and far too stiff a word shape. | Yes for the made-up texts. The page test did not hold in Currier A. |
| 3. Fillers | q, a first o and a last y are not fillers. Repeated e and i look like fillers, but they do in meaningless copied text too. | Yes |
| 4. Pen strokes | No. Splitting signs into strokes loses about as much of the tie as lumping signs together by chance. | Yes |
| 5. Reading order | No hidden order in columns or last signs. First signs of lines, read down, do show order: the habit above. | The first-sign part yes. One side claim did not. |

How to read the numbers: "A, B" means Currier A then Currier B. "First" and "second" are the two halves of
the open leaves. "Bits" measure how much one thing tells about another; more is stronger. "The tie" is how
much the last sign of a word tells about the first sign of the next (about 0.13 bits in A, 0.25 in B).

![The five ideas](results/ideas.png)

## How it was done

- Settings, predictions and pass marks went into `PLAN.md` and were committed before anything was run on the
  book. Everything was explored on the first half of the open leaves. Seven claims were then committed, and
  the second half was run once.
- To be frank about freshness: the book's ten measures, the size of the tie and its stop at line ends had
  all been measured on both halves before. The second half was fresh only for the new things here.
- Every made-up text of a kind got the same number of tries: 3 seeds for each setting, the same settings on
  each Latin text. Nothing was tuned after a score.
- Five ideas were tested, so a "hit" had to be rarer than 1 in 100 by chance and come back on the second half.
- "Nearer than what we had" uses follow-up 5's yardstick unchanged: the ten frozen measures, each gap divided
  by how much that measure varies over our comparison texts. The bar is the nearest comparison text.

## 1. Shortened Latin

**Answer: no.** Shortening Latin the way medieval scribes did makes the letters harder to guess, because it
takes out the most predictable ones. It adds a few signs that live at word ends, but far fewer than the book
has. It does nothing for the tie.

Numbers for the 1484 travel book, no cipher on top (first half, then second half):

| | Plain Latin | Shortened, light to heavy | The book (A, B) |
|---|---|---|---|
| How hard the next letter is to guess | 3.33; 3.27 to 3.30 | 3.38 to 3.47; 3.33 to 3.44 | 2.17, 2.00 |
| "Ends": how much being last tells about the sign | 0.10; 0.11 to 0.12 | up to 0.19; up to 0.21 | 0.50, 0.53 |
| The tie | 0.02 to 0.03 | at most 0.06; at most 0.04 | 0.13, 0.25 |

- Under the many-signs cipher the letters do come down (2.3 to 2.9), but plain Latin under the same cipher
  does that too. Shortening first adds nothing, and the word-end signs are blurred (0.03 to 0.13).
- Distance to the book, best of the 12 kinds: 2.65 and 1.64 on the first half, where the bar was 2.38 and
  1.51. Second half: 1.94 and 1.83 against 1.56 and 1.60. Never nearer.
- The 1753 plant list has a strong tie before any shortening (0.40 to 0.47), because it is a list. That was
  known. Shortening does not change it.

What this cannot tell:

- The rules are the common textbook ones, written from general knowledge. Real scribes varied far more, and
  no real shortened manuscript was used. We found nobody who has a long one in machine-readable form.
- Two Latin texts, one of them a modern list. A medical or herbal text might shorten differently.
- Shortening together with a cipher that looks at the sign before it (as in follow-up 4) was not tried.

## 2. Each word is one symbol

**Answer: not nearer, but it teaches something.** A text where each word has its own group of signs keeps the
word order of the language, which the book lacks, and has no tie between words.

Four makers, on the travel book (first half; the second half agrees):

| Maker | Letters | Near copies of recent words | Tie | Distance (A, B) |
|---|---|---|---|---|
| Free choice, 37 signs, common words short | 3.9 to 4.0 | 0.00 to 0.01 | 0.03 to 0.06 | 3.49, 2.21 |
| Free choice, 20 signs | 3.9 | 0.00 | 0.01 to 0.02 | 2.93, 2.07 |
| Parts, one set of 15 signs | 3.1 | 0.13 to 0.16 | 0.01 | 2.88, 1.74 |
| Parts, own signs for each place | 2.4 | 0.11 to 0.13 | 0.01 | 2.72, 1.67 |
| The book | 2.17, 2.00 | 0.07, 0.06 | 0.13, 0.26 | bar: 2.38, 1.51 |

- Free choice fails as expected: the signs are far too hard to guess.
- "Parts" means class sign, then a detail, then an ending, so related words look alike. With separate signs
  for each place it gets the letters nearly right and makes near copies, more of them than the book has. It
  hits 4 to 5 of the ten measures, as many as the best text we had, but misses badly on others: its spaces
  are fully told by the signs (1.00 against the book's 0.71 to 0.78), it has no split words, and no tie.
- This matters for an older hint. We had said that only copy-and-change nonsense makes near copies. A code
  with a message in it, where related words look alike, makes them too. So near copies are not a sign of
  nonsense.
- Follow-up 5 asked for exactly this kind of test as its next step (a code book with a sign set for each
  place). Its own code books, written as numbers, had no near copies and were no nearer (`NUMBERS.md`).

**Do look-alike words keep to the same pages?** Yes when they are close together; at a distance it is weak.

Two words "look alike" if one change turns one into the other. The figure below is how often look-alike
words stand together, against equally common words that do not look alike, with section, Currier language
and scribe held still. 1.00 means no difference. Ranges in brackets.

| How far apart | A first | A second | B first | B second | Copy-and-change sample | Made-up text with class signs |
|---|---|---|---|---|---|---|
| Same line | 1.27 | 1.42 | 1.32 | 1.29 | 1.73 | 1.23 |
| 1 or 2 lines | 1.30 (1.17 to 1.43) | 1.24 (1.04 to 1.44) | 1.21 (1.11 to 1.32) | 1.23 (1.16 to 1.31) | 1.59 | 1.25 |
| 3 to 5 lines | 1.17 | 1.29 | 1.16 | 1.17 | 1.49 | 1.24 |
| 6 or more lines | 1.06 (0.95 to 1.17) | 1.16 (0.98 to 1.34) | 1.09 (1.01 to 1.16) | 1.08 (0.98 to 1.17) | 1.25 | 1.14 |
| Other side of the leaf | 1.03 | 1.08 | 1.00 | 1.07 | 1.13 | 1.13 |

- The mark for "fits class signs" (still clearly above 1 at six lines or more, and at least half as strong as
  close by) was not met, in either Currier language, in either half.
- In B the effect fades with distance, as it does in the copy-and-change sample. In A the second half did
  not show a clear fade, so that claim did not hold there.
- What this cannot tell: our own class-sign text was flat, as it should be, but its far value did not clear
  1 either (0.98 to 1.30). So the test is too weak to rule class signs out. It only says the book's pattern
  has the shape that copying nearby words gives.

## 3. Fillers

**Answer: q, a first o and a last y are not fillers. Repeats of e and i behave like fillers, but that does
not mean they are.**

The finder asks, for each sign: does the rest of the word tell you whether the sign is there? 0 means it
tells nothing, as for a filler put in by chance. 1 means it tells everything, as for a real letter.

It was checked first on ciphers with fillers planted by six known rules. It found the true filler in 36 of
36 texts. From that, a score under 0.32 counts as filler-like. Real signs in those ciphers scored 0.57 or
more, with one exception at 0.33.

| What is cut | A first | A second | B first | B second | Copy-and-change sample |
|---|---|---|---|---|---|
| q | 0.50 | 0.53 | 0.46 | 0.46 | - |
| A first o | 0.49 | 0.52 | 0.56 | 0.56 | - |
| A last y | 0.70 | 0.74 | 0.83 | 0.82 | - |
| Repeated e | 0.20 | 0.28 | 0.26 | 0.20 | 0.06 to 0.11 |
| Repeated i | 0.19 | 0.06 | 0.11 | 0.07 | 0.10 to 0.12 |

- q, a first o and a last y sit between a filler and a real letter, above the line every time.
- Repeated e and i are under the line every time. So are several cuts nobody proposed, such as a first t or a
  first s: 5 to 9 cuts out of about 35 in each half.
- The published copy-and-change sample has no message, so it has no fillers. It scores just as low on the
  same cuts. Plain Latin and its many-signs cipher have nothing under 0.57.
- So a low score shows that the book's words come in pairs that differ only by a repeat or a first sign. A
  language, or a simple cipher of one, does not do that. Copying with small changes does.

What is left after a cut: nothing moves towards a language. Each cut moves the text a little, and just as
far towards the ciphers and the nonsense as towards the languages. Cutting q takes away about a fifth to a
quarter of the tie in B (0.26 to 0.19) and leaves the letters where they were.

What this cannot tell: a filler put in by a rule that depends on the word itself would score like a real
sign, and we planted none of that kind. And step 2 showed long ago that our measures cannot tell cipher from
nonsense, so "moves towards cipher" means little.

## 4. Pen strokes

**Answer: no.** The tie between words is not better described as stroke meeting stroke.

Three ways of splitting signs into strokes were written down first (`src/ideas_strokes.py`): our own fine
split, one after the stroke families published by the keeper of the typed copies, and a coarse
"curve or line" split. The test: swap the last sign of a word for its last stroke, and the first sign of the
next word for its first stroke. That lumps signs together, so some of the tie must go. Does less go than
when the same signs are lumped together by chance?

| Map | Share of the tie kept (A, B) first | second | Chance groupings that keep as much |
|---|---|---|---|
| 1. Shape parts | 0.57, 0.64 | 0.64, 0.61 | 1 in 10 to 4 in 10 |
| 2. Stroke families | 0.92, 0.94 | 0.83, 0.93 | 1 in 40 to 1 in 12 |
| 3. Curve or line | 0.32, 0.45 | 0.37, 0.44 | 4 in 10 to 8 in 10 |

- The mark was 1 in 100. No map reached it. Map 2 keeps most of the tie only because it lumps least: it
  leaves a, o, y, d, l and q whole.
- Letters: per stroke the book is at 1.6 to 1.9. Plain Latin split into book-hand strokes is at 2.1, down
  from 3.3 as letters. So splitting makes any text easier to guess, and the book stays the easier one, but
  the gap shrinks from about 1.2 to about 0.3. We had guessed the gap would stay. It did not.
- Word pattern: signs keep to their places in a word less sharply once they are split (0.74 and 0.77 fall
  to 0.42 to 0.63). The space rule hardly moves (0.71 to 0.80).
- One hint the other way: with map 1 the way strokes meet inside words matches the way they meet across
  spaces better than signs do (0.80 and 0.62 against 0.61 and 0.53; second half 0.91 and 0.63 against 0.53
  and 0.36). It rests on few pairs (15 to 46 on the first half), and the other two maps do not show it clearly.

What this cannot tell: the maps are made from the typed copy, not from the page. Our Latin stroke table is
rough. A better test would use measured strokes from the page photos.

## 5. Reading order

**Answer: no hidden order down the columns or in the last signs of lines. The first signs of lines do show
order, and it held.**

The method was checked first on texts with a planted order. It found columns, first signs and last signs in
3 of 3 texts. It missed "every other line", "bottom to top" and "first words of lines" in one text of three,
and "back and forth" in all three, so those four are not read here. A plain mirror reading cannot be tested
at all this way: it has the very same pairs as the normal reading.

| Reading | A first | A second | B first | B second |
|---|---|---|---|---|
| Normal, along the line (for scale) | 31 | 24 | 132 | 114 |
| Down a column, words | -0.2 | -0.3 | -0.1 | -0.1 |
| Down a column, signs | 0.4 | -0.9 | 1.0 | 0.1 |
| Last signs of lines, read down | -0.9 | 1.0 | 0.6 | 0.2 |
| Words right to left | 2.1 | -0.1 | 1.7 | 5.2 |
| **First signs of lines, read down** | **6.2** | **6.9** | **5.8** | **4.4** |

The figure is how far the reading stands above 5,000 shuffles that keep the layout, counted in spreads of
those shuffles. About 3.5 was needed to count.

The first signs of lines:

- The tie is 0.13 and 0.09 bits on the first half, 0.20 and 0.08 on the second. By chance, 1 or 2 in 5,000.
- A line starts with the same sign as the line above less often than chance: 8% against 14%, and 12%
  against 15% (first half); 3% against 11%, and 9% against 15% (second half).
- It reaches one line only. Two lines apart there is nothing.
- It is not copying: the first words of neighbouring lines are not near copies more often than chance.
- It is still there with the place in the paragraph held still (about 4 spreads each time).
- For scale, a real text spelt down the margin gave 0.45 to 0.74 bits in the planted check. The book has
  about a fifth of that.

Our reading: the scribe looked at the line above and started the new line differently. That fits what
follow-up 4 found for the tie: things are decided while writing, by what stands next to what on the page.
I'm not sure. A text hidden in the first signs under a many-signs cipher would also give a weak tie and few
repeats, and this test cannot rule that out.

Words right to left: the second half of B gave a small tie (0.011 bits, 5.2 spreads) where we had claimed
none. It is one twentieth of the normal reading's. In Latin, Italian and German the same reading is 0.4 to
1.1 times the normal one. So in the book the tie sits almost wholly on the two signs that touch, which is
what follow-up 4 said.

What this cannot tell: anything about the four readings the method could not find, or about a mirror
reading. And we do not know if the first-sign habit is already in print. All six searches were used before
it turned up.

## What was already known

| Our finding | Already in print? |
|---|---|
| Shortening does not make Latin's letters easy to guess | Yes in spirit: Lindemann and Bowern 2020 say changes of this kind do not reach the book's level. We found no test with shortened text. |
| Look-alike words stand close together | Yes: Timm 2014 and 2016. Holding section, Currier language and scribe still was not found elsewhere. |
| Words come in pairs that differ by a repeated e or i | Yes, widely described. The finder checked on planted fillers was not found elsewhere. An older paper took the tall signs out as fillers and found against it. |
| A stroke alphabet | Yes: [voynich.nu, May 2025](https://voynich.nu/extra/sta-aaa.html). We found no test of the tie at stroke level. |
| Left to right against right to left | One draft, sign by sign: [Parisel 2025](https://arxiv.org/abs/2509.10573). No column or first-sign test found. |
| First signs of lines are special | Yes, since Currier 1976. That a line avoids the first sign of the line above: yes, since 2024. We searched only after this test; see `LINESTARTS-SEARCH.md`. |

We read the two linked pages through a summary tool, not in full.

## What failed or is weak

- Three of our own predictions: that some special word ends would reach half way to the book (they did
  not), that the gap in letters between the book and Latin would stay when both are split into strokes (it
  shrank), and that no named cut would score as filler-like (repeated e and i did).
- Claim 3 in Currier A, and part (c) of claim 7 in Currier B, on the second half.
- Four of eight planted reading orders were not found in all three texts.
- Two tools were wrong at first and were replaced on the first half: a small-sample correction in the stroke
  test, and shuffles that could pair a line with itself. One maker ran for ever and was fixed. All are in
  `TRIED.csv`.
- The yardstick is crude. On the second half of B its "nearest" old text was a German book that matched none
  of the ten measures closely.
- One book per language, one published nonsense sample, two Latin texts.

## The most promising next step

Test the first-sign habit on texts whose own lines we have: the published copy-and-change sample, the Finnish
verse and the plant list. If copy-and-change text shows the same avoidance, the habit comes with that way of
writing. If nothing we hold shows it, it is a new mark that any maker of the text must match. It needs one
evening and no new data.

## Counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` | 24 |
| Made-up texts fully measured (idea 1: 288; idea 2: 192) | 480 |
| Texts with planted fillers | 36 |
| Texts with planted reading orders (run twice) | 30 |
| Cuts scored and measured on the book, per half | about 65 scored, about 62 measured |
| Readings tested on the book, per half | 12 in each Currier language, plus 2 for scale |
| Claims written before the second half | 7: 5 held, 2 did not hold in part |
| Web searches | 6 |
| Times the held-back leaves were loaded | 0 |

## Files

| File | What it is |
|---|---|
| `src/ideas_common.py` | The two halves, the yardstick, three small new measures |
| `src/ideas_latin.py` | Idea 1: the shortening rules |
| `src/ideas_words.py` | Idea 2: the four makers and the look-alike test |
| `src/ideas_fillers.py` | Idea 3: the cuts, the finder, the planted fillers |
| `src/ideas_strokes.py` | Idea 4: the three stroke maps and the grouping test |
| `src/ideas_order.py`, `src/ideas_firstsigns.py` | Idea 5: the readings, the planted orders, the closer look at first signs |
| `src/ideas_run.py`, `src/ideas_claims.py`, `src/ideas_plot.py` | The runs, the claims read off the saved numbers, the picture |
| `tests/test_ideas.py` | Hand-worked checks on made-up inputs |
| `results/ideas_*` | Every number, for each half |
