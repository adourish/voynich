# Round 8: leads from a blind reading of the whole text

Six fresh readers read the whole open text blind (three had the real text, three a scrambled copy) and wrote 277 pattern
claims; see [READING.md](READING.md). The sorted findings went to the 13-model panel with three questions: which lead to
test first, what step-by-step making process would produce all of it, and which rewritten version of the text to build and
re-test. The brief is `round8_brief.txt`. All 13 answers are kept in full at the end; the panel was Opus 4.8 and 5.5,
Sonnet 5.5, Fable 5 and 5.2, GPT-5, Gemini 3.1 Pro, Grok 4.7, Mistral Large, DeepSeek V3.1 and R1, Llama 3.3 70B and
Qwen3 235B.

## 1. The lead to test first

**Ten of 13 chose the first-line swap.** The first line of a paragraph is full of words with p or f, and one reader said
they look like the page's ordinary t and k words with p put in their place (`qopchedy` for `qotchedy` or `qokchedy`). The
test the panel agreed on:

- Take every p or f word on a paragraph's first line. Put t or k where the p or f is. Count how often the result is a word
  found on the same page away from first lines.
- Compare against: the same swap on p or f words that are not on a first line; first-line labels shuffled within the page;
  the same lookup against a random other page; and a swap to some other sign.
- If the swapped words land on the page's own t and k words well above all of those, the p is a mark of position laid over
  ordinary words. If they do not, the p and f words are a stock of their own.

Several models added a second count: whether p replaces a t or k (same number of tall signs per line) or is added on top.

**Three of 13 chose the page-level choice of ending** (Sonnet 5.5, Fable 5, Qwen3): on each page, does every word-start
share one rate of `-aiin` against `-ain`, and does that rate move in step with the page's other leanings (one e or two, k
or t, ch or sh)? If every word-start moves together under one page setting, the ending is a way of writing, not part of
the word. If each word-start keeps its own rate whatever the page, the ending belongs to the word.

Opus 5.5 added a fair warning: a real text with a decorated heading line could pass the swap test too, so a pass shows
dressing by position, not that the text is meaningless.

## 2. The making process the panel described

Twelve of 13 described the same procedure in their own words:

1. **Settings for the page.** Before writing, fix a few choices for the page: `-ain` or `-aiin`, one e or two, a lean to k
   or t, ch or sh. Copy them from the page before and now and then change one. This gives the page-level endings and the
   slow drift from page to page.
2. **Words from a small table.** Build each word as a front part, a middle and an ending.
3. **Line by line.** Write left to right; the last sign of one word limits how the next may start (the tie). Start afresh
   at each line, so the tie stops at the line break.
4. **Copy nearby.** Now and then repeat a recent word or change one sign of it; a rare form gets reused for a few lines and
   is then dropped.
5. **Dress by position, last.** A gallows on the paragraph's first word; p or f for t or k along its first line; d, y or s
   in front of other line-first words; m or g at the line end.

The useful part is where the models disagree, because each gave a prediction the others do not make:

| Model | Its own prediction |
|---|---|
| Opus 5.5 (the one dissent on step 3) | The text is one long stream and the dressing hides the link between lines: undo the dressing and the share of the tie that crosses a line break rises from 24% to over 60% |
| Fable 5.2, Grok 4.7, Fable 5 | The opposite: with the dressing undone the tie still stops at the line break |
| Fable 5.2 | A word's one-sign-different partner sits in the line directly above, near the same place across the line, more than two lines up |
| Fable 5 | The tie is lopsided: the next word's start is easier to guess from the last word's end than the other way round |
| Sonnet 5.5 | About four page switches, each acting on every word-start alike and independent of one another, explain the page-level effects |
| Grok 4.7, DeepSeek R1 | Ending and dressing are separate layers: once the page is known, a word's place in the line does not predict `-ain` against `-aiin` |
| Opus 4.8 | The tie is one fixed table, the same in Currier A and B |
| Gemini 3.1 Pro | The tie into a first-line p word matches the tie into the t or k word it stands for |
| Mistral Large | A page's first-line p words are common in step with how common their t or k partners are on that page |

## 3. The version of the text to build

**Eleven of 13 asked for the same rewrite: undo the dressing by position.** Strip the paragraph-first gallows; turn
first-line p and f back into the page's t or k; strip a line-first d, y or s where what is left is a word found on the
page; several would also deal with line-final m and g. Sonnet 5.5 and Qwen3 asked instead (and Fable 5 and Gemini as
well) for the page settings to be merged: every `-aiin` to `-ain`, and so on.

The rules must be written down before any measure is run, and the same rewrite run on the scrambled copy, where it should
change nothing (Opus 5.5).

What the panel expects from the undressed text:

- **The stock of distinct words and the share of once-only words fall** (all who answered).
- **The tie inside a line stays or sharpens** (most); Mistral Large and DeepSeek V3.1 expect it to weaken.
- **The tie across the line break** is the real fork: it stays near 24% (most), or it rises toward the prose level
  (Opus 5.5). Whichever happens settles whether the line is truly a fresh start.
