# Round 8, test 3: undo the dressing, then ask again whether the tie crosses the line break

**Short answer: with the dressing undone, the tie still stops at the line break.** The dressing was not hiding a link
between lines. The line stays a fresh start.

## Why this test

The panel ([ROUND8.md](ROUND8.md)) described the text as ordinary words "dressed" by their place: a tall sign on a
paragraph's first word, p for t or k along its first line, d, y or s in front of line-first words. Eleven of 13 asked us
to undo that dressing and re-run our measures. They disagreed on one outcome:

- Most said the word-level tie would still stop at the line break.
- Opus 5.5 said the text is one long stream and the dressing covers the link, so the share of the tie crossing the break
  would rise from about 24% to over 60%.

## The rules (fixed before any measure was run)

"Plain words" of a page are its paragraph words that are not the first word of a line and not on a paragraph's first
line.

1. **First word of a paragraph:** if it starts with p, t, k or f, is not itself a plain word of the page, and what is
   left after taking that sign off is a plain word of the page, take the sign off.
2. **Other words on a paragraph's first line** with exactly one p-type sign: put t or k in its place if that gives a plain
   word of the page.
3. **First word of any other line:** if it starts with d, y or s, is not itself a plain word of the page, and what is left
   is a plain word of the page, take the sign off.

Words ending in m were left alone. The same rules were run on a scrambled copy (each page's words dealt at random into
the same lines), where they should create nothing. Script: `src/undress_run.py`; numbers: `results/undress.json`.

## What the rules changed

| | Currier B | All open pages |
|---|---|---|
| Paragraph-first words changed (rule 1) | 85 of 387 | 115 of 579 |
| First-line p words changed (rule 2) | 109 of 592 | 155 of 854 |
| Line-first words changed (rule 3) | 317 of 1,615 | 409 of 2,613 |
| Distinct words, before and after | 4,158 and 4,085 | 6,053 and 5,972 |
| Share of distinct words seen only once, before and after | 68% and 69% | 69% and 69% |

On the scrambled Currier B copy the rules fired far less (10, 39 and 35 times), which shows they pick up real dressing
and not chance look-alikes.

## The tie across the line break

The measure is the one from [LINEBREAK.md](LINEBREAK.md): how much the whole previous word tells about the next word's
first sign, beyond its last sign, above a shuffle. "Inside a line" is cut down to the same number of pairs as there are
line breaks.

| | Across the break | Inside a line, same size | Share that crosses |
|---|---|---|---|
| Currier B, as written | +0.012 (z 0.9) | +0.048 | 24% |
| Currier B, undressed | −0.003 (z −0.2) | +0.050 | none |
| All open pages, as written | +0.016 (z 1.7) | +0.043 | 38% |
| All open pages, undressed | +0.003 (z 0.3) | +0.046 | 7% |
| Scrambled Currier B, as written and undressed | 0.000 to +0.003 | 0.000 to +0.003 | (no tie at all) |

The smaller layer that did cross the break in Currier B (what the second-to-last sign adds) also fell, from +0.023
(z 2.9) to +0.015 (z 1.9).

## What it shows

- **The line is a fresh start.** Taking the dressing off did not uncover a link between lines; what little crossed the
  break before is gone. The prediction of a rise to over 60% failed, and the majority prediction held.
- **Part of the old "cross-break" signal was the dressing itself.** The front sign put on a line-first word seems to
  depend a little on the line before, and removing it removes that signal. This is worth a test of its own.
- **The tie inside a line did not change** (+0.048 to +0.050). It does not come from the dressing.
- **The stock of words did not shrink much** (about 2% fewer distinct words; the once-only share did not fall). The
  panel expected a sharp fall. Dressing by these rules explains only a small part of the many once-only words.
- **The rules are cautious and catch a minority**: about 1 in 5 line-first words and 1 in 5 paragraph-first words. Most
  first words are either ordinary words already or do not reduce to a word of their own page.

## Caveats

- The rules only undo dressing where the bare word is on the same page. Wider rules would change more words and could
  give a different picture of the word stock.
- Currier A alone was not run: it has too few line breaks for this measure ([LINEBREAK.md](LINEBREAK.md)).
- One transliteration, one way of grouping signs.
- AI wrote and ran this, and no person has checked it.
