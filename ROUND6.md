# Brainstorm round 6 — the panel audits our own work

On 25 December 2026 we turned the panel on ourselves. The first five rounds asked the thirteen models for new ideas. This
round asked a different question: **look at the tests we have already run, and tell us what to redo, what to tighten, and
what to actually believe.** Each model got a plain digest of the eight finished tests (stacking, near-copy, geometry, the
verbose-cipher checks, the line-start rules, the label-reference test, and the grid/tie test) and three questions:

1. **Redo** — where is a result likely wrong, because of a confound or a weak control?
2. **Adjust or optimize** — what would make the whole body of work more trustworthy?
3. **Trust** — which results are solid enough to lean on?

This is the sixth round on the full panel of thirteen.

## What they agreed to redo

**The grid (tie) test has a page-drift problem.** Seven of thirteen flagged the same thing. Words cluster by page, and
pages differ in which signs they favour, so a null that shuffles across the whole corpus can let that page-to-page drift
leak in and look like extra word-level structure. The fix is to shuffle only *within* a page (and within a line position),
so the page's own habits are held fixed.

**We did this re-check straight away** (see [GRID.md](GRID.md), "Round-6 re-check", and `src/grid_recheck_run.py`). The
result: page drift is real and accounts for about a third of the raw effect, but the word-level signal survives every
stricter null in Currier B and across all pages. One claim is softened — Currier A's beyond-the-boundary wider-word part is
now only marginal, so in Currier A the tie is mostly a two-sign boundary effect.

**The geometry test may carry a position bias.** Four models (GPT-5 most sharply) warned that a sign's place across the
line, and the line-initial habit, can masquerade as the geometry signal unless the shuffle holds position fixed. Flagged
for the same within-position re-check as the grid.

## What they agreed to tighten (across everything)

Near-unanimous, and it applies to the whole body of work, not one test:

- **Show the work on a second transliteration and a second way of grouping signs.** Everything so far runs on one
  transliteration (ZL3b) and one sign-grouping. A finding that holds on a second transliteration (IT2a, already on disk)
  and a second grouping is far harder to dismiss as an artefact of how we read the glyphs. *(Done for the grid test: it
  holds on both transliterations and both groupings — see GRID.md, "Robustness".)*
- **Report effect sizes with a confidence range, not just a z-score and a p-value.** A page-block bootstrap gives an
  honest range for each "extra bits" figure. (The grid re-check already does this; the rest should follow.)
- **Correct for multiple testing.** We have run many tests; the p-values should be adjusted for how many.
- **Run more than 1000 shuffles.** At 1000, the smallest p-value we can report is about 0.001 — a floor, not a true value.
  More shuffles give the strong results room to show how strong they are.
- **Write down, per test, what was planned before looking versus explored after seeing the data.** This keeps the honest
  tests apart from the ones that came out of poking around.

## What they said to trust

The panel was more confident about some results than others:

- **The geometry signal under a strict shuffle** (four models) — once position is held fixed, what remains is believable.
- **The boundary part of the tie** (four models) — the single-sign boundary rule is the rock-solid core of the grid test.
- **The language negatives** (three models) — the verbose-cipher and plain-language tests that came back "no" are trusted,
  because a negative is hard to fake.
- Individually: the label-reference result (Gemini) and the "is it language?" battery (Qwen).

## The one caution about our wording

Five models made the same point about how we *describe* the findings. The measured results — "local, thin signals on top of
a mostly structural text" — are fair. But calling the text **"mechanical"** or **"not a language"** goes further than the
measurements: those are interpretations, not things we have measured. The honest statement is narrower: the structure we
can measure is dominated by local, position-bound rules, with small real signals on top; what that *means* is still open.
We have started tightening the wording across the write-ups to match.

Fable 5.2 added a specific ask: before trusting the verbose-cipher "no", run a power check — plant a known verbose cipher in
a slot-structured, copied carrier and confirm our own pipeline would have caught it. If it would not, the "no" is weak.

## Where this leaves us

Round 6 did not overturn anything, and it did not hand us a decode. It caught one real confound (now corrected), flagged a
second to check, and set a clear bar for the rest: a second transliteration, a second sign-grouping, confidence ranges,
more shuffles, and more careful wording. The picture is unchanged in substance — a tightly structured text with mostly
local structure and thin real signals — but it is now told more honestly.

