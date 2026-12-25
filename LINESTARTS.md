# What makes a line avoid the first sign of the line above

Follow-up 9, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

The habit survived every fair attempt to kill it. A line starts with the same sign as the line right above
about half as often as expected in Currier A, and about two thirds as often in Currier B.

It is two habits, not one. The writer avoids repeating the start of the line above, most of all `o` and `q`.
And line starts follow each other in a one-way order: `o` or `d`, then `q`, then `ch` or `sh`.

It says little on code against nonsense. It speaks against two things only: a cipher that changes its key at
each line, and line starts copied from the line above. Whoever wrote the lines chose the first sign with the
line above in view. A cipher clerk and a writer of nonsense could both do that.

**This is not a clean test of whether the habit exists.** Both halves of the open leaves had already been
used for it. And **the habit is not our find**: others described it first (see "Who found it first").

![The line-start habit](results/linestarts.png)

How to read the numbers: a "pair" is a line and the line right below it in the same paragraph; the
paragraph's first line is left out. "Ratio" is how often the two lines start with the same sign, divided by
how often that is expected with no habit. 1.00 means no habit; under 1 means avoided. Ranges in brackets are
the value give or take 1.96 standard errors, found by leaving out one page at a time. "A, B" means Currier A
then Currier B.

## How sure

| Statement | How sure | Why |
|---|---|---|
| The habit is real on the open leaves | About 9 in 10 | No dull cause removed it. Four ways of working out the expected rate agree. Others found it on their own. Not higher, because both halves were used before. |
| It is only the first sign, and only the line right above | About 9 in 10 | Second words, last signs and mid-line words show nothing. Two or more lines up shows no avoidance. |
| `o` and `q` carry most of it, but not all | About 8 in 10 | Without them a smaller shortfall is left in both Currier languages. `s` is not avoided at all. |
| There is a one-way order as well | About 8 in 10 | Same direction in both halves and both Currier languages, and others report it. |
| It is weak or missing in the star pages and one other small section | About 7 in 10 | Our counts there are small; others report the same. |
| A key that changes at each line does not make it | About 8 in 10, for the 20 simple ciphers tried | They never reach the rate, and they make second words avoid each other too, which the book does not. |
| It cannot tell code from nonsense | About 8 in 10 | A real cipher with a clerk who avoids repeats scored the same as a plain writer who avoids repeats. |
| Closer lines show it more strongly | About 6 in 10 | Same direction in both Currier languages, but the ranges overlap in A. |

## Who found it first

We did not. `LINESTARTS-SEARCH.md` has the full list. In short, and these are their numbers, not ours:

