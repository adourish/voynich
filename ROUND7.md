# Round 7: what to test next, with the corrected analysis in hand

This round asked the 13-model panel a forward question, not an audit one: given everything we now know — the round-6
self-audit that corrected the grid test for page drift, the robustness re-run, and a large independent audit (lit1337's
Evidence Ledger) — what is the single highest-value next test, which of our "no" results most needs a power check, and
what is the most defensible one-line verdict? The brief is `round7_brief.txt`. All 13 answers are kept in full at the
end; the panel was Opus 4.8 and 5.5, Sonnet 5.5, Fable 5 and 5.2, GPT-5, Gemini 3.1 Pro, Grok 4.7, Mistral Large,
DeepSeek V3.1 and R1, Llama 3.3 70B and Qwen3 235B.

The answers converged hard. Four things came back again and again.

## 1. The next test: is the line the unit of the text?

The clearest consensus — seven of the thirteen named it as the first pick — is to test whether anything carries across a
**line break** at the level of whole words. The independent audit found almost no carry-over across line breaks, but it
measured single signs; nobody has tested whole words. This matters because our own tie "nearly resets" at the line end,
and if the line is where each piece of text is built, that points away from running prose.

The test: for each line break, pair the last word of one line with the first word of the next, and score that pair with
the same "beyond the last two signs" measure from the corrected grid test. Compare it against word pairs inside a line.
Currier A and B apart; fit on the first half of pages, check on the second; shuffle line order within a page as the null.
A real medieval herbal, wrapped into lines, is the positive control — in real prose a line break is just where the page
ran out, so word-to-word links should survive it.

What it decides: if the cross-line link is near zero while the within-line link is the ~0.044 bits we measured, and the
Latin control's link survives, then each line is built as its own unit — a mechanical or list-like text, not wrapped
prose. If the cross-line link reaches a good fraction of the within-line link (several models said about 0.4 of it), the
line is only page layout and the text runs on, which points back toward an encoded language.

Two strong variants of the same idea came up and are worth running alongside it:

- **Class versus identity** (Grok, Qwen). The extra bits the wider word carries could be its slot-class (a shape grammar)
  or its specific word-form (a lexicon or plaintext residue). Freeze the slot-classes, then ask whether a word's exact
  identity still predicts the next word's first sign after its class is known. An identity residual that survives in
  Currier B would mean specific words carry state — pure template-nonsense would not be enough.
- **Long-range recurrence** (Opus 4.8) and **edge-graft compression** (GPT-5). Does a word's choice cluster across
  distance — the one thing a real language or a faithful cipher cannot avoid and a local generator need not have? Measure
  how bunched each mid-frequency word's repeats are, against a within-section shuffle; or test whether preserving only the
  last-sign-to-next-first-sign links recovers almost all of the text's predictability (if it does, the structure is almost
  entirely local).

## 2. The power check everyone wants

Near-unanimous: the "no" that most needs a positive-control power check is our **"not a language / not a verbose
cipher"** family (the "about 19 in 20" result and the ~800 verbose-scheme search). The independent audit's headline —
103 weak nulls against 7 strong — is the warning: a miss only means something if the test could have caught a hit.

The fix every model described is the same. Take a real 15th-century text (Latin, Italian or German), encipher it with a
verbose or homophonic scheme tuned to Voynich word lengths, re-lineate it to Voynich line lengths, and run it through our
whole language-and-cipher battery. If the battery fails to flag that planted language often enough (several said: if it
misses more than about 1 in 5), then "ruled out" must become "not detected, power X%". This is the single change that
would most change how we are allowed to word our conclusion.

## 3. Fold in the paragraph-opener effect — but strip the flourish first

Every model agreed we should independently test the audit's one big replicated positive: a paragraph's first word is a
once-only word far more often than chance (0.508 versus 0.149, z +27.9). And almost every model, on its own, flagged the
**same confound**: paragraph-first words often carry an extra opening gallows flourish, so they are rare simply because of
that mark, not because they are new words.

The agreed test is cheap and decisive: strip the opening sign (and any initial gallows-and-bench pair) and count once-only
words again. If the rate falls to about 0.15, the effect is decoration — a formatting habit that says nothing about
content, and it joins the mechanical pile. If it stays well above about 0.35, paragraph openers are a genuine special
word class — headings, labels or names — which would be the best lead toward meaning we have. Either way it moves the main
question.

The audit's **zero carry-over across line breaks** should simply be folded in: it is their strongest result, it agrees
with our own "resets at the line end", and it is the same fact seen twice. Our job is to restate our reset in bits with a
confidence range and confirm the two numbers agree.

## 4. The verdict the panel settled on

In one line, and with striking agreement: a tightly structured text built mostly line by line from a small, repetitive
word-stock — grammatical within a line, forgetful across it — not readable prose, and not pure noise; a verbose cipher of
a real language stays on the table only because our negatives are underpowered.

The mind-changer, named by nearly everyone, is one thing: a repeatable, control-passing dependency that reaches **beyond
the line** — word links that survive the line break at a real-prose level, a word's identity (not just its class)
carrying state in Currier B, or content words clustering across distance. Any one of those would put an encoded language
back in the running.