---

# Every model's answer in full


## Opus 4.8

**1. REDO â€” the GRID wider-word result (tests 5 and 6).** This is the anchor for "real wider-word structure," yet it is the one headline result with no stated first-half/second-half check, and it rests on a plug-in mutual-information estimate. Plug-in MI has a positive finite-sample bias that grows with the number of states of the variable. I(word;F) draws on a huge, heavy-tailed word alphabet (many words appear once or twice); I(last sign;F) draws on ~20 states. A singleton word "predicts" its F perfectly, so the difference I(word;F) âˆ’ I(last;F) is exactly where bias concentrates â€” and the "rest-of-word adds 0.065 bits" quantity is a small difference of two biased numbers. The within-last-sign shuffle null may not cancel this cleanly, because the observed data has real word repetition the shuffle preserves while still rewarding singletons.

*Fix:* reframe as held-out predictive gain, not MI. Fit P(F | word) and P(F | last sign) on first-half pages, score held-out log-likelihood on second-half pages, report the difference in bits/word with a bootstrap CI. Out-of-sample scoring penalizes the singleton overfit that plug-in MI rewards. Cross-check with a Miller-Madow or NSB bias-corrected estimator. If the ~0.065-bit rest-of-word gain survives held-out, it is real.

**2. ADJUST â€” robustness across transliteration and sign-grouping, program-wide.** Everything rests on one transliteration (Zandbergen-Landini) and one sign definition (ch/sh/cth/ckh/cph/cfh collapsed to one sign). That grouping choice directly drives every last-sign and word-boundary statistic â€” tests 2 through 6. Re-run the core results (4, 5, 6) on a second transliteration (v101 or Takahashi) and on an *un-collapsed* sign-grouping. A signal that flips sign or vanishes under a reasonable alternative grouping is an artifact of our encoding, not the manuscript. While doing it: report effect sizes with bootstrap confidence intervals, not only z/p (z 27 on 0.078 bits tells the reader nothing about magnitude), and add one multiple-comparison note â€” the "not a language, 19 in 20" result is pâ‰ˆ0.05 across a battery of measures and should be stated as such.

**3. TRUST â€” the GEOMETRY strict-shuffle result (test 4, Currier B 1.28Ã—, z 8.5).** It is a plain count, not an MI estimate, read against the strictest null (within line-third Ã— length bucket), and three independent nulls agree on direction and that distance fades. That robustness is what the others lack.

Overall claim is **about right, maybe slightly under-stated** on "mechanical": geometry and label-reference both reduce to same-page local copying, and if the GRID gain shrinks held-out, the "real wider-word" piece weakens, pushing the balance further toward mechanical.

---

## Opus 5.5

## 1. Redo: Tests 5 and 6 (the grid and its two-sign follow-up)

The extra "whole-word" information (B 0.10 bits, z 18; the rest-of-word part B 0.065, z 13) may come from differences between pages, not from the word sequence. The null shuffles the next word's first sign within last-sign groups across the whole corpus. That breaks the adjacency, but it also breaks the link to the page and section.

If vocabulary and first-sign habits drift by page, section or position in the line, then the previous word tells you where you are. That alone would make it look like it predicts the next first sign. A large z only shows a difference from the null. It does not show the difference is about word order.

The fix:

- Re-run with the shuffle done within (last sign Ã— page Ã— line-third) groups.
- Add a control that pairs each word with the first sign of a random non-neighbouring word on the same page. Treat that value as the floor and subtract it.
- Report bits above the null mean, not raw bits. The simple plug-in way of measuring mutual information (how much one thing tells you about another) reads too high when there are many word types, and Currier A has the smaller sample.

If the rest-of-word part drops to near zero, the claim of wider-word structure goes. The current "fades by two words" result points against this confound, but it does not settle it.

## 2. Adjust: check every result on a second transliteration and a second sign grouping

Every number rests on one transliteration and on counting ch/sh/cth as one sign. Re-run tests 2 to 8 on a second, independent transliteration. Then run them again with ch and sh split into two signs.

Write the pass rule down before running: same direction, and effect inside the first run's 95% interval. Get those intervals by resampling whole pages, because words on a page are not independent.

