# The power check: could our cipher search have found a cipher at all?

This is round 7's third test (see [ROUND7.md](ROUND7.md)). A large independent audit warned that most "no" results on this
manuscript are too weak to trust: a "no" only counts if the test would have said "yes" when the answer really was yes. The
panel asked us to check our own "not a cipher" result that way.

It has two parts: a new run on the many-spellings cipher search, and a second look at a check table we already had.

## Part 1. Planting a cipher of our own

[VERBOSE.md](VERBOSE.md) searched 800 settings of a many-spellings cipher for each Currier language and called it "dead as
built": the best setting reached 1 of the seven hard measures in Currier B, and its fitted numbers stayed far from the
book's (a loss of 28, where 0 is a perfect fit).

Here a text made by a known cipher setting stands in for the book, on the layout of the first half of Currier B. Then:

- **Truth.** The planted setting itself, with new seeds and a different part of the plain text, is scored by the same hit
  rule. This shows whether the rule is so strict that even the true method fails it.
- **Search.** The same search (400 chance draws, then two rounds of 100 small changes for each of two fits) is run with
  fresh draws that have never seen the plant. Its best setting is scored the same way.

Three plants were used: the setting nearest to the book from the earlier search with a new key; a word-counter cipher of
Italian with 8 spellings; and a line-counter cipher of Latin with 2 spellings. Code: `src/verbose_power_run.py`; results:
`results/verbose_power.json`.

| The text standing in for the book | True method: hard measures hit, of 7 | Search: best fitted loss (narrow, wide) | Search: hard measures hit, of 7 (narrow, wide) |
|---|---|---|---|
| Planted cipher, nearest to the book | 7 | 0.75, 2.04 | 3, 5 |
| Planted cipher, word counter, Italian | 7 | 0.62, 0.97 | 5, 5 |
| Planted cipher, line counter, Latin | 7 | 0.73, 0.73 | 6, 6 |
| **The manuscript, Currier B** (from VERBOSE.md) | not known | **28.1, 44.8** | **0, 1** (first half) |

What it shows:

- **The hit rule is fair.** The true method hits all seven hard measures every time, so the rule does not fail texts that
  really are this kind of cipher.
- **The search gets close to a planted cipher.** Its fitted loss falls to between 0.6 and 2.0, and it hits 3 to 6 of the
  seven hard measures. On the manuscript the same search stays at a loss of 28 to 45 and hits 0 or 1.
- **So that "no" has power.** If Currier B were a cipher of this family, this search would very probably have come far
  closer than it did. "Dead as built" stands for this family.

What it does not show:

- The search never named the planted rolling rule correctly (0 of 6), though it got the number of spellings and the unit
  right every time. It finds texts with the same numbers, not the same key. It is a test of "could this family make the
  text", not a way to recover a cipher.
- One search result was weak: 3 of 7 on the plant nearest to the book. So "1 of 7" on the manuscript is best read together
  with the loss (28 against under 2), which is the cleaner gap.
- Three plants, Currier B only, and the plants use the same family and the same stock of sign groups as the search. A
  cipher of another design is not covered. VERBOSE.md already says so; this check does not widen that claim.

## Part 2. What our text labeller can and cannot tell apart

An early step of the project labels a text by its five nearest neighbours among texts whose nature we know (real
languages, ciphers of them, shuffled texts, and made nonsense). Its own leave-one-out table
(`results/step2_labels.csv`) already answers the power question for it, and we had not said so plainly:

| True kind of text | How the labeller labelled it |
|---|---|
| Plain language (6 texts) | "cipher" 6 of 6; never "language" |
| One-sign-per-letter cipher (15) | "cipher" 12 to 15 of 15 |
| Many-spellings cipher (15), when that whole family is held out | "cipher" 9, "shuffled" 6 |
| Made nonsense: copy-and-change and table-and-grille (6) | "cipher" 4 to 6 of 6 |
| Shuffled text (15) | "shuffled" 15 of 15 |

So this labeller tells **ordered text from shuffled text** and nothing finer. It cannot tell a plain language from a simple
cipher (they have the same statistics), it calls structured nonsense "cipher", and it misses 4 in 10 many-spellings texts
when it has never seen that family. The manuscript's label from it ("cipher", nearest to German and Hebrew texts) therefore
only means "ordered, not shuffled". We do not rest any "not a language" claim on this labeller.

## What changes in our wording

- "A many-spellings cipher as we built it does not reach the book" now has a passed power check behind it, for Currier B.
- The line "a plain language, letter for letter: ruled out" rests on measured ranges (the book's letters are far easier to
  guess than any language's), not on the labeller. That claim has not had a planted-text power check of its own; the
  compare texts sit clearly outside the book's range, which is the evidence for it.
- The nearest-neighbour label is not evidence about language versus cipher versus nonsense, and should not be quoted as
  such.

AI wrote and ran this, and no person has checked it.