- **The cipher search's fit should not improve**, since dressing was not the missing cipher (Grok 4.7); Sonnet 5.5 and
  DeepSeek R1 expect it to improve.

## What we will do next

1. The first-line swap test, with the four comparisons above.
2. The page-level ending test: one rate for all word-starts on a page, or one per word-start?
3. Build the undressed text by rules fixed in advance, run it and the scrambled copy through the measures, and read off
   the fork on the line break.

**Update: all three were run.** The swap is partly true ([SWAP.md](SWAP.md)); a page does pick its ending in Currier B
([PAGETAIL.md](PAGETAIL.md)); and with the dressing undone the tie still stops at the line break
([UNDRESS.md](UNDRESS.md)). The scorecard of predictions is in [STATUS.md](STATUS.md).

AI wrote and ran this, and no person has checked it.

## The 13 answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired.


### Opus 4.8

## 1. Best lead: (d2), the first-line p/f substitution — it's unmeasured and sharply diagnostic

Claim to test: first-line words in p/f are the page's ordinary t/k words with p/f swapped into the gallows slot (opchedy = otchedy/okchedy dressed).

Test. For every paragraph, take first-line words starting p or f. Strip the p/f, substitute t and k at that slot, and check whether the result is attested **on the same page's** t/k vocabulary. Count the hit fraction. Split two ways: first line vs. all other lines (p/f words off the first line are the within-text control), and same-page vs. a random other page as the lookup pool. NULL: substitute against a random page's t/k stock, and separately shuffle which line is labelled "first."

Decides it: if first-line p/f words map onto same-page t/k words far above both the random-page null and the off-first-line rate, p/f is a **positional ornament applied by rule** → mechanical. If p/f words form their own vocabulary not reducible to the page's t/k stock, p/f carries independent content → points to meaningful distinction.

## 2. Making process: a per-page table walked line by line

1. The scribe keeps three columns: front parts (ok, ot, qok, qot, lk, ch, sh), middles, tails.
2. Per page he fixes a **setting** — today's tail (-ain vs -aiin), e vs ee, k vs t, ch vs sh. This gives the page-level tail choice (a) and the step-by-step drift (b) as the setting changes between pages.
3. He builds each word front x middle x tail → slot words.
4. Within a line he moves left-to-right, using the last glyph of a word to index the next word's starting row (a physical lookup). That is the tie. At each line break he **resets to a fresh starting cell** → lines are units and the tie dies at the break.
5. Fixed-position flourishes by rule: gallows on the paragraph's first word, p/f into the first line's gallows, extra d/y/s on line starts, m/g at line ends → positional dressing (d).
6. He reuses one table region for several lines before shifting → a locally-chosen form runs across neighbouring lines then stops → line-scale runs (e).

Unique prediction: the last-glyph→next-front tie is one **fixed, low-rank, directional** lookup table — the *same* in Currier A and B (one device, different settings), with a consistent front-part ordering along line position. A "bag per page" model predicts no direction; a language model predicts section-varying, full-rank grammar.

## 3. Rewrite: strip all positional dressing, then re-run the battery

Remove the paragraph-first gallows, the first-line p/f→t/k, line-initial d/y/s/o/l, and line-final m/g.

If (2) holds: the hapax/once-only inventory shrinks toward the matched-random baseline (rare dressed forms collapse onto common bodies), and the line-edge signals that separate the real text from the scrambled control (h) vanish — stripped edges should look like the scrambled edges. The within-line tie on the plain body should survive or sharpen.

Proves it wrong: if hapax stays high, the inventory doesn't shrink, first-line vocabulary stays distinct, or the tie *weakens* once dressing is gone (meaning the tie was an artifact of the edges, not a walked body).


### Opus 5.5

## 1. Best lead: item d(2), the p/f words in a paragraph's first line

This lead can show whether the p/f words are their own vocabulary or the page's ordinary words with one sign swapped.

**Test:**
- Take every word in a paragraph's first line that contains p or f.
- Swap p for t or k, and f for k or t. Count how often the result is a word attested on the same page, on neighbouring pages, and elsewhere in the section.
- Then check the tail. Of the p-words that end in -ain or -aiin, how many follow the page's own choice (item a)? Compare that with the page's own t/k words.

**Null (comparison):** use lines 2 onward of the same paragraphs. Swap t/k for p in the same way and count how often you land on an attested p-word. Repeat on the scrambled copy and on Latin prose with a planted heading line.

**What decides it:**
- Mechanical: the swapped words match this page's stock well above the section rate, and the p-words copy the page's tail choice as closely as its t/k words do. Then p is a dressing added on top.
- Meaningful: the p-words ignore the page's tail choice and show book-wide vocabulary of their own.

I'm not sure the first result rules out meaningful text. A real text with a decorated heading line could look the same.

## 2. A possible making process: one long stream, with the edges dressed afterwards

1. Set the page's settings: -ain or -aiin, one e or two, a lean to k or t. Change one setting every page or two, which gives the slow drift.
2. Build words from a slot table, in one stream that does not stop at line breaks. The next word's first sign is picked from the previous word's last sign (the tie).
3. Keep a short working list of recent forms, for example on a wax tablet, and copy from it sometimes. Clear it every few lines. This gives the runs in item e.
4. Once the line is written, dress its edges. Add d/y/s/o/l in front of the first word. Close the last word with m or g, replacing its ending. In a paragraph's first line, swap t/k for p/f. Put a gallows capital on the first word.