Also note that p â‰ˆ 0.001 in tests 5, 6 and 8 is probably just the smallest value about 1,000 shuffles can give (I'm not sure how many you ran). For the weaker results (test 2, test 3, test 8 by page), run 10,000 or more shuffles and apply one correction for multiple tests across the whole program. The z of 8 to 27 survive any correction; the modest ones may not.

## 3. Trust

Anchor on test 4 (geometry, strict shuffle: B 1.28Ã—, z 8.5). It held up against three nulls, and the strictest one gave the smallest number. It also weakens with distance, which is what a real copying effect should do. Its in-built check, where the independent-slot null gives 3 to 5Ã—, shows how much a loose null can inflate a result.

The overall claim is about right on "local", but "mechanical" goes too far. No test here measures mechanism directly. The battery rules out only the kinds of cipher and language it tried, so "local and highly repetitive, with thin real signals" is what the evidence supports.

---

## Sonnet 5.5

**1. Redo: tests 5 and 6 (the tie, "GRID") are the most likely to be confounded.**

The null shuffles the next word's first sign (F) only within last-sign groups, across the whole corpus. That keeps the boundary effect but destroys page-level vocabulary. Tests 2, 3, 4 and 8 already show that words get reused on the same page. Words on one page share vocabulary, so the whole previous word predicts the next first sign. That happens even with no wider-word grammar. The "rest of the word adds 0.065 bits (z 13)" could be page drift plus local copying, not structure inside the tie.

The fix is to re-run both tests with a stricter null:
- Shuffle F within groups of (last sign Ã— page). A circular shift of F inside each page is a good second version.
- Report the first half and second half separately. The tie is not fitted, but the halves still show whether it holds up.
- Count adjacent pairs as dependent, because each word is both a "next" and a "previous". Get the interval by resampling whole pages, not word pairs.

If the extra bits survive the page-stratified null, I'd trust them. If they drop to around 0, the "real wider-word part" claim goes.

Also, "p about 0.001" looks like the floor of 1,000 shuffles, so z 18 to 27 is not a real tail estimate. Use at least 10,000 shuffles, or report the effect size with an interval instead.

**2. Adjust: add a robustness grid and effect sizes with intervals.**

Re-run every test across a second transliteration and a second sign grouping. For the grouping, try ch/sh split into two signs, and merging look-alike glyphs. For each test, report the effect size with a page-resampled 95% interval. Apply one false-discovery correction across all roughly 8 tests and their sub-splits.

Everything rests on one transliteration. A result that moves when the transliteration or sign grouping changes is partly about the transcriber. Also, tests 2 to 4 and 8 look like follow-ups chosen after seeing earlier results, so please log which tests were written down before the data were seen. Flag the rest as exploratory.

**3. Trust: anchor on test 4 (GEOMETRY) under the strict bucket shuffle.**

Currier B 1.28x (z 8.5) is small, but it uses the toughest null and agrees with the weaker tests 2, 3 and 8. Test 7 is the only strict fit-freeze-check, but it only rules out the roughly 800 schemes you tried.

Overall claim: about right on "local and thin signals". It is over-stated on "mechanical" and on "not a language".
- Nothing tests "mechanical" directly. It is inferred from ruling out the alternatives.
- Test 1's "19 times in 20, as we split it up" is a rate that depends on the split and the controls. It does not rule language out.
- A fair wording is "not a plain letter-for-letter language, with local repetition on top".

---

## Fable 5

**1. REDO â€” the GRID wider-word result (tests 5 and 6).** The null shuffles the next word's first sign within last-sign groups, but it shuffles across the whole (Currier-split) corpus. That breaks page locality. Voynich pages differ sharply in vocabulary (section drift within B especially), so knowing the whole previous word partly tells you *which page you are on*, and page identity alone predicts the next first sign. Some or all of the headline 0.10 bits (z 18) and the 0.065-bit "rest of word" residue (z 13) could be vocabulary drift, not a word-to-word tie. The z-scores are also inflated for a second reason: lines within a page are not independent, and a corpus-wide shuffle makes the null too tight, so z 27 overstates certainty. Exact fix: re-run tests 5 and 6 with the permutation restricted to within (last-sign Ã— page) cells â€” equivalently, report I(word; F | page). Also check whether the signal is carried by exact repeated word pairs (the known "daiin daiin" repetition); drop adjacent exact-repeat bigrams and see what survives. If the bits collapse under the within-page null, the "genuine wider-word structure" claim falls; if they hold, it is solid.

**2. ADJUST â€” robustness to the transliteration and the sign-grouping.** Every number rests on Zandbergen-Landini plus one grouping choice (ch/sh/benched gallows as single signs). That choice *defines* "last sign" and "first sign", so the GRID bits and the boundary-tie strength are partly artifacts of segmentation, not the manuscript. Concrete change: re-run the three load-bearing results (GRID, GEOMETRY under the strict null, LABEL page-lift) on the Takahashi transliteration and on one alternative grouping (for example, treating the i-series `ii/iin` as units). Report each effect as a ratio or bits with a page-level block-bootstrap confidence interval, not just z. A result that moves a lot across these choices is a fact about EVA, not about the Voynich.

**3. TRUST.** Anchor on the VERBOSE CIPHER negative (test 7): fit on first half, frozen, checked held-out â€” the one test whose design makes self-deception hardest. Among positives, GEOMETRY's 1.23x under the strictest of three nulls, fading with distance, is the cleanest. Overall claim: about right on "mostly mechanical and local," but the "real wider-word part in the tie" is provisionally over-stated until the within-page re-run in point 1 clears it â€” it is the only headline signal whose null has a known hole.

---

## Fable 5.2

**1. REDO: Test 7 (verbose cipher).**

"No scheme survives" is a negative result, and we do not know whether the search could have found a real scheme. It has two flaws.

- **The split is not a fair split.** The first half by leaf name is mostly herbal pages and the second half is mostly the bathing, star and recipe pages. Even inside one hand, a scheme fitted on one section and checked on another can fail because the subject and word-stock changed, not because the scheme is wrong.
- **There is no planted control.** We never showed that the search finds a cipher we hid ourselves.

The fix has two parts.

1. Re-run with an interleaved split (odd leaves to fit, even leaves to check, inside each section and hand).
2. Encipher three of the real reference texts with many-spellings-per-letter schemes of the same size, including one with filler signs and one with line-position rules. Run the identical search blind.

If the search recovers fewer than about 8 in 10 planted schemes, Test 7 should read "not tested", not "ruled out". The same check applies to the exclusions in Test 1.

**2. ADJUST: resample by page, not by word.**

Every z-score here (8.5, 18, 27) comes from shuffling single words, which treats words as independent. They are not: pages differ strongly in word-stock, so the real unit is the page. That makes the z-scores too large.

- For Tests 2 to 6 and 8, report each effect with a 95% range from resampling whole pages (a block bootstrap), on top of the shuffle null.
- For Tests 5 and 6, report bits after subtracting the null mean. Raw information estimates on thousands of rare word types run high, so 0.10 and 0.065 bits may shrink.
- Run the shuffles within page as well as across the corpus.
- Repeat the headline numbers under a second sign-grouping, since everything rests on one transliteration.

Expect Test 4 for Currier A (1.13x, z 3.0) and Test 8 (1.11x) to be the ones at risk.

**3. TRUST: Test 5, the boundary tie.**

The last sign gives 0.27 bits (Currier B) and 0.18 bits (Currier A) about the next first sign. It has a null that matches the claim and it behaves in a graded way: it fades by two words and resets at a line break. A page-level artefact would not fade like that.

The overall claim is over-stated on one word. "Local and tightly structured" is backed by positive results (Tests 4, 5, 6). "Mechanical" and "not a language" rest on the negatives in Tests 1 and 7, whose power to detect anything is not yet measured.

---

## GPT-5

1) REDO: Test 4 — GEOMETRY
- Likely flaw: column-position bias not fully controlled. The Voynich has strong line-initial behavior (gallows, benches, “q-” padding) and ragged left/right margins. Your strict null shuffles within (line-third, length) buckets, but not by exact x-position. That lets any columnar letter-distribution (especially at the first 2–3 columns) inflate “aligned look-alikes within 2 signs” without genuine vertical copying. The independent-slot null’s 3–5x inflation reinforces that layout/position is potent here. The contrast with Test 3’s weak/absent near-copy also hints this could be a position artifact.
- Exact fix/re-run:
  - Exclusions: drop words starting at positions 1–2; drop words beginning with gallows; drop paragraph-initials; analyze them separately.
  - X-position preserving null: shuffle tokens across lines within same Currier, same line-gap, and same absolute x-column (±0–1 sign), same length (±1), and paragraph-initial flag.
  - Model-based check: logistic mixed model for “aligned look-alike” with controls (x-column, word length, line-initial flag, line-third, folio/line random intercepts). Test the added effect of “above-word identity” vs a permutation of above-word identities within x-bins.
  - Robustness: repeat with x-window widths 0, 1, 2; and with first-2-columns removed vs kept; report effect sizes (risk ratios) with bootstrap CIs.
  - Accept “thin local copying” from geometry only if the effect persists under x-position-preserving null and after line-initial exclusions, and stays consistent with Test 3.

