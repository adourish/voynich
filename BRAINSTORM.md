# The brainstorm: every idea, in full

This is the complete, unedited output of the brainstorm described in [CROSS-MODEL.md](CROSS-MODEL.md): each model's proposed tests, then each model's critique of the whole pool. Models are named; the text is as the models wrote it, lightly trimmed only of empty lines. It is raw AI output, not checked by a person.

## The panel

The brainstorm runs across thirteen AI models, from eight labs:

* Opus 4.8
* Opus 5.5
* Sonnet 5.5
* Fable 5
* Fable 5.2
* GPT-5
* DeepSeek V3.1
* DeepSeek R1
* Llama 3.3 70B
* Grok 4.7
* Mistral Large
* Qwen3 235B
* Gemini 3.1 Pro

Which models ran which round:

* **Round 1 (ideas) and Round 2 (critiques), below:** the first eight — Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, GPT-5, DeepSeek V3.1, Llama 3.3 70B.
* **Round 3** (seeded with lit1337's Evidence Ledger, in [ROUND3.md](ROUND3.md)): the same eight.
* **The last five** — DeepSeek R1, Grok 4.7, Mistral Large, Qwen3 235B, Gemini 3.1 Pro — join from the next round.

## Round 1 — the ideas each model proposed

### Opus 4.8 (Anthropic)

Five new tests, none overlapping the excluded list:

**1. Long-range mutual information decay.**
Compute mutual information between characters (and separately, word-types) at sequence distance *d*, for *d* = 1â€¦1000, and fit the curve. Natural language shows slow, power-law decay out to hundreds of symbols; Markov/local generators decay exponentially within a few symbols. A verbose cipher inherits its plaintext's slow decay even after expansion.
- Power-law tail â†’ language, or a cipher of real language.
- Fast exponential-only decay â†’ a local generator (nonsense), whatever its short-range stats.

**2. Section/topicality clustering.**
Label each page by its illustrated section (herbal, astronomical, balneological, recipes). For each word-type, test whether its page-counts are uniform across sections or concentrated (chi-square, or a dispersion index vs a shuffled baseline).
- Rare/mid-frequency words concentrate by section â†’ the text carries topic, so meaning (language or cipher-of-language).
- Vocabulary spread matches a page-blind generator â†’ nonsense. Skeptic's trap: the *illustrations* could be topical while text is filler, so this only argues "meaningful" if the clustering survives removing the commonest words.

**3. Function-word presence test.**
In any grammar a handful of words appear in almost every line regardless of topic (the, of, and). Rank words by fraction of lines they occur in, controlling for raw frequency; look for a small set with near-universal, topic-independent line coverage.
- A clear "glue" set, flat across sections â†’ grammatical scaffolding (language, or a cipher preserving word identity).
- No topic-independent high-coverage words â†’ nonsense, or a cipher that destroys word identity (e.g. homophonic-per-token).

**4. Heaps' law and hapax share.**
Plot vocabulary size vs tokens on log-log, fit the growth exponent Î², and track the fraction of once-only words (hapax) as text grows.
- Î² and hapax share in the language band (~0.4â€“0.6, hapax falling steadily) â†’ language-like lexicon.
- Î² too high / hapax share staying near 50% deep into the text â†’ a word-manufacturing process that keeps minting near-unique forms (nonsense, or a stateful cipher with per-position variation).

**5. Shape of the Currier A/B split.**
Build per-page character-transition matrices; order pages by quire and measure divergence (Jensen-Shannon) between the A-heavy and B-heavy groups, and across the page sequence.
- A smooth page-by-page gradient â†’ a generator drifting as the scribe worked (points to nonsense/procedural).
- A discrete two-cluster split that nonetheless shares deeper invariants (same slot-template, same tie strength) â†’ two dialects/hands/keys of one real system (language or cipher), not two unrelated noise streams.

Caveat on all five: each needs a matched control run on (a) a real language, (b) your best verbose-cipher build, and (c) your copy-and-change nonsense, scored on held-out pages â€” a Voynich number alone argues nothing without the three reference bands beside it.

### Opus 5.5 (Anthropic)

Here are four new tests. Each one splits the three kinds of text (real language, cipher, meaningless filler) in a different way.

1. **Is shared vocabulary explained by topic or by page order?**
   - Compute: for every pair of pages, how much their word lists overlap. Then ask how well two things predict that overlap: the same picture section (plants, stars, bathing figures), and how far apart the pages sit in the book. Use a partial Mantel test, which checks one link while holding the other fixed. Get the p-values by shuffling the section labels within each quire (a group of folded leaves), so page order is kept.
   - Language or cipher: section still predicts overlap once distance is held fixed, because pages share words when they share a subject. Copy-and-change filler: distance does all the work and section adds nothing beyond it.
   - Caution: a person writing filler may still copy within a section. Run the same test on your filler stand-in first to see what it gives.

2. **Do the labels echo in the nearby text?**
   - Compute: in the transliteration file's format (IVTFF), labels on drawings are tagged as their own items. For each label word, count how often it, or something one letter away from it, appears in running text on the same page, the facing page and pages far away. Compare with label words shuffled between pages, keeping their lengths and how common they are.
   - Language or cipher: a plant's name should turn up in its own paragraph more often than chance. Filler: no link to the page beyond the general drift.
   - Caution: if labels were copied from the text, filler would echo too. Check whether labels look like words lifted from the paragraph or like separate words.

3. **How slowly does word-to-word dependence fade over distance?**
   - Compute: the mutual information (how much knowing one word tells you about another) between word types d words apart, for d from 2 to about 2,000. Starting at d = 2 keeps the tie out. Plot it on log-log axes. Run the same on the old books, the many-spellings cipher and the filler stand-in, each cut to the same length.
   - Language, and ciphers that keep word identity: the dependence fades slowly along a power law (a straight, gentle slope on that plot). Simple word-by-word generators: it drops fast, exponentially.
   - Caution: copy-and-change filler can also fade slowly. The useful number is the slope and where it levels out, matched against your fitted filler.

4. **Is the tie the same strength for every scribe?**
   - Compute: use the scribe (hand) labels (Davis's five hands) in the transliteration. Measure the tie for each hand, and the word-list differences between hands. Get confidence intervals by resampling whole pages.
   - One system shared by everyone, whether a language or a fixed cipher: the tie strength is the same across hands, even though their word lists differ.
   - A personal habit (each scribe's own way of making up filler, or their own copying rhythm): the tie strength differs by hand, and tracks the other differences between hands.
   - Caution: Currier A versus B (the two "dialects" of the manuscript) is tangled up with hand. Compare hands within one dialect where you can.

Test 3 is the most general of the four. Tests 1 and 2 are the most direct way to tell meaning from filler, because they ask whether words follow the subject of the page.

### Sonnet 5.5 (Anthropic)

1. **Zipf-curve shape under shuffling of pages, not words**
   Compute the rank-frequency curve of word types per page, then fit the same two-parameter curve (for example Zipf-Mandelbrot) to each page. Compare how much the fitted values vary from page to page against (a) pages of real text of the same length, and (b) pages from your best fake generators.
   - Real language: the values vary a little, mostly with topic.
   - Cipher: the values match the plain text behind it, so they vary like real text.
   - Copy-and-change nonsense: the values are too steady, or drift with position in the book, because the same process makes every page.
   - Caveat: page length and the hand (scribe) change the values. Control for both.

2. **Mutual information against distance, letter level and word level**
   Compute the mutual information between two letters (or two words) that are k apart, for k from 1 to about 50. Do it within a line, then again with the word order shuffled inside each line.
   - Real language: the curve falls slowly, as a power law, because topics and grammar reach far.
   - Cipher with a short memory: the curve falls fast to zero after a few letters.
   - Copy-and-change nonsense: a spike at the copy distance, then nothing.
   - The gap between the real curve and the shuffled one shows how much of the long-range link is real word order.

3. **Entropy of the next word given the one before, with the word forms folded together**
   Fold each word to a rough class (its first and last sign only). Then compute H(next class | this class) on the manuscript. Compare it with Latin, Italian and Hebrew folded the same way, and with a Markov fake at each order.
   - Language: the drop from the one-word to the two-word context is large and similar to real text.
   - Cipher that works letter by letter: the folded numbers follow the plain text, so they look like a language.
   - Nonsense with a copy habit: the drop is shallow.
   - This is about word order, so it is separate from the within-word tie.

4. **Cross-scribe consistency of the tie and word shapes**
   The manuscript has several hands. Train the word-shape model on the pages of one hand and score the pages of another, then swap. Compare the loss to the same test run on a real text split at random into halves, and to a split by topic.
   - A single maker who keeps the same rule: the loss is near zero across hands.
   - Several people copying a real system: the loss is small, but it shows up as hand-specific habits.
   - A mechanical process each scribe set up for themselves: the loss is large.
   - Caveat: the hands also line up with topic (herbal against astral), so run it within a topic too.

5. **Compression test: a dictionary of words against a dictionary of letters**
   Compress the text with a word-level model and with a letter-level model (for example, PPM at several orders, or LZ). Look at the bits per letter against text length as the text grows from 1k to 30k words.
   - Language: the letter-level model beats the word-level one at the start, and the word-level one catches up as the text grows.
   - Cipher: the curve follows the plain language behind it.
   - Nonsense built from a small word list: the word-level model wins early and wins by a lot.
   - Run the same test on shuffled words, so the shape of the curve is not just a size effect.

### Fable 5 (Anthropic)

1. **Line-position grammar.** For each word type with â‰¥10 tokens, test whether it prefers line-first, line-middle, or line-last position (chi-squared against the word-shuffled-within-page null; report the fraction of vocabulary with a significant preference, permutation-corrected). A cipher of ordinary running prose should show almost nothing â€” line breaks are arbitrary, so position can't matter. A language shows weak effects; a line-by-line generation process (copying or gibberish composed line-wise) shows strong, widespread effects. Skeptic's control: run the same test on a prose text re-wrapped at Voynich line lengths.

2. **Same-word probability by token distance.** Compute P(token i = token j) as a curve over separation |iâˆ’j| from 1 to ~5,000 tokens, normalized by the frequency-matched expectation. Language gives a smooth, slow topic decay reaching far (hundreds of tokens). Local copy-nonsense gives a sharp spike inside ~1â€“2 lines then flat. A stateless cipher of language inherits the language curve only if one plaintext word maps to few forms; a many-spelling cipher flattens it. A flat curve with a short spike argues nonsense; a long smooth tail argues real content underneath.

3. **Labels versus running text.** The IVTFF transliteration marks isolated labels (locus type L) next to drawings. Score label words under a character n-gram model trained only on running text, and count what fraction of label types also occur in running text, against frequency-matched controls. Labels have no line above to copy from, so if the text is self-copying nonsense they should look statistically alien (worse perplexity, fewer shared types). If labels are ordinary lexicon words, a word inventory exists independent of the copying context â€” evidence against pure copy-generation, neutral between language and cipher.

4. **Vertical alignment of repeats.** Find all repeated character 6+ grams; for each pair of occurrences on the same page, record horizontal offset (position in line) and vertical offset (lines apart). Test whether twins sit directly above/below each other more than a within-page shuffle predicts. Eye-guided copying from nearby lines produces vertical clustering and column alignment; no cipher and no language does. A positive result is close to a smoking gun for visual self-copying; a clean negative weakens the copy-nonsense family that currently half-survives.

5. **Scribe transfer of the tie.** Using the published five-scribe folio attributions (or Currier A/B as a coarser split), fit your word-boundary tie model on one scribe's pages and test it on another's, in both directions, against within-scribe held-out fits. If the tie transfers cleanly, it is a property of the writing system (language or cipher). If each scribe has their own tie, it is a production habit â€” strong evidence for generated nonsense, since a cipher's rules don't change with the hand. Control for section (herbal vs recipes) by matching sections across scribes, or the comparison confounds topic with hand.

The cheapest high-value one is 4: it directly attacks the one open escape (self-copying), needs only positions already in the transliteration, and has an unambiguous null.

### Fable 5.2 (Anthropic)

Five new tests, none run or checked against your data; each needs the same script run on your existing fakes and real books as controls.

1. **Do words that look alike also behave alike?**
   - Compute: for the 500 commonest words, build a neighbour profile (counts of the words before and after). For each pair, compare profile similarity with spelling distance.
   - Language: weak link. Words with the same job ("the", "a") are spelled unrelatedly.
   - Copy-and-change nonsense: strong link, since near-spellings are born beside each other.
   - Cipher: weak, unless spellings carry grammar endings.
   - Skeptic's note: an inflected language (Latin) also shows some link, so compare against Latin, not only against a shuffle.

2. **Are words fitted to the space left on the line?**
   - Compute: for each line, the signs used before the last word, against the page's longest line. Check whether the last word's length, and the second-to-last's, shrink as space runs out.
   - Fixed content (language or cipher): words cannot shrink, so the line just breaks earlier. Only abbreviation helps.
   - Nonsense: the writer can pick any word that fits, so there is a smooth fit and few ragged ends.
   - Skeptic's note: real scribes do abbreviate at line ends, so run it on a line-by-line transcription of a real manuscript too.

3. **Does merging signs bring back hidden repeats?**
   - Compute: search by hill-climbing (small random changes, keep those that help) for a merging of signs, or sign groups, into fewer classes that most raises the count of repeated runs of three or more words. Run the same search on a word-shuffled copy and report the difference.
   - Many-spellings cipher: a specific merging gives a large jump well above the shuffled copy, because phrases the cipher split become equal again.
   - Language or nonsense: no merging beats the shuffled baseline by much.
   - Skeptic's note: fit the merging on half the pages and count repeats on the other half, or the search fools you.

4. **How far does memory reach?**
   - Compute: how much knowing one word tells you about the word d places on (mutual information), for d = 1 to 2,000, minus the same from a within-page shuffle. Repeat on the word-length series.
   - Language, and any cipher that keeps word order: a slow, steady fall-off across hundreds of words, because topics persist.
   - Copying nonsense: a sharp drop at the copy window (a few lines), then flat.
   - Skeptic's note: section changes fake long memory, so measure within sections only.

5. **Does the rule set follow the scribe or the subject?**
   - Compute: fit a sign-level model (chance of each sign given the three before) on one scribe's pages. Score held-back pages three ways: same scribe and same section, same scribe and different section, different scribe and same section. Use the published five-scribe attributions.
   - Shared system (language or agreed cipher): subject matters more than scribe.
   - Personal habit (nonsense, or each scribe making up spellings): scribe matters more, and word-internal rules themselves differ.
   - Skeptic's note: scribe and section overlap heavily. If too few pages cross over, say so and do not force a verdict.

I would run 2 and 3 first. Test 2 is the only one here where nonsense and cipher predict opposite things, and test 3 attacks the one escape route your summary leaves open.

### GPT-5 (OpenAI)

1) Word-length alternation and lag structure
- What to compute:
  - Make the sequence L of token lengths in reading order.
  - Compute autocorrelation of L at lags 1–10; report r1 and partial autocorrelations.
  - Permutation control: shuffle L to preserve the multiset of lengths and recompute to get a null distribution.
  - Optional: a runs test after binning tokens into Short vs Long by median length to detect alternation.
- What it argues for:
  - Language: typically a small negative lag-1 correlation (function/content alternation), with weak higher lags; r1 significantly below the shuffle null.
  - Cipher (monoalphabetic or homophonic of language): inherits the language’s alternation, so similar negative r1.
  - Nonsense/template generator: often near-zero r1 or even positive (if templates impose length cycles); significant deviations from language baselines or the null suggest generative constraints not tied to syntax.

2) Burstiness of word types via inter-arrival distances
- What to compute:
  - For the top N types (e.g., frequency ≥ 10–20), collect their occurrence indices along the token stream.
  - For each type, compute inter-arrival distances and their coefficient of variation (CV) and burstiness B = (CV−1)/(CV+1).
  - Compare the distribution of B to a position-shuffle null that keeps the same number of occurrences per type.
  - Also compare “families” (e.g., qo- prefixed types) vs others.
- What it argues for:
  - Language: overdispersion (CV>1, B>0) due to topical/clausal clustering; many types show clustering beyond the shuffle null.
  - Cipher of language (position-preserving order): should preserve similar burstiness.
  - Nonsense without copying: inter-arrivals close to Poisson (CV≈1, B≈0) after controlling for frequency; weak clustering suggests lack of semantics. Strong local clustering limited to morph families suggests algorithmic templates or copy-and-tweak rather than semantics.

3) Directionality asymmetry in character prediction
- What to compute:
  - Train character-level n-gram models (e.g., Kneser-Ney smoothed 3-gram/4-gram) on 80% and evaluate cross-entropy on 20%, in two ways: forward (left→right) and reversed (right→left; reverse both train and test).
  - Compute the forward–reverse cross-entropy gap ΔH and repeat with several random splits.
  - Controls: apply same procedure to a few reference languages (transliterated to the same alphabet) and to shuffled-within-word or shuffled-within-line variants of the manuscript to calibrate ΔH.
