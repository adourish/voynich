# The geometry test

This was the brainstorm's round-4 pick (see [ROUND4.md](ROUND4.md)). It supersedes both earlier copying tests — stacking
([STACK.md](STACK.md)) and near-copy ([NEARCOPY.md](NEARCOPY.md)) — by asking *where* a word's look-alike sits, and
checking it against a tougher yardstick.

## The question and the method

A word's "twin" here is an earlier word, in the lines above on the same page, that is the same or differs by one sign,
**and** starts within two signs of straight above it (aligned in its column). Real copying by eye should pile twins up one
line up and let them fade as you look further up. We count aligned twins at each line-gap (1 to 8), per page, and compare
with two nulls:

- **Slot-grammar null:** regenerate every word sign by sign from its hand's slot model (the sign in slot *i* of an
  *n*-sign word is drawn from the signs seen in slot *i* of *n*-sign words in that hand). Word lengths, line lengths and
  columns are kept.
- **Position + length shuffle:** move each word only to another slot of the same line-third (start/middle/end) and the same
  length. This keeps the exact word list and the layout, and removes only vertical adjacency. **This is the clean null** —
  it holds the repetitive vocabulary fixed.

Currier A and B are kept apart; held-back leaves are never read.

![Aligned twins fade with distance, and how far the one-line-up count sits above chance](results/geometry.png)

## The result

| Group | aligned, one line up | near ÷ far | × slot-grammar null | × vocabulary null (clean) |
|---|---|---|---|---|
| Currier B | 898 | 1.55 | 5.1 (z 63) | **1.28** (z 8.5, p<0.01) |
| Currier A | 378 | 2.32 | 3.0 (z 24) | **1.13** (z 3.0, p<0.01) |
| All open pages | 1289 | 1.72 | 4.7 (z 67) | **1.23** (z 8.3, p<0.01) |

Three things, read carefully.

**There is a real, modest geometry signal.** Against the clean null — which keeps the exact words and the layout, and only
breaks what sits above what — aligned twins one line up run 1.13 times chance in Currier A and 1.28 in Currier B. Small,
but clearly real (p < 0.01 both hands). So look-alike words do sit directly above each other a little more than vocabulary
and layout alone would give.

**They fade with distance.** Aligned twins are most common one line up and thin out the higher you look (the left panel).
Currier A fades the steepest (down to about a third by eight lines up; near-to-far ratio 2.3), Currier B more gently (1.6).
A fade with distance is the fingerprint of local, eye-level reuse — and it is sharper in Currier A, which fits the stacking
test.

**The slot-grammar null's big 3–5× is inflated — don't lean on it.** Our slot generator fills each slot independently, so
it mints far more distinct words than the real, very repetitive word-stock. So it under-produces repeats *everywhere*, not
just aligned ones, and most of that 3–5× is simply the real lexicon being repetitive, not aligned copying as such. The
honest effect size is the vocabulary-preserving one (about 1.1–1.3×).

## What it means

This pulls back a little from round 4's lean toward a pure slot grammar. Two things are now clear together: the word-stock
is extremely repetitive (the slot structure alone, with independent slots, cannot produce that much repetition), **and**
on top of it there is a small but real, position-locked reuse — look-alike words aligned one line up more than chance,
fading with distance, in **both** hands, a touch sharper in Currier A.

It is modest, and it does not revive a language or a readable cipher. The best single description stays: a tight,
self-similar word-stock with fixed slots, carrying a light layer of copying from the nearby lines above.

## Caveats

- The slot-grammar null overstates the effect (independent-slot sampling under-produces repeats); the clean number is the
  vocabulary-preserving shuffle. A better slot null would also match the real word-frequency mix — a planned refinement.
- "Aligned" means within two signs of straight above; a twin is the same word or one sign different.
- The "nearest" rule is not used here — every twin in reach is counted — so the fade with distance is a fair curve.
- AI wrote and ran this, and no person has checked it.