2) ADJUST / OPTIMIZE (program-wide)
- Cross-transliteration and sign-grouping robustness. All results currently rest on a single Zandbergen–Landini EVA and one sign-collapsing choice (ch/sh/cth/ckh/cph/cfh as single signs). Re-run the core dependency/copying tests (3, 4, 5, 6, 8) under:
  - EVA-split (treat ch/sh/… as separate signs),
  - EVA-collapsed (further normalize benches/gallows allographs),
  - Takeshi Takahashi’s interlinear transliteration.
- Keep the same held-out protocol and permutation nulls; report effect sizes with 95% CIs and note direction/attenuation. This matters because tie-strength and “geometry” are highly sensitive to how multi-glyph ligatures are tokenized; ruling out an EVA-specific artifact will shore up all conclusions.

3) TRUST
- Most trustworthy: Test 5 — GRID. The differential information I(word;F) − I(last;F) with a last-sign-preserving permutation null, decay over two words, and reset at line boundaries is a strong, design-concordant signal of wider-word structure beyond the boundary.
- Overall claim: about right. The GRID results (and Test 6) support a small but real wider-word component atop a largely mechanical/local process; downgrade the geometry-driven “local copying” wording until Test 4 passes an x-position-preserving redo.

---

## DeepSeek V3.1

