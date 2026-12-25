# Brainstorm round 4 — resolving the copying question

On 25 December 2026 we gave all thirteen models the near-copy result (which came back weak; see [NEARCOPY.md](NEARCOPY.md))
and the fact that our two copying tests disagree across the two hands — stacking points to Currier A, the near-copy test to
Currier B — and asked for the one test that would settle whether local copying is real. This was the first round on the
full panel of thirteen.

The thirteen: Anthropic Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2; OpenAI GPT-5; DeepSeek V3.1, DeepSeek R1;
Meta Llama 3.3 70B; xAI Grok 4.7; Mistral Large; Qwen3 235B; Google Gemini 3.1 Pro.

## What they agreed on

**Our nulls were too weak.** A within-page word shuffle only holds the word list fixed; it cannot tell copying apart from a
fixed "slot grammar" (every word = front tag + gallows hinge + core-ending), because the slot grammar makes near-twins and
column stacks on its own. Almost every model said the right yardstick is a **slot-grammar null**: fit the slot model to each
page, generate fake pages from it, and run the exact same test on them. Copying counts as real only if the signal in the
book beats the slot-made pages — not just the shuffle. Several add a second null that also keeps each word's place on the
line (start / middle / end) and its length, because a line-start or line-end habit could have made Currier A's column
stacks look like copying.

**The test (near-unanimous): a geometry-and-distance map.** For each word, find its exact or one-sign twin in the lines
above, and record both how many lines up it sits and how far sideways (its column offset). Real copying has a shape nothing
else fakes: a sharp peak directly above (offset near zero), one or two lines up, that fades as you look further up, and
that survives both nulls. A slot grammar gives a flat map with no sideways preference and dies under the slot null. Topic
repetition gives a slow, sideways-blind fade. Run Currier A and B apart, exact repeats apart from one-sign twins, and add a
far-line check (five or more lines up): layout stacks at any distance, copying only nearby.

**This settles A vs B.** Scoring both old signals on one grid with one null tells us: if Currier A's column stacks die under
the position-and-length null, or still show far away, they were a line-position habit, not copying; if they survive and are
local, A really does copy down the column. If Currier B's near-twins have no sideways preference, they were vocabulary and
slots. One outcome rules a side out; a split (A copies by column, B is slots) explains the disagreement.

## The verdict (all thirteen moved the same way)

Every model moved toward **(c) meaningless but structured — a slot grammar** — and away from self-copying (a) and
especially from a verbose cipher that also copies (b). The reason: once you allow for how self-similar the words are (a
near-twin turns up above by chance about 45% of the time), there is almost nothing left to call copying, and fixed endings
plus a repetitive word-stock explain most of it. Copying, if it is there at all, is small and probably confined to Currier
A. This pulls back the hopeful read of round 3: the real test tempered it.

## Which side-test first

The panel split, 8 to 5, for the **visibility test**: compare word reuse between two pages that could be seen together
while writing (the two sides of one sheet) and the front and back of one leaf (never seen together, though neighbours in
reading order). Copying needs a visible source; a slot grammar does not, and the vocabulary is matched on both sides, so
self-similarity cannot cause the result. The five who preferred the tie-split test (work out the tie separately for words
with and without a near-twin above) noted it is free and uses data we already have; the majority answered that it is
low-power, because "has a twin" is mostly chance and the twin group leans on the common endings that drive the tie. The
agreed compromise: run visibility first, then the tie-split with ending class held fixed.

---

# Every model's answer in full


## Opus 4.8

## 1. One test: does the near-twin excess decay with distance, measured against a slot-grammar null?

Copying is a *local, physical* act: a scribe looks at a specific nearby word and reproduces it with a small change. A slot-grammar produces near-twins and column stacks *everywhere*, with no preference for closeness. So the giveaway is **distance**.