The prediction only this procedure makes: the tie does cross the line break. The dressing just writes over the signs that would show it.

## 3. A version of the text to build: undo the dressing at the line edges

- Remove a d/y/s/o/l at the start of a line, but only where what is left is a word attested on that page.
- Turn a final m or g back into the ending it most often replaces, using the same page's words as the guide.
- Fix these rules in writing before any measure is run.

**If my idea is right:** the share of the tie that crosses a line break rises from 24% to well over 60%, close to the prose range. The same rules applied to the scrambled copy should change nothing.

**What would prove it wrong:** the cross-line share stays near 24%. Then the line really is a fresh start, and the dressing marks those starts rather than hiding a link between lines.

If the rewrite creates a tie in the scrambled copy too, the rules make the effect themselves, and the result counts for nothing.


### Sonnet 5.5

**1. Best lead: item (a), the page-level choice of tail.**

It is the only item that is about how the text was made and can also be tested cleanly.

- **Count:** for every page, take all words with a tail of -ain or -aiin. Do the same for e/ee, k/t and ch/sh twins. Record the share for each page.
- **Split 1, by stem:** use a model with a page effect and a front-part effect. Add a page-by-front-part interaction. The reader claim is that the tail is the same after every front part.
- **Split 2, by position:** record whether the switch ever happens inside a page, and whether it lines up with line, page, sheet or scribe-hand boundaries.
- **Null:** shuffle the tail labels among words of the same front part within the section. Also run the same test on Latin with a planted per-page switch, to show the test can find one.
- **Points to a mechanical process:** a pure page effect with no interaction. Switches flip only at page edges, flip independently of each other, and drift page to page.
- **Points to meaningful text:** the tail choice depends on the stem (a significant interaction). It moves with which other words the page uses, and flips happen mid-page.

**2. A making process a 15th-century person could follow**

1. Keep a small card of three columns: front parts, middles, endings.
2. For each page, set four switches (-ain or -aiin, e or ee, k or t, ch or sh). Copy them from the previous page and flip each one rarely. Each switch applies to the whole page.
3. Mark the paragraph openings. Each paragraph's first line is a "capital line" where t/k becomes p/f. Its first word also gets a gallows sign in front.
4. Write each line as one pass along the card: pick a front part, a middle and an ending, and let the last sign of one word limit the first sign of the next. Restart the card at the line break, so the tie stops there.
5. Give the first word of other lines a small extra prefix (d, y, s, o or l).
6. If the pen stalls, repeat the last word or reuse a line ending. That makes the runs in (e).
7. Put m or g at the line end.

The prediction no other process makes: the page switches act on every stem equally, and they are independent of one another. About four free choices per page should explain the page-level effects, and the page's favourite words should still be there after those four are removed.

**3. The text to rewrite**

Fold every page's four switches into one fixed form. Make every -ain into -aiin, every ee into e, every t into k and every sh into ch. Do it for the whole book, not by page majority. Run the same rewrite on the scrambled control and on a Latin text with planted switches.

If idea (2) is right:
- Page-level spread in tail share drops to the control level.
- The slot-built word count and the tie stay about the same, because the endings are still n and y.
- The many-spellings cipher search should fit better than before (the loss of 28-45 should fall), because the page-level spelling noise is gone.
- Item (b) should shrink but not vanish. Uncommon forms staying on one page is a word-choice effect, not a switch effect.

It is wrong if:
- The tie weakens, because then the switches were carrying structure.
- The page-level favourite words stay as strong as before, because then the page effect is about content, not switches.
- The cipher loss does not move.


### Fable 5

**1. Best lead: (a), the page-level tail choice.**

Test: on every page with ≥20 tokens from the -ain/-aiin families, split those tokens by front part (qok-, ok-, ot-, d-, ch-…). For each page, test whether all front-part families share one -aiin proportion (chi-square homogeneity within page), and whether that page proportion drifts smoothly with folio order (autocorrelation against a page-shuffled null). Null: per-family binomials drawn from the section-wide rate.

Decision rule: if every family on a page moves together under one page parameter, and that parameter co-varies with the other page choices (e/ee, k/t, ch/sh), the tail is a *rendering* setting — like a scribe's ductus — not part of the word. A language would not flip -ain→-aiin across unrelated lexemes in lockstep; that outcome says mechanical. If instead families diverge (qok- words keep their own tail rate regardless of page), the tail is lexical, which keeps meaningful text alive.

**2. The making process: seed-and-mutate, with page settings.**

1. At page start, the scribe fixes that day's conventions — tail length (one or two minims), e vs ee, k vs t lean — by copying the previous page's settings with a small chance of switching. These are penmanship choices, like choosing a hand.
2. Each line starts from a seed word (often borrowed from a nearby line, giving runs (e)). Dress it for position: gallows prefix if it opens a paragraph; p-substitution throughout a paragraph's first line; d/y/s prefix on other line-initial words.
3. Each following word is made by mutating the previous word under the slot grammar — swap the front part, keep or shift the middle — where a small memorized table says which first signs may follow the previous word's last sign. That is the tie, and it dies at the line break because each line restarts from a fresh seed.
4. End the line with final forms (m, g).