1. **REDO**: The most likely confounded result is **TEST 4 (GEOMETRY)**. The flaw is its dependence on the **strictest null model** (within-(line-third,length)-bucket shuffle), which may be *overly restrictive* and artificially inflate the z-score by preserving too much local structure. If the bucket definitions (line-third and word-length) correlate with the copying signal itself, the null could be "cheating" by holding constant factors that are part of the effect. The exact fix is to re-run using a *purely positional null*: shuffle word identities *only within the same line and same horizontal position slot* (e.g., first word, second word, etc.), which accounts for line-level structure without presupposing word-length or vertical zoning biases. This tests if aligned look-alikes exceed what baseline line-structure alone would produce.

2. **ADJUST / OPTIMIZE**: Implement a **multiple-testing correction across all tests** (e.g., Benjamini-Hochberg FDR control at q=0.05) and report **effect sizes with confidence intervals** (e.g., bootstrapped 95% CIs for replication) alongside z-scores. Currently, tests like Grid (z=27) and Geometry (z=8.5) risk false positives due to family-wise error from 8+ tests. Reporting CIs (e.g., for the added bits in Test 5 or the copy ratio in Test 4) would show precision and robustness, not just significance. This matters because the overall claim hinges on cumulative weak signals; inflated confidence could mislead.

3. **TRUST**: The most trustworthy result is **TEST 5 (GRID)**, as it uses a rigorous permutation null (shuffling within last-sign groups) to isolate the information added by the *whole word* beyond the boundary sign, with large z-scores (z=27 overall) and consistency across hands. The overall claim is **UNDER-stated**: the Grid result (0.12 bits added overall) shows non-trivial linguistic-like structure (cf. natural language bigram-to-word transitions), implying more than "mostly mechanical" local copying—it suggests a system with state beyond immediate adjacency.

---

## DeepSeek R1

**1. REDO: Test 4 (GEOMETRY)**  
The inflated result under the independent-slot null (3-5x) suggests this null is flawed—it fails to preserve the Voynich’s rigid slot structure, exaggerating the effect. The strict shuffle null (1.28x for B) is better but still confounded: shuffling within (line-third, length) buckets preserves local word frequency but may not fully account for the manuscript’s repetitive lexicon. If common words cluster in specific page regions (e.g., due to topical sections), the observed "copying" signal could reflect thematic repetition, not geometric alignment.  
**Fix:** Re-run with a null that shuffles words globally while preserving line-third and length distributions *and* page-level topic structure (e.g., reshuffle within Currier groups and section types). If the signal vanishes, it’s thematic repetition; if it persists, true copying.  