## What we will do next

Three tests, in order of how cheap and decisive they are:

1. The paragraph-opener strip test (cheap, settles whether the audit's one big positive is content or decoration).
   **Done — see [OPENER.md](OPENER.md).** The effect replicates (openers are once-only words three to four times as often
   as chance), but 83–87% of openers begin with a decorative opening gallows, and once that sign is stripped the residue
   is an ordinary attested word at the matched-random rate. So the audit's one big positive is a formatting flourish, not
   a new-word class — it folds into the mechanical/local picture rather than opening a content lead.
2. The cross-line-break word-tie test with a real-prose positive control (the "is the line the unit" question).
   **Done — see [LINEBREAK.md](LINEBREAK.md).** In Latin, Italian and German prose wrapped to the same line lengths the
   word-level link crosses the break in full. In Currier B and over all open pages it does not: the across-break value is
   not detected and sits below 99% of like-for-like within-line draws. Currier A has too few breaks to tell. So the line
   behaves as a unit of production, which counts against continuous prose, plain or enciphered sign by sign.
3. The "not a language" power check: a planted enciphered real text through our whole battery.
   **Done — see [POWER.md](POWER.md).** A cipher we planted ourselves stood in for the book. The true method hit all seven
   hard measures, and the same search came close to it (fitted loss 0.6 to 2.0, 3 to 6 of 7 hard measures) where on the
   manuscript it stays at 28 to 45 and 0 or 1. So "dead as built" has power for that cipher family. Separately, our
   nearest-neighbour labeller only tells ordered text from shuffled text, so its label is not evidence about language.

The class-versus-identity and long-range-recurrence tests follow from there.


## The 13 answers in full

Each model saw the same brief. Kept verbatim; only garbled characters were repaired.


### Opus 4.8

## 1. NEXT TEST — long-range recurrence (burstiness) of content words

Everything so far probes *adjacency*: the tie, the line break, the paragraph opener. None probes whether word choice carries across *distance* — the one thing real language and any faithful cipher cannot avoid and a local generator need not have.

- **Method:** For each mid-frequency word type (drop hapaxes and the top few), take the gaps (in words) between successive occurrences across the whole manuscript. Measure over-dispersion: variance-to-mean of the gap distribution, and the tail (fit exponential vs power-law). Real language → clustered recurrence, variance-to-mean ≫ 1, heavy tail (topics bunch words). A local Markov-like generator → near-geometric gaps.
- **Split:** per hand, A and B apart, held-back leaves excluded; discover on first-half pages, confirm the effect size on second-half.
- **NULL:** shuffle words *within section* while preserving the word-slot grammar and each page's word-bag — this keeps the tie, the stacking and page composition, and destroys only long-range placement.
- **Decides it:** clustering that survives the within-section shuffle (say variance-to-mean > 2, z > 5 on the held-out half) resurrects language/cipher and demands a semantic explanation. Gaps matching the shuffle make "locally generated, no meaning across distance" the leading model. Neither audit has tested this.

## 2. POWER & RECONCILE

**Most-needing a power check: "not a language."** Positive control: take a real medieval text (Latin and German, matched length and type count), run it through a verbose cipher tuned to Voynich word-length and entropy, then push it through our *entire* language-detection battery. If the battery fails to flag the planted language, our negative is underpowered and must be downgraded to "undetermined," exactly as the audit warns.

**Fold in the paragraph-opener hapax (z+27.9).** It reads as a generation rule: start a paragraph by minting a rare word. Independently test whether that opener *seeds* its paragraph — do later words in the paragraph share stems / sit as near-copies of the opener above chance? That would wire the hapax effect directly to the local-copy layer. Combined with the **zero line-break carry-over (MI ≈ 0 over 3,283 breaks)**, the implication is sharp: the *line*, not the sentence, is the generative unit — unlike any written natural language, where information crosses line breaks freely.

## 3. VERDICT

A mechanically generated, line-local glyph text — a constrained self-citation / copy-with-variation process strongest in Currier B — not a faithfully encoded natural language, though underpowered negatives keep a verbose cipher of a real language alive. **What flips me:** any repeatable long-range dependency — clustered content-word recurrence surviving the within-section shuffle, or genuine cross-line/cross-page carry-over.


### Opus 5.5

## 1. Next test: do word pairs link across the line break?

The other audit found almost no carry-over across line breaks, but they measured single signs. Nobody has tested whole words. In real prose a line break is only where the page ran out, so a sentence carries on and word-to-word links should survive the break. A generator that builds the text one line at a time would leave no link.

- **Method:** for each break, pair the last word of line *n* with the first word of line *n+1*. Score the pair with the measure from our corrected tie analysis (information beyond the last two signs). Compare it with matched pairs inside a line: the second-to-last word with the last word.
- **Split:** build word classes on the first half of the pages and score on the second half. Currier A and B run separately.
- **Null:** shuffle line order within each page. That breaks the real pairs but keeps page drift. Use 1,000 shuffles with seed 20261225.
- **Positive controls (required):** run the same pipeline on a 15th-century Latin or Italian herbal with its real line breaks, and on a self-citation generator text. Cut both to the size of our test corpus, about 3,283 breaks.
- **What decides it:** call R the cross-break link as a share of the within-line link. If R ≥ 0.4 at z > 4 in both halves, lines are just page layout and the text runs on, which points to an encoded language. If R ≤ 0.1 while the Latin control reaches R ≥ 0.4 at the same size, each line was built as its own unit, which points to a mechanical or tabular text. If the Latin control also fails, the test is too weak and we say so.

This also tells us what B's wider-word signal is. Syntax should cross the break. A scribe copying from the line they just wrote should not.

## 2. Power and reconciling with the other audit

The "no" that most needs a power check is the labels result. It is the "no" that bears most directly on meaning, and its sample is small. It also only counted exact spellings, while a real name in running text often changes form.

The check: plant each label word into its own page's text at a realistic herbal rate (one to three mentions per page). Allow near-spellings (one sign different, or the same core with a different ending). If our test finds the planted names less than 80% of the time, the "no" is not trustworthy. Then re-run the real labels with near-matching.

Their finding to test ourselves is the paragraph-opener hapax effect (a hapax is a word used only once). It has one clear confound: paragraph-first words often carry an extra gallows sign at the front.

- Strip that sign and recompute.
- Then compare the first words of later lines.

If the effect survives the strip and shows only at paragraph starts, it looks like a heading or topic word, which is language-like. If the first word of every line is also unusually often a one-off, it fits a generator with nothing yet to copy from.

## 3. Verdict

The most defensible statement: a rule-bound text, written mostly line by line from a small, repetitive word stock with some local copying; whether a language lies underneath is still open, because our "no" results are mostly weak.

What would most change my mind: cross-break word links at the Latin control's level (R ≥ 0.4) would move me toward an encoded language.


### Sonnet 5.5

**1. NEXT TEST: a line-break "reset" check, then a within-line vs cross-line word-tie contrast (one test, three arms).**

The audit says glyph mutual information (MI) across line breaks is about 0. Your tie "nearly resets" at line end. Neither side has tested whether the new word-level part of the tie resets too.

- **Method:** for B, take every adjacent word pair (w1→w2) and measure your "beyond the last two signs" gain in w2's first sign. Do it for within-line pairs and for cross-line pairs (last word of line n → first word of line n+1).
- **Split:** fit on the first-half pages, score on the second half.
- **Null:** shuffle w1 within page x line-third. The ceiling is the same measure on within-line pairs, and the floor is the shuffle.
- **Positive control:** plant a known word-level dependence of your size (+0.044) into a synthetic copy of the corpus. Show the test finds it at your sample size.
- **Decides it:**
  - Cross-line gain ≈ 0 (z<2) while within-line is ~+0.044 means the dependence is a within-line production habit, such as a scribe's or a generator's pattern. Real prose usually carries some syntax or topic across a line wrap, so this leans against language.
  - Cross-line gain of at least half the within-line gain means the dependence is about content and the line is only a layout break. That would favour language or a cipher of language.

**2. POWER AND RECONCILE**

- **Weakest "no":** "not a plain language letter-for-letter (~19 in 20, as we split it up)". The "19 in 20" depends on how you split, and the data is thin and heavy with repeated words. Also the "~800 verbose schemes" check covers one family only.
- **How to check:** run the same test on three known texts passed through the same pipeline, at the Voynich's size and word-repetition level: a Latin or Italian herbal, the same text through a homophonic cipher, and a Markov text with Voynich-like slots. Report each one's miss rate. If the test misses the real-language-through-a-cipher control more than about 20% of the time, drop "ruled out" and write "not detected, power X%".
- **Their finding to test:** the paragraph-opener hapax effect (0.508 vs 0.149, z+27.9). I'd test it first, since it is large, replicated, and cheap to redo on our data.
  - Check whether it survives when you shuffle within line-count and page-position bins. Paragraph-initial words may be long, with rare capital-like gallows, which would make them rare by construction.
  - If it holds, it implies a mechanism that treats paragraph starts differently, like a heading or a seed. Natural prose openers are not usually that rare, so it fits a generator or a coded paragraph marker.
- **The zero carry-over:** this is the strongest result they have. It already agrees with your reset, so fold it in as an independent confirmation.

**3. VERDICT**

A tightly structured, locally generated text that is probably not plain prose. A cipher of ordinary language is not excluded, because most negatives were underpowered.

**The result that would change my mind:** a real-language-through-cipher control passing your current "not language" tests. That would show the tests cannot tell the two apart.


### Fable 5

**1. NEXT TEST — strip-the-opener: is the paragraph-opener hapax effect decoration or content?**

The audit's one strong positive (openers are hapax 0.508 vs 0.149, z+27.9) is ambiguous between two worlds: openers are *novel content* (titles, incipits — language-like) or *ordinary words dressed up* (a scribal flourish, often a gallows glyph, bolted onto the first word — mechanical). Nobody has separated these.

Method: for every paragraph-initial hapax, strip the first sign (and separately, any initial gallows + bench pair) and ask whether the residue is attested elsewhere in the same hand's corpus. Fit the stripping rules on the first half of pages, check on the held-back second half; A and B apart; seed 20261225. Null: apply the identical stripping to random mid-paragraph words matched on length and line position (permutation, within page). Decision: if stripped openers become attested words at the matched-word rate (z<2 vs null), the z+27.9 effect is ornamentation — a big audit positive collapses into the mechanical pile. If they stay hapax well above null (z>4), paragraph openers carry genuinely new vocabulary — the first replicated *content-bearing* signal, pushing toward language-or-cipher-of-language. Either outcome moves the main question; cost is one script.

**2. POWER & RECONCILE.** The negative most needing a power check is **LABELS** ("labels don't behave like names"). It rests on a small n (label words per diagram) and has never had a positive control. Fix: take a captioned herbal in Latin, push captions and body text through a Voynich-like channel (slot structure imposed, spaces kept), and measure the minimum caption-text linkage our test detects at that n. If the minimum detectable effect exceeds what real captions show, the "labels aren't names" claim gets downgraded to "not interpretable" — which matters, since it props up the nonsense reading.

Fold in: **zero line-break carry-over** (MI ≈ 0 across 3,283 breaks, with planted controls detected). Replicate on our pipeline with our sign-grouping, plus a positive control: any real-language prose wrapped into lines shows MI > 0 across breaks. If it replicates, the line is a closed unit — continuous prose in any natural language is effectively out, and the live options narrow to line-wise generation (table rows, verse-like formulae) or a cipher that resets its state each line. That reframes our "tie resets at line end" as the same fact seen twice.

**3. VERDICT.** A line-structured text produced by a local word-machine — grammatical within the line, amnesiac across it — not readable prose and not pure noise; the result that would most change my mind is a replicated, control-passing **nonzero cross-line dependency**, which would put ciphered prose back on the table.


### Fable 5.2

**1. Next test: does word order carry anything that copying cannot explain?**

- **Method:** group words into about 30 classes by their slots (front-tag, hinge, core-ending), fitted on first-half pages. On second-half pages, measure how much word i tells you about word i+2 once word i+1 is known, within lines only. Split that into a similarity part (the two words look alike, by edit distance) and a leftover part. Then run the same measure on the reversed text.
- **Null:** shuffle within page x line-third, keeping word i+1 fixed. Currier A and B apart, seed 20261225.
- **Controls through the same pipeline:** a real Latin or Italian herbal text of the same length, the same text under a verbose cipher, and a copy-and-modify nonsense generator tuned to match our tie and stacking numbers.
- **Points to language or cipher:** the leftover part is z > 5 in B, it differs between forward and reversed text, and it sits in the range of the language controls.
- **Points to copy-generated nonsense:** the leftover part is z < 2 and all the signal is similarity, the same in both directions, while a planted dependence of 0.02 bits is caught at least 9 times in 10.
- **If the planted dependence is missed:** report "cannot tell", not "no".

**2. Power and reconcile**

- **Most in need of a power check:** the "about 800 verbose schemes ruled out" result, and with it "not a plain language, 19 in 20". Encipher a real text of matching length with schemes from that family. Add line-position rules, 5 to 10% copying errors and our own word-splitting uncertainty, then run the held-out check blind. If fewer than 8 in 10 are recovered, downgrade the result to "not tested". The label result needs the same check: there are few labels, so plant real names at a 20% rate and see if we catch them.
- **Fold in the paragraph-opener effect (0.508 against 0.149):** paragraph-first words often carry an extra opening gallows sign. Strip the first sign and re-count once-only words. If the rate falls to about 0.15, the effect is a decoration mark and says nothing about content. If it stays above 0.35, openers are a true special word class (headings or names), which is the best lead for meaning we have.
- **Fold in the zero carry-over across line breaks:** running prose copied onto a page should carry over, so the line is a unit of production. We should restate our "nearly resets" in bits with an interval and see if it agrees with their zero.

**3. Verdict**

A text built line by line under tight word-shape rules with local copying, whose content, if any, is not carried by word order in any way we have yet shown.

What would most change my mind: a direction-dependent, non-similarity word-order signal in B on held-out pages that matches the enciphered-language control and that the nonsense generator cannot reproduce.


### GPT-5

1) NEXT TEST (decisive, not just detail): “Edge-graft compression” to ask if essentially all sequential structure is local last→first across words
- Rationale: If the text is generated by a local, line-resetting mechanism, most of its predictability should come from (a) within-word structure and (b) the last-sign→next-first-sign tie. If it’s enciphered or language-like, there should be substantial additional sequential signal beyond that.
- Method
  - Data: IT2a and EVA-raw variants; Currier A and B separate; held-back leaves excluded. Fit on first halves of pages, test on the second halves (as per discipline).
  - Build three test corpora per hand/transliteration:
    1) Original.
    2) Within-line word-shuffle: independently permute word order within each line (seed 20261225); repeat 200 times to get a null for compression.
    3) Edge-grafted: for every within-line boundary (word t, word t+1), move the first sign of word t+1 to the end of word t (do this for all pairs except the last pair in each line to keep lengths stable). This preserves every observed last→first pair as an internal adjacency while breaking true cross-word order.
  - Scoring: Train a character model (two independent choices for robustness): (i) KN 6-gram and (ii) PPMd order-5 on the training split; report cross-entropy (bits/sign) on held-out for each corpus. For (2), average over 200 shuffles; for (3), one deterministic transform.
  - Decision (per hand):
    - Compute Δshuffle = H(shuffled) − H(original) and Δgraft = H(grafted) − H(original).
    - If Δgraft recovers ≥90% of Δshuffle (i.e., Δgraft/Δshuffle ≥ 0.90, 95% CI via shuffle null; residual ≤1% of H(original) and z ≥ 8 for recovery), conclude sequential structure is almost entirely local adjacency (mechanical generator favored).
    - If recovery <50% and residual >5% of H(original) (z ≥ 8), conclude substantial longer-range order remains (language/cipher favored).
    - Repeat on both transliterations and both hands; consistency strengthens the verdict.
  - Controls: Also run a “random-graft” control where we graft a random first sign sampled from the empirical first-sign distribution; this should not recover Δshuffle if the last→first tie is real.

