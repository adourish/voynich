# Brainstorm round 5 — what cracked other documents, and does it help here

On 25 December 2026 we did something new: instead of asking the panel to think again, we first went and read how six
*other* hard documents were actually deciphered, and seeded all thirteen models with those methods. The question was not
"decode it" but "which of these techniques could tell us something, given what we already know". This was the second round
on the full panel of thirteen.

The methods we put in front of them: Linear B (Kober and Ventris — counting each sign by its place in the word, then a
consonant-by-vowel grid); the Rosetta Stone (Champollion — a bilingual text and a known name as a crib); the Copiale cipher
(Knight and others — assume several symbols per letter, then let a statistical attack pick the language); the Zodiac killer's
Z340 (a transposition search plus a look-alike-letter solver, scored for expected wording); an MIT method (map an unknown
script to a known *related* language through shared word-roots); and the entropy "is it language?" tests argued over for the
Indus script. We also gave them a closely related 2026 paper, Zhang and Sheng's calibrated tests on the Voynich, which found
that only a two-key nomenclator survives, and only in Arabic or Hebrew.

## What they agreed on

**Use the old techniques as tests, not as a decode.** Almost every model turned a decipherment method into a discriminator:
aim it at the structure we already see (the slots and the tie), run it on held-back pages, and score it against a
slot-grammar-plus-copying null — the same yardstick as all our other work. A method "works" only if something survives
beyond the repetitive word-stock and the thin copying we have already measured.

**Two front-runner techniques.** The panel split, but cleanly, between two:

- **Kober's grid (Linear B), aimed at our slots or the tie** — six models. Build a table of which front-tags go with which
  core-endings (through each gallows-hinge), and measure the information one slot carries about the next, or how much the
  *whole* previous word (not just its last sign) predicts the next word's first sign. Real grammar leaves alternation
  structure — the same stem taking a constrained, predictable set of endings — that beats an independent-slot generator on
  held-back pages. If the table collapses to the null, the slots are a template, not a language.
- **The Copiale homophonic attack, rebuilt as a verbose-cipher solver** — five models. Assume one letter maps to a
  multi-sign slot pattern (exactly the open hypothesis), restrict the languages to Arabic and Hebrew (the only ones Zhang
  and Sheng left standing), derive the key on half the pages and score held-out bits-per-word against two nulls: a
  copying generator and a pure slot-grammar. Validate the whole pipeline first on a synthetic verbose cipher laid over a
  copied, slot-structured carrier. The key must be stable across disjoint page sets; if it drifts page to page, the
  "signal" was the slot grammar.

(Two more models would port the Zodiac Z340 pipeline — search reading-orders and line-wise transpositions with the solver
*inside* the search, since every odd habit we have is line-bounded, scored against the slot-plus-copying synthetics.)

## Labels as a crib

A cautious, narrow yes — with one gate that everyone converged on. Plant labels are a dead end: the plant identifications
are themselves disputed, and verbose spelling can fit any short name. The **zodiac** pages are the one real chance, because
the twelve signs are an ordered, culturally fixed set. Set it up before looking: freeze the candidate name lists and
languages, learn a sign-to-sound map on half the labels, and predict the other half. Kill false matches with a permutation
null (beat 99% of shuffled drawing-to-label pairings and decoy name lists of the same lengths).

**The gate they agree makes or breaks it:** a map learned from the labels must then work on held-out *running text* — shift
its statistics toward the target language, and break the artificial tie and slot behaviour — or the label match is a
hallucination and is thrown out. Two models add a useful caution: the readable month words on the zodiac pages are a later
hand in Latin letters, not the Voynich script, so the anchor is the ordered signs, not those added words.

## The dead end

Near-unanimous: the **MIT neural cognate method** (twelve of thirteen). It needs a known *related* language to map word-roots
against, and the Voynich has none; letter-for-letter readings are already ruled out; and the method returns a confident
mapping for *any* input, including pure slot-grammar output, so it manufactures false positives with no way to fail. One
model instead named the Linear B grid as the risky one (the slots pre-sort signs, which could fake vowel-clustering — which
is exactly why the null must be the slot-grammar generator), and another added that Rao-style entropy tests are dead for
this question, since our own slot grammar already shows a non-language can pass them.

## Where this leaves us

Given how real documents fell, the panel still does not see a decode here — it sees two sharper discriminators (the Kober
grid on the tie, and an Arabic/Hebrew verbose-cipher solver), one narrow genuine decode-route (the zodiac labels, with the
held-out-text gate), and one method ruled out. It lands close to Zhang and Sheng: if anything survives, it is a two-key
nomenclator in Arabic or Hebrew, and that is where a cipher attack should point.

---

# Every model's answer in full


## Opus 4.8