- **Splitter:** standard word tokens (spaces are real); signs and "runs" as in the stacking test.
- **Statistic:** for each word, the chance it has a one-sign twin at spatial offset *d* â€” separately for the vertical direction (same column, 1/2/3 lines up) and the horizontal direction (1/2/3 words back on the line). Plot excess-twin rate against *d*.
- **The null that matters:** not the round-3 shuffle (it only holds the word list fixed). Fit the slot model (front-tag Ã— gallows-hinge Ã— core-ending) to each page, *generate* synthetic pages from it, and run the identical distance curve on them. The shuffle is a weaker second null.
- **Verdict rule:** copying is real only if the real excess at adjacency (directly above / directly left) beats the slot-generated pages **and** falls off as *d* grows. A flat curve = slots, not copying.

This settles A vs B through direction. Stacking lives in the vertical/column geometry, near-copy in the recent/horizontal one. If Currier A shows vertical adjacency excess over the slot null while B shows horizontal, both hands copy but differently. If one side's excess vanishes against the slot null, that side is ruled out â€” the signal was slots all along.

## 2. Does the weak near-copy result move my verdict?

Yes â€” it pushes me toward **(c) structured nonsense / slot-grammar**: once self-similar vocabulary is controlled, almost nothing is left to call copying, so the burden now sits on proving copying beats the slot model, not just chance.

## 3. Which side-test first?

Run **(i) tie split by near-twin presence** first. It runs on the transliteration we already have, needs no codicology, and directly tests whether the strongest measured habit â€” the tie â€” is *part of* the copying process or independent of it; a tie difference between twinned and non-twinned words would be hard for a pure slot-grammar to fake. The visibility test (ii) is a cleaner causal probe but needs leaf/bifolio layout data and is confounded by topic similarity between nearby pages, so it is the stronger follow-up, not the opener.

*(~330 words)*

---

## Opus 5.5

## 1. The next test: does the echo fade with distance?

Copying from the line above should leave an echo that is strongest one line up and fades further away. A repetitive word stock with fixed slots gives a flat pattern: a near-twin is just as likely five lines up as one.

- **Split the text by:** Currier A and Currier B. Also split B by the separate scribes identified within it, since B is not one hand. Use running paragraph text only, with no labels or circular text.
- **What to count:** for each line distance d from 1 to 8 on the same page, measure the near-twin rate and the stacked-run rate. Measure each twice: once anywhere in the line, and once in the same column only (same word position, give or take one).
- **First null:** shuffle whole lines within a page, 1,000 times. This keeps every line's words and each word's place in its line, and breaks only which line sits above which. It is stricter than the word shuffle, because the first word of a line is unusual and that oddity is kept.
- **Second null:** synthetic pages from the slot-code model, fitted separately for each hand and page, then run through the same steps.
- **Statistic:** how much the real rate exceeds the nulls at d=1, and how steeply that excess falls from d=1 to d=4.

What each result would mean:

- **Excess at d=1 that fades, and is bigger than the slot model gives:** copying is real.
- **Flat once lines are shuffled:** it is only vocabulary.
- **Explaining A against B:** A might show a same-column effect that fades (the eye dropping to copy straight down), while B shows a small effect that ignores column. In that case both hands copy, in different ways, and the two tests were each picking up one of them. If one hand comes out flat, that side is ruled out.

## 2. Verdict

The weak near-copy result moves me toward (c): copying is too small to be what generates the text. At most it is a light priming layer on top of a slot grammar. It weakens (b) most, because a verbose cipher needs copying to explain the habits we see.

## 3. Run the visibility test (ii) first

- **The pairs are matched:** both comparisons are two consecutive pages. Two pages of one opening could be seen together while writing; the front and back of one leaf never could. So the only difference is whether the scribe could see the other page. That tests the copying idea directly, and the vocabulary problem cancels out.
- **Test (i) would be mostly noise:** about 45% of words have a twin above by chance, against a real excess of 4% at best. Splitting by "has a twin" mostly splits by luck.
- **What it needs:** the page-to-leaf map, which is already known from the folio numbers. Compare within the same hand and section.