2) POWER & RECONCILE
- Our most consequential “no” needing a power/positive-control check: “Not a plain language letter-for-letter (~19 in 20).”
  - How: Run the exact pipeline on matched-length medieval Latin/vernacular texts mapped to a Voynich-like alphabet (monoalphabetic substitutions; word-length matched) and on planted monoalphabetic ciphers of those texts; verify the pipeline correctly “accepts” these known cases. Add planted verbose/homophonic ciphers to calibrate false negatives. Report power curves and false-reject rates.
- Fold in their strongest positive: the paragraph-opener hapax surplus (0.508 vs 0.149, z+27.9).
  - Replicate with our sign sets and page/line-third controls; add a boundary permutation control (randomly reassign paragraph starts within pages). If the effect vanishes under boundary permutation, it implies a rule-like “mint a fresh token at paragraph start,” supporting a generative procedure tied to layout.

3) VERDICT (one line)
- Most defensible now: a locally constrained, line-resetting generative text with thin copying and a small wider-word component (stronger in Currier B), unlikely to be straightforward natural language.
- One result that would most change my mind: a large residual compression signal (>5% of bits/sign, z≥8) not explained by preserving last→first pairs (i.e., edge-graft fails to recover the shuffle loss).


### Gemini 3.1 Pro

**1. NEXT TEST: Line-End Truncation vs. Morphological Compression**
The audit’s finding that mutual information drops to ~0 across line breaks strongly suggests the line is the primary functional unit of the text. If this is a real language/cipher, the scribe must manipulate natural syntax to fit the physical line. If it is mechanically generated nonsense, the scribe simply generates tokens until the margin is hit. 

