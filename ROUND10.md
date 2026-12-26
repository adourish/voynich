# Round 10: back to the page images

Everything in this project so far ran on a transliteration: a file in which scholars typed each sign as a Latin letter by
eye. The page images themselves were not used for the text. The project owner asked whether we were working from the
real shapes, and the answer was no. So round 10 asked the 13-model panel to design tests on the page images, with one
worry in front: any finding could be a habit of the typists and not of the book. The brief is `round10_brief.txt`; the
13 answers are kept in full at the end.

## The finding most at risk

**All 13 models named the same one: the page spelling settings** ([PAGETAIL.md](PAGETAIL.md)), and in it the two halves
that rest on counting short, identical strokes: `-ain` against `-aiin`, and one e against two. If a typist settled
unclear strokes the same way through a page, that alone would make a page "lean". The other two settings (k or t, ch or
sh) are different shapes and are less at risk.

This matters beyond that one finding, because the page settings are built into the line maker
([LINEMAKER.md](LINEMAKER.md)).

## The tests, grouped

| Kind of test | What is measured on the images | The question | Proposed by | First pick |
|---|---|---|---|---|
| **Count the strokes ourselves** | Cut out each word typed `-ain`, `-aiin`, e or ee; count the short strokes from the ink; work out each page's lean again | Are the page settings in the ink or in the typist? | all 13 | 11 |
| **Do near copies look copied?** | Line up the two word pictures of a near-copy pair and score how alike they are, against the same hand's usual likeness; and whether a near copy sits under its source | Is the book's extra copying done by eye from the page? | Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, GPT-5, DeepSeek V3.1, Llama 3.3, Qwen3 | 0 |
| **Pen refills** | Ink darkness word by word along each line; a sudden darkening marks a fresh dip of the pen | Is the line a real unit of writing? Does the tie weaken after a refill? | Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, Gemini 3.1 Pro, Grok 4.7 | 0 |
| **Spaces from the ink** | Find word gaps from the ink alone, sweep the threshold, and work out the tie again | Do the tie and its stop at the line end depend on where typists put spaces? | GPT-5, Grok 4.7, DeepSeek R1, Llama 3.3, Mistral Large | 2 |
| **Are the marks by place real shapes?** | Height, slant and width of first-word gallows and line-end signs against the same signs mid-line | Is the dressing by place in the ink, and is the line-end m a stretched space-filler? | Mistral Large, DeepSeek V3.1, Qwen3, Gemini 3.1 Pro | 0 |
| **Squeeze at the line end** | Sign width and word gaps against place in the line; the margin left over | Was the wording fixed before the line was written (copied), or fitted as it went? | Fable 5.2, Gemini 3.1 Pro | 0 |

## Guards the panel asked for

- **Do not tune the stroke counter on the typed labels**, or the check goes in a circle. Tune it on made-up cut-outs
  with a known number of strokes (Fable 5.2).
- **Look at whether the counts fall into clean groups** (two strokes, three strokes) or one smear. A smear means the
  typist had to guess (Opus 5.5, Fable 5, Mistral Large).
- **Fading and ink spread can fake a page lean** just as a typist can. Carry ink darkness as a side measure and compare
  within one scribe's hand and one scan sharpness (Opus 4.8, Grok 4.7).
- **Use the places where the two transliterations disagree** as the key test set (Opus 4.8, Opus 5.5, Fable 5).
- **A tighter hand on a page would also look like "more strokes".** That would be a real finding, but about the writing,
  not the wording (Sonnet 5.5).
- **For anything about likeness between words**, compare with the same scribe's ordinary likeness on that page, or the
  result is only handwriting (most models).

## What each outcome of the stroke count would mean

- **Clean groups, and the page lean is still there from the ink:** the settings are the book's. The line maker stands.
- **A smear, and the typed lean follows where the typists disagree:** that half of the finding is the typist's. The line
  maker keeps k or t and ch or sh, and loses the other two.
- **A lean in the ink that follows the scribe's hand, not the page:** it is a scribe's habit, not a page setting.

## What we will run

1. **Count the strokes ourselves**, with the guards above. The page images are downloaded (public Yale scans; pages on
   held-back leaves skipped; the pictures are not republished here).
2. **Spaces from the ink**, because the tie is our central result and rests on typed spaces. An earlier study of traced
   outlines ([GAPS.md](GAPS.md)) found clear spaces are real; this repeats it on the photographs and re-does the tie.
3. **Do near copies look copied, and do they sit under their source?** This goes straight at the line maker's one
   remaining hard miss.
4. **Pen refills**, last: it is the hardest to trust, because fading over 600 years and scan lighting vary more than a
   pen's fading does.

AI wrote and ran this, and no person has checked it.

## The 13 answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired.


### Opus 4.8

**Finding most at risk:** Finding 4 (page spelling "settings"). The note admits -ain/-aiin and e/ee rest on a typist counting near-identical minims — a per-page drift in how one person resolved ambiguous strokes would *produce* exactly this "page leans one way" signal out of nothing.

---

**Test 1 — Minim census (checks Finding 4 against the images).**
*Question:* Is the -ain/-aiin and e/ee page lean in the ink, or in the typist's stroke count?
*Measured:* Cut each typed -ain/-aiin and e/ee word. Count vertical minim strokes by image processing — vertical-projection peaks of ink above baseline, plus a vision model counting strokes on the same crop. Per page, compute the machine lean and correlate with the typist's lean.
*Control/null:* Shuffle word-to-page labels (break any true page effect); machine lean should flatten. Also split by scribe/hand and by scan sharpness — curvature and fading spread peaks and could fake a count. Pages the two transliterations disagree on are the key stratum.
*Outcomes:* Machine lean tracks typist → the page effect is real ink. Machine shows no per-page lean while typist does → Finding 4 is largely a typist habit. Machine leans *differently* → both partly artefact.
*Fools us:* Fading/ink-bleed changes apparent stroke separation page-by-page, mimicking a real page setting. Guard with an ink-darkness covariate.

