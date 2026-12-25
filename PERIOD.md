# Is there a repeating period in the text?

Follow-up 10, 25 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

**No.** We found no repeating period in the open pages: not every N signs, not every N words, not every N
lines, not every N pages. Both halves of the open leaves agree.

What we can rule out is this: a repeating key that changes a few percent of the signs or more, with a
length of 2 to 120 signs or 2 to 40 words; and a table that changes by the line or by the page and comes
round after 2 to 5 lines or 2 to 6 pages.

What we cannot rule out: a key hidden under a later step that writes each letter as a varying number of
signs, a key longer than a page, or one weaker than a few percent of the signs. Gatherings of leaves could
not be tested properly.

![A planted key against the book](results/period.png)

How to read the picture: each dot is one shift of the text against itself. Height is how far the match
rate at that shift stands above the layout-keeping shuffles. A planted key (top, yellow squares) gives a
row of spikes. The book (bottom, cyan circles and magenta triangles) gives none. The grey band on the left
is next-door words, which are known to affect each other and are kept apart.

## How sure

| Statement | How sure | Why |
|---|---|---|
| No repeating key of 2 to 120 signs or 2 to 40 words that changes a few percent of the signs | About 9 in 10 | Every planted key of that kind was found on made-up text. Nothing reached the mark in either half, either Currier language, or either way of cutting signs. |
| No round of 2 to 5 lines | About 9 in 10 | Planted rounds stood 49 to 59 spreads up. The book's best stood 2.0 and 0.7 up (first half), 1.8 and 0.8 (second). |
| No round of 2 to 6 pages | About 7 in 10 | Planted rounds were found, but only 30 to 44 pages a half, and leaves are missing between them. |
| No state that changes with the gathering | Cannot tell | Testable in Currier A only. A small sign on the first half did not come back. |
| No key of any kind | Not shown | See the blind spots. |

## Words used

- *Offset*: how far a copy of the text is shifted against the text, in signs or in words.
- *Match rate*: the share of places where the text and its shifted copy show the same symbol. This is the
  "index of coincidence" of the old code breakers, taken at each offset.
- *Comb*: for a trial period N, the match rate at offsets N, 2N, 3N and so on, less the rate at the other
  offsets. A true period gives a positive comb.
- *Columns*: the text dealt into N columns by its place from the start of the line or page, the classical
  test for a key.
- *Fourier view*: the match-rate curve turned into strengths of regular beats.
- *Kasiski count*: find runs of signs that come back; are the gaps between them multiples of N?
- *Shuffle*: the words of each line dealt out again inside the line, first and last word staying. It keeps
  the layout and every word, and breaks any key that steps on with each sign or word.
- *Spreads* (z): how far a number stands above the shuffles' average, counted in the shuffles' own spread.
- *Chance*: the share of shuffles whose biggest peak, over everything scanned, is as big as the book's
  biggest. This is how the number of offsets and periods scanned is allowed for.

## What each idea predicted, written before looking

| Idea | Predicted | Seen |
|---|---|---|
| Code with a repeating key | A comb at N and all its multiples, as high far out as close by, the same N in both halves | No comb at any N |
| Code with a table for each line or page, on a round | Lines or pages N apart more alike than those N-1 or N+1 apart | No |
| Code with a key that starts afresh each line | The same place in two lines matches however far apart the lines are | No. What match there is fades with distance |
| Nonsense by copying nearby words | No comb. Next-door lines more alike, fading with distance | Yes, this shape |
| Plain prose | Nothing, bar a few shared words in next-door lines | Fits too, as far as this test goes |

Our guess before looking was 85% for "no period". What would have counted for a key: the same period in
both halves, peaks at N, 2N, 3N that do not fade, seen by two methods, under both shuffles.

## Step 1. Does the finder work? Made-up texts first

All on the layout of the first half's Currier B pages, 200 shuffles each. None of the book's words were used.