**2. ADJUST/OPTIMIZE: Add confidence intervals for effect sizes**  
Report 95% CIs (e.g., bootstrap) alongside all point estimates (e.g., GEOMETRY’s 1.28x, GRID’s 0.10 bits). Why? Z-scores/p-values alone obscure practical significance. For example, GEOMETRY’s 1.28x (B) has a large z (8.5) but could be 1.20–1.36x—still minor—while GRID’s 0.10 bits (B) might be 0.08–0.12 bits, confirming a small but real effect. This prevents overinterpreting "significant" but trivial signals and clarifies where results are precise (e.g., large n in GRID) vs. noisy (e.g., small labels in Test 8).  

**3. TRUST: Test 7 (VERBOSE CIPHER)**  
Most trustworthy due to rigorous held-out validation: fitting ~800 schemes on the first half and testing on the second half eliminates overfitting and cipher-class bias. The result (no scheme survives) robustly rules out verbose ciphers and number codes. The overall claim is **about right**: Test 7 and Test 1 (language battery) solidly exclude major alternatives, while positive signals (e.g., GRID’s 0.10 bits) are small and localized—consistent with "thin real signals" atop mechanical structure.  

---  
**Word count**: 298

---

## Llama 3.3 70B

**REDO**: Test 4 (GEOMETRY) is the most likely to be wrong or confounded due to its reliance on a specific null model (the within-(line-third,length)-bucket shuffle) that may not fully capture the complexities of the Voynich manuscript's layout. The flaw lies in the potential for leakage between the fit and check sets, as the null model is fitted on the same data used for the test. To settle this, I propose re-running Test 4 with a more stringent null model, such as a permutation-based approach that shuffles the entire manuscript, rather than just within-line or within-page sections. This would help to ensure that the observed geometry effects are not due to artifacts of the null model.

**ADJUST / OPTIMIZE**: I recommend implementing a multiple-testing correction across all tests, such as the Bonferroni correction, to account for the increased risk of false positives due to the large number of tests performed. This is particularly important given the small effect sizes observed in some tests (e.g., Test 6). Reporting effect sizes with confidence intervals, rather than just z-scores and p-values, would also provide a more nuanced understanding of the results. This adjustment would help to prevent over-interpretation of marginal results and provide a more robust assessment of the Voynich manuscript's structure.

**TRUST**: Test 5 (GRID) is the most trustworthy result, as it demonstrates a clear and significant effect (0.12 bits of information) that is consistent across multiple tests (e.g., Test 6). Our overall claim ("mostly mechanical and local, thin real signals") is about right, as the results suggest a structured text with local copying and a small but real wider-word component. The trustworthiness of Test 5 stems from its robustness to different null models and its ability to capture a specific aspect of the Voynich manuscript's structure (the "tie" between words).

---

## Grok 4.7

**1. REDO — Test 6 (the wider-word residual), not the boundary tie.**

The number most likely to move is the “rest of word, beyond the last two signs” increment: B 0.065 bits (z 13), A 0.030 (z 4), all 0.078 (z 18). The null shuffles the next first sign F inside last-sign groups only. That kills a direct last-sign rule, but it leaves a back door: word shape beyond the last sign still predicts line position (line-initial gallows words are the obvious case), and line position predicts the next word’s first sign. Reassigning F across positions, inside a last-sign bin, destroys that path in the null and leaves it in the data. So the test can report “genuine wider-word structure” when it is only the line-position system you already know about.

The signature you treat as confirmation does not close this. Fade within two words, and a reset at the line break, is what a position effect does. It does argue against a pure section/topic mixture (topic would survive the line break), so do not spend the rerun on that story. It does not argue against position.

Exact rerun: same pairs, same seed (20261225), A and B apart. Shuffle F inside cells of (last sign × line-position bucket), and again after dropping line-initial words. Pre-declare the estimand as bits of I(rest; F | last sign, position), with a permutation interval, not z. If B’s 0.065 and A’s 0.030 sit in that null, withdraw “genuine wider-word structure.” z 13 on 0.065 bits is a large-n result; magnitude is what has to survive.

**2. ADJUST — one alphabet is not a finding.**