---

## Sonnet 5.5

**1. The test: a distance-decay test against a "same slots, any page" null**

- **Splitter:** the same one you already use. Cut each word into front tag, gallows hinge and core-ending.
- **Statistic:** the above-chance excess of one-sign twins, and of stacked runs of 4 or more signs, measured separately at each distance. Use 1, 2, 3, 5 and 10 lines above. Do the same for the same line, and for the same line number on a different page.
- **Null:** draw each word from a page of the same hand and section, matched on its slot pattern and length (front, hinge, ending). This keeps the self-similar vocabulary and the fixed slots. The only thing it removes is nearness.
- **Prediction:** real copying makes the excess fall steeply with distance, and only on the same page. A slot grammar with a repetitive word-stock gives a flat line, and the same excess against other pages.
- **Controls:** run it on a built slot-grammar text and on the 10 control texts that "copying is all you need" failed on. Also report stacking with the first two columns removed.

This can explain the A versus B split in two ways:

- **Line starts:** the stacking signal in A may be mostly line starts. The line-above habit already shows those are constrained.
- **Ceiling:** A is more rigid, so chance twins are nearly saturated and there is no room left for a copy signal. I'm not sure of this one, but the test will show it. If A's excess shrinks once you remove line starts and match slots, drop stacking as evidence of copying.

**2. Does the weak result move my verdict?**

Yes, toward (c), meaningless but structured. A 1.04x excess in B and nothing significant in A leaves (a) and (b) with very little evidence, although I can't rule them out.

**3. Which side-test first?**

Run (ii), the visibility test, first.

- **Why:** it targets the mechanism directly. Facing pages (f1v and f2r) were seen together, while the two sides of one leaf (f1r and f1v) never were. Both pairs are neighbours in page order, so section, hand and ink are matched. Only visibility differs.
- **Prediction:** copying predicts more reuse across facing pages. A slot grammar predicts no difference.
- **Why not (i) first:** splitting the tie by "has a twin" is biased by selection. Words that have a twin are mostly the common endings, and the tie depends on endings, so you would measure the ending mix rather than copying. Run (i) afterwards, with ending class held fixed.

---

## Fable 5

**1. One next test: the "twin geometry" test â€” ask whether look-alike words sit in the same column, using a null that keeps the vocabulary.**

Both earlier tests confounded two things: the words a page uses (vocabulary) and where it puts them (geometry). Copying from the line above is a geometric claim; the slot-grammar can mimic the vocabulary but has no way to know what sits directly overhead. So test geometry with vocabulary held fixed:

- Splitter: none needed â€” work on whole words as transliterated, spaces as given.
- For every pair of words on a page that are identical or differ by one sign, with vertical distance 1â€“3 lines, record the horizontal offset between them (word position, or character column).
- Statistic: the fraction of such pairs sitting within Â±1 position of directly above, and how that excess decays with vertical distance (copying is local, so it should fade; a grammar effect is distance-free).
- Null: the same shuffle as the near-copy test â€” redeal the page's own words into the same line slots. This keeps the exact word list and line lengths, so the 45% chance-twin problem is fully controlled; only placement is destroyed.
- Run it separately for Currier A and B, and separately for exact repeats versus one-sign twins.

This merges the two disagreeing tests into one. If A shows in-column excess and B does not, then A's stacking is real local copying and B's tiny near-twin excess was just vocabulary â€” the disagreement is explained. If neither hand beats the null, both signals were self-similar vocabulary plus slots, and local copying is ruled out.

**2. Verdict move:** the weak near-copy result moves me toward (c), a meaningless but structured slot-grammar, with only a residual, not-yet-dead possibility of real copying confined to Currier A.

**3. Run side-test (i) first â€” the tie split by twin status.** It costs nothing: same data, same splitter, one extra grouping, and the tie is the strongest, most robust signal we have, so it has power the near-copy test lacked. If words with a near-twin above show no stronger tie, copying and the tie are independent and the grammar story gains. Test (ii) is the better pure discriminator (a grammar cannot know which pages were visible together), but it needs the bifolio map, crosses page boundaries where topic confounds enter, and the near-copy result already says any cross-page copying effect will be small â€” so do it second.

