# Predictions for the second half

Written before loading half 2. Split: open leaves, stratified by (section, language),
seed 20251224 in `src/common.py` (half 1 = 42 leaves / 14,635 words; half 2 = 42 leaves /
16,305 words). All exploration so far used half 1 only. Paragraph text only; Currier A
and B kept apart. "Excess MI" = plug-in MI minus the mean of a label-permutation null
(same table size), in bits.

On half 1 I examined roughly 150–200 statistics across 8 scripts; the claims below are
the ones I want to keep. Each gives the expected half-2 value and what would prove me
wrong.

## The explanation I am keeping

The last-sign/first-sign tie is a **junction effect in a one-sign-memory writing
process**: the sign about to be written depends on the sign just written, a space only
weakens that dependence, and a physical interruption (line end, drawing in the line)
removes it entirely. Word identity plays no role beyond its edge sign. The form written
at a boundary flexes (same word-rest appears with different edge signs depending on the
neighbour). A one-sign Markov machine with full reset at line starts reproduces the tie,
the stop at line ends, and the letter predictability; a word-salad with the same words
does not have the tie.

## Claims and falsifiers

C1. **The tie exists within lines.** Dot-gap excess MI: A ≈ 0.10 (predict 0.06–0.16),
    B ≈ 0.21 (predict 0.15–0.27). Wrong if below half the half-1 value or if the
    permutation null covers the observed MI.

C2. **No tie across line breaks** (same paragraph). Excess within ±0.06 of 0 for both
    languages. Wrong if excess > 0.08 with |z| > 3.

C3. **Gradient by boundary strength:** within-word ≫ unsure space (comma) > sure space
    (dot) > drawing/line end ≈ 0. Predict comma excess ≥ 2× dot excess in both languages;
    drawing-gap excess consistent with 0 (within 2 null-sd, and < half the dot excess).
    Wrong if comma ≤ dot or drawing-gap tie is clearly present (> 2 sd and > dot/2).

C4. **Edge-locality.** In held-out prediction of the next word's first sign: last sign of
    the previous word does at least as well as (a) the last two signs and (b) the whole
    previous word (gains within 0.02 bits or better). The previous last sign carries no
    information about the next word's LAST sign (|excess MI| < 0.02). Its information
    about the next word's second sign is mediated by the first sign (adding prev-last on
    top of first-of-next gives no positive gain). Wrong if whole-word context beats the
    last sign by > 0.03 bits, or a last→last tie > 0.03 appears.

C5. **Strict adjacency.** Distance-2 excess MI < 20% of distance-1 in both languages.
    Wrong if d=2 is ≥ 30% of d=1.

C6. **Few carriers, same carriers.** ≤ 12 cells reach 80% of the MI. In B the top
    positive cells include y→q, r→a, s→a, o→l and the top negative include n→q, l→q,
    y→ch, y→sh; in A positive r→a, y→q, y→k, o→l and negative y→ch, y→sh. Wrong if the
    MI is spread (> 25 cells for 80%) or the named cells flip sign.

C7. **The dot-gap pattern mirrors the within-word sign grammar.** PMI correlation
    (cells with expected ≥ 5): within-word~dot r ≥ 0.35; comma~dot r ≥ 0.5. The
    one-parameter model P(b|a) ∝ P(b)·ratio_within(a,b)^λ explains most of the A tie
    (≥ 50% of the full-table gain) but a minority of the B tie (< 40%), because B's
    biggest carrier y→q is boundary-specific. Wrong if r < 0.2 or the A/B contrast
    reverses.

C8. **Not composition.** Excess survives shuffle-within-line and shuffle-within-page
    nulls at ≥ 70% of its raw value (so not page, hand, topic or position-in-line).
    Wrong if either null absorbs > half the excess.

C9. **The form flexes within families.** Stratified by word-family (same rest, edge sign
    varying), permutation test of family-conditional MI between edge-sign choice and the
    neighbour's adjacent sign: significant at p < 0.05 in B for both the w2-prefix and
    w1-final-sign versions (A has less data; predict same direction, p < 0.2). Wrong if
    B's effect vanishes (p > 0.3).

C10. **q-profile.** In B, q-initial words follow y-final words in ≥ 70% of cases while
     ch/sh-initial words do so in ≤ 45%; after n-final words q-initial is ≤ 10%.
     In A same direction (q after y ≥ 1.5× the ch/sh rate). Wrong if the contrast
     shrinks below these bounds.

C11. **Cross-half transfer.** The boundary table X(first|last) trained on half 1 beats
     the half-2 marginal when scoring half-2 dot pairs by ≥ 0.12 bits/pair in B and
     ≥ 0.04 in A (held-out log-loss). Wrong if transfer gain < half of that.

C12. **Line edges are their own thing.** Line-start first-sign and line-end last-sign
     distributions differ from mid-line by KL ≥ 0.3 bits (A) / ≥ 0.5 bits (B), with 'm'
     concentrated at line ends and gallows/p enriched at line starts in B. Wrong if KL
     < 0.15 or the named enrichments are absent.

C13. **Replication of the one-sign machine.** Trained on half 2 alone, it again matches
     the half-2 battery: boundary MI within ±0.06 of real, cross-line ≈ 0, within-word
     MI within ±0.1, mean word length within ±0.2 signs. Wrong if any of these miss.

I also expect (weaker, exploratory — not kept as claims): the second transliteration
(IT2a) shows the same dot-gap excess within ±0.03 of ZL; position-in-line buckets all
show the tie (each within ±50% of the overall value).