**1. Best technique to port: Linear B positional analysis (Kober/Ventris), adapted as a slot-grid test.**

We already know Voynich words are slot-coded (front-tag Ã— gallows-hinge Ã— core-ending). Kober's method asks whether those slots behave like a phonology (a consonantÃ—vowel grid with shared alternations) or like a template filler. Exact test: split the corpus by Currier hand. For each slot position, tabulate every sign and its co-occurrence with signs in adjacent slots, building a positionÃ—position contingency table. Measure whether sign classes in one slot systematically alternate against classes in the next (Kober's "bridging" signs â€” a stem that takes a predictable set of endings). Null/control: shuffle sign choices within each slot independently, preserving marginal frequencies, and also run the planted word-class encoding from Zhang & Sheng. Real morphology shows alternation structure (the same stem reappearing with a constrained ending set, and endings that co-vary) that survives beyond what independent-slot shuffling and a word-class generator produce. If the slot-grammar explains all of it, the grid collapses to the null â€” that tells structured template, not language.

**2. Labels-as-crib: worth a narrow, pre-registered attempt, mostly to kill false matches.**

Set it up adversarially. Pick one closed, orderable set â€” the zodiac months (12, with known medieval name variants across Latin/German/Occitan). Pre-register before looking: the label-reading rule, the candidate language list, and a match score. The killer control is the permutation null â€” score the real drawingâ†”label alignment against all 11! mislabelings (star labels, plant labels similarly against shuffled plant IDs). A real crib must beat essentially every permutation, not just look plausible on one. Also require the same sound values, once assigned, to predict a *second* independent label set. Plant names are a dead crib (plant IDs are themselves disputed, so no ground truth); stars and months at least have fixed order. Expect failure, but a clean permutation null is the only thing that makes a near-match reportable rather than wishful.

**3. Dead end: MIT neural decipherment (Luo/Barzilay).**

It requires a known *related* language to map cognates against via minimum-cost flow. The Voynich has no established language family, no related script, and no confirmed sound values â€” so there is no anchor to flow toward. It would "converge" on whatever language you feed it, producing a confident false positive with no way to falsify. Non-specific by construction here.

---

## Opus 5.5

# Round 5 answer

## 1. Technique to port: Kober's "same stem, different endings" test, aimed at the tie

Linear B gave way once Kober showed that word endings changed in a pattern tied to grammar. We can ask the same question about our strongest signal, the tie between one word's last sign and the next word's first sign. Is the tie set by the boundary signs alone, or by which word comes before?

- **Split on:** Currier A and Currier B. Within each, use word pairs on the same line, not crossing a line end.
- **Measure:** how much the next word's first sign is predicted by (a) the last sign of the word before, and (b) the whole word before. Report the extra information (b) adds over (a), corrected for small counts.
- **Control 1:** a slot-grammar generator with the tie built in at the sign level only, matched to our slot and word frequencies. It also gets the line-start rule and copying from the line above at the observed rate (about 1.1â€“1.3x).
- **Control 2:** the same measure on our 28 ordinary texts, plus synthetic autokey and Bifid texts.
- **What would tell them apart:** real language should show clear extra information from the whole word, because grammar works on words. If whole words add nothing beyond the boundary sign, the tie is mechanical. That would point to a generator or a cipher that carries state from one sign to the next.

An autokey cipher whose key starts again at each line would also explain why the tie resets at line end. Build that cipher and check it against the line-start rule before anyone treats it as a candidate.

## 2. Labels as a crib: worth one small test, written down in advance

Most label attempts fail because there is too much freedom. Plant identifications are disputed, and a cipher with many spellings per letter can be made to fit almost any name.

The month names on the zodiac pages are not cribs. They were added later in Latin letters, and there is no Voynich text that runs alongside them.

**First, a check that needs no crib.** The pharmaceutical pages redraw plants from the herbal pages. Do drawings that match get labels that match more often than shuffled pairings do? If they don't, a crib attack has nothing to work on.

**If that check passes:**
- Freeze the transcription and the lists of candidate names first.
- Fix the mapping rule on half the labels, then predict the other half.
- The null is the same procedure on labels shuffled between drawings, and on labels made by the slot-grammar generator.
- Count a match only if it beats 99% of shuffles and still makes sense when applied to the running text.

## 3. Dead end: neural decipherment (Luo and Barzilay)

It needs a known related language, and it maps characters roughly one to one through shared word roots (cognates). We have no candidate related language. We have already ruled out simple one-sign-per-letter codes, and a cipher with many spellings per letter breaks the one-to-one mapping the method assumes. So it has nothing to learn from.

Rao-style entropy tests are also dead for this question. Our slot grammar already shows that a structured text that is not language can pass them.

---

## Sonnet 5.5

**1. Best technique to port: a Linear B-style grid test, aimed at the tie.**