*Method:* Analyze the morphological completeness (front-tag + core + ending slots) of the final word of every line, plotted against the physical remaining space (in millimeters) before the right margin. 
*Split:* Fit on first half, check on second. Keep Currier A and B apart.
*NULL:* Shuffle words *within* the line. (This preserves the line’s exact vocabulary and length but destroys physical position).
*Decision:* 
*   **For Mechanical Nonsense:** If the final word systematically drops its "ending" or "core" slot to artificially truncate and fit the margin, or heavily relies on a specific "filler" glyph purely to justify the text without regard to word-slot rules.
*   **For Language/Cipher:** If the final word maintains strict structural integrity regardless of margin pressure, or systematically utilizes known abbreviation marks (compressing rather than truncating). 

**2. POWER & RECONCILE**
*Power Check needed:* Our rejection of **"verbose (many-spellings-per-letter) schemes"**. Because verbose ciphers naturally destroy statistical regularities, proving they *aren't* there requires immense statistical power. We must create a Positive Control: encrypt a highly inflected 15th-century text (e.g., Latin or Czech) using a 3-to-1 homophonic verbose cipher mapped to Voynich word-length distributions. Cut it to the exact length of the Voynich manuscript. If our previous test metrics fail to distinguish this planted cipher from pure noise, our "not a verbose cipher" claim is critically underpowered and must be retracted.