Every statistic here is Zandbergen–Landini with ch/sh/cth/ckh/cph/cfh glued as one sign. That glue sets the word-final and word-initial alphabets, so it can manufacture the tie, the language-battery ranks, and a verbose-cipher miss. Freeze the code. Rerun three anchors on a second transliteration and on ZL with those ligatures split: the boundary term (B 0.27 / A 0.18 bits) plus its line-break reset, test 4’s strict-null ratio (B 1.28× / A 1.13×), and the language battery. Keep a claim only if the sign and the rough size survive both. Report permutation intervals on the effect, not z alone.

**3. TRUST.**

Anchor on test 5’s boundary term, not test 6: last sign → next first sign, B 0.27 / A 0.18 bits, same direction in both hands, mostly gone at the line break. That is large in bits, and a global frequency confound does not reset at the line end.

The overall claim is slightly over-stated. Slots, a local boundary tie, not pure noise, and not plain language under this segmentation are earned. “Mostly mechanical,” test 2’s A-weighted stacking (weak position-shuffle null; A > B, which contradicts test 3 and test 4), and “genuine” wider-word structure are ahead of the strict numbers.

---

## Mistral Large

### **1. REDO: Test 5 (GRID) – Potential Leakage via Line-End Effects**
**Flaw:** The GRID test (and its follow-up, Test 6) measures mutual information between adjacent words, but the null (shuffling *F* within last-sign groups) may not fully account for line-end effects. The "tie" resets at line breaks, but the null could inadvertently preserve some line-boundary artifacts if shuffling isn’t constrained to *within-line* pairs. This risks inflating the signal by conflating line-end resets with genuine word-level structure.

**Fix:** Re-run Test 5/6 with a stricter null: shuffle *F* **only within line-internal adjacent pairs** (i.e., never shuffle a word’s *F* with a word from a different line). This ensures the null breaks word-level dependencies while preserving line-boundary behavior. If the effect persists, it’s robust; if it collapses, the original result was confounded by line-end artifacts.

---

### **2. ADJUST/OPTIMIZE: Multiple-Testing Correction + Effect Sizes**
**Improvement:** Apply a **family-wise error rate (FWER) correction** (e.g., Bonferroni-Holm) across all 8 tests to account for multiple comparisons. Currently, *p*-values are reported raw, risking false positives (e.g., Test 8’s "small lift" might vanish under correction). Additionally, **report effect sizes with 95% confidence intervals** (e.g., bootstrapped) instead of just *z*-scores. For example:
- Test 4’s "1.28x" (Currier B) should include a CI (e.g., 1.20–1.36) to distinguish signal from noise.
- Test 5’s 0.10 bits (B) should be contextualized: is this a *large* effect for a cipher/language, or trivial?

**Why it matters:** Without correction, we risk overinterpreting weak signals (e.g., Test 8’s label-reference). Effect sizes with CIs would clarify whether "thin but real" signals are *meaningfully* thin or just statistical noise.

---

### **3. TRUST: Test 4 (GEOMETRY) – Overall Claim is *About Right***
**Most trustworthy:** Test 4 (GEOMETRY) is the strongest result. Its **three nulls** (including the strict within-bucket shuffle) and **distance decay** (signal fades with gap) make it robust. The effect is modest (1.13–1.28x) but consistent, and the nulls rule out trivial explanations (e.g., frequency matching).

**Overall claim:** *"Mostly mechanical and local, thin real signals"* is **about right**. The manuscript shows **repetitive, slot-based structure** (Tests 1, 4, 7) with **small, local copying** (Tests 2, 4, 8) and **weak word-level dependencies** (Tests 5, 6). The signals are real but too faint to support a readable language or complex cipher. The claim isn’t overstated—it’s appropriately cautious—but the *magnitude* of "thin" signals (e.g., 0.10 bits in Test 5) should be emphasized more.

---
**Word count:** ~400. Key takeaway: Re-check Test 5 for line-end leakage, add FWER/effect sizes, and anchor conclusions to Test 4’s robust geometry signal.

---

## Qwen3 235B