Unique prediction: the tie should be **asymmetric**. A left-to-right mutation chain makes the next word's first sign more predictable from the previous word's last sign than the reverse (forward conditional entropy < backward). Phonotactics in real language is near-symmetric; a copy-and-mutate chain is not. Nobody else's procedure predicts a directional tie.

**3. Rewrite: normalize the page settings.**

Map every page to one canonical convention — merge -ain/-aiin, e/ee, k/t twins, ch/sh twins — and also strip the four positional dressings (d). If (2) is right: the type count collapses sharply, page-favourite-word effects (b) and cross-page vocabulary walls largely vanish, while the within-line tie, slot structure, and 24%-cross line-break result stay unchanged, since those come from the chain, not the settings. Proven wrong if pages keep distinct vocabularies after normalization (topic-like content survives), or if the tie weakens — that would mean the tail was part of the mechanism, not an overlay.


### Fable 5.2

**1. Best lead: d(2), the p/f words in a paragraph's first line.**

It is unmeasured, and it can show whether dressing is a late layer laid over finished words, and where those words came from.

- **Count:** take every p/f word in paragraph-first lines. Swap p→t, p→k, f→t, f→k. Record whether the result occurs (a) elsewhere on the same page, (b) in the three lines just before, (c) on a matched page of the same section.
- **Null:** the same swap done on t/k words in body lines (the ordinary t↔k twin rate), plus the same test on page-shuffled text.
- **Also count:** p/f plus t/k per first line against t/k per body line. Equal totals mean p replaces t/k; a higher total means p is added.
- **Decides:** same-page hits at about twice the other-page rate, with equal totals, mean dressing is a substitution on page-local words.
- **Meaningful text:** undressed words are a frequency-weighted sample of the whole page.
- **Mechanical process:** undressed words match the lines just before far better than the rest of the page.

**2. Making process: "copy from above, change one slot".**

1. Keep a small table of fronts, middles and tails.
2. At each page or sitting, fix a setting: one tail (-ain or -aiin), one e-length, a lean to k or t.
3. Write the first line by building words from the table, each front chosen by a fixed rule from the previous word's last sign (the tie).
4. For every later line, start afresh from the line above: take a word near the same position, change one slot, then continue rightwards with the tie rule. The tie therefore stops at the line break.
5. A rare form, once made, is copied downwards for a few lines until it gets changed away (the runs).
6. Last, dress by position: a gallows on the paragraph's first word, p for t/k across its first line, d/y/s on line-first words, m at line end.

**Unique prediction:** a word's one-sign-different partner sits in the line directly above, near the same horizontal position, more often than two lines up. Resemblance falls off with line distance, not with word-count distance, once both are controlled. A meaningful text or a pure table process predicts no such vertical preference.

**3. Rewrite: undo all positional dressing.**

Strip the paragraph-first gallows. Turn first-line p/f into whichever t/k twin the page attests. Strip line-first d/y/s where the remainder is attested on the page. Leave -m words unchanged but flag them.

If I am right:

- The tie still fails to cross the line break (stays near 24%).
- Once-only words fall sharply.
- A classifier can no longer tell first lines from body lines above chance.
- The vertical resemblance gets stronger, because dressing was hiding matches.

**Proved wrong if:** line-break crossing rises towards the prose level (70% or more). Then the "line as unit" result was an artefact of dressing, and step 4 is false. Also wrong if undressed words are unattested above the matched-random rate, since dressing would then be real vocabulary.


### GPT-5

1) Best lead to test next: d(2) — “first paragraph line packed with p/f words that look like the page’s ordinary t/k words with p in their place.”

How to test:
- Data split: Within each page, mark tokens on the first line of each paragraph vs all other lines.
- Count 1 (enrichment): Compute the odds ratio ORpf = (p/f-start rate on first lines) / (p/f-start rate off-first lines). Null H0: ORpf ≈ 1. Use bootstrap CIs over pages and sections (Currier A/B, baths).
- Count 2 (pairing): Define a front-slot mapping t/k ↔ p/f while keeping the page’s usual prefix family (q/o/l/ch/sh) intact. For each first-line p/f token, strip the front core letter (p/f) and test if the same remainder (middle+ending) occurs off-first-line with a t/k core on the same page. Report matched-pair fraction versus two nulls: (i) page-level random line labels; (ii) the scrambled-copy pages.
Decision:
- Mechanical positional dressing: ORpf >> 1 and matched-pair fraction >> both nulls; remainder distributions (middle+ending) on first-line p/f closely match off-line t/k remainders (e.g., small EMD or chi-square).
- Not mechanical/positional: ORpf ≈ 1 and/or pairing near null; or p/f first-line remainders differ systematically from off-line t/k.