- What it argues for:
  - Language: clear directionality; forward typically beats reverse (ΔH>0) at the character level because of prefix/suffix asymmetries.
  - Cipher of language (substitution/fractionation without reversal): retains directionality; ΔH similar to languages.
  - Nonsense Markov-like generator or symmetric templating: ΔH≈0 (reversible statistics), unless the generator itself enforces directional templates. A small or inverted ΔH after controls suggests nonlinguistic generation.

4) Across-line bigram suppression map
- What to compute:
  - For each pair (c,d) of characters, count occurrences in three contexts: within-word, across-word within a line, and across a line break (end of line to start of next).
  - Compute odds ratios or log-odds for across-line vs across-word-within-line, with Laplace smoothing; test significance with a permutation that shuffles line breaks while preserving word order and line lengths.
  - Identify which pairs/classes (identical letters, “gallows” classes, vowels/consonant proxies if you have a coarse mapping) are selectively suppressed or enhanced only at line breaks.
- What it argues for:
  - Language or ordinary layout: a general reduction across line breaks, but not a sharp, selective ban on specific pairs beyond what within-line stats predict.
  - Cipher with layout rule: sharp, targeted suppressions (e.g., identical or specific pairs) only at line boundaries point to encipherment or a scribe’s algorithm tied to layout rather than linguistic syntax.
  - Nonsense: erratic, pair-specific behavior that does not align with within-line bigram propensities and is not reproducible under the permutation null suggests mechanical constraints rather than linguistic ones.