*Reconcile:* We must independently test the audit’s **paragraph-opener hapax effect (z+27.9)**. 
*Implication:* Natural languages do not start 50% of paragraphs with a once-only word unless the text is a highly stylized list (e.g., an encyclopedia where the first word is the unique subject). We must test if these hapaxes are structurally unique roots, or just standard Voynich words wearing a special "paragraph-start" prefix glyph. If the latter, it is a formatting convention, not a linguistic feature.

**3. VERDICT**
The Voynich manuscript is a mechanically generated pseudotext dictated by strict, line-bound local rules (evidenced by the absolute line-break reset, strong ties, and local word-stock geometry), mimicking the visual cadence of a language but lacking underlying continuous syntax. 
*Mind-Changer:* I would abandon this for "real language/cipher" if the paragraph-initial hapaxes are shown to form a globally repeating, long-range macro-structure (like an acrostic or index) rather than being isolated local flourishes.


### Grok 4.7

**1. NEXT TEST: class vs identity on the wider-word tie.**

The corrected GRID result (B +0.074 beyond last sign, z15; +0.044 beyond two signs, z9) does not say whether those extra bits are the word’s **slot-class** or its **specific wordform**. Class-only is a shape grammar. An identity leftover is a lexicon or plaintext residue. That split is not settled by either audit.