(~380 words)

---

## Fable 5.2

**1. The next test: a "where is the twin" map, checked against two nulls**

Real copying has a shape that vocabulary and slots cannot fake: the source sits close above and in nearly the same place across the line.

- **Splitter:** words as written (spaces are real). Run Currier A and B separately, with the same code.
- **Statistic:** for every word, record each exact or one-sign twin in the 10 lines above. Note how many lines up it is and how far sideways (in word positions, and in signs from the left margin). Count the excess over the null in each cell of that grid.
- **Null 1 (position kept):** shuffle the page's words only among the same line position (first, last, middle). The old stacking null did not keep this, so line-start and line-end habits could have made the Currier A stacks.
- **Null 2 (slots kept):** swap each word with another from the same section that has the same front-tag and ending. This keeps the slot grammar and removes any copying.
- **Controls:** the scribe-imitation generator (known copying), a slot-grammar text with no copying, and a Latin text poured into the same lines.

How to read it:

- Copying: a sharp peak one or two lines up and almost directly above, which survives both nulls and looks like the generator control.
- Topic clustering: an excess that fades slowly over many lines, with no sideways preference.
- Slots only: nothing is left after Null 2.

This settles the A versus B disagreement because both old signals are scored on one grid with one null. If the Currier A stacks vanish under Null 1, they were line-edge habits. If the Currier B excess is flat sideways, it was clustering.

**2. Verdict**

It moves me from (a) and (b) toward (c), but only part of the way: with 45% of words twinned by chance, that test had little room to show copying, so it weakens the case without ruling it out.

**3. Run (ii), the visibility test, first**

- It is the only test where vocabulary and slots are the same on both sides of the comparison, so self-similarity cannot produce the result.
- The two pages on one side of a sheet are usually further apart in reading order than the front and back of one leaf. Topic alone predicts less reuse there, so more reuse would point strongly to copying by eye.
- Test (i) is weak for now. Nearly half of all words have a twin by chance, so the "has a twin" label is mostly noise.

Cautions for (ii): keep hand and section the same within each pair, use a paired shuffle test because there are few pairs, and note that it assumes the sheets were written unbound.

---

## GPT-5

1) One next test: Column‑aligned lag copying test

Goal: detect position‑locked, short‑range copying that a slot‑grammar cannot fake.

Splitter
- Units: EVA words; lines as given. For each word, assign a start column = cumulative character count within its line (monospaced; width = 1 per glyph).
- Consider pairs of lines at lags d = 1, 2, 3 above.

Aligned near‑copy definition
- A word W on line L has an aligned candidate on line L−d if a word above starts within ±2 columns of W’s start (or their footprints overlap).
- Count it as a near‑copy if Levenshtein distance ≤ 1 (report exact matches separately).

Statistic
- For each d, compute the rate: aligned near‑copies per word. Also the decay: rate(d=1) vs rate(d=2,3).
- Compare Currier A vs B.

Controls and null (destroy copying while keeping vocabulary, slots, and columns)
- Column‑preserving shuffle: within each line, permute the words but keep their start columns (reassign words to the same column slots).
- Shape‑class constraint: restrict permutations within coarse “slot” classes to preserve slot grammar: class = (first glyph, has‑gallows yes/no, ending from top‑20 endings, length bin).
- Also run a column‑shear control: circularly rotate each line’s column positions by a random offset; keeps line content and the above line unchanged, but breaks vertical alignment.
- Null distribution: 1000 iterations; compute the same rates.