**Test 2 — Near-copy overlay (something the typed file cannot hold).**
*Question:* Are the ~50% excess one-sign-away word pairs physically re-traced templates, or independently written?
*Measured:* For each close pair on a page, register the two word images (affine align) and measure shared-stroke pixel/contour similarity; compare to similarity of random same-length pairs on the page.
*Control/null:* Same-scribe baseline similarity (one hand is self-similar everywhere); scrambled pairings. A vision model judges real-vs-altered when one member is swapped for a distant word.
*Outcomes:* Close pairs far more image-similar than baseline → mechanical copying/templating, which our line-by-line maker lacks. No excess → the near-copies are a counting coincidence of the alphabet, not a process.
*Fools us:* A self-consistent hand makes *all* its words similar; the baseline must be scribe-matched or the signal is just handwriting.

**Test 3 — Line-end physical reset (new angle, tests the "tie stops at line break").**
*Question:* Does the tie's reset at line breaks line up with a physical pause/re-inking, i.e. is the break a real writing boundary?
*Measured:* Along each line, measure ink darkness, stroke width and baseline drift. Flag line-final words for a darkness jump or pen-lift at the next line-start.
*Control/null:* Compare to mid-line word boundaries (no reset expected) and to prose scribes' known re-ink cadence. Randomise which boundaries are "line breaks."
*Outcomes:* Re-inking concentrates at line starts → the break is a genuine production unit, supporting the restart-each-line model. No physical marker → the reset is a layout rule only, still interesting but not a pause.
*Fools us:* Scan exposure varies down the page, faking darkness steps at fixed positions; normalise darkness per local window.

---

**Run first:** Test 1. Finding 4 is the one whose foundation the brief already flags as a typist's stroke count, and a machine minim census settles book-vs-typist directly and cheaply before anything built on page settings is trusted.


### Opus 5.5

# Round 10: three tests on the page images

I would run Test 1 first. Finding 4 is the one most likely to come from the typist rather than the book.

## Test 1: Count the strokes ourselves (checks finding 4)

a. **Question:** Do the page-level leans (-ain or -aiin, e or ee) still hold when we count the short strokes from the ink instead of trusting the typist?

b. **What we measure:** From the typed file we find every word ending in -ain, -aiin or -aiiin, or containing e or ee, and cut out that part of the word. We count the short strokes by summing the ink in each pixel column and counting the peaks. Each word gets a stroke count and a width, both scaled by the height of its small letters. A vision model gives a second, blind count on 500 crops. Then we work out each page's lean again from the image counts.

c. **Control:** Compare clean separate strokes with merged ones, and check whether the counts fall into separate groups (two, three) or spread out evenly. Measure inside each scribe's hand (the handwriting styles researchers have already told apart), and only on pages with the same scan resolution. Compare against the pages where the two transliterations disagree.

d. **What the outcomes mean:** If the counts fall into clear groups and the page lean survives, the page settings belong to the book. If the counts spread out evenly and the lean tracks typist disagreement, finding 4 shrinks to the k/t and ch/sh leans. If the lean matches scribe hand and not page, these are scribe habits rather than page settings.

e. **How it could fool us:** Strokes squeezed together at line ends, or ink spreading on rough vellum, can merge two strokes into one.

## Test 2: Pen refills and the tie (something a typed file cannot hold)

a. **Question:** Is the tie between neighbouring words tied to the act of writing itself? In other words, does it weaken wherever the scribe stopped to dip the pen?

b. **What we measure:** Ink darkness along each line, word by word, with the vellum's own shade sampled beside each word and subtracted. A sudden jump to darker ink marks a refill. We then compare how strong the tie is across a refill and across a word gap with no refill, at the same position in the line.

c. **Control:** Refill points moved to random places within the same line. Even-lighting checks on blank vellum. Leaving out the pages with known later re-inking.

d. **What the outcomes mean:** If the tie weakens after a refill in the middle of a line, it comes from a short-term writing habit (looking back at the last word), which fits the line-by-line text-maker. If the tie ignores refills but still stops at the line break, the line is a unit that was planned in advance.

e. **How it could fool us:** Later retouching, ink fading, and lighting differences across the scan can all look like refills.

## Test 3: Do near copies look physically copied? (checks finding 5's miss)

a. **Question:** Are near copies (words one sign away from a nearby word) more alike in how they were written than chance would allow?

b. **What we measure:** We cut out every word, scale it to the same height, and measure its slant, letter spacing, stroke thickness and overall shape. The number that comes out is the similarity score of each near-copy pair within 5 lines, set against the score for the same typed words further apart.

c. **Control:** Handwriting drifts a little within any patch of a page, so we take off the average similarity of unrelated neighbouring words. As a second check, we test whether word pictures shuffled within a page fool the measure.

d. **What the outcomes mean:** If near copies are unusually alike, the scribe copied by eye from the page, so our text-maker needs a "look back and change one sign" step. If they are no more alike than chance, the near copies come from the rules, or from the typist splitting one shape into two readings.

e. **How it could fool us:** We may not fully remove the local drift in the handwriting.

## Which to run first

Test 1. It is cheap, it uses only plain image processing, and it directly checks the finding that depends most on the typist. If finding 4 weakens, the page settings in our text-maker have to change before any other test means much.

Most at risk: finding 4, the -ain/-aiin and e/ee page leans, because they depend on a typist counting identical short strokes.


### Sonnet 5.5

**Test 1 — Stroke recount (is it the book's or the typist's?)**

a. Question: do the page-level leans (-ain/-aiin, e/ee) show up when strokes are counted from the pictures, not the typed letters?

b. Cut out every word with a line-and-word finder. Inside each word, count the short upright strokes with a vertical ink-profile and connected-parts count, scaled by the page's letter height. Output: a per-word stroke count and a per-page share of "long" runs. Compare it to the typed label word by word, then page by page. A vision model gets 200 crops and the question "two strokes or three?", scored against a sealed human count.