2) A concrete making process (15th century plausible):
- Page setup: Before writing, pick page “dial” settings: tail choice (-ain vs -aiin), twin leans (k vs t; ch vs sh; e vs ee), and a page-favourite stem/end list. This yields page-level flavour and drifting across pages.
- Line-by-line generation:
  - Start a paragraph: First word gets a gallows prefix (decorative capital).
  - First line mode: apply a positional transform to the core front letter family t/k → p/f on that line’s tokens; allow extra small prefixes (d/y/s/o/l) at line starts.
  - Within a line: select stems from the page-favourite set; build slot-wise (front–middle–end). Enforce the intra-line tie: the previous word’s last sign class constrains the next word’s front class. Add thin local copying (mutate one sign; sometimes repeat).
  - Line end: prefer m/g endings; break resets the tie.
  - Rare-form runs: occasionally toggle a run mode (for 3–8 consecutive lines) that boosts a rare ending or form; in baths, insert a “p-line” periodically (every 3–5 lines).
Unique measurable prediction:
- On a page, first-line p/f tokens share the same remainder inventory as off-line t/k tokens with very high overlap (e.g., Jaccard > 0.7), but this overlap collapses when comparing p/f off-first-line vs t/k off-first-line.

3) Rewrite to build and re-test:
- Rewrite: Undo positional dressing. Map first-line p/f cores back to t/k where a same-page remainder twin exists; drop extra tiny prefixes at line starts; strip paragraph-initial gallows; normalize line-final m/g to their common non-edge endings.
Expected if (2) is right:
- Line-edge effects flatten: ORpf → ~1; line-initial prefix excess returns to page baseline; autocorrelation peaks for “p-lines” in bath pages disappear; intra-line tie measures remain (line-break still kills them).
Wrong if:
- After rewrite, ORpf stays high, pairing remains elevated, or p-line periodicity persists; or the remainder overlap does not collapse as predicted.


### Gemini 3.1 Pro

**1. BEST LEAD: Positional Dressing (d2) — First-Line p/f substitution**
The claim that paragraph-initial lines swap standard *t/k* characters for *p/f* characters is the most critical to test. If layout dictates spelling, it strongly points to a generation mechanism over natural language.
*   **The Test:** Extract all paragraph-first lines. Identify all words containing *p* or *f*. Replace *p* with *t* and *f* with *k*. Compare this altered vocabulary to the standard vocabulary of the remaining lines in the same paragraph/page. 
*   **The Null:** The altered *p/f* words produce illegal strings or vocabulary that does not exist in the rest of the paragraph.
*   **The Deciding Result:** If replacing *p/f* with *t/k* yields the exact standard vocabulary of the page at high rates, the process is likely **mechanical**—a scribe adding "top-line flourishes" to base stems. If the *p/f* words remain morphologically distinct or map to entirely different word classes, it points to **meaningful text** (e.g., a grammatical marker for new sections).

**2. THE MAKING PROCESS: "Base Menu & Margin Modifiers"**
A 15th-century scribe could produce this using a two-step mental or physical lookup system:
*   **Step 1 (The Page Menu):** Before starting a page, the scribe selects a "menu" of approved endings (e.g., *-aiin* instead of *-ain*, *-eedy* instead of *-edy*) and a base stem pool. This creates the page-level tail choice (a).
*   **Step 2 (Drafting the Line):** The scribe builds a line token-by-token. They select a front-middle stem, then attach a page-menu ending (creating slots). To maintain flow, the scribe uses the previous word's tail to constrain the next word's start (creating the intra-line tie). 
*   **Step 3 (Dressing the Layout):** Flourishes are applied based *strictly on where the pen is on the page*: adding a gallows to the very first word; using the ornate *p/f* variants instead of *t/k* on the top line (d); prepending *d, y,* or *s* to words touching the left margin to make a clean edge; and appending *m* or *g* to stretch words to hit the right margin. Line-scale runs (e) happen when the scribe loses their place in the source/mental pool and repeats a recent stem sequence on the line below.
*   **Unique Prediction:** The character-level "tie" rules connecting to a *p/f* word in line 1 will statistically match the ties connecting to a *t/k* word in line 2+. The tie ignores the flourish.

**3. A VERSION OF THE TEXT TO BUILD: The "Undressed" Text**
*   **The Rewrite:** Strip all positional dressing. Delete paragraph-initial gallows. Convert first-line *p/f* to *t/k*. Strip line-initial *d/y/s* and line-final *m/g*. Finally, merge page-level twin tails (e.g., convert all *-aiin* to *-ain*). 
*   **If Right:** When run through the battery, the global vocabulary size will collapse drastically, yet the strength of the intra-line "ties" will *increase* and become uniform across the whole text, proving the dressing was a superficial layer hiding a simpler mechanical engine.
*   **If Wrong:** Stripping these elements will create thousands of "illegal" Voynichese words that appear nowhere else in the manuscript, and the tie metric will degrade, proving these affixes are integral, functional morphology, not layout dressing.


### Grok 4.7

1. Best lead: (d2), still unmeasured. Do not test “p/f like line starts”; that is already known. Test a substitution.