Decision rule
- Local copying predicts: a significant excess over both nulls for d=1 that decays sharply by d=2,3; and stronger effect when alignment is required than when not.
- Slot‑grammar without copying predicts: observed ≈ null under both controls (especially under column‑preserving, shape‑class shuffles); weak or no decay.
- Currier A vs B: If A shows aligned excess but B does not, stacking (A) reflects copying; if neither does, stacking is column/slot structure, and B’s weak near‑copy is lexical self‑similarity.

2) Verdict shift
- The weak near‑copy excess pushes me toward (c): structured but likely meaningless slot‑grammar; copying, if present, is marginal.

3) Which side‑test first?
- Run (ii) the visibility test first. It has a clean, physical null (front/back of a leaf) and a matched control (same hand, genre, slot grammar), so any excess reuse across two pages visible together is strong, orthogonal evidence for visual copying. Test (i) ties vs near‑twins is confounded by spacing and the already tiny near‑copy signal, so it’s lower power.

---

## DeepSeek V3.1

1. **Test:** Compare the rate of vertical sign runs (stacking) *within* words that are near-twins (differ by one sign) versus non-twins. For each near-twin pair, measure if the differing sign breaks a vertical run of the shared signs. The null is that the run-length distribution for shared signs is identical for twin and non-twin words. Controls: within-page line shuffles (preserving vocabulary and line structure) and between-page comparisons. If copying is real, the shared signs in twins should show *stronger* vertical alignment than chance, especially in Currier A (where stacking is strong). If it's just slot grammar, the vertical alignment should be identical for twins and non-twins.

2. The weak near-copy result favors (c) meaningless but structured (slot-grammar/nonsense) over active local copying or verbose cipher, as the self-similar vocabulary and fixed slots largely explain the observed near-duplicates.

3. Run the **visibility test** first. It directly probes the copying mechanism (whether pages were written while viewing adjacent text on the sheet) and can immediately distinguish between a copying process and a static slot grammar, which would show no such visibility effect. The tie-strength test is secondary, as it may only reflect general word-formation rules.

---

## DeepSeek R1