Run it on the sign-ending â†’ next-word-opening link, since that is your strongest and oddest signal.

- **Split:** Currier A and B separately. Within each, train on half the pages and test on the held-back half. Never pool pages that sit close together.
- **Measure:** the mutual information (how much one thing tells you about another) between the ending of word n and each of these:
  - the front tag of word n+1,
  - the core of word n+1,
  - the front tag of word n+2, as a distance control.
- **Null:** resample each slot on its own from that page's slot frequencies, keeping line lengths. This keeps the slot grammar and the repetitive word-stock, and removes any link between slots.
- **Real structure looks like this:**
  - The mutual information stays above the null on the held-back pages, in the same direction and size.
  - It drops sharply from word n+1 to n+2.
  - It resets at line breaks.
  - The ending â†’ front-tag table forms a consistent grid, meaning endings group into classes that choose the same next tags. Test this by checking that the table has low rank (few independent patterns) on training pages and predicts held-back counts.
- **Result that kills it:** the effect vanishes under the null, or it is as strong at n+2 as at n+1. It would then be a by-product of copying from the line above plus the repetitive word-stock. Run the same test on the copy-simulated texts as a second control.

**2. Labels as a crib: weak, but cheap if tightly boxed.**

- **Problems:**
  - There are very few labels, and each is one to three words.
  - The plant identifications are disputed.
  - The readable month names on the zodiac pages are in a later hand, not the Voynich script, so they cannot be the crib.
  - Any short word can be matched to something in some language.
- **Safe setup:** don't search for readings. Test structure only.
  - Write down the hypothesis and the languages before looking.
  - Use the closed set of 12 zodiac signs, in their fixed order.
  - Prediction: if the labels are names, labels for related items should share endings, as the Latin months September to December share "-ber". Count shared endings across those four pages against 10,000 random four-page sets.
- **Ruling out a false match:**
  - Correct for the number of languages and word-lists you try.
  - Learn the mapping on half the labels and predict the other half.
  - Run the same match with fake label sets made of random words of the same lengths. If fake sets score as well, the match means nothing.

**3. Dead end: the MIT neural decipherment method.**

It needs a known related language whose words correspond to the unknown ones, and cognates (words with a shared origin) to link them. Here the language family is unknown, and the text may not be language at all. There is no bilingual text to check a mapping against. The method will always return some mapping, and nothing here can tell you whether it is right.

I'm not sure the Copiale-style solver is also a dead end. Your own and the external results show it finds nothing readable. The slot grammar also breaks the plain-language model it relies on.

---

## Fable 5

