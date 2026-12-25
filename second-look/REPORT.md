# What makes the last-sign / first-sign tie

## The answer

The tie is made at the point of writing, by a process whose working memory is **one
sign**, and which is broken by **physical interruptions on the page**, not by anything
in the content. Concretely:

- The sign that opens a word depends on the single sign that closed the word before it —
  and on nothing else. Not on the previous word's identity, not on its earlier signs,
  not on the place in the line or the page.
- A space only *weakens* this dependence; an unsure (narrow) space weakens it less; a
  drawing standing between the words, or a line end, removes it completely. The
  dependence falls off in exactly the order of physical separation:
  touching signs ≫ unsure space > sure space > drawing ≈ line end ≈ 0.
- The dependence across a sure space largely mirrors the manuscript's own within-word
  sign grammar: the pairs of signs that like or avoid each other inside a word are, to a
  weakened degree, the same pairs that like or avoid each other across a space.
- The word's written form flexes at the junction: the same word-remainder appears with
  different edge signs depending on the neighbour's adjacent sign (so either the
  spelling adapts, or a fitting variant is picked — the data cannot separate those two
  wordings, but it does rule out choice of a *whole different word*).
- Each line starts fresh, and line edges have their own special forms (e.g. final `m`
  almost only at line ends). The line behaves as a unit of composition, like a row
  filled left to right, not like a wrapped sentence.

A one-sign Markov machine — next sign depends on previous sign; a space keeps the last
sign in memory but switches to a weaker "junction" table; a line start wipes the memory
— reproduces every statistic we measured: the size and pattern of the tie, its death at
line ends, the strict one-step reach, and letters exactly as predictable as the book's.
A "word salad" of the real words in random order has identical letter statistics and no
tie at all. Real old books (Latin, Italian, German, Hebrew, Finnish) behave the opposite
way: their word-boundary ties are *word-driven* (the whole previous word predicts the
next word far better than its last letter does) and do **not** mirror their within-word
letter grammar.

So the thing that makes the tie is a **graphical, local writing habit, not word-level
language structure**. Whatever the words "are", their edge signs are being joined by
rules that live at the pen, one sign deep, and that stop wherever the pen's run is
interrupted. This does not say whether a message is hidden underneath, and nothing here
is a decoding; it characterizes the process that put the signs on the page.

## Method in one paragraph

Open leaves split into two halves of 42 leaves each, stratified by (section, Currier
language), fixed seed 20251224 (`src/common.py`). All exploration on half 1 only
(~14.6k words); 13 claims written in `PREDICTIONS.md` with falsifiers; then half 2
(~16.3k words) opened once and every claim tested (`src/confirm.py`,
`results/half2_confirmation.txt`). Paragraph lines only; Currier A and B always kept
apart. "Excess MI" is plug-in mutual information between the previous word's last sign
and the next word's first sign, minus the mean of a label-permutation null of the same
size (this removes small-table bias); context comparisons use cross-validated held-out
log-loss with leaves as folds (no bias from table size). Error ranges: permutation-null
sd, and bootstrap over leaves. During exploration I examined roughly 150–200 statistics
across 8 scripts; only the 13 pre-registered claims count as results, and the half-2
numbers below are the confirmatory ones.

## What held on the second half (21 of 22 formal checks)

**C1 — the tie exists.** Sure-space excess MI: A 0.096 ± 0.004 bits (half 1: 0.104),
B 0.216 ± 0.002 (half 1: 0.206). Leaf-bootstrap 95% on the raw MI: A [0.164, 0.218],
B [0.230, 0.282].

**C2 — it stops at the line end.** Last word of a line vs first word of the next line
in the same paragraph: excess A +0.042 ± 0.020, B −0.014 ± 0.009. (A's value is twice
its sd but inside the pre-registered ±0.06 band; B is cleanly zero.)

**C3 — gradient by physical separation.** Within word 1.39 / 1.62 bits (A / B); unsure
space 0.42 ± 0.03 / 0.57 ± 0.01; sure space 0.096 / 0.216; a drawing between the words
0.03 ± 0.04 (n=181) / 0.08 ± 0.05 (n=131) — consistent with zero.