c. Null: shuffle the typed labels within each page, and re-run on a down-sampled, blurred copy of each page. Also compare pages by scan resolution, fading and curvature. Check stroke spacing on a fixed sign, such as a plain "o", to measure the scribe's hand.

d. If the lean survives in the image counts and is stronger than the null, the page settings are in the book. If it fades, it came from the typist's counting. If image counts lean but not with the typed labels, the typist is unreliable here.

e. The lean may come from the pen, not the text. A tighter hand or a new ink session on a page looks like "more strokes". That would be a real finding, but about writing, not wording.

**Test 2 — Ink restarts along a line (something a typed file cannot hold)**

a. Question: was the text written in short runs, and do the runs line up with the typed breaks (tie stopping at line ends, page settings)?

b. Measure ink darkness, stroke width and baseline drift for each word, then smooth along the line. A sudden dark jump marks a pen re-dip. A slant or width change marks a pause. Output: a restart position for each line, then the share of restarts that fall on line starts, paragraph starts and spelling-setting changes.

c. Null: place the same number of fake restarts at random word gaps in the same line. Control for parchment tone, show-through and lighting by using the empty margin beside each line as the baseline.

d. If restarts sit at line starts and setting changes, writing was done in physical bursts, which fits our line-by-line maker. If they sit at random places, line breaks are page layout only. If they sit at neither, the settings are not tied to writing sessions.

e. Later retouching and uneven fading give false jumps. Vellum thickness changes darkness without any pen event.

**Test 3 — Near-copy by picture (does "one sign away" mean one sign away?)**

a. Question: are the extra near copies a real habit, or the typist's choice of how to type the same shape?