**1. Technique worth porting: the Copiale EM attack (#3), rebuilt with an honest null.**

Knight's attack assumed a homophonic cipher and let the statistics pick the plaintext language. Port it as a *verbose-cipher* solver (one plaintext letter â†’ a multi-sign slot pattern, which is exactly the open hypothesis), restricted to Arabic and Hebrew since Zhang & Sheng already excluded the rest for the surviving nomenclator model.

The exact test:
- **Split:** Currier B only; derive the key on half the B pages, score on held-back B pages. Repeat per quire to check key stability.
- **Measure:** held-out bits-per-word under the solver's best key, versus the same measure under two controls.
- **Null/controls:** (a) a Timm-Schinner self-citation generator fitted to the same pages (copying + repetitive word-stock), (b) a pure slot-grammar generator with matched word frequencies. Validate the whole pipeline first on synthetic verbose ciphers *laid over* a copied, slot-structured carrier â€” the Copiale team's validation step, but with our confounds built in.
- **Decisive result:** the solver compresses held-out Voynich meaningfully better than both nulls *and* recovers the same key on disjoint page sets. If the key drifts page to page, the "signal" is the slot grammar, not a cipher.

**2. Labels-as-crib: yes, but only the zodiac medallions, and pre-registered.** The twelve month names are the one place we have Champollion-style cartouches: a known, *ordered* list sitting next to the text. Setup to kill false matches: fix the candidate name lists (Latin, Romance, Arabic, Hebrew month/star names from period sources) before looking at any label; require one single mapping to explain k labels jointly, never one at a time; compute significance by permuting label-to-drawing assignments and by scoring decoy name lists with matched length distribution; derive on half the labels, confirm on the held-out half. Plant labels are weaker â€” the plant identifications themselves are guesses, so the crib is soft before you start. I'd spend effort on zodiac first, plants only if zodiac shows anything.

**3. Dead end: MIT neural decipherment (#5).** It needs a known related language supplying cognates â€” a genuine genetic relative, not just a candidate plaintext. Voynichese matches no script family, and our own results (letter-for-letter language ruled out ~19/20) say the surface text is not a lightly-disguised relative of anything. With no cognate signal, minimum-cost flow has nothing to align; it would return a mapping anyway, which makes it worse than useless â€” it manufactures confident noise.

---

## Fable 5.2

**1. Port Kober's grid (Linear B), as a held-out stem-by-ending test.**

- **Split:** Currier A and B separately; fit on half the pages, test on the held-back half. Cut each word into stem (front-tag + hinge) and core-ending.
- **Measure (a):** whether stems fall into classes that take only some endings. Fit the classes on the training pages, then score how well they predict which stem + ending pairs appear on the held-back pages.
- **Measure (b):** whether a stem's ending depends on the ending of a word two or three places away, after removing the known last-sign to first-sign tie.
- **Null:** a slot-grammar generator with the same slot frequencies, the same boundary tie and the same copy-from-the-line-above rate.
- **Controls:** Latin and Italian; a Timm-Schinner copying text; a verbose cipher of Latin that also copies.
- **Reading the result:** real structure means the Voynich and the Latin-based controls beat the null on both measures and the copying text does not. If the copying text also passes, the test cannot tell the cases apart and we say so. If the Voynich fails (b), the endings are filled freely by slot and are not grammar.

**2. Labels: worth one pre-registered attempt, expected to fail.**

Start with a test that needs no decoding. Does a label recur in the running text of its own page more than on other pages? The null is the same count with labels shuffled between pages of the same section. If the answer is no, the labels do not refer to anything and we stop.

If yes, use only the zodiac pages. The twelve month identities are certain, while the plant identifications are disputed and give too much freedom.

- Fix the name lists and candidate languages before looking.
- Fit a sign-to-sound mapping on half the labels and predict the other half.
- Run the same pipeline on shuffled drawing identities and on decoy name lists of matched length.
- Accept a match only if the real score beats 99% of shuffles, after counting every language and list tried.

One caution: labels follow the same slot grammar as the text and many share one opening sign. That is odd for freely spelled names.

**3. Dead end: the MIT cognate method (Luo/Barzilay).**

It needs a known related language and a roughly letter-to-letter mapping between cognates. We have no candidate language, and letter-for-letter readings already failed on about 19 of 20 held-back pages.

Its matching step also returns a best mapping for any input, including pure slot-grammar output. With many candidate languages and no null that can fail, a "hit" would tell us nothing.

---

## GPT-5

1) Port Copiale-style EM, but compare models via MDL with an explicit “channel” for Voynich quirks. Exact test:
- Split: Use EVA (and v101 as a robustness check). Stratify by Currier A/B and quires; 5-fold CV at the page level with whole lines preserved.
- Models to fit:
  A) Language+channel: homophonic/verbose substitution from plaintext letters to glyph-sequences; trigram LM for candidate languages (Latin, Middle High German, Middle English, Occitan, Italian, Hebrew, Arabic), plus a channel with: (i) word-copy from prior 2 lines with distance-decay tuned to the observed 1.1–1.3x; (ii) slot-shape perturbations (front-tag/gallows/end) and the inter-word “tie” as a state; (iii) line-start avoidance.
  B) Null 1: slot-HMM generator (front-tag × hinge × core) with inter-word tie and line-start avoidance + light copying (Timm–Schinner style), but no latent plaintext.
  C) Null 2: two-key nomenclator (as in Zhang & Sheng), with class words and fillers.
  D) Null 3: shape-preserving shuffles (permute tokens within shape classes; keep line structure).
- Measure: Held-out cross-entropy and total MDL (model + data) per token; language ID posterior; stability across Currier A/B.
- Decision: Language+channel must beat the best null by ≥0.05–0.10 bits/token on all folds and both hands, and generalize a single learned code across held-out pages. Failure to clear this consistently implies the observed structure is explained by slot-grammar + copying without plaintext.

2) Labels-as-crib: Worth trying, but only with strict controls to kill false matches.
- Target: Zodiac folios and star labels (finite, historically catalogable name sets). Build multilingual lexica (Latin/vernacular constellation/month names, medieval variants), pruned and pre-registered.
- Mapping class: same homophonic/verbose channel as above but restricted (max k spellings/letter; expansion ≤2.0×; global across folios).
- Protocol: Train mapping on half the labels of 2 zodiac folios; preregister all choices. Test whether the learned map decodes the held-out labels on other zodiac folios to the correct name set with top-1 or top-3 match significantly above: (i) permuted label lists, (ii) wrong-constellation decoys, (iii) plant-label pages. Require replication across Currier A/B and persistence when swapping EVA/v101. Report Bayes factors and FDR. If success vanishes under any control, call it a false match.

3) Dead end: MIT neural decipherment via cognates. It requires a known related language and shared cognate structure across comparable corpora; Voynich offers no candidate relative, its word-formation is dominated by slot-grammar and line-state effects, and labels are too sparse/noisy for cognate graphs. The method will either fail to converge or “succeed” on spurious slot patterns—non-informative here.