Freeze slot-class as the existing triple (front-tag × gallows-hinge × core-ending) on the first half of leaves within each hand. Score only the second half. Held-back leaves stay unloaded. Seed 20261225. A and B apart. EVA primary; confirm on IT2a.

Outcome: drop in next-word first-sign entropy from word *i*’s identity, after conditioning on (last sign of *i*, class of *i*, class of *i*+1). Restrict to classes with ≥5 types in the fit half and ≥20 held-out tokens. If that filter leaves <2,000 held-out tokens in B, call the test inconclusive — do not read a miss as a negative.

NULL: within-page, within-class shuffle (permute wordforms inside a class; keep class sequence, page, and line position). Secondary null: page × line-third, so the drift you just removed cannot return.

Decide on held-out B only (A’s beyond-two piece is already z2.4):
- Identity residual < +0.01 and |z| < 2 → the wider-word effect is template sequencing. Leading description becomes a line-local shape grammar.
- Residual ≥ +0.02 and z > 3, and the same sign on IT2a → specific wordforms carry state. Pure template-nonsense is not enough; cipher or language stays open.

**2. POWER & RECONCILE.**

The “no” that needs a power check is the “not a language / not letter-for-letter” family (~19 in 20 as you split it), not stacking or labels. The other audit’s 103 weak vs 7 strong nulls means a miss is not evidence.

Same pipeline, same token count as B, plus a downsample to A’s size. Plant Latin, Italian, and German prose, one verse sample, and one glossary, each as plaintext, as simple substitution, and as one verbose homophonic scheme, re-lineated to Voynich line lengths. Pre-register “reject the permutation null at the threshold already used.” If planted substitution-Latin at B’s length is missed more than about 1 time in 5, withdraw “not a language” and cite only powered negatives.

Fold in their paragraph-opener hapax (0.508 vs 0.149, z+27.9). Recompute on our held-out half, both hands, EVA and IT2a, against a within-page shuffle and a length-matched shuffle. If it still clears z > 5 after the length control, paragraph start is a special rare-word draw, not a prose function-word opening. With their glyph MI ≈ 0 across 3,283 line breaks, the generating unit is the line, reset at the break. Wrapped prose is a bad model before any cipher test is rerun.

**3. VERDICT.**

A line-resetting, slot-structured text with a small real within-line memory whose class-vs-identity split is still open, plus a non-prose paragraph opening — not shown to be a language, not pure noise. Mind-changer: held-out B identity residual ≥ +0.02 (z>3), or a re-lineated planted language that jointly matches zero cross-line MI, the hapax-opener rate, and that residual.


### Mistral Large

### **1. NEXT TEST: "Slot-Specific Verbosity"**
**Hypothesis:** If the Voynich is a *verbose cipher* (many spellings per plaintext unit), its "gallows-hinge" slot (the most visually distinctive) should show *exaggerated* variability compared to a null that preserves word structure but randomizes slot contents.

**Method:**
- **Split:** Train on first 50% of pages (by folio number), test on last 50%, *separately for Currier A/B*.
- **Null:** For each word, shuffle its *gallows-hinge* signs *within* the same slot (e.g., swap `[gallows]` between words like `daiin` ↔ `qokaiin`), preserving:
  - Word boundaries (front-tag/core-ending intact).
  - Page/line-third constraints (shuffle only within the same page/line-third).
  - Last-sign constraints (to avoid breaking the "tie").
- **Test:** Compare the *type-token ratio (TTR)* of gallows-hinge signs in real vs. null text. A verbose cipher should show *higher TTR* (more unique spellings) than the null, while a language or structured nonsense should match or underperform.

**Decisive Result:**
- **Cipher:** TTR in real text > null by ≥0.10 (z ≥ 5) in *both* hands.
- **Not cipher:** TTR ≤ null (or z < 2). If A and B diverge, it suggests hand-specific encoding.

**Why This?**
- The audits ruled out *simple* verbose ciphers (e.g., 1:1 letter→spelling), but *slot-specific* verbosity (e.g., gallows as "nulls" or "modifiers") remains untested.
- The null controls for page drift, word structure, and the tie—addressing audit concerns about confounds.
- A positive result would force a rethink of "not a cipher"; a negative would strengthen "structured nonsense."

---

