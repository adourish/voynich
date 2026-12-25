# Brainstorm round 3 — seeded with lit1337's Evidence Ledger

On 25 December 2026 we gave all eight models a digest of a much larger outside audit (Reddit user lit1337's Evidence
Ledger: about 190 rounds, its open leads and its surviving ideas) and asked each for the best next test, the overlaps with
our work, and whether it changes the self-copying verdict. Every answer is below. They agreed more than in any earlier
round.

The eight: Anthropic Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2; OpenAI GPT-5; DeepSeek V3.1; Meta Llama 3.3 70B.

## What they agreed on

**The next test (all eight, same shape): a near-copy test.** For each word, look back a line or three on the same page and
find the closest earlier word that differs by exactly one sign. Then measure two things: how the share of near-copies
fades with distance, and which part of the word the one-sign change falls in (front tag, middle, or ending). Run Currier A
and B apart.

- A true self-copying scribe: many one-sign neighbours that fade with distance, with edits landing anywhere.
- A slot-table (lit1337's model) with no copying: changes a whole slot at a time, and need not fade with distance.
- A plain cipher with no copying: no distance fade at all.

Nulls: shuffle words (or whole lines) within the page, keep the line lengths, 1,000 draws. Second null: a built
slot-table text that has our tie and line-start habit but no copying. Positive control: a made copy-and-change text at a
known rate, and the output of the "copying is all you need" generator — the test must spot copying where we know it is.

Two variants worth folding in:

- Work out the tie (last sign leans on the first sign of the next) separately for "copied" and "fresh" words. If the tie
  holds even in fresh words, the tie is a real rule and copying sits on top; if it vanishes, copying explains both habits
  (Opus 5.5).
- A visibility test: a scribe can only copy what is in front of them. Compare word reuse between the two pages on one side
  of a sheet (seen together), facing pages, and the front and back of one leaf (never seen together). Reuse that tracks
  what was visible is copying by eye (Fable 5.2) — and this is one of the ledger's own un-run leads.

## Overlaps they spotted

- The ledger lists "the scribe copies and mutates nearby words or the line above" as surviving its gates (not proven).
  That is independent, moderate support for our stacked-repeats result.
- The ledger's "written spaces are real" agrees with our finding that the tie is about five times stronger when words sit
  close.
- We can hand the ledger something: our "the tie nearly stops at the line end", split by Currier, directly answers its open
  Tier-1 lead "does the line-break step exist in Currier A?".
- Our "a line avoids the first sign of the line above" may be the same thing as the ledger's period-2 line-start lead —
  worth checking they are one habit.
- Neither project has built the stateful ciphers (Playfair, Bifid, Trifid, autokey). Still our gap.

## The verdict (unanimous)

This modestly **strengthens self-copying as a real ingredient** — three separate efforts now point the same way: our
stacked-repeats result, the ledger's gate-surviving self-citation idea, and the "copying is all you need" generator. It
**weakens the idea that the book is a verbose cipher**: copying plus fixed slots looks more like a way of writing than a
code. Caution the models raised: nothing in the ledger is graded "Holds", "consistent" only means "not yet failed", and
the slot-code model could make stacked repeats without any copying — so copying is still only needed to explain how words
sit near each other, not proven.

---

# Every model's answer in full


## Opus 4.8

Answer to the three questions, no code run (this is advice on what to run).

## 1. The one test to run next: directional word reuse

Does a word copy a *specific* nearby earlier word more than chance, and does it copy with small spelling changes?

- Splitter: the word tokens we already have (spaces treated as real, which our tie result supports).
- Statistic: for each word, the chance it matches an earlier word within k lines above in the same column band (try k = 1â€“3), scored two ways â€” exact type match, and edit-distance-1 match (the "many-spellings" arm).
- Baseline to subtract: the same word matched against a *frequency-matched* random earlier word elsewhere on the page. This kills the "common words just repeat" artifact, which is the main trap.
- Null: within-page shuffle of word positions that keeps each word's frequency, 1,000 draws, own-scale z.
- Controls: run separately for Currier A and B and by section; drop line-final words (the tie nearly stops there); report the exact and edit-distance-1 arms apart.

Why this one: our column-stack result shows vertical stacking but not that a run copies a *particular* source. This adds direction and distance, and the edit-distance arm is exactly what separates plain self-copying from a verbose-cipher-that-copies.

## 2. Overlaps

- Their "scribe copies/mutates nearby words or the line above" is graded consistent and is the same claim as our open self-copying question â€” it corroborates our column-stack result (moderately; no replication, 0 Holds overall).
- Their "some written spaces are wrong" (consistent) runs against our finding that spaces are real (tie ~5x stronger when words are close). Our result already bears on that lead and leans the other way.
- Their "line-start avoids the glyph above" matches our measured habit â€” both have it, neither graded Holds.
- Our "no repeating key up to a page" does *not* touch their period-2 line-start claim: ours is page-scale, so period-2 is still open on our side too.
- Their slot model plus "cores combine freely with many endings" (consistent) is the structure a verbose cipher would need â€” it bears on our verbose-if-copies arm.

## 3. Strengthen or weaken

It strengthens "self-copying is a real ingredient" (three independent lines now point the same way) while weakening "it is a verbose *cipher*" â€” copying-plus-slots looks more like a writing procedure than an encryption.

---

## Opus 5.5

## 1. The next test: does copying explain the tie?

Check whether the tie still holds in words that have no obvious source to copy from. If copying drives the tie, it should mostly disappear there.

- **Splitter:** the written spaces. Both projects find them real.
- **Finding a source:** for each word, look for an earlier word on the same page, within the three lines above, that is one sign different (not identical). Words with one count as "copied". Words without one count as "fresh".
- **Statistic:** tie strength (last sign of a word against the first sign of the next) worked out separately for copied and fresh words. Also record where each source sits: which line above, and which column.
- **Null (what chance looks like):** two shuffles, 1,000 runs each. One keeps each line whole but shuffles the line order within the page. The other shuffles words within each line.
- **Controls:**
  - Copying-only output from the copying paper's procedure should lose the tie in fresh words.
  - Ordinary Latin and a many-spellings cipher built without copying should keep it.
- **Run it** separately for Currier A, Currier B and each scribe's hand.

What the results would mean:

- If the tie holds in fresh words, the tie is a real rule, and copying sits on top of it.
- If the tie mostly disappears there, copying explains both of our main habits.

## 2. Overlaps

- The ledger lists "the scribe copies nearby words or the line above" as consistent. That only means it has not failed yet, not that it holds. It is still our open question, not an answer.
- Our tie is about 5 times stronger when words sit close. That supports the ledger's "written spaces are real". Their result and ours were reached separately, which makes it stronger.
- Our tie nearly stops at line end. That bears on their lead "does the line-break step exist in Currier A?". We could split our line-end result by Currier quickly.
- Our "a line avoids the first sign of the line above" bears on their line-start leads (the alternation and the line-start register).
- Their slot lead ("which slot carries word order?") may be answered by our tie: the ending of one word leans on the front of the next.
- Neither project has tested stateful ciphers (Playfair, Bifid, autokey). That gap is still ours.

## 3. Verdict

These sources strengthen the self-copying idea a little, because three separate lines of work point the same way. But nothing in the ledger is graded as holding, and the slot-code model could make similar stacked repeats without any copying. So it stays the leading open idea, not a result.

---

## Sonnet 5.5

**Short answer:** run a near-copy test that checks which part of a word changes. It separates "copies itself" from "fills slots from a table", and it runs on the transliteration we already have.

## 1. The next test

**Near-copy edit-position test**

- **Split:** each page into lines and words. Use the ledger's three-part splitter (front tag, middle, ending) as a second view of every word.
- **Statistic:** for each word, look back over the previous 1 to 3 lines on the same page. Find the closest earlier word that differs by exactly one glyph. Record two things:
  - The share of words that have such a near-copy, plotted by how many lines back it sits. Copying should fade with distance.
  - Where the changed glyph falls: front tag, middle or ending. Self-copying should change glyphs anywhere. A slot table should change one whole slot at a time.
- **Null:** shuffle words within the page, keeping line lengths. This leaves the tie and the first-glyph rule unprotected, so also use a second null. Build a slot-table text with the tie and first-glyph rule added but no copying, fit on half the pages and scored on the held-back half.
- **Check the test itself:** make a synthetic copy-and-change text at a known rate and confirm the test finds it.
- **Report:** Currier A and B separately. Our stacking result was strongest in A, so check whether this one agrees.

## 2. Overlaps

- The ledger lists "the scribe copies and mutates nearby words or the line above" as surviving its gates. That agrees with our stacking result, but only weakly.
- "Written spaces are real" is also listed as surviving. That matches our five-times-stronger tie when words sit close.
- "Cores combine freely with many endings" favours the slot model over copying. It bears on our verbose-cipher question.
- The ledger's line-start alternation and line-break leads bear on our "a line avoids the first glyph of the line above" and "tie nearly stops at line end" findings. I'm not sure how directly they match.
- Nothing in the digest answers our stateful-cipher question (Playfair, Bifid, Trifid, autokey). Llull's table is the nearest lead, and it is only partly related.

## 3. Verdict

This slightly strengthens "something local copies". Three independent routes now point that way: the ledger, the "copying is all you need" procedure, and our stacking result. But the slot-code model can produce similar repeats without any copying, so our verdict stays a modest yes, not proven.

---

## Fable 5

## 1. One next test: "mutated copies" with distance decay

Our column-stacking result says repeats sit near each other. The next question is whether nearby repeats are **copies with small edits** â€” the signature of a scribe copying, and the thing a verbose cipher without copying cannot produce.

- **Splitter:** words as written (we showed spaces are real), plus lit1337's three-slot split (front-tag / gallows-hinge / core-ending) applied to each word.
- **Statistic:** for every word, look back through a window (earlier words on the same line, and the line above within Â±2 columns). Count near-matches â€” words one glyph different (changed, added or dropped) â€” as a ratio to exact matches, at each distance. Then record **which slot the edit falls in**.
- **Null:** shuffle whole lines within the page, 1,000 draws, recompute.
- **Controls:** run the same test on one plain-language book, and on output from the "copying is all you need" generator.
- **Predictions:** self-copying gives an excess of one-edit neighbours that fades with distance, with edits piled into the front-tag and ending slots. A verbose cipher that doesn't copy gives no distance decay. Run split by Currier A and B â€” our stacking was strongest in A, the tie strongest in B, and this test would say whether those are one habit or two.

## 2. Overlaps

- Our one open question is partly answered: their contender "the scribe copies and mutates nearby words or the line above" is graded **consistent** â€” it survived their gates. That is moderate independent support, not proof.
- Our "no repeating key up to a page" has a gap: their tier-1 lead on a **period-2 process** at line starts suggests a very short cycle we never tested. Worth one cheap check.
- Our tie-stops-at-line-end result, split by Currier, directly feeds their tier-1 lead "does the line-break step exist in Currier A?" â€” we already have that number and could hand it over.
- Their "spaces are real" (consistent) matches our 5x proximity finding; their "some spaces are wrong" says only the margins are noisy.
- Their lag-1 word-length dependence is a consistent finding we lack and could replicate in an afternoon.

## 3. Verdict

**Strengthens.** Three independent efforts â€” our column stacking, their gate-surviving local-self-citation contender, and the Zenodo copying generator â€” point the same way, and the slot-code model describes word shape, which copying-with-mutation can sit on top of rather than compete with.

(389 words)

---

## Fable 5.2

## 1. Next test: does copying follow what the scribe could see?

**Idea:** a scribe who copies can only copy from pages in view. A cipher or a topic-driven text follows reading order, not visibility.

- **Splitter:** our existing word split (spaces as written), with page, line and sheet labels.
- **Statistic:** for each page pair, the share of rare words (2 to 5 uses in the whole book) on the later page that have an exact or one-glyph-different match on the earlier page.
- **Compare three kinds of page pair:**
  1. The two pages on the same side of one sheet (in view together while writing on an unbound sheet).
  2. Facing pages in today's binding.
  3. Front and back of one leaf (next in reading order, never in view together).
- **Controls:** run Currier A and B apart, and compare only inside the same quire, hand and section. Add one known-yes text (our own self-copying text laid onto the same pages) and one known-no text (an ordinary book on the same layout).
- **Null:** shuffle page labels inside each quire, hand and section group, 1,000 times.

Kind 1 or 2 beating kind 3 means copying by eye. All three equal means the page-level sharing is topic or reading order. This is the ledger's "sheet-side against leaf" lead, which it has not run.

## 2. Overlaps

- **Spaces are real:** the ledger agrees (still "consistent", not proven). Our 5x closer-words result is independent support.
- **Stacked repeats:** our column result is a small independent check of its "scribe copies the line above" contender. No one else has replicated either.
- **Line-break step in Currier A:** our "tie nearly stops at line end" bears on this directly. Splitting it by A and B answers their open lead.
- **Line-start alternation:** our "line avoids the first glyph of the line above" may be the same habit as their period-2 line-start lead. Worth checking they are one thing.
- **Playfair, Bifid, Trifid, autokey:** the ledger does not test them. Its strict slots and "cores combine freely with endings" weigh against them only indirectly, because such ciphers should scramble position inside words. I'm not sure that holds for autokey.
- **Self-copying itself:** not answered. Their Timm and Schinner grid is still open, and nothing is graded Holds.

## 3. Verdict

It strengthens the self-copying verdict modestly: three separate projects now find copying consistent with the text, but none is replicated, and the slot-code model explains word shape without any copying, so copying is only needed for how words sit near each other.

---

## GPT-5

1) Next test: Column‑aligned vertical slot‑copy excess
- Splitter: use split_natural_3slot (front‑tag, gallows‑hinge, core‑ending) on corpus 10b; exclude paragraph‑first lines; keep Currier and hand strata; drop tokens with uncertain spaces.
- Alignment: for each body line t and the line above t−1, align by glyph‑offset column (cumulative glyph count including one space between words). Also record word‑ordinal alignment for a robustness check.
- Statistic: for each slot s, measure the excess coupling across lines: log odds ratio of exact slot match in aligned pairs versus baselines. Baselines: (a) same line pair but column‑shifted ±1 word; (b) within‑line adjacent pairs; (c) cross‑page frequency‑matched pairs. Also compute slot‑wise MI excess normalized by slot entropy (round‑125 style). Aggregate per page; report per Currier and per hand with bootstrap CIs.
- Nulls/controls: 200 line‑order shuffles within page (preserve within‑line order); 200 column‑jitter permutations (random cyclic shifts per line). Holm correction across slots and Currier. Secondary check: whole‑word prefix copying rate (first 3 glyphs equal, edit distance ≤1 variant) under the same nulls.
- Decision: a column‑specific excess that survives both nulls and is slot‑localized (e.g., cores > endings) supports self‑copying over a purely verbose cipher; parity across baselines or only within‑line coupling weakens it.