---

## DeepSeek V3.1

1. **Technique to port: Linear B’s positional sign clustering and grid construction.**  
   Given the Voynich’s rigid slot-structure (front-tag × gallows-hinge × core-ending), we should treat each slot as a distinct positional context. Split words into their three slots (or finer if sub-slots exist). For each sign, measure its frequency per slot. Signs clustering strongly in one slot (e.g., front-tag) may indicate functional classes (like vowels or consonants in Linear B). The null is random sign distribution across slots; a result showing strong positional biases (e.g., certain signs only in gallows-hinge) would reveal grammatical or phonetic structure beyond the known repetitive vocabulary. This directly tests whether the slot-code masks a linguistic system.

2. **Labels-as-crib: Dead end with current evidence.**  
   Labels are short (often 1-2 words), non-unique, and may be descriptive (not names) or even non-linguistic markers. A false match is likely due to the high repetition of common Voynich words (e.g., "qokey" appears in many plant labels). To rule out false matches, any crib attempt must: (a) Use only labels with unique, identifiable features (e.g., a plant with distinct morphology tied to a specific name in multiple herbals); (b) Require the same candidate plaintext word to appear consistently across all instances of that label; (c) Show that the candidate word is rare in the Voynich (not a high-frequency term). Current tests show no such consistency—e.g., the same plant often has different labels. Without a bilingual anchor or unique names, this is prone to chance matches.

3. **Dead end: MIT neural decipherment via cognates.**  
   This requires a known related language to map characters through cognate structure. The Voynich has no established related language or script. Attempts to link it to European, Semitic, or Asian languages have failed statistically. Without a candidate language for cognate alignment, the method has no input and would force spurious matches. The technique is designed for cases like Ugaritic (related to Hebrew), not isolated scripts. The Voynich’s lack of bilingual text or clear genealogical ties makes this inapplicable.

---

## DeepSeek R1

### 1. Technique Worth Porting: Copiale Homophonic Attack (with Slot Constraints)  
**Test Design**: Adapt the Copiale cipher's EM statistical attack (technique 3) but incorporate Voynich-specific slot grammar.  
- **Split on**: Word slots (front-tag, gallows-hinge, core-ending) and the "tie" constraint (last sign → first sign of next word).  
- **Measure**: Likelihood of slot mappings under a homophonic cipher model, using a language model (e.g., medieval Latin/German) and the observed "copy from above" signal (1.1–1.3x baseline).  
- **Null/Control**: Synthetic texts mimicking Voynich's slot structure, repetitive vocabulary, and line-start habit but with randomized slot mappings.  
- **Decisive Result**: If the EM algorithm converges to a slot mapping that yields statistically significant n-gram coherence *and* respects the tie/line-copying signal—exceeding the synthetic null by >3σ—it suggests a verbose cipher. Failure (no convergence or null-matching) implies structured nonsense amplified by copying.  

### 2. Labels-as-Crib: Dead End with Caveats  
**Why Attempt?** Labels are the only crib candidates, but success is unlikely:  
- **Setup for Safety**: Use only *uniquely identifiable* labels (e.g., zodiac months like "Pisces" or "Aries") across multiple folios. Require:  
  - Consistent decryption of the *same* label in all occurrences.  
  - Cross-validation: Deciphered labels must form coherent semantic clusters (e.g., plant names match herbal sections) and align with medieval lexicons.  
- **False-Match Rule-Out**: Reject any solution where deciphered labels:  
  - Fail frequency tests (e.g., "Taurus" shouldn’t appear in plant sections).  
  - Don’t propagate to adjacent text via the same cipher rules.  
- **Why Dead End?** Zhang & Sheng (2026) show Voynich resists even two-key nomenclators; labels are sparse, ambiguous (e.g., plant drawings are stylized), and may be ciphertext themselves. Prior crib attempts (e.g., Latin plant names) produced gibberish.  

### 3. Dead-End Technique: Linear B Positional Grid (Kober/Ventris)  
**Reason for Failure**: Relies on identifying vowels via sign clustering at word-start/end—but Voynich’s rigid slot structure invalidates this.  
- **Specific Flaw**: Voynich words are *pre-segmented* into slots (e.g., gallows signs only in "hinge" position). This artificially concentrates signs in fixed slots, mimicking vowel clustering without linguistic meaning.  
- **Contradictory Evidence**: The slot grammar’s "tie" (last→first sign constraint) is stronger than any real language (Currier B) and resets at line breaks. This stateful behavior disrupts positional vowel-consonant grids, which assume stable word-internal phonotactics.  
- **Outcome**: Grids would reflect slot artifacts, not language. Tests on held-back pages already rule out plain-language models, and slot-driven signs would yield false "vowel" clusters.  