| Made-up text | Flagged? | What the finder said |
|---|---|---|
| Latin under a key that steps with each sign, length 3, 7, 12 and 31 | 4 of 4 | The planted length each time (110 to 169 spreads) |
| The same, key starting afresh each line | Yes | 7, by the columns from the line start (293 spreads) |
| Key that steps with each word, length 2 and 5 | 2 of 2 | 2 and 5 |
| Weak keys: only the 3 commonest letters change | 2 of 2 | 7 and 5 |
| Key by sign, then each letter written as 1 to 3 signs | Yes, but wrong | Said 11, not 7 |
| Key by word, then each letter written as 1 to 3 signs | Yes | 5 |
| A table for each line, on a round of 2 or 3 | 3 of 3 | 2, 3, 2 (49 to 59 spreads) |
| A table for each page, on a round of 2 or 4 | 6 of 6 | 2, 4, 2 (chance 0.02 or less) |
| A table for each gathering (Currier A layout) | Seen | Same gathering more alike by 0.037 (0.030 to 0.044) |
| Plain Latin, plain Italian, shuffled Latin, six one-table ciphers | 0 of 9 | - |
| Finnish verse | **Yes** | A beat near 19 to 20 signs: the verse line |
| Our nonsense by copying, 3 texts | **Yes**, 3 of 3 | 11 to 12 words: it copies from the same place in the line above |
| Our nonsense by table and card, 3 texts | **Yes**, 3 of 3 | Its table really comes round |
| The published copy-and-change sample | No | - |

- The finder finds every planted key and gives its length. It leaves prose and one-table ciphers alone.
- **A flag is not a key.** Verse, a table that comes round, and copying from the line above are flagged
  too. So a peak would have needed a second look at its shape. In the book there was no peak to look at.
- **How weak a key is still found.** With alphabets that differ in one letter only: by sign, found when that
  letter is 3% of the text (5 spreads), missed at 1.4%. By word, found at 12%, 8% and 3%, missed at 6% and
  1.4%. So the floor is "a few percent of the signs".
- The Kasiski count, judged alone, flagged two texts with no period. It was kept as support only.
- The first design flagged plain Latin (repeated phrases never survive a shuffle). It was changed before
  the full run; see `TRIED.csv`.

## Step 2. The book

Paragraph text only. Currier A and B apart. "First" and "second" are the two halves of the open leaves.

| | A first | A second | B first | B second |
|---|---|---|---|---|
| Pages, words, signs | 44; 4,919; 20,556 | 40; 3,308; 13,717 | 36; 9,416; 43,760 | 30; 9,298; 42,677 |
| Offsets and periods scanned in one run | 3,513 | 3,480 | 3,586 | 3,586 |

**Chance that shuffles do as well as the book** (mark for a peak: 0.004 or less; 1,000 shuffles):

| Method | A first | A second | B first | B second |
|---|---|---|---|---|
| Comb, signs | 0.62 | 0.27 | 0.42 | 0.48 |
| Columns, signs | 0.049 | 0.21 | 0.013 | 0.060 |
| Fourier view, signs | 0.58 | 0.92 | 0.52 | 0.068 |
| Comb, single letters | 0.54 | 0.15 | 0.38 | 0.74 |
| Columns, single letters | 0.067 | 0.18 | 0.21 | 0.49 |
| Fourier view, single letters | 0.56 | 0.78 | 0.35 | 0.032 |
| Biggest Kasiski count, in spreads (mark 5) | 2.4 | 2.6 | 3.1 | 4.0 |

- The book's biggest comb stood 2.6 to 3.4 spreads up. In 95 of 100 shuffles the biggest comb reaches
  about 3.7. So the book's best is an ordinary best.
- The best period named was different every time (107, 25, 115 and 60 signs or words). A real key would
  name the same one.
- Each run reads the text as signs, first signs of words, last signs of words, whole words and word
  lengths, on a clock that runs over the page and one that runs inside the line.

**Does it change when things are left out?** No peak in any of these either (400 shuffles each):

| Run | Lowest chance over comb, columns, Fourier: A first, A second, B first, B second |
|---|---|
| Words shuffled inside the page instead of the line | 0.11, 0.11, 0.022, 0.065 |
| Paragraph-first words blanked | 0.042, 0.12, 0.052, 0.080 |
| Star pages left out | 0.067, none to leave out, 0.010, 0.16 |