**1. Proposed Test: "Gallows Anchor Drift"**
- **Splitter:** Focus on words containing gallows characters (e.g., `t`, `k`, `f`, `p`). Track the position *relative to the gallows* where a sign change occurs (or doesn't) compared to a *high-similarity* word above (within 3 lines, similarity > threshold, e.g., sharing core signs).
- **Statistic:** For such changes in Currier A vs. Currier B, calculate the **proportion where the changed sign occurs *exactly one position after the gallows***. Compare rates between dialects/gallows types.
- **Controls & Null:** Maintain the *exact word slots* and *word frequencies* per dialect/null, reshuffling word tokens internally within-page/within section/shuffling sign changes relative to gallows anchors. Slot integrity is maintained. Null hypothesis: no clustering of changes near gallows anchors.
- **Resolves A/B?:** If slot rigidity explains *stacking* (signs aligning due to fixed positions), A & B should change signs near gallows proportionally. A strong *stacking* signal in A but weak *near-copy* signal suggests its "slots" might be stricter. A high rate of change specifically *after* gallows in A (vs. B/vs random slots) would indicate copying *replicating slots reliably*; uniform change rates suggest inherent/synchronic structure explains both signals.

**2. Weak Near-Copy Verdict:**  
The weak near-copy result, nullified by self-similarity, *dramatically reduces* the likelihood that significant active local copying (options a or b) occurred during writing, making slot-based *structured nonce* (c) seem more probable for explaining the *near-twin* phenomenon.

**3. Side-Test Priority:**  
Run the **visibility test (ii)** first. It probes the core copying mechanism hypothesis (*environmental* visual source) directly, potentially invalidating it entirely if absent, saving effort. If a visibility signal exists, it would then make the *tie* comparison (i) more relevant (does copying correlate with interaction strength?).

---

## Llama 3.3 70B

To address the questions posed:

1. **Next Test**: To settle whether local copying is real, I propose a "Local Similarity Clustering" test. This involves splitting the text into overlapping windows of 5-7 words, calculating the similarity between each window and every other window within a certain distance (e.g., 10 lines), using a statistic such as the Jaccard similarity coefficient. Controls would include shuffling the words within each line and comparing the similarity scores to a null distribution generated by randomly rearranging the words across the entire text. This test could help explain the Currier A vs B disagreement by identifying whether the similarity patterns are due to local copying or the self-similar vocabulary and fixed slots.

2. **Verdict Shift**: The weak near-copy result leans my verdict towards (c) meaningless but structured (a slot-grammar / nonsense), as the self-similar vocabulary and fixed slots can largely explain the observed patterns without requiring actual copying.

3. **Side-Test Priority**: I recommend running side-test (i) first, which involves calculating the "tie" separately for words that do vs do not have a near-twin above. This test can provide insights into whether the structural features of the text, such as the "tie" phenomenon, are related to the presence of near-twins, potentially shedding more light on the nature of the text's generation and structure. Understanding this relationship could offer clues about the text's meaning or lack thereof, and whether it follows a specific grammar or pattern that could be exploited in further analysis.

---

## Grok 4.7

**1. Next test: position-matched stacking residual**

The old stacking null is too loose. A free within-page shuffle wipes out the habit that some word shapes prefer the start, middle, or end of a line. If Currier A has tighter line lengths and stronger position habits, those shapes pile into the same columns by layout alone. That fakes a stack in A and makes B look different for another reason.

Split each line into three bins (start / middle / end) and keep word length. Statistic: the stacking score you already use — how often a repeated run of signs, in words of one fixed length, sits in the same column. Report A and B separately.

Three comparisons. Old null: shuffle the page’s words into the same line lengths; this should recover the ~2× excess in A. New null: permute words only among slots with the same bin and the same length, so vocabulary, line lengths, and position habits stay, but vertical neighbors do not. Far-line check: the same score against lines five or more away. Layout stacks at any distance; local copying stacks only nearby.

Read it this way. If A’s excess dies under the bin-matched shuffle and still shows up far away, A’s stacking is position habit, not copying, and the A/B split is A’s tighter position coupling (report that as one side number). If A’s excess survives the bin-matched shuffle and is absent far away, columnar copying is real in A, and the near-twin test missed it because the copy is aligned runs, not one-sign edits of whole words. Same rule for B. One outcome rules a side out; a split (A = layout, B = local) explains the disagreement.

**2. Verdict**

The weak near-copy result moves me to (c): once self-similar vocabulary is controlled, local copying adds almost nothing, so the live account is slot-grammar / structured nonsense, not self-copying or a verbose cipher that also copies.

**3. Side-test**

Run the visibility test first. About 45% of words have a one-sign twin above by chance, so splitting the tie on “has a twin” mostly splits noise. Visibility does not use that label: it asks whether word reuse is higher on two pages seen together than on the two sides of one leaf, within the same hand. Copying needs a visible source; a slot-grammar does not. Split by hand so it can also speak to the A/B split.

---

## Mistral Large

### **Next Test: "Twin-Trail Alignment"**
**Splitter:** For every word *W* in line *L*, find its nearest one-sign twin *W’* within 3 lines above. Record the *column offset* (horizontal shift) between *W* and *W’* (e.g., if *W’* starts 2 signs left of *W*, offset = -2). **Statistic:** The *variance* of these offsets across the manuscript. **Controls:** (1) Null = shuffle *W’* positions within their original lines (preserves line lengths and word list); (2) Null = replace *W’* with a *random* one-sign variant of *W* (tests if offsets are driven by slot constraints). **Why:** If copying is real, offsets should cluster (low variance) due to scribal "drift" or alignment habits. If slots dominate, offsets will scatter (high variance). Currier A’s stronger stacking suggests it may show tighter alignment; if B’s near-twin excess is slot-driven, its offsets will match the random-variant null.

---

### **Verdict on Copying**
The weak near-copy result *tilts toward (c) meaningless but structured* (slot-grammar/nonsense), as the signal is nearly explained by self-similar vocabulary and fixed endings, but the stacking test keeps (a) or (b) weakly alive for Currier A.

---

### **Side-Test Priority: (i) Tie Strength by Near-Twin Status**
**Why first:** If copying is real, words with near-twins above should show *weaker* ties (scribes may "correct" endings when copying, disrupting the tie habit). If ties are *stronger* for near-twins, it suggests slot constraints (e.g., fixed endings force ties regardless of copying). This directly tests the interaction between the two signals and is computationally trivial. Test (ii) (visibility) is less urgent—it’s a weaker proxy for copying and harder to interpret without resolving the tie/near-twin relationship first.

---

## Qwen3 235B

1. **Next test**: Run a *conditional shuffling test* splitting the manuscript by *Currier hand (A vs B)* and *line position* (top/middle/bottom third of page). For each line-position block in each hand, preserve the actual word-length sequence and sign-by-sign vocabulary frequencies, but shuffle only the *order of words* within each line-position block across pages. The statistic: count how often a word is preceded or followed in the same line by a near-twin (differing by one sign) — *but only if the near-twin occurs in the same line-position zone*. Compare observed vs. shuffled frequency of *local* near-twin pairs (same line or adjacent lines, within ±2 words). Control: same test but with full-page shuffling that breaks line-position structure. This isolates whether words *in close physical proximity* recur more than expected *beyond vocabulary structure and slots*. If stacking in Currier A persists under line-position shuffling but not in Currier B, it supports genuine local copying in A; if both vanish, it points to slots + self-similarity.

2. The weak near-copy result, after controlling for self-similarity, pushes me toward (c) meaningless but structured — a slot-grammar with repetitive patterns, not true copying.

3. Run **(ii) the visibility test first**. If reuse is stronger between *pages on one side of a sheet* (simultaneously visible) than *front/back of a leaf* (folded, invisible during writing), it directly implicates visual access — and thus *intentional copying* — as a driver of repetition. This addresses the mechanism; the tie test (i) is secondary, as ties may reflect spacing habits rather than copying intent. Visibility offers a physical, falsifiable mechanism for copying — essential for resolving the disagreement between stacking (space-sensitive) and near-copy (content-sensitive) signals.

---

## Gemini 3.1 Pro

**1. The Next Test: The Horizontal Offset Test**
To separate active visual copying from a rigid slot-grammar, we must test *where* near-twins sit relative to each other. 
*   **The Splitter:** Analyze Currier A and Currier B separately.
*   **The Statistic:** For every word with a near-twin in the 1–3 lines above, calculate its *horizontal character offset* (how many characters to the left or right it sits from perfectly vertical alignment). 
*   **The Null/Control:** Shuffle words within their original lines. This preserves the repetitive vocabulary, line lengths, and the exact slot-grammar, but destroys true vertical geometry.
*   **Resolution:** If a scribe is actively looking up and copying, near-twins will heavily spike at an offset near zero (directly above) or slightly to the right (delayed copy) compared to the null. If it’s just a slot-grammar, near-twins will fall randomly along the above lines, matching the null perfectly. If Currier A spikes at zero but B matches the null, it perfectly resolves the disagreement: A does literal visual copying, while B generates twins purely through a stricter slot-grammar.

**2. The Verdict**
The massive 45% baseline chance of finding a near-twin heavily shifts my verdict toward **(c) meaningless but structured (a slot-grammar / nonsense)**, because the manuscript's extreme vocabulary constraints naturally generate near-twins without requiring any active "copying" mechanism.

**3. The Side-Test**
Run **(i) the tie constraint for twins vs. non-twins** first. The "tie" is our strongest, most proven localized writing habit; testing whether this subconscious motor habit breaks down when writing a near-twin will instantly tell us if these words are actively "injected" via copying (which should interrupt the flow and break the tie) or generated naturally by the same underlying slot-grammar. The visibility test is fascinating, but the tie test tackles the mechanics of production directly at the pen tip.

---