**Word count**: 398

---

## Llama 3.3 70B

**Task 1: Technique to port**
The most promising technique to apply to the Voynich manuscript is the homophonic cipher analysis with an EM statistical attack, similar to the Copiale cipher method (Knight et al.). To implement this, I would:
* Split the text into individual words and measure the frequency of each symbol in different positions (e.g., word-start, word-end, and core).
* Use an n-gram language model to analyze the symbol patterns and identify potential homophonic substitutions.
* Run an EM algorithm to estimate the parameters of the homophonic cipher, using a null model that assumes a random distribution of symbols.
* Evaluate the output using metrics such as perplexity or likelihood, and compare it to the null model. A significant difference would indicate the presence of a real structure.

**Task 2: Labels-as-crib route**
A real attempt on the drawing labels is worth exploring, but with caution. To set it up, I would:
* Select a subset of labels with clear and distinct symbols, such as plant or star names.
* Compare the symbol frequencies and patterns in these labels to those in the main text, using statistical methods (e.g., chi-squared test) to identify potential correlations.
* To rule out false matches, I would use a control set of random symbols or labels from other manuscripts, and evaluate the statistical significance of the findings.
* If a significant correlation is found, I would attempt to decipher the label text using the identified patterns and symbols, and verify the results using independent methods.

**Task 3: Dead end**
The MIT neural decipherment method (Luo/Barzilay) is a dead end for the Voynich manuscript. The reason is that this method requires a known related language to map characters between the unknown script and the known language. Since the Voynich manuscript does not have a clear linguistic or cultural connection to any known language, this method is unlikely to be effective. Additionally, the lack of bilingual text or a confirmed crib makes it difficult to establish a reliable mapping between the Voynich script and a known language.

---

## Grok 4.7

1. Port the Zodiac pipeline, but search line-synchronous transforms, not English wordlists. The unexplained facts — the word-boundary tie, its reset at line end, line-start avoidance of the glyph above, and the thin vertical-copy signal — are all line-bounded. One-key homophonic solving has already lost to copying; Z340’s lesson is that the solver works only once reading order is inside the search.

Split Currier A and B. Use running text only. Hold out whole pages so vertical neighbors stay intact. Pre-register a small key list: as-written, column and diagonal reads, line reversal, and Playfair/Bifid/autokey with state forced to reset at line start, plus the same ciphers with state carried across lines. Score each key by held-out n-gram likelihood under Arabic and Hebrew only — the only languages the 2026 calibration left open — and, separately, by a vertical-copy likelihood. Null: synthetic pages from the slot grammar, the empirical word stock, and a copy kernel matched to the observed 1.1–1.3× distance-fading signal, same lineation; run the identical search. A hit is a key whose held-out gain over the copy model sits outside that synthetic distribution and that wins on the manuscript but not on the synthetics. The cross-line state control must lose on the manuscript if the line reset is real. A readable-looking string is not a result. If the best key also wins on the synthetics, publish the failure.

2. Plant labels are a dead end as cribs: species IDs are disputed, labels are short, and verbose spelling gives every short label a match. Zodiac months are worth one pre-registered attempt, because the cycle is ordered and some months repeat across folios. Freeze the name lists first. Learn a symbol map on a subset of months; score only held-out months and the same month on another folio, map frozen. Rotate the month assignment as the null, and apply the frozen map to plant labels, which must not score as month names. If a match needs the map refit per label, it is false. One failure retires the crib.

3. Luo and Barzilay’s cognate minimum-cost flow cannot work here. It needs a known related language. None is known, there is no bilingual, and an unconstrained alignment will always return a nearest language — an artifact of the cost function, not evidence.

---

## Mistral Large

### **1. Most Promising Technique: Porting the *Copiale Cipher* EM Homophonic Solver with Slot-Aware Constraints**
**Exact Test:**
- **Split:** Treat the Voynich’s *slot-code* structure (front-tag × gallows-hinge × core-ending) as a *positional homophonic cipher*. Assume each slot maps to a *distribution* of plaintext letters (e.g., front-tags = initial consonants, core-endings = vowels/suffixes).
- **Measure:** Run an Expectation-Maximization (EM) attack with:
  - A *slot-aware n-gram model* (e.g., 3-grams constrained by slot boundaries).
  - A *language model* over 40+ candidate languages (prioritizing Hebrew/Arabic per Zhang & Sheng’s two-key nomenclator survival).
  - A *copying penalty*: downweight solutions where adjacent lines share >1.3× the null copying rate (to filter repetitive vocabulary).