**C4 — one sign is all that matters.** Held-out gain for predicting the next word's
first sign: last sign +0.083 / +0.225 bits; last two signs no better (+0.091 / +0.230);
the whole previous word *worse* (+0.073 / +0.154). The previous last sign tells you
nothing about the next word's **last** sign (excess 0.019 / 0.017, under a tenth of the
first-sign tie), and what it tells you about the next word's **second** sign is entirely
carried by the first sign (adding it on top gives −0.18 / −0.10, i.e. nothing).

**C5 — strictly adjacent.** Skipping one word, the tie is 6% (A) / 3% (B) of its
distance-1 size; at distance 3 it is gone.

**C6 — few carriers (held in B, only partly in A — the one failure).** In B, **three**
cells cover 80% of the MI: `y→q` (obs/exp 1.68, the single biggest), `r→a` (3.3),
`s→a` (5.9); with `o→l` (5.5) close behind, and strong avoidances `n→q` (0.39),
`l→q` (0.51), `y→ch` (0.69), `y→sh` (0.57). In A the same cells point the same way
(`r→a` 2.5, `o→l` 9.2, `y→k` 1.9, `y→q` 1.4; `y→ch/sh` < 1) but 18 cells are needed for
80% of the MI where I predicted ≤ 12: **A's tie is more spread out than half 1
suggested.**

**C7 — the space is a weak break in the sign grammar.** PMI-pattern correlation between
within-word sign bigrams and sure-space junction pairs: r = 0.61 (A, 39 cells) / 0.53
(B, 51 cells); between unsure-space and sure-space patterns r = 0.69 / 0.70. A
one-parameter model (junction probability ∝ marginal × within-word-ratio^λ, λ ≈ 0.2)
explains 69% of A's tie but only 22% of B's: B has, on top of the weakened within-word
grammar, one big junction-specific convention — `q` after `y` (next: C10).

**C8 — not composition.** Shuffling word order within each line, or within each page,
keeps ≥ 89% of the excess in both languages: no part of the tie comes from pages, hands,
topics or position in the line.

**C9 — the form flexes within word families.** Among tokens whose remainder-of-word is
attested with more than one edge sign (e.g. `X` vs `qX`, or stem+`n` vs stem+`r`), the
choice of edge sign still follows the neighbour's adjacent sign: family-stratified
permutation tests p ≈ 0.005 in all four versions (both languages, both sides of the
boundary). So the tie is not (only) a choice between unrelated words; the *variant* is
chosen to fit the junction.

**C10 — the q rule.** In B, a `q`-initial word follows a `y`-final word 77% of the time
(ch/sh-initial words: 29%), and follows an `n`-final word only 7% of the time. Same
direction in A (45% vs 24%).

**C11 — the junction table transfers.** The last→first table learned on half 1 predicts
half 2's junction pairs 0.059 (A) / 0.187 (B) bits/pair better than half 2's own
marginal — the tie is one stable system across the manuscript, per language.

**C12 — line edges are their own thing.** First-sign distribution at line starts differs
from mid-line by KL 0.69 / 1.30 bits; last-sign at line ends by 0.51 / 0.87. Final `m`:
12.7% / 20.1% at line ends vs 2.0% / 0.6% mid-line. Words at line edges take special
"no-neighbour" forms — consistent with the junction habit having nothing to join to
there.

**C13 — the one-sign machine replicates.** Trained on half 2 and poured into the real
line layout: junction MI 0.163 vs real 0.130 (A), 0.264 vs 0.257 (B); cross-line ≈ 0;
within-word MI 1.40 vs 1.39 / 1.61 vs 1.62; sign entropy 3.96 vs 3.95 / 3.86 vs 3.86
bits; conditional entropy 2.66 vs 2.63 / 2.38 vs 2.35; mean word length 4.22 vs 4.20 /
4.60 vs 4.61. It also writes 64% / 69% of its word tokens as words attested in the real
text, without having a vocabulary at all. The word-salad control matches all the letter
statistics and has zero tie (0.004 / −0.001).