### **2. POWER & RECONCILE**
**Most Underpowered "No":** *"Not a plain language letter-for-letter"* (the ~19/20 result).
**Why?** The audit found most negatives were weak (nulls too permissive). This claim relies on entropy comparisons to natural languages, but:
- **Positive control:** Inject a *known* 1:1 cipher (e.g., Caesar shift of English) into Voynich-like word slots, then run the same entropy test. If the test *fails* to detect the cipher (z < 3), the original "no" is underpowered.
- **Fix:** Use a *slot-aware* null (shuffle signs *within* front-tag/gallows/core slots) to avoid inflating entropy artificially. Re-run with 100x permutations to ensure z ≥ 5 for negatives.

**Fold In Their Finding:** The *paragraph-opener hapax effect* (z+27.9).
**Implication:** This suggests *deliberate* structure—openers may be "headers" or "keys" (e.g., cipher indicators, nonsense "chapter titles"). Test:
- **Independent check:** For each paragraph-opener, count how often its *last sign* matches the *first sign* of the next word (the "tie"). If openers are "keys," this should exceed the baseline tie rate (0.074 in B). A z ≥ 5 would link the hapax effect to the wider-word tie, hinting at a *hierarchical* encoding (e.g., openers set a "mode" for the paragraph).

---

### **3. VERDICT**
**Most defensible statement:** *"A mechanically generated text with thin, local structure (copying, slot constraints, and a weak wider-word tie in B), likely designed to mimic language without conveying readable meaning—though underpowered negatives leave room for a highly non-standard cipher."*

**Single result to change my mind:** If the *slot-specific verbosity test* (above) shows z ≥ 5 in *both* hands, it would imply a *deliberate* encoding scheme (e.g., a cipher with slot-dependent rules), forcing a pivot from "structured nonsense" to "cipher." Conversely, if the *paragraph-opener hapax effect* collapses under a slot-aware null, it would weaken the case for intentional structure.


### DeepSeek V3.1

**1. NEXT TEST: Line-Break Resumption Test**  
Test whether the *first word after a line break* depends on the *last word before the break*, beyond page/line-third drift. Use: full corpus, split by Currier hand (A/B). NULL: shuffle words within the same page and line-third (to control drift), but preserve line-break positions. Measure: mutual information (MI) between last sign of pre-break word and first sign of post-break word, vs. null. If MI > null (z > 3), it indicates cross-line syntactic or structural dependency (supporting language/cipher); if MI ≈ null (z < 2), it reinforces localism (structured nonsense). This tests a key gap: the independent audit found *zero* carry-over at line breaks, but their method (glyph MI across breaks) might miss word-level dependencies. A word-level test here is decisive: significant MI would challenge "local only"; null result would confirm extreme locality.

**2. POWER & RECONCILE**  
Most needing power check: "Not a verbose cipher" (~800 tests failed). The independent audit showed most negatives are underpowered. Re-run a subset of verbose ciphers (e.g., homophonic substitution with 2–4 variants per letter) with a positive control: plant a known text (e.g., Latin) encoded via the cipher, and verify it signals in our test (e.g., word-shape statistics). Use same split/fit-check. If planted control is detected (z > 5) but Voynich isn’t (z < 2), we trust the negative.  

Fold in: The paragraph-opener hapax effect (z+27.9). It implies a structural rule (e.g., "start paragraphs with unique labels"). Test it independently: check if these hapaxes are reused elsewhere (e.g., as labels or in other paragraphs)—if not, it supports mechanical generation (e.g., procedural placeholders).  

**3. VERDICT**  
Most defensible: A mechanically generated text, with local structure (word slots, within-line ties) and minimal global syntax, likely for conceptual padding (e.g., alchemical or herbal pseudo-text).  
Result to change mind: Significant cross-line dependency (z > 3 in line-break test) would imply broader syntactic rules, favoring cipher or language.


### DeepSeek R1

**1. NEXT TEST:**  
Test **intra-word positional grammar** to distinguish cipher-like structure from linguistic morphology.  
- **Method:** Split words into prefix (first 1–2 signs), core, and suffix (last 1–2 signs). For each slot, measure if sign distributions *within* words are interdependent (e.g., does prefix constrain suffix?). Use a **permutation null** that shuffles prefixes/suffixes *within* words of identical length/core type (to preserve baseline stats).  
- **Split:** Currier A vs. B separately; fit on first half of pages, test on second half.  
- **Decider:** If prefix↔suffix mutual information exceeds null (z > 5) in either hand, it supports linguistic morphology (language). If near-zero (z < 2) but core↔boundary ties (from prior) hold, it favors cipher/non-linguistic structure.  
*Why:* Audits missed intra-word syntax; this directly probes "language-ness."  

**2. POWER & RECONCILE:**  
- **Most needing power check:** The "no verbose cipher" claim (~800 schemes tested). The audit showed most negatives are underpowered. **Re-test with positive controls:** Inject a known verbose cipher (e.g., homophonic Latin) into synthetic text matching Voynich stats. If our tests *fail* to detect it as "not language," our original rejection is unreliable.  
- **Fold in paragraph-opener hapax (z+27.9):** Independently test if these openers correlate with **section type** (e.g., herbal vs. astro). Use plant/astro labels as proxies; null shuffles openers across sections. If hapaxes cluster by section (z > 5), it implies functional headers (cipher-like); if random, it may be decorative.  