- **Null/Control:** Compare against a *slot-shuffled* Voynich (randomly permute signs *within* each slot) and a *synthetic homophonic cipher* of known text (e.g., Latin) with matching slot structure.
- **Result:** A *readable output* (e.g., >5% of words matching a candidate language’s lexicon) would suggest a homophonic cipher; *no improvement over null* would confirm the slot-grammar is either non-linguistic or a more complex cipher (e.g., autokey).

---

### **2. Labels-as-Crib: Worth a Controlled Attempt**
**Setup for Falsifiability:**
- **Target:** Zodiac labels (e.g., "Aries," "Taurus")—short, culturally stable, and adjacent to consistent drawings.
- **Method:**
  1. **Generate candidate mappings:** For each label, list all possible phonetic/orthographic matches in candidate languages (e.g., Hebrew *ṭaleh* for "Aries").
  2. **Test for *systematicity*:**
     - If labels are cribs, their slot patterns should *predict* other words in the same section (e.g., "Aries"’s front-tag should recur in words near Aries drawings).
     - Use a *Fisher exact test* to check if label slot-patterns co-occur with other words more than chance (null: random slot assignments).
  3. **Negative control:** Apply the same test to *non-zodiac* labels (e.g., plant names). If zodiac labels show no stronger signal, the crib is false.
- **Why it might fail:** Labels could be *semantic* (e.g., "plant with red flowers") or *misaligned* (e.g., a ciphertext label maps to a *description*, not a name). The test rules this out by requiring *slot-pattern consistency*.

---

### **3. Dead End: MIT Neural Decipherment (Cognate Mapping)**
**Why It Fails:**
- **No known related language:** The method requires a *cognate-rich* donor language (e.g., Ugaritic → Hebrew). The Voynich’s slot-grammar and copying signal are *unlike* any known script family. Even if Hebrew/Arabic are candidates, their cognate structures (triconsonantal roots, templatic morphology) don’t align with the Voynich’s *positional slots*.
- **Slot-grammar breaks cognates:** Cognate mapping assumes *linear* character correspondences (e.g., Latin *pater* → Spanish *padre*). The Voynich’s *front-tag/gallows/core* structure would force cognates to split across slots, violating the method’s core assumption of *local* character mappings.
- **Controlled tests already exclude it:** Zhang & Sheng’s work shows that *no* single-key cipher (including cognate-based ones) survives; the Voynich’s statistics are closer to a *two-key nomenclator* or *word-class encoding*, neither of which fits the MIT approach.

---

## Qwen3 235B

1. **Technique to port: Homophonic + transposition search (Zodiac Z340 method, adapted).**  
   *Exact test:* Treat the Voynich as a homophonic cipher with a possible line-wise transposition. Split the text by Currier hand (A/B), then by line. For each hand, generate candidate transpositions: (a) reverse line order; (b) shift lines by 1±n; (c) apply a columnar read-off assuming a grid width (8–15 words). For each, run a homophonic solver using a 3-gram model over Latin, Arabic, Hebrew, and proto-Romance (based on Zhang & Sheng’s surviving candidates), allowing 2–5 symbols per plaintext letter. Score outputs by: (i) n-gram likelihood, (ii) match to slot-code constraints (e.g., does the cipher preserve front-tag/gallows/core patterns?), and (iii) *new* word-link entropy — if real structure exists beyond repetition, it should rise above the "copy-from-above" baseline (~1.3x null). A result where multiple transpositions yield coherent, non-trivial plaintext fragments *and* exceed the copy-signal in predictiveness would suggest real enciphered language. Null: shuffle line order synthetically in real texts and confirm solver fails.

2. **Labels-as-crib: Not worth a major attempt.**  
   The drawings lack unambiguous referents: no plant matches a known species with certainty, zodiac labels have no clear astronomical alignment, and star charts don’t map known constellations. Any match (e.g., “Taurus” in Latin) risks *apophenia* — we can always force a phonetic or symbolic fit. To rule out false matches, we’d need: (a) a label tied to a unique visual (e.g., a named star with a recorded position in 1400); (b) a consistent cipher mapping across multiple such labels; (c) confirmation in non-label text. None exist. Without independent validation, this route produces untestable claims. Current evidence (no bilingual section, no repeated label patterns) suggests labels are part of the same system, not external anchors.

3. **Dead end: MIT neural cognate mapping (Luo/Barzilay).**  
   This requires a *known related language* and cognate pairs. The Voynich shows no demonstrable relation to any known language family — no shared morphology, no detectable cognates, and Zhang & Sheng show no solver recovers readable output in Romance, Germanic, or Semitic. Without a confirmed linguistic ancestor or sister text, the method has no anchor. It assumes phylogenetic structure, which the manuscript may lack entirely. Even if it’s encoded Latin, the slot-code and copying distort cognate signals beyond recovery. This technique cannot work without a proven language family link — which we do not have, and may never get.

---

## Gemini 3.1 Pro