**Rounds of lines and pages** (mark 0.0125 or less; 1,000 shuffles):

| | A first | A second | B first | B second |
|---|---|---|---|---|
| Round of 2 to 5 lines, chance | 0.44 | 0.53 | 0.99 | 0.99 |
| Round of 2 to 6 pages or 2 to 4 leaves, chance | 0.42 | 0.31 | 0.75 | 0.71 |

**Gatherings.** Are two pages of one gathering more alike than two pages of different gatherings about as
far apart? Currier A, signs: 0.0064 (0.0023 to 0.0105) on the first half, -0.0015 (-0.0042 to 0.0013) on
the second, on a usual match rate of 0.083. It did not come back. In Currier B a section is nearly one
gathering, so there are only 8 matched pairs and the ranges are wide. We cannot tell.

## What did show, and why it is not a period

- **Next-door words.** At offsets under 21 signs the match rate departs from the shuffles a lot, and the
  same way in both halves of Currier B (11 spreads down at 3 signs, 7 up at 6 signs). That is the known
  pull between neighbouring words. It does not repeat further out.
- **Next-door lines are more alike, and it fades.** Signs drawn from two lines match more often than after
  shuffling the lines. In points of match rate, on a level of about 8.7:

| Lines apart | B first | B second | A first | A second |
|---|---|---|---|---|
| 1 | 0.34 (0.27 to 0.41) | 0.37 (0.28 to 0.45) | 0.21 (0.15 to 0.28) | 0.26 (0.13 to 0.40) |
| 2 | 0.22 (0.19 to 0.26) | 0.21 (0.13 to 0.29) | 0.02 (-0.06 to 0.10) | 0.09 (-0.04 to 0.22) |
| 3 | 0.17 (0.12 to 0.22) | 0.19 (0.11 to 0.27) | 0.10 (-0.01 to 0.21) | 0.00 (-0.10 to 0.10) |
| 4 | 0.11 (0.06 to 0.16) | 0.08 (0.02 to 0.15) | 0.04 (-0.01 to 0.10) | -0.09 (-0.23 to 0.04) |
| 5 | 0.08 (0.02 to 0.14) | 0.08 (0.01 to 0.16) | -0.03 (-0.11 to 0.06) | -0.05 (-0.21 to 0.11) |

  A key that starts afresh each line would give a flat row. Fading is what copying from nearby lines, or a
  slow drift down the page, gives. Follow-up 6 had seen the same fading for look-alike words, so this is not
  fresh.
- **A line holds together a little.** Signs in the same line match more than signs in other lines of the
  page, 5 to 12 spreads above shuffles. On the same test plain Latin scores 5, Finnish verse 22, our copying
  nonsense 26, the published copy sample 14, and a cipher with a table for each line 195. So the book sits
  with ordinary text and copied text, far from a table for each line.
- **One small thing seen twice.** In Currier B, deal the first signs of words into two columns by their
  place in the line (odd and even word places). The columns are a little more uniform than after
  shuffling: 4.8 spreads on the first half, 4.2 on the second, a difference of 0.04 to 0.05 points of match
  rate. It is not there for single letters, and with everything scanned it does not reach the mark (chance
  0.013 and 0.060). We read it as a faint place-in-the-line effect, not a key. It ties to the line-start
  work of follow-up 9 and may be worth one look there.

## What held on the second half

| Claim | Result |
|---|---|
| 1. No peak by comb, columns or Fourier view; no Kasiski count of 5 | Held. Lowest chance 0.032; biggest Kasiski 4.0 |
| 2. No round of lines or pages | Held |
| 3. Next-door lines more alike, fading in B | Held (not a fresh claim) |
| 4. The near miss does not grow into a peak | Held. It was seen again at 4.2 spreads, so: small, twice seen |
| 5. Same gathering more alike in Currier A | **Did not hold.** -0.0015 (-0.0042 to 0.0013) |
| 6. A hump at one line's length in B under the in-page shuffle | **Did not hold.** The best was at 6 words (3.6 spreads); 9 words stood 2.4 up |

