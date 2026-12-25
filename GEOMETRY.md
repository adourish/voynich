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
  length. This keeps the page's own word list and the layout, and removes only vertical adjacency. **This is the strictest
  null** — it holds the repetitive vocabulary *and* each page's own word mix fixed.
- **Frequency-matched null:** replace every word with a real word of the same length, drawn at random by how often that word
  occurs in the hand. This keeps the real word-stock and its frequencies (so the overall level of repetition matches the
  book), but not each page's own local word bursts. A looser check than the shuffle, and a fair stand-in for a slot grammar
  that knows the real vocabulary.

Currier A and B are kept apart; held-back leaves are never read.

![Aligned twins fade with distance, and how far the one-line-up count sits above chance](results/geometry.png)

## The result

A ladder of three nulls, loosest to strictest:

| Group | aligned, one line up | near ÷ far | × independent-slot null | × word-stock null | × word-stock + layout (strict) |
|---|---|---|---|---|---|
| Currier B | 898 | 1.55 | 5.1 (z 63) | 1.77 (z 17) | **1.28** (z 8.5) |
| Currier A | 378 | 2.32 | 3.0 (z 24) | 1.59 (z 10) | **1.13** (z 3.0) |
| All open pages | 1289 | 1.72 | 4.7 (z 67) | 1.97 (z 26) | **1.23** (z 8.3) |

Every number is above chance at p < 0.01. Three things, read carefully.

**There is a real, modest geometry signal.** Against the strictest null — which keeps each page's own words and the layout
and only breaks what sits above what — aligned twins one line up run 1.13 times chance in Currier A and 1.28 in Currier B.
Small, but clearly real. So look-alike words do sit directly above each other a little more than vocabulary and layout alone
would give.

**They fade with distance.** Aligned twins are most common one line up and thin out the higher you look (the left panel).
Currier A fades the steepest (down to about a third by eight lines up; near-to-far ratio 2.3), Currier B more gently (1.6).
A fade with distance is the fingerprint of local, eye-level reuse — and it is sharper in Currier A, which fits the stacking
test.

**The three nulls make a ladder, and that ladder is itself the finding.** The independent-slot null (3 to 5 times) is
inflated and should not be leaned on: it fills each slot on its own, so it mints far more distinct words than the real,
very repetitive word-stock and under-produces repeats everywhere. Match the real word-stock and its frequencies, and the
figure drops to about 1.6 to 2.0 times. Also hold each page's own word mix fixed — the strictest null — and it drops again,
to about 1.1 to 1.3 times. So most of the apparent "copying" is just how repetitive the vocabulary is (the big step from 5×
to about 1.9×), a further chunk is that single pages dwell on particular words (the step from about 1.9× to about 1.2×), and
what is left over — the honest size of any real local copying — is that last 1.1 to 1.3 times.

## What it means

This pulls back a little from round 4's lean toward a pure slot grammar. Two things are now clear together: the word-stock
is extremely repetitive (the slot structure alone, with independent slots, cannot produce that much repetition), **and**
on top of it there is a small but real, position-locked reuse — look-alike words aligned one line up more than chance,
fading with distance, in **both** hands, a touch sharper in Currier A.

It is modest, and it does not revive a language or a readable cipher. The best single description stays: a tight,
self-similar word-stock with fixed slots, carrying a light layer of copying from the nearby lines above.

## Caveats

- Lean on the strictest null (word-stock + layout kept), about 1.1 to 1.3 times. The independent-slot null overstates the
  effect; the frequency-matched null is a fair middle reading but does not control for a page dwelling on one word.
- "Aligned" means within two signs of straight above; a twin is the same word or one sign different.
- The "nearest" rule is not used here — every twin in reach is counted — so the fade with distance is a fair curve.
- AI wrote and ran this, and no person has checked it.
