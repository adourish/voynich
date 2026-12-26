# What we have tried, and where it stands

A plain list of every idea this project has tested, newest at the bottom of each group, so you can see at a glance what is
ruled out and what is still open. For the one-page progress note, see [STATUS.md](STATUS.md). The full numbers are in the files named. Every "try" is also a row in
[TRIED.csv](TRIED.csv), failures included.

**The short of it:** it does not look like a plain language; we cannot tell a code from nonsense; nothing we built matches
the manuscript on everything. AI did all of this, and no person has checked it. It is not solved.

## How to read the verdict

- **Ruled out** means a made-up text of that kind misses the manuscript on measures it was not fitted to, on pages kept
  back for the check. It is our judgement, not proof.
- **No nearer** means it lands no closer than things we already had.
- **Open** means we could not rule it out.
- "The tie" is the way the last sign of a word leans on the first sign of the next. It is the hardest thing to copy.

## What kind of text is it?

| Idea | What we did | Verdict | Where |
|---|---|---|---|
| A plain language, letter for letter | Ten measures against five old books and 311 languages | Ruled out, about 19 in 20 | [RESULTS.md](RESULTS.md) |
| A simple one-sign-per-letter code | The letters stay too easy to guess | Ruled out | [KNOWN.md](KNOWN.md) |
| A many-signs-per-letter code, fixed | Built it, fitted it, scored it | No nearer: misses the tie and split words | [RESULTS.md](RESULTS.md) |
| Copy-and-change nonsense | Our stand-in, and the authors' own sample | No single maker fits everything | [RESULTS.md](RESULTS.md) |
| A table and a card with holes | Built it, scored it | Worse than copying | [KNOWN.md](KNOWN.md) |
| Numbers or data (16 kinds) | Counts, lists, star tables, accounts, number codes | Ruled out for plain numbers. A number code gets close only by cutting numbers in two, which cannot be read | [NUMBERS.md](NUMBERS.md), [VERBOSE.md](VERBOSE.md) |
| Recipes or remedies | Against 286 real recipes from about 1390 | Ruled out: the book hardly repeats itself | [RECIPES.md](RECIPES.md) |
| Shortened Latin | Built by the scribes' own rules | Ruled out: letters get harder, not easier | [IDEAS.md](IDEAS.md) |
| Each word is one symbol (like a Chinese character) | Free, and built from parts | No nearer: no tie, word shape too stiff | [IDEAS.md](IDEAS.md) |
| A code with many, changing spellings per letter | Built our own, 3,200 settings | No single setting fits; a cipher of this exact kind: open, about 6 in 10 against | [VERBOSE.md](VERBOSE.md) |
| Line-by-line making with no message (the "line maker") | Page settings, sign-chain words, a tie that restarts each line, copying from above, marks by place | Closest so far: 6 of 7 hard measures on unseen pages (version 2); still misses near copies and is too free in word shape | [LINEMAKER.md](LINEMAKER.md) |

## How was it written?

| Idea | What we did | Verdict | Where |
|---|---|---|---|
| A pen habit put the spaces in | 15 kinds of fake, 9,000 settings | Did not pass, twice | [RESULTS.md](RESULTS.md) |
| The "words" are pieces of longer words | Measured the real gaps on the photos | Clear spaces are real; only unsure spaces may join pieces | [GAPS.md](GAPS.md) |
| Fillers (signs with no meaning) | Took out q and others, measured what was left | q is not a filler | [IDEAS.md](IDEAS.md) |
| A different way to split the signs (pen strokes) | Two stroke mappings | No: does not explain the tie | [IDEAS.md](IDEAS.md) |
| Read another way (columns, backwards, mirror) | Six reading orders | No hidden order found | [IDEAS.md](IDEAS.md) |
| A repeating key, found by a peak over all the text | Autocorrelation, index of coincidence, Kasiski | No repeating key of any length up to a page | [PERIOD.md](PERIOD.md) |

