# The line-break test: is the line the unit of the text?

This is round 7's second test (see [ROUND7.md](ROUND7.md)), the one most of the 13-model panel put first. Inside a line,
the whole previous word tells us a little about the next word's first sign, beyond what its last sign tells us (see
[GRID.md](GRID.md)). The question here: does that word-level link carry across a **line break**?

In running prose a line break is only where the page ran out, so the link should carry across it in full. If each line was
built on its own, the link should stop at the break.

## The method

We measure the same "extra" information as the grid test (in bits, each read against its own shuffle within the page) for
two sets of word pairs:

- **inside a line**: a word and the next word on the same line;
- **across a break**: the last word of one line and the first word of the next line on the same page.

Three layers are measured: what the second-to-last sign adds beyond the last sign; what the whole word adds beyond the last
sign; and what the whole word adds beyond the last two signs.

There are far fewer line breaks (about 2,000 in Currier B) than within-line pairs (about 16,700), and this measure shrinks
with sample size. So the fair comparison is like for like: we cut the within-line pairs down to the number of breaks, 200
times over, and see where the across-break value falls in that range.

**Positive controls.** Real Latin, Italian and German prose, wrapped into lines of the same lengths as Currier B. There the
break is arbitrary, so the test must find the link crossing in full. If it did not, the test would be too weak to use.

Currier A and B apart; held-back leaves never read. Code: `src/linebreak_run.py` (first run) and
`src/linebreak_matched.py` (the like-for-like run); results in `results/linebreak.json` and
`results/linebreak_matched.json`.

## The result

The whole word beyond its last sign, across a break against inside a line at the same sample size:

| Text | across a break | inside a line, same size (95% range) | share that crosses | within-line draws at or below the across value |
|---|---|---|---|---|
| Latin prose (control) | +0.032 bits (z 3.3) | +0.027 (0.006 to 0.047) | 121% | 73% |
| Italian prose (control) | +0.126 (z 9.2) | +0.132 (0.100 to 0.161) | 95% | 33% |
| German prose (control) | +0.342 (z 25) | +0.329 (0.286 to 0.384) | 104% | 75% |
| **Currier B** | +0.012 (z 0.9, not detected) | +0.048 (0.019 to 0.078) | **24%** | **0.5%** |
| **All open pages** | +0.016 (z 1.6, not detected) | +0.043 (0.022 to 0.063) | **37%** | **1%** |
| Currier A | +0.007 (z 0.5, not detected) | +0.016 (−0.013 to 0.043) | cannot tell | 31% |

Three things.

**The test works.** In all three real-prose controls the link crosses the break in full: the across-break value sits in the
middle of the like-for-like within-line range (share that crosses 95% to 121%), on every layer.

**In the manuscript the word-level link stops at the line break.** In Currier B, and over all open pages, the across-break
value is not detected and sits below 99% or more of the like-for-like within-line draws. The part beyond the last two signs
behaves the same way in Currier B (5% crosses; below 96% of draws).

**Currier A cannot be told.** It has about 1,000 breaks, and at that size even its within-line link is not clearly above
zero, so there is nothing to compare.

One loose end: in Currier B the layer "what the second-to-last sign adds" does seem to cross the break (+0.023 bits, z 2.9,
89% of the within-line figure), though not in Currier A or over all pages. It is one cell of nine at a modest z, so we note
it and do not lean on it.

## What it means

Where we can measure it, the line behaves as a **unit of production**: what a whole word tells you about the next word
holds inside a line and is lost at the line end. Wrapped prose in three languages does not do that. Together with the
independent audit's finding of no sign-level carry-over across breaks, and our own earlier finding that the tie resets at
line ends, this is the same fact seen a third way, now at the level of whole words and with controls that pass.

This counts against the text being continuous prose that was simply written out line after line, whether plain or
enciphered sign by sign. It does not rule out text that is made line by line: verse, list or table rows, or a cipher that
starts fresh on each line.

## Caveats

- Line-final and line-first words are known to be special in this manuscript (their own endings and starts). Part of the
  loss at the break may come from that, which is itself a sign that lines are built as units.
- The like-for-like draws are random within-line pairs, not matched for position in the line.
- Currier A is undecided, not a "no".
- One transliteration (Zandbergen-Landini) for this test.
- AI wrote and ran this, and no person has checked it.