On each page, take paragraph-first-line words with gallows p or f. Rewrite that gallows to the page’s own majority of t versus k (qop→qot or qok, and the f and unprefixed pairs). A hit is a rewrite attested on that same page off the first line. Three nulls, fixed in advance: the same rewrite on mid-line p/f words; first-line labels shuffled inside the page; gallows swapped to a random other gallows, not the page’s t/k. Require the excess over the best null in bath and herbal sections separately, so one section cannot carry it.

Mechanical: hits only for the page’s t/k, and only on first lines — a position-locked rewrite of ordinary page words. Meaningful, or a real extra lexicon: hit rate at the null. Hits on mid-line p/f words too mean a spelling pair, not dressing; do not promote it.

2. Making process. He does not compose across the line break. He keeps a page sheet and the line he just wrote.

Open the page by copying the previous page’s tail palette and flipping one binary (ain/aiin, e/ee, ch/sh, or k/t). That tail is mandatory on every stem. Rare cores are coined once and stay on this sheet.

Write a line left to right. Paragraph start: ordinary core, gallows in front. That paragraph’s first line: in the gallows slot write p or f, not t or k. Other lines: prefix d, y, s, o, or l, then ordinary cores. Each next word comes from the sheet, or from the line just written with one sign changed. Attach the page tail. Choose the onset from a short list allowed after the previous word’s last sign. Near the right edge, end on m or g. Line break: clear the onset constraint. A rare core is reused for a few lines, then dropped. Every few lines, repeat a p-line even if no new paragraph starts.

Unique prediction: affix and tail are separate layers. Once page is controlled, line position does not predict ain/aiin, and line-final m/g cores match mid-line cores on that page. Whole-word copying keeps tail entangled with position. Wrapped prose keeps the onset constraint across the break.

3. Rewrite. Undress, do not reinterpret. Strip paragraph-initial gallows. On paragraph-first lines, map p/f to that page’s majority t or k. On other line starts, strip one leading d/y/s/o/l only if the remainder is attested on the page. Leave tails and line breaks.

If the procedure is right: body tie inside the line stays; cross-line tie stays far below the wrapped-prose benchmark; first-word hapax excess falls to the matched-random rate; the page ain/aiin contrast is unchanged; type count falls; cipher fit loss stays large, because dressing was not the missing cipher.

Wrong, and the procedure is dead, if undressing makes the tie cross the break at prose-like rates — the line was wrapping, not a production unit — or if first-line p/f rewrites miss same-page t/k words at the null.


### Mistral Large

### **1. BEST LEAD: Positional Dressing (d2) – First-Line p/f Words**
**Test:** Measure whether *p*- and *f*-initial words in the first line of a paragraph are systematically derived from the page’s *t/k*-initial words (e.g., *qopchedy* vs. *qotchedy/qokchedy*). **Null:** The *p/f* words are random variants, not tied to *t/k* words.

**Method:**
- For every first-line *p/f* word, check if its stem (after removing *p/f*) exists as a *t/k* word on the same page.
- Compare to a control where *p/f* words are randomly reassigned to stems from other pages.
- **Expected meaningful text:** >80% of *p/f* words match *t/k* stems on the same page (suggesting deliberate substitution).
- **Expected mechanical process:** <30% match (random noise).

**Why:** If *p/f* words are *t/k* words with a prefix, it implies a rule-based transformation, not free variation. This would link positional dressing to the slot-based word structure, suggesting a generative process.

---

### **2. THE MAKING PROCESS: A Two-Stage Template System**
**Step-by-step procedure:**
1. **Page-Level Template:** The scribe selects a "flavor" for the page (e.g., *-ain* vs. *-aiin*, *k* vs. *t* twins). This is written on a slip or memorized.
2. **Line-Level Slots:** For each line, the scribe picks a "front" (e.g., *qok-*, *ot-*) and a "middle" (e.g., *-che-*, *-sh-*), then appends the page’s chosen tail (*-ain* or *-aiin*).
3. **Positional Dressing:**
   - **Paragraph start:** Add a gallows to the first word.
   - **First line:** Replace *t/k* with *p/f* (e.g., *qotchedy* → *qopchedy*).
   - **Other line starts:** Add *d/y/s* (or *o/l*) to the first word.
   - **Line ends:** Force words ending in *m/g* to the end.
4. **Local Variation:** Occasionally repeat a word, vary a sign, or split/join strings (*ol shedy* ↔ *olshedy*) to mimic natural drift.
5. **Runs:** For thematic sections (e.g., bath pages), reuse a "p-line" template every few lines to create rhythm.

**Unique Prediction:** *First-line p/f words should cluster in frequency with their t/k counterparts.* If *qotchedy* is common on a page, *qopchedy* should appear in the first line at a rate proportional to *qotchedy*’s frequency. Other models (e.g., cipher, glossolalia) would not predict this correlation.

---

### **3. VERSION TO BUILD: Undo Positional Dressing**
**Rewrite:** Remove all positional modifications:
- Strip gallows from paragraph-first words.
- Replace first-line *p/f* words with their *t/k* equivalents (e.g., *qopchedy* → *qotchedy*).
- Remove *d/y/s/o/l* from other line starts.
- Reassign *m/g*-ending words randomly within lines.