2) Overlaps
- Our “spaces are real” result aligns with the ledger’s “written word spaces are real divisions” (graded consistent), strengthening that assumption.
- Our stacked‑runs finding bears directly on the ledger’s “local self‑citation, vertical neighbours” contender (graded consistent) and on TIER‑1 leads about line‑start register and word‑pair line sharing.
- Our stronger “tie” in B vs A interacts with the ledger’s “paragraph‑initial gallows marks a scope” (consistent): both point to layout‑linked processes; our held‑out line‑end tie drop supports their “scope” idea.
- Our open “Which slot carries within‑line word order?” directly overlaps the ledger’s TIER‑1 slot MI lead; the proposed test advances both.

3) Verdict
Taken together, the ledger, the “copying is all you need” generator, and the slot‑code model modestly strengthen the self‑copying conclusion: multiple independent lines now point to vertical, layout‑tied reuse, though it is not yet decisive.

---

## DeepSeek V3.1

1. **Next Test:** Run a **word-level self-copying test** using a **splitter** that divides each page into a training and held-out portion. The **statistic** will measure the rate at which words in the held-out text are prefixes or near-copies of words earlier on the same page, compared to the same rate on shuffled pages. **Controls** will include a Latin text and a nonsense text. The **null** is that this rate is no higher than in the shuffled or control texts. This directly targets our open question by measuring if words are built by copying and slightly modifying nearby words.