5) Finite-state word-template complexity (minimal DFA of the lexicon)
- What to compute:
  - Build a deterministic automaton that accepts exactly the set of distinct word types: start with a trie, merge equivalent suffix subtrees (DAWG), then minimize to the minimal DFA.
  - Report number of states/edges, average branching factor, and entropy of next-symbol choices by state (weighted by token frequencies).
  - Controls:
    - Within-word character shuffles preserving each word’s length (destroys templates).
    - Bigram-preserving surrogate: sample new words from the global character bigram model with the original length distribution.
    - Comparable-size word lists from known languages (same transliteration alphabet size).
- What it argues for:
  - Language: larger, messier DFA with many branching points; complexity comparable to real languages of similar size.
  - Cipher with strong templating or generative nonsense: markedly smaller DFA, few high-degree hubs, and low per-state entropy indicate a tight template family producing most words. A big gap from both controls and language baselines supports templatic generation rather than organic morphology.

Notes for all: keep page/quire/hand subsets separate to check stability; report effect sizes against permutation/surrogate nulls, not just p-values.

### DeepSeek V3.1

Of course. Given the team's extensive work, the goal is to propose novel, computationally testable ideas that target the core, unresolved mysteries: the "tie" and the line-start habit, and to distinguish a complex cipher from sophisticated nonsense.

Here are 5 new, concrete, and runnable ideas.

### 1. N-Gram Entropy Profile Comparison