## Habits we measured (true of the book, whatever it is)

| Habit | What we found | Where |
|---|---|---|
| The tie between neighbouring words | Real; at least two parts; stronger the closer the words stand | [TIE.md](TIE.md), [GAPS.md](GAPS.md) |
| The tie stops at a line end | Nearly; verse does the same, so it is not a sign of nonsense | [SEARCH.md](SEARCH.md) |
| A line avoids the first sign of the line above | Real; others found it first; cause unsettled | [LINESTARTS.md](LINESTARTS.md) |
| The line is a unit | The word-level tie does not cross a line break; in wrapped real prose it does. Undoing the marks at line edges does not bring it back | [LINEBREAK.md](LINEBREAK.md), [UNDRESS.md](UNDRESS.md) |
| Paragraph-first words | An ordinary word with a tall sign put in front, not new vocabulary | [OPENER.md](OPENER.md) |
| p and f on a paragraph's first line | About 14 times the usual rate; a swap for t or k in Currier A, mostly an added sign in Currier B | [SWAP.md](SWAP.md) |
| A page picks its spelling | In Currier B a page leans to `-ain` or `-aiin`, one e or two, k or t, ch or sh, across unrelated words; barely in Currier A | [PAGETAIL.md](PAGETAIL.md) |

## The drawings

| Idea | Verdict | Where |
|---|---|---|
| The drawings, labels or counts are a key | Nothing found says yes | [IMAGES.md](IMAGES.md) |
| The same pictures appear in other books | Similar ones do; no copied source found | [IMAGES.md](IMAGES.md) |
| Petals and leaves can be counted | A ten-page trial says yes for leaves | [counts/](counts/README.md) |

## Still open

- A cipher with many, changing spellings for each letter, if it also copies earlier words (the one escape left). The
  brainstorm's top test — do repeated runs sit stacked on the page? — gave this a modest yes, strongest in Currier A, not
  a smoking gun; see [STACK.md](STACK.md). A follow-up, the near-copy test, then tempered it: once you allow for how
  self-similar the words already are, the "copied from the line above" signal is tiny in Currier B and absent in Currier A;
  see [NEARCOPY.md](NEARCOPY.md). The geometry test then checked *where* a word's look-alike sits, against a tougher
  slot-grammar null: look-alike words do sit aligned one line up a little more than chance (about 1.1 to 1.3 times) and the
  excess fades with distance — a light layer of copying from nearby lines, in both hands, a touch sharper in Currier A, on
  top of a very repetitive word-stock; see [GEOMETRY.md](GEOMETRY.md). The grid test (Kober's Linear B method aimed at the
  tie) then found that most of the tie is a single-sign boundary rule, with a real but smaller word-level part that is local
  and resets at line ends — not long-range grammar; see [GRID.md](GRID.md). And the label-reference test checked the crib
  route: the picture labels do not behave like names (a label word is in its own section's text no more than chance), so a
  crib is not supported; see [LABELREF.md](LABELREF.md). In round 6 the panel audited all of this and caught a page-drift
confound in the grid test — corrected: the word-level part is about a third smaller but holds, and Currier A's wider-word
part is only marginal; see [ROUND6.md](ROUND6.md). In round 7 the panel brainstormed the next test from that corrected
analysis and a large independent audit, and converged on testing whether the line is the unit of the text; see
[ROUND7.md](ROUND7.md).
- Why Currier A lines up on the page more than Currier B, while B has the stronger word-to-word tie (new, from STACK.md).
- Measuring the gaps the typist was unsure of, by eye, on the photos.
- What makes the tie so strong, and what makes the line-start habit.
- Whether the tie is even real, or an accident of where the spaces fall (see [CROSS-MODEL.md](CROSS-MODEL.md)).
- Stateful ciphers we never built as controls: Playfair, Bifid, Trifid, autokey.

## Ideas from other people

See [COMMUNITY.md](COMMUNITY.md) for ideas we were sent, with notes on how to test each one.