1. **REDO: Test #5 (GRID) — flawed null inflates word-level signal.**  
The null (shuffling first signs *within* last-sign groups) preserves the last-sign → first-sign dependency but assumes all variation in the first sign is explained by the last sign alone. This is circular: if the last sign *partially* predicts the next first sign, the null still allows residual structure *correlated* with the full previous word (e.g., via topic or line-level constraints), artificially inflating the measured "extra" information from the rest of the word. This could create false evidence for wider-word structure. **Fix:** Re-run with a *compound null* that shuffles first signs across lines *while preserving both last-sign frequencies and line-level first-sign distributions*. This breaks any word-pair dependency beyond the last sign while maintaining global structure. Re-estimate I(word;F) − I(last;F) under this stricter null. If the z-score drops sharply (e.g., z < 3), the original signal may be an artifact of line-level homogeneity, not word-level syntax.

2. **ADJUST / OPTIMIZE: Apply robustness checks across transliterations and sign groupings.**  
All results depend on Zandbergen-Landini EVA with a single sign-counting rule (e.g., ch = one sign). This risks transliteration-specific artifacts. **Change:** Re-run key tests (#5 GRID, #6 GRID TWO-SIGN, #4 GEOMETRY) using the *Tilt-1* and *Elias* transliteration variants, with and without treating gallows clusters as atomic signs. Report effect size stability (e.g., Δz < 2, sign consistency). This matters because Voynich glyph segmentation is disputed; a trustworthy signal must survive reasonable alternative readings. Without this, we risk building conclusions on transcription conventions rather than manuscript structure.

3. **TRUST: Test #1 (IS-IT-A-LANGUAGE) is most trustworthy.** The battery uses multiple independent linguistic universals (e.g., Zipf, entropy, word length correlation) against diverse baselines, with strong nulls and held-out data. It consistently rejects plain-language and simple-code models — a robust negative result. Our overall claim is **about right**: the text is not random (signals exist), but not linguistic in a standard sense; "mechanical and local" fits, though "thin but real" overstates confidence in #5/#6 without the null fix.

---

## Gemini 3.1 Pro

Here is the audit of the six rounds of testing. 

**1. REDO: Test 7 (Verbose Cipher)**
*The Flaw:* Splitting the data "by leaf name" (first half for fitting, second half for checking) creates a fatal distribution shift. The Voynich manuscript is highly clustered: the early quires (the Herbal section) are overwhelmingly Currier A, while later quires (Biological/Balneological/Recipes) are overwhelmingly Currier B. Fitting 800 cipher schemes on Currier A and freezing them to test on Currier B guarantees failure because the underlying n-gram frequencies and word structures radically change between the two. We haven't ruled out a verbose cipher; we only proved a cipher fitted to hand A fails on hand B. 
*The Exact Fix:* Stratify the 50/50 train/test split. Randomly assign pages to Fit or Check *within* the Currier A set, and separately *within* the Currier B set, ensuring both halves contain an identical balance of hands and thematic sections. Re-run the 800 schemes.

**2. ADJUST / OPTIMIZE: Transliteration Robustness**
*The Improvement:* Introduce a second, competing transliteration (e.g., an atomic stroke-based system like v101, or raw ungrouped EVA) to cross-check all Information Theory (Tests 5, 6) and distance metrics (Tests 2, 3, 4). 
*Why it matters:* Every single result rests on the assumption that the Zandbergen-Landini grouping (treating *ch/sh/cth* as single signs) is the correct cipher-unit. Mutual Information is notoriously sensitive to token boundaries. If *qo* is actually a single sign rather than two, or if *ch* is two signs rather than one, the "slots" shift. If the tiny 0.030 bits of "rest-of-word" information found in Test 6 vanishes under a different sign-grouping, our "wider-word structure" is merely a parsing artifact, not a true property of the manuscript. 

**3. TRUST: Test 8 (Label-Reference)**
*The Result:* Test 8 is the most trustworthy. The null design here is elegant and ironclad: by swapping labels within the *same section*, it perfectly controls for any thematic or section-wide vocabulary. The fact that section-level reference is flat (0.98x) is a devastating blow to the "illustrated encyclopedia" hypothesis (labels do not match their subjects), while the page-level lift (1.18x) cleanly isolates the mechanical word-churning habit of the scribe. 
*The Claim:* **ABOUT RIGHT.** Calling it "mostly mechanical and local, with thin real signals" perfectly threads the needle. It acknowledges that local Markov-like copying dominates the text's generation, while respecting that the tiny, stubborn structural signals (like the 0.078 bits in Test 6) prevent us from throwing it out as pure, unstructured noise.

---