*   **What to compute:** Calculate the entropy (a measure of predictability) for n-grams of different sizes (e.g., n=1 to n=5) *within* words and *across* word boundaries. Compare this profile to three controls: 1) A real language (e.g., Latin, Middle English), 2) A complex cipher plaintext (e.g., text enciphered with a homophonic cipher), and 3) A sophisticated nonsense generator (e.g., a Markov chain model trained on the VM's own word-internal statistics to replicate its within-word patterns).
*   **How to run it:** Use a Python script to slide a window of size `n` over the text, calculating the Shannon entropy for each n-gram size. Perform this calculation separately for n-grams that span a word boundary (e.g., the last 2 glyphs of word A and the first 3 of word B) and those that are entirely within a single word.
*   **What it argues for:**
    *   **Language:** The entropy profile across word boundaries should closely match the profile of real language controls. Natural languages have specific, predictable patterns of how words end and begin (morphology, syntax) that create a distinct entropy signature at their junctions.
    *   **Cipher:** A good cipher should flatten or distort the natural language's entropy profile. If the plaintext was a language, the ciphertext's cross-word entropy might be higher (more random) or follow a different pattern than the controls. If it matches the homophonic cipher control, it argues for a cipher.
    *   **Nonsense:** A sophisticated nonsense generator that only models *within-word* patterns (like a Markov chain) would fail to capture the *cross-word* "tie." Its entropy for n-grams spanning word boundaries would be significantly higher (more chaotic) than the VM's, which would strongly argue against nonsense and for a system where word adjacency is meaningful (language or cipher).

### 2. Conditional Probability of Line-Initial Glyphs

*   **What to compute:** Test the hypothesis that the first glyph of a line is actively avoided due to the scribe's writing habit or a cryptographic rule. Calculate the probability of each glyph appearing at the start of a line, *conditional* on it being the last glyph of the previous line. Compare this to the unconditional probability of a glyph starting a line.
*   **How to run it:** For every line break, record the pair (last_glyph_of_previous_line, first_glyph_of_new_line). Build a probability matrix P(first_glyph | last_glyph). If the avoidance is a hard rule, P(first_glyph = last_glyph | last_glyph) should be nearly zero. Compare the observed conditional probabilities to the expected probabilities if line starts were random (i.e., just the overall frequency of each glyph).
*   **What it argues for:**
    *   **Scribe Habit (Nonsense/Cipher):** A strong, consistent negative correlation (e.g., never repeating the same glyph) across the entire manuscript would point to a low-level, mechanical process. This is more likely a habit of a scribe generating text or a simple cryptographic rule than a feature of a deep language.
    *   **Language:** In a language, the constraint would be softer and more nuanced. Certain glyphs might be less likely to start a line after others due to grammatical rules, but it wouldn't be a blanket avoidance. The pattern would be patchier and less statistically uniform.
    *   **A strong, uniform result** here would provide a specific, measurable mechanism for one of the manuscript's most persistent habits, moving it from an observation to a quantified feature.

### 3. Word Recurrence Interval Analysis

*   **What to compute:** For each unique word type, calculate the distribution of intervals (number of words) between its occurrences. Compare the shape of this distribution—its mean, median, and decay rate—to those of real languages and to the output of a context-triggered nonsense generator.
*   **How to run it:** Script to iterate through the text, for each word recording the positions where it occurs. For each word, compute the gaps between these positions. Aggregate these gap distributions for all words and analyze the summary statistics.
*   **What it argues for:**
    *   **Language:** Words in natural language follow Zipf's law and have bursty recurrence intervals (a word, once used, is likely to be used again soon). The distribution of gaps will have a long tail but a low median.
    *   **Cipher:** If it's a cipher for a language, it should preserve this bursty recurrence interval distribution.
    *   **Nonsense/Generated:** If the text is generated by a process without memory (like a simple Markov chain), word recurrence will be more random, approaching a Poisson process. The interval distribution will look different, typically with less burstiness. If the text is generated by a more complex, context-aware nonsense maker (like the "copy-and-change" model), it might replicate burstiness. A failure to replicate the *specific* bursty interval profile of language would be evidence against both language and a cipher that preserves it.

### 4. "Word Shape" Consistency Across Scribal Hands

*   **What to compute:** It's widely accepted multiple scribes wrote the VM. If the text is language or cipher, the rules governing valid "word shapes" (sequences of character classes) should be consistent across scribes. If it's nonsense, each scribe might have their own habits. Train a classifier (e.g., a simple Random Forest) to predict which scribe wrote a word based *only* on features of the word itself (e.g., length, first glyph, last glyph, set of glyphs used).
*   **How to run it:** Use the common scribe attribution (e.g., "Hand 1", "Hand 2" based on curvy vs. angular script). Extract features from each word. Train a model to predict the scribe from these features. Use cross-validation to see if the prediction accuracy is significantly above chance.
*   **What it argues for:**
    *   **Above-Chance Prediction (Nonsense):** If a scribe can be identified from the *structure* of the words they write, it strongly suggests the word formation is a personal habit or idiolect, not a systematic language or cipher rule. This would be powerful evidence for nonsense.
    *   **Chance-Level Prediction (Language/Cipher):** If the word shapes are statistically indistinguishable between scribes, it means they were all following the same set of generative rules. This is necessary (but not sufficient) for language or a cipher.

### 5. Analysis of "Unsure Space" Gaps via Minimum Edit Distance

*   **What to compute:** The team notes "unsure spaces" may join pieces. For each unsure gap between two glyph sequences (let's call them A and B), calculate the minimum edit distance (Levenshtein distance) between the joined word (A+B) and all other words in the manuscript. Compare the distribution of these minimum distances to the same distribution for words formed across *certain* spaces and for random pairings of word-final and word-initial sequences.
*   **How to run it:** Script to identify unsure spaces from the dataset. For each, create the candidate word `A+B`. Compute `min_edit_distance(A+B, any_other_word_in_MS)`. Do the same for words formed across certain spaces and for artificially joined random word-end/word-start pairs.
*   **What it argues for:**
    *   **Language/Cipher:** If unsure spaces truly separate word pieces, then the joined word `A+B` should be a valid lexical unit. It should have a very small minimum edit distance (0 or 1) to other words in the text, significantly smaller than the distances from random joins. This would suggest the unsure spaces are errors and the text has a richer, more repetitive lexicon than it appears.
    *   **Nonsense:** If the distribution of min-edit distances for joined unsure-space words is no different from that of random joins, it means `A

### Llama 3.3 70B (Meta)

Here are 3 to 5 new, concrete, and runnable ideas to help determine the nature of the Voynich manuscript:

1. **Word Length Distribution Analysis**
	* Compute: Calculate the distribution of word lengths in the Voynich manuscript and compare it to known languages and generated nonsense texts.
	* Outcome: If the distribution matches that of a known language, it could argue for a language. If it's unique or resembles nonsense texts, it might suggest a cipher or meaningless filler.
2. **Glyph Co-Occurrence Network Analysis**
	* Compute: Build a network of glyphs based on their co-occurrence patterns and calculate network metrics (e.g., clustering coefficient, degree distribution).
	* Outcome: If the network exhibits properties similar to those of languages (e.g., small-world networks), it could indicate a language. If the network is more random or lacks structure, it might suggest a cipher or nonsense.
3. **Entropy Analysis of Glyph Sequences**
	* Compute: Calculate the entropy of glyph sequences at different scales (e.g., individual glyphs, word-level, paragraph-level).
	* Outcome: If the entropy patterns resemble those of known languages, it could argue for a language. If the entropy is unusually low or high, it might suggest a cipher or meaningless filler.
4. **Markov Chain Modeling of Glyph Transitions**
	* Compute: Build Markov chain models of glyph transitions at different orders (e.g., first-order, second-order) and evaluate their performance.
	* Outcome: If the models can accurately predict glyph transitions, it could indicate a language with underlying structural patterns. If the models fail to capture the patterns, it might suggest a cipher or nonsense.
5. **Comparative Analysis of Glyph Frequency and Rank**
	* Compute: Compare the frequency and rank distributions of glyphs in the Voynich manuscript to those of known languages and generated nonsense texts.
	* Outcome: If the distributions match those of a known language, it could argue for a language. If the distributions are unique or resemble those of nonsense texts, it might suggest a cipher or meaningless filler.

These ideas focus on characterizing the structural properties of the Voynich manuscript and comparing them to known languages and generated texts. By analyzing these properties, we can gain insight into the nature of the text and potentially distinguish between a language, cipher, or nonsense.

## Round 2 — each model's critique of the whole pool

The first six critiques judged the first six idea sets; the two newest models (Opus 5.5, Sonnet 5.5) judged all eight. None was told whose idea was whose.

### Opus 4.8

## Per-set verdicts

**Set 1.** Strongest: **#5 minimal DFA** â€” directly quantifies templatic word generation against both language and surrogate controls. Weakest: **#1 word-length autocorrelation** â€” a weak discriminator; ciphers and language look alike and the effect is tiny. #3 (directionality) is good and testable. All testable.

**Set 2.** Strongest: **#4 scribe word-shape classifier** â€” cleanly separates personal idiolect (nonsense) from a shared system. Weakest: **#3 recurrence intervals** â€” just repeats the burstiness idea (Set 1 #2) and is near common knowledge. #1 (cross-word entropy) is vague: "flatten or distort" isn't a sharp prediction. #5 is concrete and clever.

**Set 3.** Entirely textbook â€” word-length, co-occurrence net, entropy, Markov, Zipf rank. All five repeat analyses long since run on Voynich; no controls specified. #3 entropy is the only one with residual value, and only as a control. Weakest: **#5 freq/rank** (Zipf â€” settled decades ago). Skip this set.

**Set 4.** Strongest: **#2 section topicality clustering** â€” a real test of *meaning*, with the right caveat (drop common words). Weakest: **#4 Heaps/hapax** â€” largely done, and high hapax is already known. #1 (MI decay) and #3 (function words) are both strong. Good that it demands three reference bands.

**Set 5.** Strongest: **#2 line-fitting** â€” the rare test where cipher and nonsense predict *opposite* results, not just different magnitudes. #3 (sign-merging to restore repeats) smartly attacks the many-spellings-cipher escape with proper held-out fitting. Weakest: **#4 memory reach** â€” duplicates Set 4 #1 and Set 6 #2.

**Set 6.** Strongest: **#4 vertical alignment of repeats** â€” near-smoking-gun for eye-guided self-copying, unambiguous null, uses positions already in the transliteration. Weakest: **#2 same-word by distance** â€” another MI/topic-decay restatement. #3 (labels vs running text) is genuinely novel: labels can't copy from a line above.

## Top 5 across all sets

1. **Set 6 #4 â€” vertical alignment of repeats.** Only test that could *directly* catch visual self-copying, the escape route the others leave open. Cheap, clean null.
2. **Set 5 #2 â€” words fitted to line space.** The single test where nonsense and fixed-content (language/cipher) predict opposite outcomes, so it actually forks the hypotheses.
3. **Set 2 #4 â€” scribe word-shape classifier** (close kin to Set 6 #5 and Set 4 #5). Separates per-scribe habit from one shared system â€” the sharpest framing of the nonsense-vs-system split.
4. **Set 4 #2 â€” section topicality clustering.** The best direct test of whether the text carries *meaning* at all, with the right common-word caveat.
5. **Set 1 #5 â€” minimal DFA of the lexicon.** Quantifies templatic morphology against language and surrogate baselines â€” the strongest structural measure of "word-manufacturing."

Note: the whole long-range-memory idea recurs in four sets (Set 4 #1, Set 5 #4, Set 6 #2); run it once, not four times. Set 3 adds nothing new.

*(~430 words)*

### Opus 5.5

**Set 1**
- Strongest: 4, the line-break letter-pair map. It aims at the line-edge habits and uses a proper shuffle as its baseline.
- Weakest: 3, reading forwards versus backwards. Text is about as predictable read either way, so any gap is small and has no agreed meaning.
- Flags: 2 repeats ideas found elsewhere.

**Set 2**
- Strongest: 2, the line-start letter given the letter that ended the line before. It is cheap and gives a clear number.
- Weakest: 1. The "cipher" comparison text is never defined, and its predictions point both ways.
- Flags: 5 is cut off mid-sentence. 4 treats "you can tell the scribe from the words" as proof of nonsense, but the two "dialects" (Currier A and B) and the page topics already explain that, so it is common knowledge. 3 duplicates Set 1 #2.

**Set 3**
- Strongest: 2, the network of which signs appear together, and only just.
- Weakest: 1 and 5, word lengths and Zipf ranks. These were measured decades ago.
- Flags: the whole set is vague and well known. No idea says what result would favour which kind of text.

**Set 4**
- Strongest: 2, words clustering by section, with the useful step of dropping the commonest words first.
- Weakest: 5, a smooth drift between the A and B dialects. A real language can drift as well, so a drift proves nothing.
- Flags: 2, 3 and 4 are largely published already.

**Set 5**
- Strongest: 2, whether words shrink to fit the space left on the line. It is the only idea in any set where cipher and nonsense predict opposite results.
- Weakest: 5, scribe versus subject. Scribe and section overlap so much that it may not give an answer, as the set itself admits.
- Flags: none. The cautions written into each idea are good.

**Set 6**
- Strongest: 4, whether repeated pieces sit straight above or below each other. It is cheap and has a clear baseline.
- Weakest: 1, words preferring a place in the line. Line-position effects are already known, and they do not separate copying from a cipher with layout rules.
- Flags: 1 is common knowledge.

**Set 7**
- Strongest: 1. A test that separates the effect of page topic from page order (a partial Mantel test) cleanly splits "shared subject" from "copied from nearby".
- Weakest: 4. It duplicates Set 6 #5, although its "compare within one dialect" step is worth keeping.
- Flags: 3 repeats ideas found elsewhere.

**Set 8**
- Strongest: 3, how predictable the next word is once words are folded into rough classes.
- Weakest: 2. It measures up to 50 words apart "within a line", but lines hold only about 10 words, and its "short-memory cipher" prediction is wrong.
- Flags: 1 fits a curve to each page, and pages are too short for that to be reliable.

**Top 5**
1. Set 6 #4, repeats lined up vertically. It is the sharpest test of the copy-and-change idea.
2. Set 5 #2, words fitted to the line. Cipher and nonsense predict opposite results.
3. Set 7 #1, topic versus page order. It is the most direct test of meaning against filler.
4. Set 5 #3, merging signs to bring back repeated phrases, fitted on half the pages and checked on the other half. It is the one direct test of a cipher with many spellings.
5. Set 6 #5, whether the word-boundary pattern carries over from one scribe to another, done within one dialect as Set 7 #4 suggests. A shared system and personal habits predict different results.

Runners-up: the labels tests (Set 6 #3 and Set 7 #2), and long-range memory measured within sections (Set 5 #4).

### Sonnet 5.5

**Per set**

- **Set 1.** Strongest is #4 (line-break pair map): it targets the line-start habit and has a clean permutation null. Weakest is #1 (length autocorrelation): the effect is small and the prediction is weak. #2 (burstiness) is common knowledge, since it's the classic Montemurro/Zanette result. #3 (forward-reverse entropy gap) is vague on what a "nonsense" result would look like.
- **Set 2.** Strongest is #2 (line-initial glyph given the previous line's last glyph): direct and testable. Weakest is #5: it is cut off mid-sentence, and a joined word having a near match proves little. #1 is vague about what counts as "cross-word entropy". #3 is common knowledge.
- **Set 3.** Strongest is #2 (glyph network), only because it's the least standard. Weakest is #5 (glyph frequency and rank). The whole set is generic, common knowledge and vague, with no controls or nulls. #1, #3, #4 and #5 are all textbook.
- **Set 4.** Strongest is #5 (A/B split as a smooth gradient versus two clusters), which is novel and falsifiable. Weakest is #4 (Heaps' law), which is common knowledge and already known. #1 (mutual information decay) is repeated in Sets 5â€“8. #3 (function words) is partly known.
- **Set 5.** Strongest is #3 (hill-climb merging of signs to restore repeats), because it attacks the verbose-cipher escape route and uses a held-out split. Weakest is #4, a repeat of the mutual-information test. #2 (line-end fitting) is strong, since cipher and nonsense predict opposite things.
- **Set 6.** Strongest is #4 (vertical alignment of repeats), a decisive test with an unambiguous null. Weakest is #5 (scribe transfer of the tie): scribe and section are confounded, and the same idea appears in Sets 2, 4, 7 and 8. #1 (line-position grammar) is partly known. #2 repeats the mutual-information test.
- **Set 7.** Strongest is #1 (partial Mantel: topic versus page distance), which separates meaning from copying. Weakest is #4 (tie by scribe), a repeat. #3 repeats the mutual-information test but is well specified.
- **Set 8.** Strongest is #5 (compression curves, word versus letter model). Weakest is #1 (per-page Zipf): it is vague and confounded by page length and hand. #2 repeats the mutual-information test. #4 repeats the scribe test.

**Top 5**

1. **Set 6 #4, vertical alignment of repeats.** It is the only test aimed squarely at visual self-copying, it needs only data already in the transliteration, and a clean negative would weaken the copying-nonsense family.
2. **Set 5 #3, merging signs to find hidden repeats.** It targets the many-spellings cipher, the one escape route the other tests don't touch. The held-out half and the shuffled control keep it honest.
3. **Set 7 #1, partial Mantel (section versus page distance).** It cleanly separates "pages share words because of subject" from "pages share words because they sit close together".
4. **Set 5 #2, words fitted to the space left on the line.** Cipher and nonsense predict opposite things here. It is cheap, and it needs a control on a real manuscript.
5. **Set 7 #3, mutual information decay starting at d=2.** Five sets proposed this test. Set 7's version is the best specified: it excludes the tie, is matched against fitted fakes, and compares slope and levelling-out point.

I'd add Set 1 #4 and Set 4 #5 as close runners-up. Skip Set 3 entirely.

### Fable 5

**Set 1.** Strongest: #5 (minimal DFA of the lexicon) â€” it turns "templatic words" into one measurable number with real controls. Weakest: #1 (length autocorrelation) â€” the predicted signal is tiny and all three hypotheses can produce near-zero r1, so most outcomes decide nothing.

**Set 2.** Strongest: #4 (scribe classifier on word shape) â€” above-chance prediction is a sharp, hard-to-explain-away signal. Weakest: #3 (recurrence intervals) â€” it's Set 1's burstiness idea restated, and Voynich burstiness is already well studied. #2 mostly re-measures the known line-start effect; #5 was cut off and its "small edit distance" criterion is weak, since in a templatic lexicon almost any string is within edit distance 1 of some word.

**Set 3.** Weakest set; every item (word-length distribution, Zipf rank-frequency, entropy, Markov fit) is 50-year-old common knowledge about the manuscript, and the "outcome" lines are circular ("if it matches language, it's language"). Least-bad: #2 (co-occurrence network), the only one not fully trodden â€” but "small-world â†’ language" is false (shuffled text is small-world too). None is flagged as novel or decisive.

**Set 4.** Strongest: #3 (function-word presence) â€” simple, and its negative result cleanly splits cipher types. Weakest: #4 (Heaps'/hapax) â€” already published for the Voynich; repeats common knowledge. #1 (MI decay) is good but also exists in the literature (Montemurro & Zanette), so it's replication, not news.

**Set 5.** Strongest: #2 (words fitted to remaining line space) â€” the only test anywhere here where nonsense and cipher predict *opposite* outcomes, and it's cheap. Weakest: #4 â€” duplicates Set 4 #1. #3 (sign-merging search) is clever but dangerous: hill-climbing on repeat count overfits; the held-out split it prescribes is mandatory, not optional.

**Set 6.** Strongest: #4 (vertical alignment of repeats) â€” unique prediction (only eye-guided copying makes it), unambiguous null, data already in the transliteration. Weakest: #2 â€” a third copy of the recurrence-distance idea. All five are testable; this is the best set.

**Top 5 overall**

1. **Set 6 #4, vertical alignment of repeats.** Only self-copying predicts column-aligned twins; a positive is near-decisive, a negative really hurts the copy-nonsense family.
2. **Set 5 #2, line-end word fitting.** The lone opposite-predictions test: fixed content can't shrink words to fit, a free generator can.
3. **Set 6 #3, labels vs running text.** Labels have nothing above them to copy; an independent attack on the same escape route, using data nobody else here touches.
4. **Set 2 #4, scribe classifier** (Set 6 #5 is the same idea; prefer #5's section-matching control). Personal word-shape idiolects would be strong nonsense evidence; indistinguishability is a real constraint.
5. **Set 1 #5, minimal DFA complexity.** The best single quantification of how template-like the lexicon is, with honest surrogate controls.

Common thread: the winners target where generation hypotheses *diverge* (layout freedom, copying geometry, hands), not aggregate statistics where language, cipher, and good nonsense all overlap.

### Fable 5.2

**Verdict:** Sets 5 and 6 are the best, Set 3 can be dropped, and I have not run any of these tests.

## Each set

**Set 1**
- Strongest: 2 (how clumped each word is). It has a clean shuffle baseline, and splitting by word family separates topic from copy-and-change.
- Weakest: 3 (forward against backward prediction). In theory a text is equally predictable in both directions, so any gap mostly reflects the model, not the text.
- Flags: 5 restates the well-known "words follow a slot template" finding. The "erratic" nonsense prediction in 4 cannot be tested.

**Set 2**
- Strongest: 5 (joining words across unsure spaces). It is the only one with a proper random-join control, but it tests the transcription more than the kind of text, and it is cut off mid-sentence.
- Weakest: 4 (guess the scribe from word shape). The two known "dialects" (Currier A and B) guarantee above-chance guessing, so the result proves nothing.
- Flags: 1 is vague, because "flatten or distort" fits any outcome. 3 repeats Set 1's idea 2 with less rigour.

**Set 3**
- Strongest: 4 (sign-to-sign prediction models), but only as the least bad.
- Weakest: 2 (network of signs). It gives no prediction that tells the three cases apart.
- Flags: all five are vague or common knowledge, with no baselines and no thresholds.

**Set 4**
- Strongest: 1 (how fast shared information fades with distance). It splits local generators from real content, though it has been published before.
- Weakest: 4 (vocabulary growth). A generator can match the curve easily, so it separates little.
- Flags: 2 is a known published result. In 5, "smooth drift means nonsense" does not follow, because a real language or scribe can drift too.

**Set 5**
- Strongest: 2 (are words fitted to the space left on the line). Nonsense and cipher predict opposite things.
- Weakest: 5 (scribe against subject). Scribe and section overlap too much, as the set admits.
- Flags: 4 duplicates Set 4's idea 1. In 3, a failed search is weak evidence, because the search may simply have missed the right merging.

**Set 6**
- Strongest: 4 (do repeats sit above each other). It has a clear baseline, is cheap, and aims straight at self-copying.
- Weakest: 1 (words preferring line positions). Line-position effects are already well documented, so it mostly confirms what is known.
- Flags: 5 has the same scribe and section overlap problem as Set 5's idea 5.

## Top 5 overall

1. **Set 6, idea 4: vertical alignment of repeats.** A positive result is near-proof of copying by eye, and a negative result really weakens that family.
2. **Set 5, idea 2: words fitted to line space.** It is the only test where cipher and nonsense predict opposite results. It needs the real-manuscript control, because scribes abbreviate at line ends.
3. **Set 6, idea 3: labels against running text.** Labels have nothing above them to copy from, so this is a natural experiment already in the data.
4. **Set 5, idea 1: do look-alike words behave alike.** It tests the copy-and-change mechanism directly. It must be compared against Latin, because inflected languages show some of this too.
5. **Set 6, idea 2: same-word chance by distance.** This is the most concrete of the three "memory reach" ideas. Add Set 5's fix of measuring within sections only.

Runner-up: Set 5, idea 3 (merging signs to bring back repeats). It is worth running only if the earlier many-spellings test left that route open.

### GPT-5

SET 1
- Strongest: 4 Across-line bigram suppression map — directly targets the “tie” with a clean, line-break–shuffle null; highly diagnostic of layout-bound rules vs language.
- Weakest: 1 Word-length alternation — effect is small, typology-dependent, and fragile to tokenization; low discriminative power.
- Flags: none; all are testable and specific.

SET 2
- Strongest: 2 Conditional probability of line-initial glyphs — quantifies a concrete line-start avoidance rule against a clear baseline; ties straight to the core “tie” puzzle.
- Weakest: 5 “Unsure space” edit-distance join — depends on subjective “unsure” annotations and an unclear decision rule; truncated and under-specified.
- Flags:
  - 1 N-gram entropy profile: testable but generic; high risk of confounds; overlaps with directionality/Markov tests elsewhere.
  - 3 Word recurrence intervals: largely duplicates “burstiness” (Set 1.2).
  - 5 As written, incomplete and operationally vague.

SET 3
- Strongest: 4 Markov chain modeling of glyph transitions — straightforward, calibratable, and exposes order/regularities with baselines.
- Weakest: 5 Frequency–rank distributions — Zipf-like curves are near-universal; offers little discrimination and repeats well-known facts.
- Flags:
  - 1 Word-length distribution: generic and long-known; weak diagnostic value.
  - 2 Glyph co-occurrence network: too vague (which metrics? what baselines?) to ensure interpretability.
  - 3 Entropy analysis: generic; needs precise contrasts to be meaningful.

SET 4
- Strongest: 1 Long-range mutual information decay — strong discriminator (power-law vs exponential); attacks the “local generator” class directly.
- Weakest: 2 Section/topicality clustering — easily confounded by illustrations/section labeling; inference to “meaning” is weak.
- Flags:
  - 2 Confounded by nontextual topical cues; limited evidential weight.
  - 4 Heaps’/hapax: widely known and often non-deciding; needs strong baselines to matter.

SET 5
- Strongest: 3 Merging signs to recover hidden repeats — incisive for many-spellings cipher; has a clear held-out control to prevent overfit.
- Weakest: 2 Fitting words to line space — heavily confounded by medieval justification/abbreviation practices; low specificity.
- Flags:
  - 1 “Lookalike words behave alike”: confounded by inflection; needs careful language controls (acknowledged).
  - 2 Strong scribal/formatting confounds reduce interpretability.
  - 4 Overlaps conceptually with long-range dependence tests (Sets 4.1/6.2) but still useful if carefully controlled.

SET 6
- Strongest: 4 Vertical alignment of repeats — near–smoking gun for self-copying; crisp within-page shuffle null and high specificity.
- Weakest: 1 Line-position grammar — line breaks are editorial; even with rewrap controls, effects can be ambiguous and bleed into layout habits.
- Flags:
  - 1 Interpretation confounds (line wrapping vs grammar).
  - 2 Same-word probability by distance overlaps with long-memory measures; still testable.
  - 5 Requires clean scribe attribution and section matching; feasible but data-hungry.

Top 5 ideas across all sets
1) Set 6.4 Vertical alignment of repeats — Highly specific to visual self-copying; a positive result decisively favors copy-generation over language/cipher.
2) Set 5.3 Merging signs to recover hidden repeats — Directly probes many-spellings cipher vs language/nonsense with a strong held-out validation; high discriminative value.
3) Set 1.4 Across-line bigram suppression map — Precisely quantifies line-bound rules (the “tie”); distinguishes layout-driven constraints from linguistic ones.
4) Set 1.3 Directionality asymmetry in character prediction — Robust, well-controlled test for genuine directionality; separates language/cipher from symmetric generators.
5) Set 6.5 Scribe transfer of the tie — Tests whether the boundary rule is system-level or a per-scribe habit; clean inference about production mechanism.

These five are targeted, operationally clear, and offer high signal-to-noise with strong nulls and controls, directly addressing the line-bound habits and the language/cipher vs generated-nonsense distinction.

### DeepSeek V3.1

Of course. Here is a concise, critical evaluation.

### **Evaluation of Each Set**

**SET 1**
*   **Strongest:** #1 (Word-length alternation). Directly tests a core linguistic feature (function/content word alternation) against robust null models.
*   **Weakest:** #5 (Finite-state complexity). Computationally heavy; results could be ambiguous (e.g., agglutinative languages might have simpler DFAs).
*   **Flag:** None. All are specific and testable.

**SET 2**
*   **Strongest:** #1 (N-Gram Entropy Profile). Elegantly targets the "tie" mystery by comparing within-word vs. cross-word predictability.
*   **Weakest:** #3 (Word Recurrence Intervals). Vague ("compare the shape"); burstiness is already a common test, making it less novel.
*   **Flag:** #5 is cut off and untestable as presented.

**SET 3**
*   **Strongest:** None. All are standard, low-resolution analyses that "just repeat common knowledge."
*   **Weakest:** All. They are vague ("resemble," "match," "unusually low") and lack specific null models or controls.
*   **Flag:** All. They are not novel and are too vague to be decisively testable.

**SET 4**
*   **Strongest:** #2 (Section/topicality clustering). A powerful test for meaning; a positive result would be very hard to explain as nonsense.
*   **Weakest:** #5 (Currier A/B split). The interpretation is ambiguous; a gradient could also be a topic shift in a real language.
*   **Flag:** None. All are well-defined and testable.

**SET 5**
*   **Strongest:** #3 (Merging signs for repeats). A brilliant, direct test for a verbose cipher that creates multiple spellings for the same plaintext word.
*   **Weakest:** #2 (Words fitted to space). Interpretation is confounded by scribal abbreviation in real languages, a major weakness.
*   **Flag:** None. All are novel and testable.

**SET 6**
*   **Strongest:** #4 (Vertical alignment of repeats). A near "smoking gun" test for visual copying; a clean result is highly interpretable.
*   **Weakest:** #1 (Line-position grammar). The control (rewrapping prose) is flawed, as real prose wrapped at VMs line lengths *would* show weak line-position effects.
*   **Flag:** None. All are excellent, targeted tests.

---

### **Top 5 Ideas Across All Sets**

1.  **Merging signs for repeats** (Set 5, #3). This is the most direct attack on the leading cipher theory (verbose substitution). A positive result would be monumental evidence for a cipher.
2.  **Vertical alignment of repeats** (Set 6, #4). The clearest test to rule in/out visual self-copying, a prime nonsense hypothesis. It's simple and unambiguous.
3.  **N-Gram Entropy Profile** (Set 2, #1). Excellently targets the fundamental "word tie" problem to distinguish between language and context-free generation.
4.  **Section/topicality clustering** (Set 4, #2). A strong test for semantic content. If rare words cluster by illustration topic, it's compelling evidence for meaning.
5.  **Word-length alternation** (Set 1, #1). A foundational, robust test for the presence of syntactic-level structure (language/cipher) vs. templatic generation (nonsense).

### Llama 3.3 70B

### Set 1 Analysis
- Strongest idea: **Finite-state word-template complexity (minimal DFA of the lexicon)**. This idea has the potential to distinguish between a language, a cipher, and nonsense by analyzing the complexity of word templates.
- Weakest idea: **Across-line bigram suppression map**. While this idea attempts to identify patterns across line breaks, it may be too specific and might not yield conclusive results due to the variability in scribe habits and manuscript layout.
- Flagged idea: **Directionality asymmetry in character prediction** could be flagged for being somewhat vague in its approach to distinguishing between language and cipher, as the outcome depends heavily on the specific models and controls used.

### Set 2 Analysis
- Strongest idea: **N-Gram Entropy Profile Comparison**. This approach systematically compares the entropy profiles of the Voynich manuscript with those of known languages and ciphers, providing a quantitative basis for differentiation.
- Weakest idea: **Analysis of "Unsure Space" Gaps via Minimum Edit Distance**. While interesting, this method might be too sensitive to the specific definition and handling of "unsure spaces," potentially leading to inconclusive results.
- Flagged idea: **Conditional Probability of Line-Initial Glyphs** could be seen as somewhat repetitive of common knowledge about scribe habits but does offer a quantifiable approach to analyzing these habits.

### Set 3 Analysis
- Strongest idea: **Glyph Co-Occurrence Network Analysis**. This method offers a novel approach by analyzing the network properties of glyph co-occurrences, which could reveal underlying structures indicative of language or cipher.
- Weakest idea: **Word Length Distribution Analysis**. Although useful, this analysis might be too general and not sufficiently discriminative among language, cipher, and nonsense.
- Flagged idea: **Entropy Analysis of Glyph Sequences** is somewhat vague and needs more specific controls and comparisons to known languages and ciphers to be effectively testable.

### Set 4 Analysis
- Strongest idea: **Long-range mutual information decay**. This approach can effectively distinguish between language (or its cipher) and local generators of nonsense by analyzing how predictability decreases with distance.
- Weakest idea: **Section/topicality clustering**. While insightful, this method's effectiveness depends on the clarity of section distinctions and the assumption that topics are consistently marked with specific words.
- Flagged idea: **Heaps' law and hapax share** is flagged for requiring careful control runs on known languages and generated texts to ensure the validity of its conclusions.

### Set 5 Analysis
- Strongest idea: **How far does memory reach?** This analysis of mutual information over distance can provide clear insights into whether the text exhibits long-range dependencies characteristic of language.
- Weakest idea: **Do words that look alike also behave alike?** While this approach is interesting, its applicability to distinguishing between language, cipher, and nonsense might be limited by the complexity of linguistic and cryptographic structures.
- Flagged idea: **Are words fitted to the space left on the line?** could be seen as somewhat specific to certain types of manuscripts and scribe practices, potentially limiting its general applicability.

### Set 6 Analysis
- Strongest idea: **Vertical alignment of repeats**. This method directly addresses the hypothesis of self-copying nonsense by examining the vertical alignment of repeated sequences, offering a clear and testable prediction.
- Weakest idea: **Line-position grammar**. Although useful, this analysis might yield results that are difficult to interpret without strong controls, given the variability in line lengths and scribe habits.
- Flagged idea: **Same-word probability by token distance** is a valuable approach but requires careful comparison with known languages and ciphers to establish a robust baseline for interpretation.

### Top 5 Ideas Across All Sets
1. **Finite-state word-template complexity (minimal DFA of the lexicon)** (Set 1) - Offers a systematic way to analyze word structure complexity.
2. **N-Gram Entropy Profile Comparison** (Set 2) - Provides a quantitative comparison with known languages and ciphers.
3. **Long-range mutual information decay** (Set 4) - Effectively distinguishes between language/cipher and local nonsense generators.
4. **Vertical alignment of repeats** (Set 6) - Directly tests the self-copying nonsense hypothesis.
5. **Glyph Co-Occurrence Network Analysis** (Set 3) - Reveals underlying structural properties of the text through network analysis.

These ideas are chosen for their potential to provide clear, quantitative distinctions between language, cipher, and nonsense, and for offering novel approaches to analyzing the Voynich manuscript's structure and composition.

### Llama 3.3 70B (first pass)

### Set A Analysis
- Strongest idea: **Directionality asymmetry in character prediction** (idea 3) - It effectively assesses whether the text exhibits directionality, a fundamental property of languages, making it a strong discriminator between language, cipher, and nonsense.
- Weakest idea: **Across-line bigram suppression map** (idea 4) - While insightful, its complexity and the need for specific classes of pairs (e.g., identical letters, "gallows" classes) might make it less straightforward to interpret and generalize.
- Flagged for vagueness/testability: None directly, but the interpretation of results in **Finite-state word-template complexity** (idea 5) could be nuanced and require careful consideration of what constitutes a "tight template family" and how it distinguishes between cipher and nonsense.

### Set B Analysis
- Strongest idea: **N-Gram Entropy Profile Comparison** (idea 1) - This approach offers a clear, computationally feasible method to distinguish between language, cipher, and nonsense based on how entropy changes across word boundaries, leveraging a fundamental linguistic property.
- Weakest idea: **Analysis of "Unsure Space" Gaps via Minimum Edit Distance** (idea 5) - While interesting, its applicability and interpretability might be limited by the assumption that unsure spaces can be consistently identified and that the minimum edit distance effectively captures lexical validity.
- Flagged for vagueness/testability: **Word Recurrence Interval Analysis** (idea 3) could be challenging to interpret without clear benchmarks for what constitutes "bursty recurrence intervals" in language versus cipher versus nonsense, requiring careful control experiments.

### Set C Analysis
- Strongest idea: **Entropy Analysis of Glyph Sequences** (idea 3) - Entropy is a well-understood measure that can effectively distinguish between structured and unstructured (or less structured) texts, making it a straightforward yet powerful tool.
- Weakest idea: **Comparative Analysis of Glyph Frequency and Rank** (idea 5) - While this can provide some insights, frequency and rank distributions can be influenced by numerous factors and might not offer clear distinctions between language, cipher, and nonsense without additional context.
- Flagged for vagueness/testability: **Glyph Co-Occurrence Network Analysis** (idea 2) could be considered somewhat vague without specific network metrics and benchmarks for language and nonsense, as the interpretation of network properties can vary widely depending on the context.

### Top 3 Ideas Across All Sets
1. **Directionality asymmetry in character prediction** (Set A) - It's a clear and direct test for a fundamental property of language, offering a strong basis for distinguishing between language, cipher, and nonsense.
2. **N-Gram Entropy Profile Comparison** (Set B) - This idea leverages a fundamental aspect of linguistic structure (entropy across word boundaries) in a computationally feasible way, making it a powerful discriminator.
3. **Entropy Analysis of Glyph Sequences** (Set C) - As a widely understood and applicable measure, entropy analysis can provide clear insights into the structuredness of the text, helping to differentiate between language, cipher, and nonsense.

These ideas are selected for their clarity, computational feasibility, and the fundamental linguistic properties they assess, making them strong candidates for testing the nature of the Voynich manuscript.