To be frank about freshness: both halves had been measured many times before, but never for a period. The
comb, the columns, the Fourier view, the Kasiski count and the rounds were new on both. The pull between
next-door words and the likeness of next-door lines were already known.

## What a repeating-key code is left looking like

It would have to be one of these:

- **Hidden under a second step** that writes each letter as a varying number of signs. Our made-up text of
  that kind was flagged but its key length was not found. Yet it was flagged, and the book was not, so even
  this needs a weaker key than the one we planted.
- **Stepping by something we did not count**: not signs, letters or words. For example syllables, or a key
  that moves only at some signs.
- **Longer than a page**, or longer than 120 signs with too few repeats to see.
- **Very weak**: changing under about 3% of the signs.
- **Not repeating at all**: a key that never comes round leaves no period. This test says nothing on that.

A plain classical many-alphabet cipher also fails for an older reason, which is general knowledge and not
our finding: such a cipher flattens sign counts and makes the next sign hard to guess, and the book is the
opposite.

## What was known before

Four searches. We found no earlier comb, column or Kasiski test of the book for a key.

| Work | What it did | Read |
|---|---|---|
| [Matlach, Janečková and Dostál, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8794160) | For each sign, the gaps between its appearances as a series; autocorrelation over 40 steps and a Fourier transform. About 90% of steps were significant against 12% in English; their Vigenère sample was near zero. They do not argue for a repeating key. | A tool's summary of most of the paper |
| Landini, 2001, and Schinner, 2007 | Spectral analysis and a random-walk test: long-range order in the text | Second-hand only, through [voynich.nu](https://voynich.nu/a5_synt.html) and the paper above |
| [A forum thread, September 2025](https://www.voynich.ninja/printthread.php?tid=4910) | Whether a long word tends to follow a short one depends on whether line breaks are counted | A tool's summary of the open posts |
| [voynich.nu, on the text](https://voynich.nu/a5_synt.html) | Repeated phrases of two or more words are rare in the book | A tool's summary |

Our Kasiski count agrees with the last row: only 15 to 129 runs of two words came back on the same page in
a half.

## What this cannot tell

- Periods longer than 120 signs or 40 words inside a page, and anything that runs from page to page. The
  two halves are leaves picked by chance, so pages of a half do not follow each other.
- Labels, circles and other text outside paragraphs. Only paragraph text was used.
- One typed copy (Zandbergen-Landini). The second copy was not run.
- The made-up keys sit on Latin from one book. A key on another language might be easier or harder to find.
- The page test has few pages, and the gathering test almost none in Currier B.

## Counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` | 27 |
| Made-up texts scanned (36 full, 12 weak keys, 8 on the Currier A layout for lines and pages only) | 56 |
| Runs on the book, each half | 9 or 10 scans and 3 or 4 line-and-page runs |
| Offsets and periods scanned in one run | about 3,500 |
| Claims written before the second half | 6: 4 held, 2 did not |
| Web searches | 4 |
| Times the held-back leaves were loaded | 0 |

## The best next step

Test the one blind spot that matters: a key under a step that writes letters as a varying number of signs.
Count by a unit that survives that step, for example a candidate "letter group" (follow-up 6 built such
splits), and run the same comb on it, first on the made-up text that fooled the finder here.

## Files

| File | What it is |
|---|---|
| `src/period_common.py` | Streams, match counts, comb, columns, Fourier view, Kasiski count, the scan |
| `src/period_layers.py` | Lines, pages and gatherings |
| `src/period_fakes.py` | The made-up texts and their check |
| `src/period_book.py`, `src/period_report.py` | The runs on a half, and the short form of the numbers |
| `src/period_plot.py` | The picture |
| `tests/test_period.py` | Hand-worked checks on made-up inputs |
| `results/period_fakes.json`, `results/period_fakes_weak.json` | Step 1 |
| `results/period_explore_summary.json`, `results/period_check_summary.json` | The book, each half |
| `results/period.png`, `results/period_plot_planted.json` | The picture and its planted curve |