- It was described on the Voynich Ninja forum on [8 August 2024](https://www.voynich.ninja/thread-4343.html)
  as the "Vertical Impact Effect": `o` under `o` is very rare, `q` under `q` is rare, `s` under `s` is not avoided.
- At least five projects measured it in November and December 2026, among them
  [glenviddich, study 4](https://github.com/glenviddich/voynich-analyse/tree/HEAD/studies/04-line-initial-glyphs)
  (0.38 in A, 0.59 in B), [Flo's Lobster](https://github.com/lobsterflo/voynich-manuscript/pull/8) (0.45 and
  0.61), [Kummervold's draft](https://arxiv.org/abs/2612.17262) and
  [coforfe](https://github.com/coforfe/voynich-decipherment-tests) (6.0% against 14.3% in A, 9.8% against
  15.7% in B).
- They report that ordinary books do not do it, that household accounts whose text lines and sum lines take
  turns do, and that copying programs repeat the sign above more often than luck.

Our figures (0.45 and 0.67) sit beside theirs. What this follow-up adds is the attempt to break it, the
description of what is and is not avoided, and the test of four causes with equal tries.

## 1. Trying to kill it

The expected rate, four ways. All open leaves: 767 pairs in A, 1,228 in B. Seen: 6.0% in A, 10.7% in B.

| How "expected" was worked out | Expected (A, B) | Ratio A | Ratio B |
|---|---|---|---|
| 1. Lines shuffled inside the paragraph | 13.4%, 16.0% | 0.45 (0.31 to 0.58) | 0.67 (0.58 to 0.77) |
| 2. Lower line swapped for a line at the same place in another paragraph | 14.1%, 15.4% | 0.42 (0.29 to 0.56) | 0.70 (0.57 to 0.83) |
| 4. Lines shuffled only inside blocks of four | 12.1%, 15.5% | 0.50 (0.36 to 0.63) | 0.70 (0.61 to 0.78) |
| 3. No shuffle: the seen rate two, three and four lines up | 16.9%, 17.9%, 16.9% (A); 20.9%, 17.1%, 17.0% (B) | | |

- The four agree. Way 1 was also checked against an exact formula. By chance: under 1 in 2,000 shuffles.
- Each half alone: A 0.56 and 0.26; B 0.75 and 0.59.
- One thing to know about the picture's left panel: two or more lines up looks a little above 1. Part of
  that is forced. A shuffle keeps the signs of the paragraph, so starts that are missing right below must
  turn up further down. A planted habit with nothing else in it gave 1.13 to 1.16 two lines up.

Was the program fooling us? No. Made-up first signs with no habit, on the book's layout, 200 texts of
each kind:

| Made-up text | Mean shortfall, points (A, B) | Flagged as a habit |
|---|---|---|
| Signs drawn by place in the paragraph only | -0.2, -0.4 | 2% of texts |
| Each paragraph has its own favourites | +0.1, 0.0 | 4% to 5% |
| Two kinds of line taking turns | +1.5, +2.4 | 50% and 97% |
| A planted habit | +3.7, +3.5 | 97% and 100% |
| The book | +7.4, +5.2 | |

Two kinds of line taking turns would fool the test. But it leaves a mark: the rate is low again three lines
up (0.87 and 0.79 in the made-up texts). In the book three lines up is 1.19 and 1.09. So that is not it.

Dull causes, each taken away in turn. The ratio after taking it away:

| Taken away | A | B |
|---|---|---|
| Nothing (for comparison) | 0.45 | 0.67 |
| Second line of each paragraph as well | 0.43 | 0.66 |
| Every line that starts with a tall sign | 0.48 | 0.68 |
| Paragraph broken wherever a line starts `p` or `f` | 0.45 | 0.68 |
| Last line of each paragraph | 0.43 | 0.65 |
| Short lines (last lines and lines under half the usual length) | 0.43 | 0.64 |
| Lines with a drawing in them | 0.48 | 0.68 |
| All pages that have such a line | 0.60 (0.38 to 0.83) | 0.69 |
| Labels, titles and other line types (and the paragraph broken there) | 0.43 | 0.66 |
| Signs cut as single typed characters | 0.50 | 0.67 |
| Tall signs lumped; `ch` and `sh` lumped | 0.44; 0.43 | 0.68; 0.67 |
| The second typed copy (Takahashi) | 0.43 | 0.68 |
| Only pairs whose starts stand under each other on the page (glyph map) | 0.40 | 0.76 |
| The five pages that add most | 0.49 | 0.72 |
| Lines starting `q` | 0.55 | 0.83 (0.74 to 0.92) |
| Lines starting `o` | 0.62 | 0.67 |
| Lines starting `o` or `q` | 0.75 (0.55 to 0.96) | 0.84 (0.74 to 0.93) |

Every range stays under 1. Paragraph and page lengths: it is there in paragraphs of 3 to 5, 6 to 9, and 10
or more lines (A 0.61, 0.38, 0.45; B 0.74, 0.83, 0.50) and in the top, middle and bottom third of the page.
One of those, B paragraphs of 6 to 9 lines, has a range that reaches 1 (0.63 to 1.04).

One kill mark was met by the letter, and we do not think it counts. The check "take the first sign off
where the rest of the word is a known word" gave 0.93 (0.82 to 1.03) and 0.99 (0.90 to 1.08). Our mark said
that counts as killed. But the rule was badly made: it called the first sign "extra" in 74% and 80% of all
lines, because most of the book's words are still words with one sign off. So it was nearly a test of the
second sign. A tighter rule, tried once after seeing this, calls it extra in 18% and 13% of lines. With that
sign taken off the ratio is 0.69 and 0.63; with those lines left out it is 0.49 and 0.63. So an extra sign
in front is not what makes the habit. This second look was made after the fact, and that should be held
against it.

A few pages, one scribe, one section?

- Pages with a shortfall: 57 of 84 in A, 48 of 66 in B. The five biggest pages hold 28% and 29% of it.
- Scribes: scribe 1 (A) 0.45; scribe 2 (B) 0.56; scribe 3 (B) 0.83 (0.69 to 0.98); scribe 5 too few pairs.
- Sections: herbal A 0.38, herbal B 0.56, the bathing pages 0.52, text-only pages 0.54. The star pages of B
  are weak at 0.85 (0.70 to 1.00). The cosmological pages of B show nothing (1.03, only 44 pairs). So "all
  through the book" is too strong, as others also say.

Choices made while searching, counted.

- Before this follow-up: 12 readings were tried in each Currier language on the first half. One stood out.
  A closer look then made four choices (leave the paragraph's first line out, shuffle inside paragraphs,
  count "same sign", look 1 to 3 lines up). One claim was written and held on the second half.
- Here: 83 rows were added to `TRIED.csv`: 4 kinds of made-up first signs (800 texts), 5 for the ways of
  working out the expected rate, 26 dull-cause checks, 22 descriptions, 18 for other texts and our makers
  (one of them a failed run), 6 causes (720 made-up texts) and 2 after-the-fact checks. A row often holds
  both Currier languages. Three things were added after the first numbers were seen and are marked so.

## 2. What it looks like

Which signs avoid themselves. Times a sign stands right under itself, seen against expected:

| Sign | A: seen, expected | B: seen, expected |
|---|---|---|
| `o` | 3, 26 | 11, 18 |
| `q` | 2, 13 | 14, 43 |
| `d` | 14, 22 | 31, 43 |
| `y` | 12, 22 | 31, 42 |
| `t` | 1, 4 | 6, 8 |
| `s` | 10, 8 | 35, 36 |

`o` and `q` hardly ever repeat. `d` and `y` repeat about two thirds as often as expected. `s` is not avoided.

Which follows which. Among pairs with two different signs there is order too (0.08 and 0.07 bits above
shuffles; 11 of 42 and 10 of 53 sign pairs stand outside the shuffled range).

| Line above starts, line starts | A: seen, expected | B: seen, expected | The other way round (A; B) |
|---|---|---|---|
| `o` then `q` | 54, 28 | 36, 25 | 29, 28; 22, 25 |
| `d` then `q` | 26, 19 | 68, 40 | 13, 19; 38, 40 |
| `q` then `ch` | 15, 7 | 23, 8 | 10, 7; 9, 8 |
| `q` then `sh` | 16, 10 | 27, 10 | 7, 10; 11, 10 |
| `y` then `d` | 35, 25 | 56, 43 | 18, 25; 37, 42 |
| `s` then `o` | 4, 11 | 11, 19 | 17, 11; 21, 19 |

The order runs one way: the reverse pairs sit at chance or below. Of all pairs with two different signs,
64% (A) and 62% (B) go in the commoner direction, where shuffles give 59% and 58%. Both halves agree for
every pair in the table.

How much of the line start.

| What is compared between the two lines | Ratio A | Ratio B |
|---|---|---|
| First sign | 0.45 (0.31 to 0.58) | 0.67 (0.58 to 0.77) |
| First two signs | 0.33 (0.16 to 0.49) | 0.62 (0.48 to 0.76) |
| Second sign alone | 0.82 (0.73 to 0.92) | 0.98 (0.89 to 1.07) |
| First sign, look-alike signs lumped | 0.69 (0.60 to 0.78) | 0.82 (0.75 to 0.89) |
| Whole first word | 0.38 (too few to say) | 0.69 (0.35 to 1.04) |
| First sign of the second word | 0.96 (0.86 to 1.07) | 1.09 (1.01 to 1.18) |
| First sign of the last word | 1.01 | 1.04 |
| Last sign of the line | 0.97 | 1.03 |

- It is the first sign. The second sign shows a little in A and nothing in B.
- Look-alike signs are not avoided as such. Among pairs with different signs, signs of one family follow
  each other about as often as shuffled (A 12.3% against 13.9%, chance 0.06; B 13.8% against 14.3%).
- Second words, last words and last signs show nothing.
- The first sign of a line tells almost nothing about the other words of that line (0.004 and 0.003 bits).

Words above each other in mid-line are not avoided. By count from the left the ratio is 0.97 and 1.05; by
which word really stands above on the page (glyph map) it is 1.01 and 1.04. If anything they are a little
alike in B.

Near copies from the line above. A word counts as a near copy if it is the same or one change away.

| Is this word a near copy of ... | Ratio A | Ratio B |
|---|---|---|
| First word of the line: the first word above (the same spot) | 0.74 (0.47 to 1.00) | 0.91 (0.75 to 1.06) |
| First word of the line: any other word above | 1.20 (1.10 to 1.30) | 1.12 (1.04 to 1.21) |
| Second word of the line: the second word above | 1.09 (0.88 to 1.30) | 1.13 (0.98 to 1.28) |
| Second word of the line: any other word above | 1.16 (1.07 to 1.25) | 1.12 (1.05 to 1.19) |

So the first word of a line does look like words of the line above more often than chance, as every word
does. It looks like the first word above less often, or no more often. Copies seem to be taken from
anywhere but the same spot. In A this rests on a range that just reaches 1, so I'm not sure of it.

Closeness and lining up (glyph map; 579 pairs in A, 891 in B; cut at each page's own middle value, which
is the after-the-fact version):

| Pairs | Ratio A | Ratio B |
|---|---|---|
| Lines close together | 0.30 (0.16 to 0.43) | 0.58 (0.43 to 0.72) |
| Lines far apart | 0.54 (0.29 to 0.80) | 0.91 (0.72 to 1.11) |
| Starts lined up | 0.47 (0.30 to 0.63) | 0.86 (0.68 to 1.04) |
| Starts shifted | 0.36 (0.11 to 0.61) | 0.59 (0.46 to 0.72) |

- Closer lines show it more, in both Currier languages. In B the far-apart pairs show almost nothing. The
  first cut, with one middle value for the whole Currier language, gave the same picture in B (0.60 and
  0.87) and nothing clear in A (0.46 and 0.38).
- Lining up went against our guess: it is no weaker where the starts are shifted sideways, and in B it is
  stronger there. I do not know why. The middle shift is small (about a third to a half of a small-letter
  height), so "shifted" may mostly mean a normal ragged margin.

## 3. Texts whose own lines we hold

| Text | Are the line ends original? | Ratio, line right above |
|---|---|---|
| The book | Yes | 0.45 (A), 0.67 (B) |
| Published copy-and-change sample, its own 1,200 lines | Yes | 1.07 (0.98 to 1.16) |
| Finnish verse, verse lines | Yes | 1.27 (1.20 to 1.34) |
| Recipes of about 1390, one step a line | No, cut by us at the printed points | 1.11 (1.07 to 1.15) |
| Recipes of 1381, one step a line | No | 1.00; of no use, 97% of its lines start with "and" |
| Plant list, one entry a line | Entries yes | 1.15 (1.10 to 1.20) |
| Latin, Italian and German prose poured into the book's lines | No | 1.03, 1.04, 1.10 (ranges hold 1) |
| Our step-2 copy maker, fresh lines | Fresh | 1.58 to 1.62 |
| Our step-2 table maker, fresh lines | Fresh | 0.99 to 1.05 |
| Our two tie makers of follow-up 4, 10 texts each | Fresh | 1.08 (0.96 to 1.17) and 1.02 (0.86 to 1.24) |

- None shows it. That was our prediction. Texts with real lines start neighbouring lines alike a little
  more often than chance, and a maker that copies the word above does so far more.
- Prose poured into the book's lines shows what "lines break only between words" gives: nothing here.
- The published sample marks no paragraphs. We took a new paragraph after each line under 40 characters;
  all 165 paragraphs found that way open with a tall sign, so the rule is sound.
- So the habit is a mark that a maker of the text has to match, and none we hold does.

## 4. Code against nonsense

Four causes were written down with what each predicts before any was run. Each got the smallest text we
could think of, on the book's own lines, with 20 settings drawn by chance and 3 texts a setting. Two more
were added after the first scores, with the same tries.

Seven numbers were scored: the ratio one, two and three lines up; the order among pairs with different
signs (two numbers); whether first words are near copies; and the ratio for second words. "Distance" is how
far a text is from the book over the seven, in units of the book's own ranges. Under 1 is close.

| Cause | Best distance | Middle of 20 | What its best setting gets right and wrong |
|---|---|---|---|
| W, a writer who avoids starting like the line above | 0.99 | 1.30 | Right: the rate, the reach of one line, second words. Wrong: no one-way order |
| R, line starts follow a set round | 1.10 | 1.38 | Right: the one-way order. Wrong: the rate stays at 0.73 to 0.99; a strong round comes back three lines up (1.6), which the book does not show |
| K, a cipher with a new key for each line | 1.49 | 1.85 | Wrong: the rate is 0.65 to 1.09; with few keys second words avoid each other too (down to 0.69), and three lines up dips; no order |
| C, the first word copies a word of the line above | 5.82 | 8.22 | Wrong: lines start alike more often, not less (1.3 to 1.9), and first words are near copies |
| WR, a writer with both habits (added later) | 0.58 | 1.13 | One setting of 20 hits all seven numbers in both Currier languages |
| VW, a real cipher whose clerk avoids repeats (added later) | 1.11 | 1.56 | Same as W: the rate and reach, no order |

What we had predicted, and what happened:

- W: predicted to make the rate and reach and nothing else. Right. We had not expected the book to have an
  order that W cannot make.
- K: predicted to reach the rate only with few keys, and then to spoil second words and the reach. Right.
- C: predicted to push the wrong way unless the change always falls on the first sign. It pushed the wrong
  way at every setting.
- R: predicted to make the order. Right. It cannot make the rate by itself.
- Our guess of the best fit was W at 40% and R at 25%. Neither alone fits. Both together do.

What this says:

- Against a key that changes line by line. Such a key changes the whole line, so second words and
  mid-line words should avoid each other as well. In the book only the first sign does. This covers the 20
  simple ciphers tried, not every cipher.
- Against line starts copied from the line above. Copying repeats the sign above. The book does the
  reverse, while the rest of the line does look copied from nearby (near copies 1.1 to 1.2). So if the text
  was made by copying and changing, the line start was handled by a different rule from the rest.
- Not for or against a code as such. VW is a real cipher that can be read back, and it scores like W.
  The habit needs only that the first sign of a line was partly free to choose. A code can leave that
  freedom (several signs for one letter, signs that mean nothing, or the choice of where to break a line).
  Nonsense has it for nothing.
- A small lean, no more: the order `o` or `d`, then `q`, then `ch` or `sh` looks like a routine for
  starting lines, and the first sign tells nothing about the rest of its line. A routine laid over the text
  is easy to picture for a writer filling a margin, and also for a clerk adding signs that mean nothing. We
  cannot tell these apart.

Our guess before starting was 70% that the habit would survive the kill checks. It did. We now put about
9 in 10 on it being real on these leaves, and about 65% on "avoid the line above, plus a routine order"
being the right description. On code against nonsense nothing moved.

## A clean test on the held-back leaves (described only, not run)

1. Freeze `src/linestarts_common.py` and the settings as they are: paragraph lines, the paragraph's first
   line left out, signs cut as now, lines shuffled inside the paragraph, 2,000 shuffles.
2. Write the claims down and commit them first. Proposed:
   - (a) the ratio one line up is under 0.85 in each Currier language, with a range that stays under 1;
   - (b) `o` under `o` and `q` under `q` together are seen under half as often as expected;
   - (c) `o` then `q` and `d` then `q` together are seen more often than `q` then `o` and `q` then `d`;
   - (d) the ratio for the first sign of second words has a range that holds 1;
   - (e) the WR setting that fitted here (`avoid` 0.59, `pull` 1.57, three kinds), unchanged, lands within
     the held-back leaves' own ranges on at least five of the seven numbers.
3. Run once. Report every claim, hit or miss. The held-back leaves are a small share of the book, so (a)
   may only be testable for both Currier languages together; say so in the claim before running.
4. This would spend the held-back leaves on a finding that others have already repeated on the whole book.
   It is only worth it together with other claims waiting for those leaves.

## What surprised us

- The kill mark that was met was our own badly made check, not a real cause. Three in four line-first words
  are still words with their first sign off, so "is the first sign extra?" cannot be asked that simply.
- Avoiding the same sign is only half of it. There is a one-way order as well, and a plain wish not to
  look repetitive cannot make that.
- The starts need not line up. We expected a habit of the eye to be strongest where one start stands right
  under the other. It is not.
- `s` is not avoided at all, in either Currier language, while `o` almost never repeats.
- Two or more lines up looks higher than chance, and part of that is only how the shuffle counts.

## What failed or is weak

- Both halves were already used. Nothing here is a fresh confirmation.
- One kill mark was met by the letter (above). Our reason for setting it aside was found after the fact.
- Three checks were added after the first numbers were seen: the tighter extra-sign rule, closeness cut
  page by page, and the makers WR and VW. WR was built to fit, and 1 of its 20 settings fits everything; that
  shows two habits are enough, not that they are the truth.
- The tie makers of follow-up 4 could not be run on the whole B layout: the copy maker ran out of words. They
  were run on its first 9,000 words.
- The glyph map covers about three quarters of the pairs, and most of it is machine-placed.
- The causes are the smallest texts we could think of. A cleverer line-key cipher was not tried.
- VW has very few lines that start alike at all (1% to 3%), so its scores are noisy.
- One book per language, one published nonsense sample, and the recipe line ends are ours.
- The numbers from other projects are quoted as theirs. We did not rerun them.

## Files

| File | What it is |
|---|---|
| `PLAN.md`, "Follow-up 9" | The checks, predictions and kill marks, committed before running; two dated lists of extras |
| `src/linestarts_common.py` | The lines, the pairs, the expected rate, the ranges, the glyph map reader |
| `src/linestarts_kill.py` | Part 1: made-up first signs, the four ways, the dull causes |
| `src/linestarts_describe.py` | Part 2: signs, pairs, how much of the line start, mid-line words, near copies, closeness |
| `src/linestarts_texts.py` | Part 3: the texts with their own lines and our makers |
| `src/linestarts_score.py`, `src/linestarts_makers.py` | Part 4: the seven numbers and the four causes |
| `src/linestarts_extras.py` | The three after-the-fact checks |
| `src/linestarts_plot.py`, `results/linestarts.png` | The picture |
| `tests/test_linestarts.py` | Hand-worked checks on made-up inputs |
| `results/linestarts_*.json` | Every number |
| `LINESTARTS-SEARCH.md` | Who found the habit first (written by the search, not by this follow-up) |

Line positions were measured from: Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0),
snapshot of 22 November 2026.
