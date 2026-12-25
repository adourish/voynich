# The grid test: is the tie grammar, or just the boundary sign?

This is the brainstorm's round-5 pick (see [ROUND5.md](ROUND5.md)). Alice Kober cracked Linear B by showing that word
endings changed in a patterned, grammar-like way. We ask the same of our strongest and oddest signal — the **tie**, where the
last sign of a word constrains the first sign of the next.

The question: is the tie set by the **boundary sign alone** (the last sign of one word and the first of the next — a
mechanical, two-sign rule, which is what a slot grammar or a stateful cipher would give), or does the **whole previous word**
carry extra information, as real grammar would (grammar works on whole words, not just final signs)?

## The method

For each pair of neighbouring words on a line we compare two predictors of the next word's first sign:

- the **last sign** of the previous word (the boundary alone);
- the **whole** previous word.

The statistic is how many extra bits of information the whole word adds over its last sign. Because a whole word has very
many values, raw information is inflated, so we read the extra only against a **permutation null** that keeps the boundary
sign and its link to the next first sign, but breaks any tie between the word's wider identity and that first sign. The
observed extra above that null is the real word-level part. Two controls: the same measure one word further on (should fade
if it is local) and across a line break (the tie is known to reset there). Currier A and B are kept apart; held-back leaves
are never read. 1000 permutations.

![The tie split into its boundary-sign part and its word-level part, and how the word-level part fades](results/grid.png)

## The result

| Group | boundary sign gives | whole word adds (above null) | word-level share | fades by two words? | resets at line break? |
|---|---|---|---|---|---|
| Currier B | 0.27 bits | **0.10 bits** (z 18) | about 27% | yes (to 0.03) | yes (not significant) |
| Currier A | 0.18 bits | **0.07 bits** (z 8) | about 28% | yes (to 0.01) | yes (not significant) |
| All open pages | 0.21 bits | **0.12 bits** (z 27) | about 36% | yes (to 0.05) | mostly (0.03, small) |

Three things.

**Most of the tie is the single boundary sign.** Roughly two-thirds to three-quarters of the information the previous word
carries about the next word's first sign is already in its last sign alone. That is a mechanical, two-sign rule — exactly
what a slot grammar's boundary constraint, or a cipher that carries state from sign to sign, would produce.

**But a real word-level part exists.** The whole word adds a genuine, rock-solid extra slice — about a quarter to a third of
the total (0.07 to 0.12 bits, p around 0.001). So the tie is not purely a two-sign habit; the wider word matters a little.

**It is local and line-bounded.** The word-level extra fades fast — about two-thirds of it is gone one word further on — and
it mostly resets across a line break (not significant on its own in either hand). This is a local, within-line effect, not
the long-range, sentence-spanning structure a grammar would leave.

## What it means

This does not pull toward language, and it does not pull toward pure mechanism — it sits in between, which fits everything
else we have found. The tie is dominated by a single-sign boundary rule (slot-grammar or stateful-cipher flavour), with a
smaller but real word-level component that is local and resets at line ends. In a real language you would expect the whole
word to dominate, through grammar and word-to-word collocation, and the effect to reach well beyond the next word. Here it is
the reverse: the boundary sign dominates, and the word-level part is a local add-on.

So, like the stacking, near-copy and geometry tests, the grid test leaves us with a tightly structured text whose structure
is mostly mechanical and local, with thin real signals on top — not a readable language, and not pure noise.

## Follow-up: is the word-level part just a two-sign rule?

The word-level slice above could be carried by the **second-to-last sign** alone — a two-sign boundary rule — rather than by
the wider word. We split it into three layers for the next word on a line: the last sign; what the second-to-last sign adds
on top; and what the rest of the word (everything before the last two signs) adds on top of that. Each extra layer is read
against its own permutation null (500 shuffles).

| Group | last sign | 2nd-last sign adds | rest of the word adds |
|---|---|---|---|
| Currier B | 0.27 bits | 0.035 (z 20) | **0.065** (z 13) |
| Currier A | 0.18 bits | 0.052 (z 14) | 0.030 (z 4) |
| All open pages | 0.21 bits | 0.050 (z 36) | **0.078** (z 18) |

It is **not** just a two-sign rule. The signs before the last two still carry real information about the next word's first
sign (all p around 0.002). The two hands differ: in Currier B the wider word adds more than the second-to-last sign does
(0.065 versus 0.035), so B has genuine beyond-the-boundary structure; in Currier A it is the other way round (0.030 versus
0.052), so A's word-level part is more of a two-sign boundary effect. This fits B being the richer hand, with the stronger
tie. The code is `src/grid_twosign_run.py`.

## Caveats

- "The whole word adds X" means beyond its last sign. The follow-up above shows this is genuinely wider-word structure, not
  only a two-sign rule — most clearly in Currier B.
- The measure predicts only the next word's **first sign**, which is what the tie is about; it is not a full grammar probe.
- Information is in bits, debiased against the permutation null; raw (undebiased) figures are higher and should not be used.
- AI wrote and ran this, and no person has checked it.