b. Take pairs of words typed one sign apart within a nearby window. Also take typed-identical pairs and random pairs. Align the crops and compute a shape distance (contour or feature similarity, plus a vision model's "same or different?").

c. Null: pairs matched for length, page and distance. Control for scan scale by normalising to letter height.

d. If the one-apart pairs look as close as the typed-identical pairs, the surplus is typist-made. If they differ by a real stroke, it is the book's. If they are closer than typed-identical pairs, that points to copying by hand.

e. Short words look alike anyway. A running hand can change one sign into another.

**Run first:** Test 1. It is cheap, it has a sealed answer, and its result decides how far every typed finding can be trusted. If the lean disappears, the rest of our page-level story needs redoing before we add new image work.

**Most at risk:** finding 4, because it rests on a typist counting short identical strokes.


### Fable 5

**Test 1 — Count the strokes ourselves.** (Checks a finding against the images.)
*Question:* Are the page-level spelling leanings (finding 4), which rest on counting short identical strokes (-ain vs -aiin, e vs ee), in the ink or in the typist?
*Measured:* Cut out every word the file types as -ain or -aiin. On each crop, straighten the baseline, take a vertical-stroke profile, and count minim peaks automatically; also measure the total ink width of the minim run. Output: a machine stroke count per word, plus the width as a continuous number.
*Control:* Words where both transliteration versions agree serve as calibration; disagreement words are the test set. Score the counter on a hand-checked sealed sample of 200 crops first. Compare across scan resolution and page position to rule out blur effects.
*Outcomes:* If machine counts reproduce the page leanings, finding 4 is the book's and "page settings" stand. If minim-run widths form one smeared continuum with no clean 2-vs-3 split, the leaning is partly the typist resolving ambiguity consistently per page — finding 4 weakens.
*Could fool us:* Faded or re-inked strokes merge peaks; the counter could inherit a per-page bias from ink condition just as the typist did.

**Test 2 — Pen-dip rhythm.** (Something a typed file cannot hold.)
*Question:* Was the text put down in bursts (copying from a source in chunks) or steadily word by word (composing/generating)?
*Measured:* Ink darkness per word along each line, background-normalized. Detect re-inking points (sudden darkening after gradual fading). Numbers out: words per dip, and whether dips align with word starts, line starts, or the tie boundaries.
*Control:* Null = the same darkness series with word order shuffled within the line; also compare against a dated Latin manuscript scan processed identically. Normalize per page to remove lighting and parchment tone.
*Outcomes:* Dips locked to line starts fit line-by-line production (supports finding 2's line-break reset being physical, not just statistical). Long steady runs crossing lines fit practiced copying from a finished draft.
*Could fool us:* Fading over 600 years and scan exposure vary more than dip-fade does; iron-gall ink darkens unevenly, so "dips" may be chemistry, not behaviour.

**Test 3 — Are near copies visual copies?**
*Question:* The ~50% excess of words one sign away from a nearby word (finding 5's miss): do these pairs also match unusually closely in letterform, width and slant, as if the eye copied the earlier token?
*Measured:* Crop both words of each near-copy pair, align, and compute a shape-similarity score on the shared signs. Compare to the same score for identical-word pairs at matched distances.
*Control:* Baseline = similarity of same-word pairs far apart on the page (scribe's normal variation). Split by scribal hand.
*Outcomes:* Extra visual similarity → near copies come from local visual copying (a self-copying mechanism belongs in the text-maker). No extra similarity → they come from the generation process itself.
*Could fool us:* Neighbouring words share local pen condition (same dip, same fatigue), inflating similarity without copying.

**Run first:** Test 1 — it is cheap, fully automatic, and finding 4 feeds the text-maker's "page settings", so the whole model leans on it.

**Most at risk of being a typist's artefact:** finding 4.


### Fable 5.2

# Round 10: three image tests

## 1. Stroke count: are -ain/-aiin and e/ee two clear classes on the page?

- **Measured:** Cut out every word typed as ending -ain, -aiin or -aiiin, and every e/ee/eee run. Count the short strokes by ink peaks along a line through mid-height, and measure the run's width in units of that page's own stroke spacing. Separately, vision models count strokes on the same cut-outs against a sealed key.
- **Control:** Synthetic cut-outs with a known count, pasted from real strokes, give the counter's error rate. Compare the two typed versions with each other and with the image count, page by page. Repeat within each scribe's hand and each scan-sharpness band.
- **Outcomes:** If counts fall in two clean humps and the page lean survives, the setting is the book's. If counts form one smear and the typed lean follows the typist's disagreement rate, that half of finding 4 is the typist's. A lean in run width without clean counts would point to a writing habit (cramped or loose) more than a spelling choice.
- **Could fool us:** Tuning the counter on typed labels makes the check circular. Tune it only on the synthetic cut-outs.

## 2. Line-end squeeze: was the text fixed before the line was written?

- **Measured:** Along each line: sign width, word gap, ink darkness and drift from the baseline, against position in the line. Also the leftover margin after the last word, and whether m-final words sit where space ran short. Darkness jumps mark pen refills: record whether they fall at word starts, line starts or anywhere.
- **Control:** The same measures on wrapped prose manuscripts of the period, where scribes squeeze and abbreviate near the margin. Lines beside drawings serve as a second "forced short line" case. A within-page shuffle of line order gives the null for fading and page curve.
- **Outcomes:** Squeeze near the margin means the words were set in advance (copied). No squeeze, even margins, and end words chosen by length to fit means the line was filled as it was written, which fits finding 5.
- **Could fool us:** A tidy fair copy of a line-built draft would show both signs at once. Parchment curve near the gutter can also mimic squeeze.

## 3. Look-up copying: do near copies sit under their source?

- **Measured:** The horizontal ink position of every word. For each word one sign away from a word in the three lines above, measure the sideways offset to it and the pixel similarity of the shared part.
- **Control:** Shuffle words within their line (keeps line membership, breaks position). Also compare with exact repeats, and with the text-maker's output laid out at the real word widths.
- **Outcomes:** Offsets bunched near zero, beyond the shuffle, mean the writer glanced up and altered what was there. That gives a concrete copying rule for the missing 50%. No bunching means the copying came from memory or a separate sheet.
- **Could fool us:** Line-position dressing puts similar words in similar columns anyway. The test must compare within the same position band.

## Which first

I would run test 1 first. It is the cheapest, needs only cut-outs we must make anyway, and settles whether two of the four page settings in our text-maker are real. Tests 2 and 3 reuse its line and word finder.

**Most at risk of being a typist's artefact:** finding 4, in its -ain/-aiin and e/ee half.


### GPT-5

TEST 1. Stroke-run page-leaning audit
a. Question: Are the page-level leanings (e vs ee, -ain vs -aiin) in the ink, or from typists counting ticks?
b. Measure: For every bench-like “e/ee” and final -ai[n] clusters, crop word images; binarize; skeletonize; detect bench units by locating short horizontal/arched strokes attached to the baseline; count separable stroke runs and pen-lifts; for -ai[n], count distinct i-ticks by tip separation and pen-lifts. Output: per page, the ratio of 1-bench vs 2-bench, and -ain vs -aiin, from the ink. Tools: plain image processing plus a small CNN trained on a hand-labeled subset to classify 1 vs 2 benches and 1 vs 2 ticks.
c. Control/null: (i) Robustness to threshold/blur; (ii) stratify by scribe/quire; (iii) replicate on downsampled and sharpened scans; (iv) independent retyping of a subset to compare image counts vs typist counts; (v) page-label shuffles as null for page-level leaning.
d. Outcomes: 
- Image-based page leanings match transliteration: real setting in the writing process.
- Image-based leanings weaken/disappear while typist leanings persist: typist artefact (over/under-counting ticks).
- Mixed: some pages genuine, some typist-biased; indicates heterogeneous ambiguity.
e. Main pitfall: Stroke fusion/splitting from bleed-through or compression may miscount benches/ticks, especially on dark or thin strokes.

TEST 2. Boundary-and-tie resegmentation test
a. Question: Do the within-line “tie” and word-internal slot constraints survive when spaces come from the ink, and does the tie truly reset at line breaks?
b. Measure: Build image-driven tokenization: detect connected components; merge by proximity along baselines; compute inter-component gap widths; segment words from gaps (no transliteration). Map each image token to the nearest typed token by line position. Recompute (i) word-internal successor constraints and (ii) tie strength (conditional probability of first sign given last sign of previous word) using image tokens. Stratify by gap strength (strong vs weak spaces) and by line breaks. Output: tie magnitude per stratum; stability across segmentation thresholds.
c. Control/null: (i) Vary gap thresholds; (ii) scramble word order within lines as a null; (iii) exclude warped/damaged regions; (iv) compare across scribes; (v) test on Latin/German manuscripts with wrapped prose to verify that the tie should carry across line breaks there.
d. Outcomes:
- Tie strong within lines and collapses at line breaks across segmentations: supports line-by-line construction and shows it is not a typist-space artefact.
- Tie highly sensitive to segmentation or persists across line breaks: weakens the claim; typist boundary decisions may be driving it.
- Slot constraints robust under image tokens: word-building rules are intrinsic; if not, transliteration may be shaping them.
e. Main pitfall: Misalignment between image tokens and typed tokens can confound conditional statistics; page curvature can inflate end-of-line gaps.

TEST 3. Pixel-similarity near-copy map
a. Question: Do “near copies” (one-edit neighbors) also show unusually high shape similarity in the ink, and do such pairs cluster locally (evidence for local copying/echoing)?
b. Measure: Crop and normalize each word (scale, baseline). Extract embeddings (HOG/SIFT + a light CNN). For each token, find top-N nearest neighbors by cosine distance. Compute: (i) proportion of nearest neighbors within ±3 lines/200 px; (ii) correlation between edit distance and pixel similarity; (iii) local excess of high-similarity pairs vs page-wide baseline. Output: spatial clustering indices of shape-similar tokens.
c. Control/null: (i) Within-page random shuffles of token positions; (ii) length-binning (control for short/common words); (iii) compare to contemporary Latin/German pages; (iv) scribe-stratified analysis.
d. Outcomes:
- Significant local clustering of highly similar shapes beyond null: supports local visual copying/echo mechanism not captured by text-only models.
- Weak clustering and low edit–pixel correlation: near-copy excess may be generative, not visual copying.
e. Main pitfall: Common short words inflate similarity; imperfect normalization (skew/curvature) can blur embeddings.

Run first: TEST 2. It directly targets the biggest methodological risk—typist-defined spaces—while bearing on multiple core findings (1 and 2) and can be executed with straightforward segmentation and simple tie statistics.

Most at-risk finding: 4 (page-level e/ee and -ain/-aiin leanings), because it hinges on typists’ tick counts.


### Gemini 3.1 Pro

Here are three image-based tests designed to bypass transliteration and analyze the physical reality of the manuscript.

**1. Minim Count Verification (Checking the Typist)**
**a. NAME:** Stroke Ambiguity Check. *Are page-level spelling settings real, or typist habits?*
**b. WHAT IS MEASURED:** We extract image crops of words transliterated with varying minim clusters (EVA -ain vs -aiin, e vs ee). Using plain image processing, we calculate horizontal pixel-density profiles to count the physical vertical strokes in these specific slots. 
**c. CONTROL:** High-res scans of known ambiguous medieval Latin words (like *minimum*) to establish baseline stroke-merging rates, plus comparing pages transcribed by different known EVA typists.
**d. OUTCOMES:** If physical stroke counts measurably shift page-by-page as the transliteration claims, Finding 4 is a true feature of the text-maker. If the physical strokes are highly ambiguous/identical across pages but were typed differently depending on the page or the typist’s fatigue, Finding 4 is a human illusion.
**e. FOOLING US:** Faded ink or cracked vellum breaking a single continuous stroke into what looks like two distinct strokes.

**2. Ink Dip Cycling (Beyond the Typed File)**
**a. NAME:** Quill Dip Topography. *Did the physical writing process drive the line-level structure?*
**b. WHAT IS MEASURED:** Image processing measures the average pixel darkness/opacity of the ink for each word sequentially, normalized against the immediate local vellum background. We map where the ink is darkest (a fresh dip) and where it fades.
**c. CONTROL:** Establishing normal dip-fade baseline curves using scans of standard 15th-century Latin/Italian manuscripts.
**d. OUTCOMES:** If ink resets strictly at line starts and fades toward the end, it heavily reinforces the line-by-line generation model (Finding 5). If darkness resets reliably just before "tie" boundaries (Finding 2) mid-line, the tie may be an artefact of a mechanical pause to dip the quill, rather than a linguistic rule.
**e. FOOLING US:** Uneven scan lighting, varying vellum absorption, or later historical re-inking of faded characters.

**3. Spatial Justification Morphing (Beyond the Typed File)**
**a. NAME:** Terminal Glyph Stretching. *Are positional signs structural, or mechanical space-fillers?*
**b. WHAT IS MEASURED:** We compute the width-to-height pixel ratio of bounding boxes for specific terminal characters (like EVA 'm' or 'y') at the very ends of lines compared to their appearances mid-line. 
**c. CONTROL:** The natural width variance of the exact same characters placed strictly in the horizontal center of lines.
**d. OUTCOMES:** If line-end 'm's are measurably physically stretched compared to mid-line 'm's, they are mechanical padding used to achieve flush right-justification. This would mean Finding 3's "line-end dressing" is a layout trick, not a text-generation rule. If their widths are rigid regardless of position, their placement was dictated before the pen hit the page.
**e. FOOLING US:** Page curvature near the binding or margins warping the 2D apparent width of characters in the photographs.

***

**PRIORITY:**
I would run **Test 1 (Minim Count Verification)** first. If the page-level spelling dials (like -ain vs -aiin) turn out to be nothing more than a typist changing their subjective threshold for what counts as a distinct stroke on different days, a major pillar of our text-maker model collapses and requires immediate recalculation.

**MOST AT RISK:**
**Finding 4** is by far the most at risk of being a typist’s artefact, as distinguishing between two or three joined minims by eye is famously subjective.


### Grok 4.7

1. MINIM AUDIT. Do Currier B page leans to -ain/-aiin and e/ee survive when short strokes are counted from ink, not by a typist?

Crop word-final ink blobs labeled ain/aiin or e/ee in either transliteration, plus unlabeled endings of similar length. In a band through minim height, count darkness peaks separated by more than a set fraction of stroke width. Outputs: peaks per ending, and a page score (mean peaks; share of endings with one extra peak).

Control: the same counter on a public Latin page with known minims, and on Voynich gallows as a negative. Null: permute scores within a section, and regress out mean ink contrast. A real setting should remain after fade is removed and should match a transliteration only where the ink count matches it.

If page clusters hold in the ink counts, finding 4 is in the book. If they collapse, or track fade, the "settings" are counting noise. If ink clusters but picks other pages than either typist, the lean is real and the labels are biased.

Fool: thick strokes split into two peaks; faint strokes vanish; show-through adds a peak. A heavier hand looks like a different spelling.

2. RELOAD PROFILE. Was a line written in one pen-load, or were line-edge words added later?

Crop each text line, remove a smooth lighting gradient, sample median darkness and stroke width along the baseline. Outputs: slope per line, count of sudden darkenings above a threshold fixed on Latin controls, and whether jumps sit at line start, a wide gap, or the last word. No typed labels.

Control: continuous contemporary prose versus later rubrication. Null: after the lighting fit, a left-right flip should kill a true writing-direction decay and spare a scan gradient. Drop lines near drawings and the gutter.

Steady decay with reloads at ordinary gaps fits normal writing. Reloads piled on line-initial and line-final words, flat ink between, fits a second pass of positional dressing. No decay anywhere fits retracing or a scan artefact.

Fool: iron-gall aging, a later reader retracing faint words, or verso show-through mimicking a reload.

3. GAP SWEEP. Does the line-internal tie track real ink gaps, or only spaces a typist typed?

On each line, measure gaps between ink components, scaled by local x-height. Sweep the threshold that defines a "word." At each threshold, recompute last-shape → first-shape constraint using image families (a vision model judged only "same / different" on sealed altered pairs), not EVA letters. Outputs: tie strength versus threshold, and agreement with each typist's spaces.

Control: Latin prose, where a true space effect should peak near real spaces. Null: shuffle components within the line; strength should fall to that floor. If the Voynich tie peaks only at the typist's cuts and is flat across equally wide unmarked gaps, it is a segmentation choice.

A peak at a stable physical gap, dying at the line break, means a writing pause. A peak only at typed spaces means finding 2 is partly the typist's. Strength that grows with gap width is hesitation; strength that ignores width is a rule applied after spacing was fixed.

Fool: touching letters merge words; a gap before a drawing is not a word space; gutter curvature inflates gaps.

Run the minim audit first. Finding 4 already rests on counting identical short strokes; the test is cheap crops and peak counts, and if it fails, slot and tie results that reuse those stroke cuts are suspect before any production story is worth the scans.

Most at risk: finding 4.


### Mistral Large

### **Three Image-Based Tests for the Voynich Manuscript**

---

#### **1. "Stroke-Count Fidelity" – Are the -ain/-aiin and e/ee distinctions real, or typist artefacts?**
**a. Question:** Do the visual stroke counts in the manuscript match the transliteration’s binary choices (e.g., two vs. three minims in *ain/aiin*), or are these distinctions an artefact of how typists segmented signs?

**b. Measurement:**
- **Image processing:** For every word containing *ain/aiin* or *e/ee* (per transliteration), extract the relevant glyph cluster (e.g., the "i" sequence in *ain*). Use connected-component analysis to count vertical strokes (minims) in the ink outline, ignoring ligatures or flourishes. For *e/ee*, measure the horizontal span of the glyph and count ink peaks (local maxima in a horizontal projection profile).
- **Output:** A per-word stroke count (integer) and a confidence score (variance in stroke width/spacing).

**c. Control/Null:**
- **Null hypothesis:** Stroke counts are uniformly distributed (e.g., *ain* and *aiin* are the same glyph with typist overcounting).
- **Control:** Compare stroke counts in *Currier A* (where the -ain/-aiin distinction is weak) vs. *Currier B* (where it’s strong). If the distinction is real, *Currier B* should show bimodal stroke counts; if it’s a typist artefact, counts should be unimodal or correlate with typist identity (if known).

**d. Outcomes:**
- **Bimodal stroke counts in Currier B:** The distinction is real; the text-maker varied strokes intentionally (e.g., for page-level "settings").
- **Unimodal counts:** The distinction is a typist artefact; findings about page-level spelling settings collapse.
- **Correlation with typist:** The distinction reflects typist habits, not the manuscript.

**e. How it could fool us:**
- Ligatures or ink bleed might merge strokes, making *aiin* look like *ain*. Solution: Use high-resolution scans and cross-check with ink darkness (merged strokes may be darker).

---

#### **2. "Line-Break Reset" – Does the "tie" (last-sign → next-first-sign constraint) truly vanish at line breaks, or is this a typist’s space-insertion habit?**
**a. Question:** Is the observed tie break at line ends a property of the manuscript’s *writing process*, or an artefact of how typists inserted spaces at line breaks?

**b. Measurement:**
- **Image processing:** For every line break, measure:
  - The *ink gap* between the last word of the line and the first word of the next (baseline-aligned horizontal distance).
  - The *vertical overlap* of the last and first glyphs (e.g., does a descender from the last word touch an ascender from the first?).
  - The *slant* of the last/first glyphs (are they pulled toward the margin, suggesting a pause?).
- **Vision model:** Train a lightweight model (e.g., a small CNN) to classify line breaks as "natural" (ink gap > threshold, no overlap) or "forced" (small gap, overlap, or slant distortion). Compare to the transliteration’s space assignments.

**c. Control/Null:**
- **Null hypothesis:** Line breaks are arbitrary; ink gaps and overlaps should be similar to within-line word gaps.
- **Control:** Compare to a Latin manuscript (e.g., a 15th-century herbal) with known line-wrapping. If the Voynich’s line breaks show *less* ink continuity than the Latin control, the tie break is likely real.

**d. Outcomes:**
- **Larger ink gaps at line breaks:** The tie break is real; the text-maker treated line starts as "fresh" (supporting the line-by-line generation hypothesis).
- **No gap difference:** The tie break is a typist artefact; the constraint may carry across lines.
- **Overlap/slant distortions:** The scribe *physically* paused at line breaks (e.g., re-inking), reinforcing the tie break.

**e. How it could fool us:**
- Page curvature or scan distortion might exaggerate gaps. Solution: Use flatbed-scanned folios or correct for curvature.

---

#### **3. "Positional Dressing Heatmap" – Are the positional marks (gallows at line starts, p/f in first lines) visually distinct, or just typist misreadings?**
**a. Question:** Do the "positional dressing" signs (e.g., tall gallows at line starts) look *visually different* from their non-positional counterparts, or are they typist misclassifications?

**b. Measurement:**
- **Image processing:** For every instance of a positional sign (e.g., gallows at line start, *p/f* in first line), extract the glyph and measure:
  - *Height* (relative to line height).
  - *Slant* (angle of the main stroke).
  - *Ink density* (local darkness, normalized by line average).
  - *Stroke order* (via thin-stroke analysis: are positional signs written with a single motion or multiple?).
- **Vision model:** Use a Siamese network to compare positional vs. non-positional instances of the same sign (e.g., gallows at line start vs. mid-line). Output a similarity score (0–1).

**c. Control/Null:**
- **Null hypothesis:** Positional and non-positional signs are visually identical; differences are typist noise.
- **Control:** Compare to a known positional script (e.g., Arabic *hamza* placement) where visual distinctions are documented. If the Voynich’s positional signs show *less* visual difference than the control, the effect is likely a typist artefact.

**d. Outcomes:**
- **Visual differences (height, slant, ink):** Positional dressing is real; the text-maker varied signs by position (supporting a "decorative" layer added after word generation).
- **No visual difference:** The effect is a typist artefact; findings about positional constraints collapse.
- **Stroke-order differences:** The scribe used different *techniques* for positional signs (e.g., re-inking), suggesting intentionality.

**e. How it could fool us:**
- Fading or ink bleed might make signs look taller/darker. Solution: Use multispectral imaging or compare to well-preserved folios.

---

### **Which to Run First?**
**Run "Stroke-Count Fidelity" first.** The -ain/-aiin and e/ee distinctions underpin the "page-level spelling settings" finding (#4), which is the most fragile: it rests entirely on typists counting short, identical strokes. If this collapses, the generative model’s "page settings" claim (and possibly the line-by-line hypothesis) would need revision. The test is also cheap (basic image processing) and decisive (bimodal vs. unimodal stroke counts).

**Finding most at risk of being a typist artefact:** **#4 (page-level spelling settings).**


### DeepSeek V3.1

**Test 1: Gallows Height & Positional Dressing**
a. NAME: First-Word Gallows Verification.
b. MEASURES: Using image processing, we isolate the first word of each paragraph. We measure the pixel height of its first character and compare it to the median height of the same character type mid-line. We also measure the horizontal gap before it.
c. CONTROL: Compare against the same measures for the first word of *every* line (not just paragraphs). The null is that gallows height and preceding gap are uniform regardless of position.
d. OUTCOME: If confirmed, it validates finding #3 (positional dressing) as a physical feature of the book, not a transcription bias. If not, the typist may have over-interpreted faint strokes or spacing.
e. FOUL: Page curvature or fading could artificially compress the top of a paragraph-initial word, making a gallows appear shorter.

**Test 2: Stroke-Count Page Settings**
a. NAME: The -ain/-aiin & e/ee Reality Check.
b. MEASURES: For high-frequency suffixes (e.g., `-ain`), we use a vision model (e.g., CLIP) trained on a small set of human-counted word images to classify each token as having the short or long form. We then test if this classification clusters by page.
c. CONTROL: The null is that the ratio of long-to-short forms is random across pages. We control for the scribe (Currier A/B) and page wear. A positive result would be a page-level bias in the actual images matching the typed finding.
d. OUTCOME: If confirmed, finding #4 (page-level spelling settings) is real, suggesting a conscious or mechanical text-generation process per page. If not, it may be a typist's consistent counting error on certain pages.
e. FOUL: The model could be fooled by ink blobs, fading, or a scribal habit of making final strokes lighter, artificially reducing counts.

**Test 3: Word-Shape Similarity & "Near Copies"**
a. NAME: Visual Near-Duplicate Detection.
b. MEASURES: Using a self-supervised vision model (e.g, DINO), we extract feature vectors for every segmented word image. For each word, we find its nearest visual neighbour within a 20-word window and measure their cosine similarity.
c. CONTROL: Compare the rate of high-similarity pairs to a baseline from shuffled word images on the same page. The null is that visual similarity between adjacent words is random.
d. OUTCOME: A high rate of visual "near copies" would confirm the transliteration-based observation and challenge our text-generation model, which fails to produce them. It suggests a process involving visual copying or repetition.
e. FOUL: Commonly repeated sequences of simple characters (e.g., `ol`, `ar`) will naturally look similar; the signal must be stronger than this baseline.

**First to Run & Most at Risk:**
I would run Test 2 first because finding #4 (page-level spelling settings) is the **MOST at risk** of being a typist's artefact. It rests entirely on counting nearly identical strokes, a task highly susceptible to individual bias, varying image quality, or a typist's developing habits. Confirming or refuting this immediately tells us if a major pillar of our generative model is sound or must be discarded.


### DeepSeek R1

Here are three concrete, sceptical image-based tests:

---

**1. NAME: Stroke Density vs. Typist Stripe**  
*Question: Is the "-ain/-aiin" alternation in Currier B an artifact of typists counting strokes inconsistently?*  
**b.** Measure ink-density clusters in the word-final *(ai)n-like* sequences on high-res word crops. Extract discrete density peaks within a standard bounding box. Count peaks (≈ strokes) automatically via thresholded pixel groupings after tilt correction.  
**c. CONTROL:** Apply the same crunch to word-*initial* sign groups of similar structure on the same page. Also manually verify on pages where *both* spellings occur. Expect page level consistency if artefact.  
**d. What Outcome Means:** If density-peak counts match both EVA "-in" & "-iin" *and* page-lean, a scribe stroke-trait exists. If counts match only the typist's choice regardless of peak reality, the finding is contaminated.  
**e. Fool Risk:** Ink bleed/clumping fakes multiple strokes or hides separations.

---

**2. NAME: Word-Gap Uniformity**  
*Question: Are the "spaces" and "near copy" words real, or typist insertion artefacts?*  
**b.** Measure pixel column darkness across entire lines to find gaps. Auto-define "word" boundaries where average column ink < threshold *continuously* for >X pixels (adjustable). Score how often this splits/match transliterated spaces vs. finds new "words".  
**c. CONTROL:** Compare gap-size distribution between lines vs. *within* scribe-typical word-shapes (e.g., dense-initial words). Run null with synthetic blobs with spacing noise.  
**d. What Outcome Means:** If continuous gaps dominate at typist splits, "words" hold. New splits increase near-copies? Generative model gap-assumption wrong. Bad fits imply gaps are scribal/post-hoc.  
**e. Fool Risk:** Ink fade or page damage creates illusory gaps within single tokens.

---

**3. NAME: Shape-Rigidity Illusion**  
*Question: Does vision confirm the "slot" structure from transliteration, or just project character labels?*  
**b.** Feed vision model (e.g., ResNet-18) images of single *center-positioned word crops*, task: predict surrounding word's transliterated word-shape class. Use simple baselines (random, constant word).  
**c. CONTROL:** Train *only* on pages by one scribe, test cross-scribe. Null test: shuffle word position before predicting – tie expects positional dependence.  
**d. What Outcome Means:** High cross-accuracy = slot patterns visible. Better than shuffled? Line/position context matters directly in ink. Fail → slot rigidity may be a transliteration bias.  
**e. Fool Risk:** Model overfits to scribal flourishes not structural traits.

---

**First I'd run: Stroke Density vs. Typist Stripe.** Finding 4 leans hardest on stroke-count trust. If illusory, much “page setting” structure could unravel immediately.  

**Most at risk: #4 (Page Spelling Settings)** – Typists counting "-in" vs "-iin" are precisely the weak interpretative filter the worry targets.


### Llama 3.3 70B

Here are three image-based tests to investigate the Voynich manuscript:

**Test 1: Typist's Influence on Word Boundaries**
a. Name: Boundary Check
b. Measured: Ink flow and stroke connections between adjacent words, using plain image processing to detect potential word boundaries.
c. Control: Compare word boundaries across different pages and sections, considering scan quality and page curvature.
d. Outcome: If word boundaries are consistent across the manuscript, it suggests the typist's decisions are not influential. If boundaries vary, it may indicate typist's artefacts.
e. Potential pitfall: Poor scan quality or page curvature could lead to false positives or negatives.

**Test 2: Page-Level Spelling Consistency**
a. Name: Spelling Style
b. Measured: Ink patterns, stroke counts, and letterforms for specific signs (e.g., -ain vs -aiin) within each page, using a combination of plain image processing and vision models.
c. Control: Compare spelling styles across pages with similar themes or illustrations, accounting for different scribes' hands.
d. Outcome: If spelling styles are consistent within pages but vary across pages, it supports the finding of page-level spelling settings. If not, it may be a typist's artefact.
e. Potential pitfall: Insufficient sample size or inconsistent vision model training data.

**Test 3: Near-Copy Word Detection**
a. Name: Word Similarity
b. Measured: Pixel/feature similarity between words, using vision models to identify near-copies (words with only one sign difference).
c. Control: Compare word similarity within and across pages, considering page layout, illustrations, and potential re-inking.
d. Outcome: If near-copies are detected consistently across the manuscript, it supports the finding of a text-maker with no message. If not, it may indicate a different text creation process.
e. Potential pitfall: Vision model biases or overfitting to specific page layouts.

I would run Test 1: Boundary Check first, as it directly addresses the worry about typist's influence on word boundaries and can help validate or refute existing findings. This test can also provide a foundation for subsequent tests. Finding 4 (page-level spelling settings) is the most at risk of being a typist's artefact, as it relies heavily on the typist's counting of short identical strokes.


### Qwen3 235B

**1. TEST NAME: "Gallows Height Anchor"**  
*Question: Are paragraph-start gallows signs objectively taller, or is this a transliteration artefact?*  
a. Measures whether the tallest glyphs consistently appear at paragraph starts.  
b. Cut out first 3 words of each paragraph from images; measure max vertical ink extent per word (pixels from baseline to top). Compare to non-initial words. Use simple image processing (threshold, bounding box). Output: average height ratio (initial vs. non-initial).  
c. Control: Compare to same-position words on blank-line-started paragraphs (if any), and measure baseline drift across the page. Also compare across scribes (Currier A/B hands) and check for ink pooling (re-tracing) via local darkness.  
d. If gallows are truly taller initially, it supports deliberate visual marking—part of positional dressing. If not, the effect may stem from typist interpretation of emphasis as structure.  
e. Risk: Scribes may vary pressure or ink, creating false height; or typists may interpret boldness as height.  

**2. TEST NAME: "Stroke Count Consistency"**  
*Question: Do -aiin vs. -ain endings reflect real stroke differences, or typist interpretation?*  
a. Tests whether repeated short vertical strokes (e.g., "ii" vs. "i") are physically distinct.  
b. Crop word endings flagged as -ain/-aiin in transliteration. Use edge detection + connected component analysis to count upward strokes in final 3mm. Output: stroke count per word ending. Compare across pages with same/different "spelling settings."  
c. Control: Compare to faded vs. fresh ink areas; use pages with known ink flaking. Also blind-test a subset with two independent counters.  
d. If stroke counts cluster by page (e.g., all "aiin" words on a page have 3+ strokes), supports real page-level settings. If counts vary randomly, "spelling" may be typist overinterpretation of minor ink marks.  
e. Risk: Ink bleed or cracking may split/merge strokes; typists may have systematically miscounted.  

**3. TEST NAME: "Word Shape Clustering Without Transcription"**  
*Question: Can image-based similarity detect "near copies" (one-sign-off words) without any typing?*  
a. Asks whether visual word forms repeat with small variations, independent of transliteration.  
b. Cut every word as image (50px height, binarized). Use a lightweight CNN (e.g., ResNet-18) to embed shapes; compute pairwise cosine distances. Cluster words per page. Output: % of words within 0.15 distance of a near neighbor (threshold from random shuffles).  
c. Control: Shuffle word images across pages (breaks local copying); compare to same-page real data. Also test on artificially altered images (e.g., random stroke deletion).  
d. If real pages show more near-clusters than shuffled, it confirms "near copies" are visual, not transliteration noise—supporting a generative process with minor variation.  
e. Risk: Similar ink degradation could create false clusters; scribe’s motor habits may mimic copying.  

**First to run: "Stroke Count Consistency"**—because findings 4 (-ain/-aiin, e/ee) hinge on typist stroke counting, and this directly tests whether those distinctions exist in ink. If stroke counts don’t align with transliterated "spelling," half of finding 4 collapses.  

**Most at-risk finding: #4**—the page-level spelling settings, especially -ain/-aiin and e/ee, are highly vulnerable to typist subjectivity in counting tiny, degraded strokes.