**Expected Outcome if (2) is Right:**
- The "tie" (last sign → next word’s first sign) should **weaken** (fewer constraints without prefixes).
- Line-scale runs (e) should **persist** (they’re not positional).
- Page-level tail choices (a) should **remain intact** (they’re independent of dressing).

**Proves It Wrong If:**
- The tie **strengthens** (suggesting positional dressing was masking noise).
- Runs (e) **disappear** (implying they were artifacts of dressing).
- Page-level patterns (a) **break** (implying they depended on dressing).

**Why:** This tests whether positional dressing is superficial (as in a template system) or structural (as in a cipher). If the text’s core patterns survive, the template model gains support. If they collapse, the process is more integrated.


### DeepSeek V3.1

1. **BEST LEAD: Item (d) — Positional Dressing.**  
Test: Quantify the rate of p/f substitutions in the first line of paragraphs (e.g., count words like *qopchedy* vs. *qotchedy* on paragraph-initial lines vs. elsewhere). Null: p/f words are no more frequent on first lines than elsewhere. Result: If p/f words are overrepresented on first lines (especially substituting for t/k), it suggests intentional formatting—like a scribe decorating paragraph starts. This points to meaningful text (stylistic convention) if patterned; if random, it might be mechanical (e.g., cipher padding). Also test (d3): check if line-initial words often add d/y/s/o/l prefixes beyond base forms.

2. **MAKING PROCESS:**  
A 15th-century scribe could use a **template-driven method**:  
- Each page has a fixed set of "tail" morphemes (e.g., -ain/-aiin) chosen per page (a).  
- Words are built from slots (front-mid-tail) with a Markov chain per line (explaining the "tie" within lines).  
- For paragraphs: first word adds a gallows prefix (d1); first line substitutes p/f for t/k (d2); other line starts add d/y/s (d3); line ends favor m/g (d4).  
- Line-scale runs (e) arise from reusing a rare form temporarily (e.g., a borrowed phrase or cipher key).  
**Unique prediction:** The p/f substitution in first lines should *only* occur there and should map 1:1 to t/k forms elsewhere (e.g., *qopchedy* only in first lines, *qotchedy* elsewhere). No other process predicts this specific, position-limited swap.

3. **REWRITE RULE:**  
**Undo positional dressing:** Remove gallows from paragraph-first words, strip d/y/s/o prefixes from line-initial words, revert p/f to t/k in first lines, and move line-final m/g words inward. Then re-run measures:  
- The "tie" (word-word transition bias) should weaken at line breaks (since dressing breaks continuity).  
- Line-scale runs (e) might persist if they are content-driven, not positional.  
- If the text becomes more uniform (e.g., word slots stabilize), it supports the dressing hypothesis. If no change, the patterns are inherent to the content, not production.


### DeepSeek R1

**1. BEST LEAD: Test item (d2)** - "the paragraph's whole FIRST LINE is packed with p and f words" replacing t/k sounds.  
*How to test:* Take all paragraph-first lines. For each page, compare high-frequency k/t-initial words (e.g., *qotchedy*, *okain*) in normal positions vs. their p/f counterparts (e.g., *qopchedy*, *opain*) *only in first lines*. Run a paired test (Wilcoxon signed-rank):  
- **NULL:** P/F forms appear in first lines at rates matching their k/t versions' *random* line-1 occurrence (compute baseline from section).  
- **Decide:** If p/f forms dominate first lines (>95% of expected k/t slots) and k/t forms are suppressed below chance, it confirms positional dressing. **Meaningful text** would show weaker, inconsistent replacement (e.g., p/f forms scatter throughout). **Mechanical process** predicts near-total substitution.  

**2. MAKING PROCESS:**  
A 15th-century scribe could use a **top-down positional mapper**:  
1. **Generate base sequences:** Create lines of "base words" using standard slots/generators (fixing word-shape rules).  
2. **Apply page-level rules:** Select suffixes/variants consistently per page (e.g., -ain/-aiin per (a)).  
3. **Apply positional rules *after* line generation:**  
   - For paragraph starts: Insert gallows prefix (d1), replace k/t with p/f *throughout first line* (d2).  
   - For other line starts: Add prefix (d, y, s, etc.) to existing word (d3).  
   - Shift m/g-final words rightward to line-end slots (d4).  
4. **Copy locally** to fill gaps, creating runs/thin copying (e).  
*Unique prediction:* **Page-level variant choice (a) and positional dressing (d) are statistically *independent*.** A page using "-ain" could show *any* positional rule strength, measured by consistency of p/f replacement (>95% vs. ~60% if ad-hoc). Rivals (e.g., cipher dialects) would link variant choice *to* position.  

**3. REWRITE TEXT:**  
**Strip positional dressing:**  
- Remove gallows from paragraph-first words.  
- Convert p/f back to inferred k/t in paragraph-first lines (e.g., *qopchedy* → *qotchedy*).  
- Remove d/y/s prefixes from line-start words.  
- Leave m/g-final words untouched (positional but not "dressed").  
*Prediction if mapper correct:* Core measures **improve**:  
- Line-as-unit behavior strengthens (initial signs correlate *better* without added prefixes).  
- Word-tie strengthens (initial/medial signs stabilize after k/t restoration).  
- Known cipher fit loss *decreases* by ~10 points (removing noise).  
*Proof against:* If undressing *introduces* new anomalies (e.g., word slots disintegrate), the positional elements were structural, not added.


