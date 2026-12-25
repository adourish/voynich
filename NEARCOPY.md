# The near-copy test

This was the brainstorm's round-3 pick (see [ROUND3.md](ROUND3.md)), and it tempers the hopeful read of the stacking
test.

## The question

If a scribe made the book by copying a word from the lines just above and changing one sign, then many words should have
a one-sign "near-twin" a line or three above — *more often* than if you take the same page's words and shuffle them into
new places. And the copying should fade the further up you look, with the changed sign landing anywhere in the word.

## What we did

For each open page on its own, we take the paragraph lines in order. For every word we look back up to three lines above
and find the closest earlier word that differs by exactly one sign (a swap, an added sign or a dropped sign). We record
whether it found such a near-twin, how many lines up it sat, and where the changed sign fell (the first sign, the last
sign, or the middle).

The test: shuffle the page's own words into the same line slots — this keeps the page's exact word list and line lengths,
and only scrambles *where* each word sits — and count near-twins again, 1,000 times. So the shuffle already carries however
repetitive the vocabulary is; the test asks the sharp question: **are near-twins arranged above each other more than
chance, once you allow for how self-similar the words already are?**

Currier A and B are kept apart. Held-back leaves are never read.

![Near-twin rate against chance, and where the changed sign falls](results/nearcopy.png)

## The result

| Group | near-twin rate | chance | times chance | z | p |
|---|---|---|---|---|---|
| Currier B | 0.473 | 0.456 | 1.04 | 5.7 | 0.001 |
| Currier A | 0.412 | 0.407 | 1.01 | 1.3 | 0.09 |
| All open pages | 0.452 | 0.439 | 1.03 | 5.6 | 0.001 |

Three things stand out.

**Near-twins are everywhere by chance.** Almost half of all words already have a one-sign twin in the three lines above
*even after shuffling*. Voynich words are so alike that near-twins turn up all over the page without any copying.

**The extra, above-chance signal is tiny.** In Currier B it is real but small (1.04 times chance; clear only because the
count is large). In Currier A it is not above chance at all (1.01 times, p = 0.09). So "words copied from just above" is,
at most, a small effect, and it shows up in only one of the two hands.

**The ending changes least.** When there is a near-twin, the changed sign is the last sign only 11–19% of the time, and
the front or middle most of the time. A fixed, closed set of endings — as in the slot-code model people have proposed —
fits that better than free copying, which should change the ending as often as anything else.

(Near-twins do thin out the higher you look — gap 1 more than gap 2 more than gap 3 — but taking the *nearest* match
favours gap 1 on its own, so that fade is not by itself proof of copying-by-distance.)

## What it means

This is a weak result, and it pulls against the stacking test. Once you control for how repetitive the vocabulary is, the
"copied from the line above" signal nearly vanishes: small in Currier B, absent in Currier A. Most near-twins are just the
word-stock being self-similar, not local copying.

There is also a tension between our two copying tests. The stacking test's column signal was strongest in **Currier A**;
this near-twin-above signal is only in **Currier B**. The two clues point at different hands, so neither is a clean
fingerprint of copying-by-eye.

**Verdict:** self-copying is at most a weak, hand-specific ingredient, not the main driver. The repetitive word-stock and
fixed word-endings explain most of what first looked like copying.

## Caveats

- The "nearest" rule inflates the one-line-up count, so the fade with distance is not clean evidence on its own.
- "One sign" counts a swap, an add or a drop; it is measured on signs (ch, sh, cth … count as one), not pixels.
- Currier A has far fewer words, so the test has less power there; its flat result is "not shown", not "shown absent".
- AI wrote and ran this, and no person has checked it.