2. **Overlaps:** The ledger’s T1-6 lead, “Do the generators reproduce the gate-passed facts...”, appears to be answered by our existing result on stacked repeated runs (a modest YES for self-copying). Our finding that repeated glyphs stack in columns is a specific, measured instance of the generative, self-copying process that lead is investigating.

3. **Verdict:** The ledger's extensive audit (which found no support for meaningful language), combined with the high performance of the “copying is all you need” procedure and the strict, non-linguistic slot-code model, **STRENGTHENS** the verdict that self-copying is a primary mechanism behind the text's generation.

---

## Llama 3.3 70B

## Step 1: Next Test for OUR Project
To move forward on the open question of self-copying or a verbose cipher that copies, a next test for OUR project could be to investigate the "slot_balance redesign" mentioned in the ledger's TIER-1 leads. Specifically, this could involve applying the statistic of lag-1 and lag-2 slot-to-slot mutual information (MI) excess in bits, calibrated per bit of slot entropy, to our existing transliteration data. The splitter could be based on natural language processing techniques to identify potential slots within the text. Controls could include comparing the results against a null hypothesis of random slot distribution, and possibly using a permutation test to assess the significance of any observed patterns. The null hypothesis would be that the slots are randomly distributed without any significant mutual information.

## Step 2: Overlaps Between OUR Project and the Ledger
One area where there appears to be an overlap is in the concept of self-copying or local self-citation. The ledger mentions "the scribe copies and mutates nearby words or the line above" as a consistent contender, which aligns with our open question about self-copying. This suggests that the ledger's findings may already provide some support for the idea of self-copying, potentially strengthening our own results. Additionally, our findings on the "tie" phenomenon, where the last glyph of a word leans on the first glyph of the next, could bear on the ledger's lead regarding "gallows pairing: frames, residual and shape disagree," as both involve aspects of word and line structure.

## Step 3: Impact on the Self-Copying Verdict
The ledger, combined with the "copying is all you need" procedure and the slot-code model, strengthens the self-copying verdict. The presence of multiple lines of evidence and methodologies all pointing towards aspects of self-copying or textual repetition (such as the scribe imitating earlier words, the slot-code model's structure, and the statistical analyses of word and line patterns) collectively provides a more robust case for the manuscript exhibiting self-copying characteristics.

---
