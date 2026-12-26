# The paragraph-opener effect: new words, or a decorated capital?

This is round 7's first test (see [ROUND7.md](ROUND7.md)). The large independent audit (lit1337's Evidence Ledger, see
[community/evidence-ledger-findings.md](community/evidence-ledger-findings.md)) found one big, replicated positive: the
first word of a paragraph is a **once-only word** — a word that appears just once in the whole book — far more often than
a within-page shuffle predicts (0.508 against 0.149, z +27.9). A once-only word is called a hapax.

That could mean two very different things. Either paragraph openers carry genuinely new vocabulary — headings, labels or
names, which would be a real lead toward meaning. Or they are ordinary words wearing an extra opening flourish — the tall
"gallows" stroke the manuscript often puts on the first word of a paragraph, like a decorated capital — which would make
them rare just because of that mark, and tell us nothing about content. Our whole 13-model panel, independently, flagged
this same confound. This test separates the two.

## The method

For each hand (Currier A and B) and overall, we take the first word of every paragraph and ask three things. Held-back
leaves are never read; the measures run on both the Zandbergen-Landini (ZL) and the Landini-Stolfi (IT) transliterations.

- **Does the effect replicate?** The share of opener words that are once-only, against a within-page shuffle null (pick
  the same number of random words from the same page, 2000 times). This is lit1337's test on our data.
- **Do openers start with a flourish?** The share of openers whose first sign is a gallows (t, k, p, f or their combined
  forms), compared with the share of all words that start with a gallows.
- **What is left after the flourish is removed?** Strip the first sign from each opener and ask whether the residue is an
  attested word — one that appears elsewhere in the same hand's text. Compare that against the same strip applied to
  random words matched on length. If openers become attested at the matched-word rate, the rareness was the flourish and
  the word's length, not new vocabulary.

The code is `src/opener_run.py`; results in `results/opener.json`.

## The result

| Group | opener once-only share vs null | openers starting with a gallows (vs all words) | after stripping the first sign: residue is an attested word (vs matched random words) |
|---|---|---|---|
| Currier B | 0.556 vs 0.164 (z 21) | **0.87** (all words 0.08) | 0.67 vs 0.70 (z −1.5) |
| Currier A | 0.651 vs 0.226 (z 13) | **0.85** (all words 0.14) | 0.57 vs 0.62 (z −1.3) |
| All open pages | 0.527 vs 0.162 (z 24) | **0.84** (all words 0.10) | 0.68 vs 0.72 (z −2.9) |

The second transliteration (IT) gives the same picture throughout (opener once-only 0.48 to 0.62, z 13 to 22; gallows
start 0.83 to 0.86; strip residue attested at the matched rate, z −0.7 to −1.6).

Three things.

**The effect is real and replicates.** On our own data, in both hands and both transliterations, a paragraph's first word
is a once-only word three to four times as often as a within-page shuffle predicts. So lit1337's finding is not a fluke of
one pipeline.

**But almost every opener wears a flourish.** Between 83% and 87% of paragraph openers begin with a gallows sign, against
only about 8% to 14% of words in general. That is the decorated-capital pattern, and it is overwhelming.

**And once the flourish is removed, the opener is an ordinary word.** Strip the first sign and the residue is a word
attested elsewhere in the text about as often as a random word of the same length is — the gap is small and barely
significant (z between −0.7 and −2.9). In other words, after you take off the opening stroke, a paragraph's first word is
not meaningfully rarer than any other word of its length.

## What it means

The paragraph-opener once-only effect is a **formatting convention, not a content class**. The first word of a paragraph
is an ordinary word given a decorative opening gallows, which makes the written form unique even though the underlying
word is common. It is the same kind of flourish a medieval scribe would put on a dropped capital — a layout habit, not a
heading or a name.

This matters for the big question in a specific way: it takes the independent audit's single strongest positive result
and shows it does **not** carry new vocabulary or meaning. It folds into the same picture as the rest of our work — a
tightly structured text with strong local and layout rules — rather than opening a door to content. The honest residue is
small: openers are at most a few points rarer than matched words after stripping, which is not enough to claim a hidden
word class.

## Caveats

- "Once-only" is measured on the open (non-held-back) pages of each hand, so a word counted as unique here might appear on
  a held-back leaf. This is the same limit all our counts have.
- The strip removes exactly one sign. A scribe's flourish is usually one gallows, but a few openers may carry a gallows
  plus a following bench; stripping only the gallows gives the same answer (residue attested 0.58 to 0.70).
- The small, barely-significant residual gap (openers a touch rarer than matched words) is left as-is; it is too small to
  read as a content signal, and it is well within what word-length matching leaves behind.
- AI wrote and ran this, and no person has checked it.