### Llama 3.3 70B

**BEST LEAD:** Item (d) POSITIONAL DRESSING is the most worth testing next. To test it, we can count the frequency of p and f words in the first line of each paragraph and compare it to their frequency in the rest of the text. We can also measure the similarity between these words and the page's ordinary t/k words. A significant difference in frequency and similarity would suggest that positional dressing is a deliberate feature of the text, pointing to a meaningful text. On the other hand, if the frequency and similarity are similar to chance, it would suggest a mechanical process.

**THE MAKING PROCESS:** One possible procedure for producing the text is as follows:

1. Choose a page-level theme or topic.
2. Select a set of word roots and tails (e.g., -ain, -aiin, -edy) associated with the theme.
3. Generate a set of words by combining the roots and tails, using a set of rules to determine the combination (e.g., "qok-" words always take the -ain tail on this page).
4. Use a set of templates to arrange the words into lines, with the first line of each paragraph receiving special treatment (positional dressing).
5. Add line-scale runs and neighbour habits to create a sense of flow and cohesion.

This procedure predicts that the frequency of word roots and tails will be correlated across pages, but not within pages. This is because the page-level theme determines the choice of roots and tails, but the word-level combination is determined by the rules.

**A VERSION OF THE TEXT TO BUILD:** Let's propose a rewrite that undoes positional dressing by replacing the first word of each paragraph with a randomly selected word from the rest of the paragraph. If our proposed making process is correct, this rewrite should disrupt the correlation between word roots and tails across pages, but not within pages. Specifically, we expect to see a decrease in the frequency of p and f words in the first line of each paragraph, and a decrease in the similarity between these words and the page's ordinary t/k words. On the other hand, if the rewrite has no effect on these measures, it would suggest that positional dressing is not a crucial feature of the text, and our proposed making process is incorrect.


### Qwen3 235B

**1. BEST LEAD: (a) – Page-level tail choice**  
Test: For each page, count the ratio of *-aiin* to *-ain* forms across **all** word stems (e.g., *ok-*, *ot-*, *qok-*). Split: Compare pages where *-aiin* dominates (>70%) vs. *-ain* dominates. Null: Randomly reshuffle tail assignments per stem within each page (preserving counts, breaking page-level coherence). Measure: Cross-page drift in tail preference (e.g., gradient from *-ain* to *-aiin* over 3–5 pages) and co-occurrence of the same tail across unrelated stems on a page.  
If tail choice is **global per page** (high intra-page correlation, low stem specificity, smooth drift), it points to a **mechanical or procedural constraint**—e.g., a shifting cipher setting or ink adjustment. If tails are **stem-locked regardless of page**, it supports **meaningful morphology**. But observed stem-independent tail swapping per page contradicts natural language and favours **process over semantics**.

**2. THE MAKING PROCESS: The Rotating Quill Mechanism**  
A scribe uses a split-nib quill or dual-ink setup, where minor pressure or rotation changes the output of a sign. Step-by-step:  
- Words are built in slots (prefix + stem + suffix) from a fixed list.  
- The scribe composes **line by line**, enforcing a **transition constraint** (tie) via muscle memory or a guide pattern (e.g., last stroke of word shapes first stroke of next).  
- At the **start of each page**, they adjust the quill (e.g., rotate 90°, switch ink reservoir), which systematically alters certain signs: *-ain* → *-aiin*, *k* → *t*, *ch* → *sh*. This explains **(a)**.  
- For **positional dressing (d)**:  
  - Paragraph start: add gallows (rubrication-like emphasis).  
  - First line: press harder → p/f variants (ink bloom).  
  - Line-medial: add d/y/s via flick stroke.  
  - Line-end: m/g as stop marks.  
- **Line-scale runs (e)**: Temporary reversion to prior quill state (e.g., misaligned nib) creates brief recurrence of rare forms.  

Predicted unique measure: **Correlation between tail variants and independent sign twins (e.g., pages with more *aiin* also have more *ee*, *sh*, *p*)** — a **multi-sign coherence shift** not expected in linguistic drift.

**3. VERSION TO BUILD: Merge all -ain/-aiin variants to -ain per page**  
Rewrite: Replace every *-aiin* with *-ain* on every page, preserving all other structure.  
If the **Rotating Quill** is right:  
- The **page-level tail coherence (a)** vanishes.  
- **Line-scale runs (e)** should weaken (fewer rare form clusters).  
- **Tie strength within lines** should **increase slightly**, as reduced variation sharpens transition patterns.  
- **Thin copying** should **drop**, as local similarity was partly artifactual from quill state.  
If instead **meaningful morphology** were behind *-aiin*, merging would **worsen slot predictability** and **break the tie** — but if the tie **improves**, it proves the variation was **noise from a mechanical process**, not linguistic.  
Failure: If no measure shifts, the tail choice was ornamental or random — but given its page-wide consistency, that would still refute semantic content.