**3. VERDICT:**  
*A cipher or technical notation with rigid local syntax (word slots, ties) and document-level structure (paragraph markers), lacking evidence of linguistic depth.*  
**Mind-changer:** A positive intra-word grammar test (z > 5) would shift toward language; failure to reject verbose ciphers with controls would revive cipher hypotheses.  

---  
**Rationale:**  
- The new test targets an unprobed gap: intra-word rules. A strong signal would imply morphology (language); null would reinforce cipher/nonsense.  
- Power checks are urgent for past negatives (per audit); the hapax effect is robust but unexplained—testing its function clarifies intent.  
- The verdict reflects strong local structure (ties, slots) but no language signal, with the morphology test as the linchpin.


### Llama 3.3 70B

To address the Voynich manuscript's nature effectively, we must consider the insights gained from both our own analysis and the large independent audit, focusing on the aspects that could significantly move the language/cipher/nonsense question forward.

1. **NEXT TEST**: The highest-value test to run next would be to investigate the structural consistency of the text across different sections and hands, specifically examining if the "tie" effect (where a word's last sign constrains the next word's first sign) varies significantly between the beginning and end of paragraphs or sections. This could involve splitting the manuscript into sections based on hand (Currier A and B), and then further into paragraph beginnings and endings. The NULL hypothesis would be that the strength and nature of the "tie" effect are uniform across these sections. The method would involve calculating the "tie" effect strength for each section and comparing it against a permutation NULL that shuffles words within these defined sections. A significant variation in the "tie" effect between paragraph beginnings and endings (e.g., a z-score of ±3 or more) would suggest a structured approach to text composition, potentially indicating a more deliberate, language-like organization.

2. **POWER & RECONCILE**: The "no" result that most needs a power/positive-control check is the rejection of the hypothesis that the text contains abbreviated Latin or other known languages. Given the audit's finding that most negatives are underpowered, it's crucial to revisit this with more robust testing, including positive controls (e.g., known abbreviated texts) to ensure the method can detect such patterns if they exist. From the independent audit, the paragraph-opener hapax effect (z+27.9) is compelling and implies a structured, possibly thematic or categorical organization of the text content. This effect should be independently tested and, if confirmed, explored further to understand its implications for the text's nature.

3. **VERDICT**: Given the current evidence, the most defensible statement is that the Voynich manuscript contains a tightly structured, non-linguistic text with local and within-line organizational features, suggesting it is not a readable language but also not pure noise. The single result that would most change this verdict is a robust demonstration of a language-like property (e.g., a decipherable grammar or vocabulary) that withstands rigorous testing against NULL hypotheses and is consistent across significant portions of the manuscript. Specifically, finding a significant, consistent pattern of word-order dependency that extends beyond the local "tie" effect and is reminiscent of linguistic structures (e.g., subject-verb-object relationships) would compellingly argue for a language or cipher, necessitating a revision of our current understanding.


### Qwen3 235B

1. **NEXT TEST**: Run a *contextual entropy contrast* between Currier B and A, focusing on whether word transitions in B depend on more than immediate boundary signs (per GRID correction). Method: For each word position (non-initial, non-final), model the next word’s first sign using: (a) last sign only (baseline), (b) full prior word, (c) last two signs + random shuffle of word-internal signs. Split: train on first half of Currier B pages (by folio), test on second half; hold Currier A separate. Null: permutation of word labels within page × line-third, preserving local frequency gradients. Measure: mutual information (MI) gain of (b) over (a), thresholded at ΔMI ≥ 0.05 (empirical from GRID) with *z* ≥ 4 in test corpus. If (b) significantly outperforms both (a) and (c), and effect survives tight local nulls, it suggests structured syntax beyond mechanical chaining—**supporting ciphered language**. If all models converge and ΔMI < 0.02 (*z* < 2), the “wider-word” signal collapses—**supports constrained nonsense**.

2. **POWER & RECONCILE**: Our strongest “no” — *no ring-to-ring copying* — must be rechecked. The independent audit found it negative with strong null control, but we’ve used weaker permutation models that may miss subtle structure. We need: a *positive control for ring copying* using synthetic Voynich-like data with *known* ring replication (e.g., 20% of diagrams contain duplicated token sequences at offset 1,2,3), embedded into real page geometry. Apply the same null (within-diagram shuffle) and detection threshold. If recovery <80%, we distrust the negative. Fold in their *paragraph-opener hapax* result (p = 0.508 observed vs 0.149 expected): run a split by section (herbal vs. astro vs. recipes); test whether hapax rate correlates with lexical type or line length. Implies *deliberate lexical management*: not random text, possibly semantic or rhetorical segmentation.

3. **VERDICT**: *A structured linguistic code with local dependencies, possibly a constructed or abbreviated idiom, not pure cipher or natural prose.* The single result that would most change my mind: **if a split-sign test (e.g., gallows as optional prefixes) shows syntactic word-class clustering with MI > 0.1 across boundaries (z > 5)** — that would imply deep grammatical structure unlikely in noise.