Robustness extras (exploratory, both held): the independent transliteration (IT2a) gives
excesses within 0.03 of ZL3b on both halves (A 0.118, B 0.243 on half 2); the tie is
present in every position-in-line bucket (though A's first-word-pair bucket is weaker:
0.075 ± 0.019 vs 0.143 overall).

## The rival explanations, tested

**Self-citation / collocation (words copied or chosen as whole words).** Three
independent tests say no. (1) The whole previous word predicts the next word's first
sign *worse* than its last sign alone (C4). (2) The apparent word-to-word predictability
(+1.1 to +2.1 bits) is identical at distance 1, 2 and 3 in the line — it is topic
leakage, not adjacency. (3) Adjacent words are no more similar in spelling than words
two or three apart (d1 0.108–0.110 vs d2 0.105–0.121, both halves) — in B, similarity
actually peaks at distance 2, a small alternation curiosity. Word-level copying cannot
make a tie that lives only in the edge signs of immediately adjacent words.

**Natural-language boundary effects (agreement, sandhi, collocations).** The five
comparison books show boundary excess MI of only 0.02–0.10 at matched sample size
(a highly formulaic Linnaean catalogue reaches 0.37), and their ties are word-driven:
whole-word gain 0.25–0.70 bits vs last-letter gain 0.02–0.09 (except one Latin text
with ~no tie), with boundary patterns uncorrelated with their within-word letter
grammar (r = −0.07 to +0.21, vs Voynich 0.53–0.63). Voynich's tie has the opposite
anatomy on every axis.

**Position/page/hand composition.** Killed by C8 (shuffle-within-line/page) and by the
position-preserving shuffle in exploration (null MI indistinguishable from chance).

**Transcription artifact.** The two independent transliterations agree on the effect to
within 0.03 bits. Both read the same ink, so a *scribal* spacing habit (spaces placed
where the junction is loose) cannot be excluded — but that is itself a version of the
answer, not an alternative to it.

## What did not hold, and surprises

- C6-A failed as stated: A's tie needs ~18 sign-pairs to cover 80% of its MI, not ≤ 12.
  The named carriers all kept their directions; the claim's "few" was too strong for A.
- A's cross-line excess (+0.042 ± 0.020) and first-pair bucket are borderline; A is
  noisier throughout (less text, weaker tie).
- B's d=2 similarity bump (both halves) was not predicted and is unexplained.

## What I could not tell

- **Direction:** whether the earlier word's ending adapts to the coming word or the
  later word's beginning adapts to the one just written — the flex shows on both sides.
- **Flex vs. variant choice:** "the spelling changes" and "the fitting variant of the
  same word is picked" are observationally the same here.
- **Why `y→q`:** B's dominant junction rule is not a within-word bigram continuation
  (little `yq` inside words); it is a junction-specific convention whose origin I cannot
  determine from this data.
- **Soft spaces:** adjacent pairs concatenate into attested words 2–2.5× more often than
  shuffled pairs (dots) and 1.6× (commas), but absolute rates are small (2%, 16–25%);
  whether some spaces are genuinely "optional" word divisions is open.
- Whether anything meaningful sits underneath the surface process. Nothing here decodes
  anything, and nothing here says the book is meaningless — only that the visible
  junction behaviour is produced by a one-sign-deep, physically interruptible habit.

## What I tried that failed

- Naive conditional-MI estimates with word-remainder contexts gave large negative
  "gains" (overfitting); replaced with hierarchical back-off before they were usable.
- The first "whole word predicts next word" result looked like strong evidence for
  word-level structure until the distance control exposed it as topic leakage.
- A first version of the adjacent-similarity test (against a global shuffle) also
  overstated adjacency for the same reason; the distance-matched version removed it.

## Files

- `src/common.py` split and loader helpers; `src/mi.py` MI/permutation/bootstrap.
- `src/explore1–7.py` half-1 exploration (tie, carriers, context, gradient, books,
  distance, families, controls); `src/gen.py` the one-sign machine and word-salad
  control; `src/confirm.py` the half-2 tests; `src/save_results.py` re-runs everything.
- `PREDICTIONS.md` written before half 2 was opened.
- `results/half1_*.txt`, `results/half2_confirmation.txt` full numeric output.