**1. PORTED TECHNIQUE: Kober’s Grid (Linear B)**
Given the Voynich’s strict "slot-code" structure (front-tag x gallows-hinge x core-ending), Alice Kober’s positional grid method for Linear B is the most logical fit. Instead of assuming sound values, we test for grammatical inflection or polyalphabetic state. 
*   **Exact Test:** Build a co-occurrence matrix. Rows are front-tags; Columns are core-endings; Cells are the frequencies of specific gallows-hinges connecting them. 
*   **Measure:** Calculate the Mutual Information (MI) between front-tags and core-endings, controlling for the hinge. 
*   **Null/Control:** A synthetic Voynich text generated purely from the observed baseline slot-grammar, where tags, hinges, and endings are selected independently based on their baseline frequencies, plus the "copying" signal.
*   **Resulting Tell:** If the Voynich matrix reveals strict, mutually exclusive clusters (e.g., Tag A *never* pairs with Core B unless Hinge C is present) that significantly beat the null’s MI, it implies morphological agreement (like verb conjugations) or a stateful cipher. If the matrix smoothly matches the null, the text is a hollow slot-machine generating structured nonsense.

**2. LABELS-AS-CRIB: Worth it, but strictly constrained**
Medieval plant names vary too wildly to be reliable cribs, but the Zodiac labels (months/signs) are finite and culturally rigid. Given that only a two-key nomenclator (potentially Hebrew/Arabic) survived recent tests, this is worth a highly restricted attack.
*   **Setup:** Use a Copiale-style Expectation-Maximization (EM) algorithm to force-map the Zodiac labels to known Medieval Latin, Occitan, Hebrew, and Arabic astrological terms, allowing for homophonic (verbose) substitution. 
*   **False-Match Rejection:** A short crib can *always* be statistically overfit. To rule out a hallucination, any decipherment key generated by the Zodiac labels must be applied to a held-out page of the main text. If the main text’s output does not immediately shift its conditional entropy into the range of the target language (breaking the Voynich's artificial line-tie and slot-code behaviors), the label match is a false positive and must be discarded. 

**3. DEAD END: MIT Neural Decipherment (Cognate Mapping)**
The Luo/Barzilay neural cognate mapping is a definitive dead end for the Voynich. This model relies on mapping characters and morphological footprints between an unknown script and a *known related language*. We already know the Voynich’s extreme slot-code morphology, low word-pair line-sharing, and line-bound "ties" do not match the character distribution of *any* natural language (plain letter-for-letter is ruled out). Because the physical layout of the page (line starts/ends) dictates the character choices, any algorithm relying on natural linguistic cognate structures will simply hallucinate a mapping out of the noise.

---

# Sources: how the other documents were cracked

These are the outside methods this round was seeded with. Links are to the sources we read; summaries are ours.

- **Linear B** (Kober, Ventris, Chadwick): positional sign counts and a consonant-by-vowel grid.
  [Wikipedia](https://en.wikipedia.org/wiki/Linear_B), [decipherment notes](https://math.ucsd.edu/~crypto/Projects/ElizabethSmit/decipherment.html).
- **Egyptian hieroglyphs / Rosetta Stone** (Young, Champollion): a bilingual text and royal-name cribs in cartouches.
  [Wikipedia](https://en.wikipedia.org/wiki/Decipherment_of_Egyptian_hieroglyphs).
- **Copiale cipher** (Knight, Megyesi, Schaefer, 2011): a homophonic cipher broken by a statistical attack that also
  identifies the language. [Wikipedia](https://en.wikipedia.org/wiki/Copiale_cipher), [paper](https://aclanthology.org/www.mt-archive.info/10/BUCC-2011-Knight-2.pdf).
- **Zodiac Z340** (Oranchak, Blake, Van Eycke, 2020): a transposition search plus a homophonic solver, scored for expected
  wording. [Wolfram blog](https://blog.wolfram.com/2021/03/24/the-solution-of-the-zodiac-killers-340-character-cipher/).
- **Neural decipherment of lost languages** (Luo, Cao, Barzilay, 2019): map an unknown script to a *related* known language
  through cognates. [arXiv:1906.06718](https://arxiv.org/abs/1906.06718).
- **Entropy "is it language?" tests** (Rao et al. 2009, and the Sproat critique): [PubMed](https://pubmed.ncbi.nlm.nih.gov/19389998/).
- **Closely related, on the Voynich itself** — Zhang and Sheng (2026), *Can Statistics Tell Whether an Undeciphered Text Is
  Language? Calibrated Tests on the Voynich Manuscript*: [arXiv:2610.34499](https://arxiv.org/abs/2610.34499). Calibrates
  tests on texts whose answer is known; finds only a two-key nomenclator survives, and only in Arabic or Hebrew.
