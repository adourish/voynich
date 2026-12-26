# Round 9: more blind-reading tests, designed by the panel

The first blind reading ([READING.md](READING.md)) had a language model read the whole text and write down what it
noticed, with a scrambled copy as a check. It gave real leads, so the project owner asked for the same kind of test from
more angles. All 13 panel models were asked to design three new blind-reading tests each, and to fix the weak points of
the first one. The brief is `round9_brief.txt`. The 13 answers are kept in full at the end.

## What was weak in the first reading, and the fixes the panel agreed on

| Weak point | Fix (and who asked for it) |
|---|---|
| One model read it, and it half-remembered the published text | Swap every sign for another by a secret key, a new key for each reader (all 13). Ask each reader "what is this text?" first, and score those who recognise it apart (Opus 5.5, Fable 5.2) |
| Readers might not be able to do the task at all | Give the same task on a text we understand, such as Latin or Italian of the period swapped the same way. If readers fail there, the result counts for nothing (all 13) |
| Free reading gives impressions, not numbers | Give a task with one right answer and score it against a sealed key (all 13) |
| A reader may win on a shallow cue | A simple counting program does the same task; readers must beat it (Opus 5.5). Decoys are matched in length and taken from the same page |
| Our own finding that a page picks its spelling would give answers away | Re-spell decoys into the page's own habits, or merge the spellings, before the test (Fable 5, Fable 5.2, Sonnet 5.5) |
| One kind of reader | Use at least three or four different models and score each on its own (Grok 4.7, Fable 5.2, Opus 5.5) |

Fable 5.2 added an honest doubt: swapping the signs may not fully block memory, because the shapes of the words survive
the swap. The "what is this text?" question is the check on that.

## The tests, grouped

The 39 designs fall into nine kinds. "First pick" counts the models that would run that kind first.

| Kind of test | What the reader does | The question it answers | Proposed by | First pick |
|---|---|---|---|---|
| **Pick the next line** | Sees the lines before, picks the true next line out of four (decoys from the same page) | Does a line depend on the lines before it, beyond the page's stock of words? | Opus 4.8, Sonnet 5.5, Fable 5, Grok 4.7, Llama 3.3 | 3 |
| **Paragraph tests** | Marks where paragraphs start in text with the marks removed, or picks the real paragraph from a shuffled one | Is a paragraph a real unit, beyond its dressed first line? | GPT-5, Mistral Large, Qwen3, DeepSeek V3.1, DeepSeek R1 | 3 |
| **Find the seam** | Two stretches are joined at a secret line; mark the join, or say there is none | Does a page have a subject of its own, or is the text one slowly drifting stream? | Opus 4.8, Sonnet 5.5, Fable 5, Fable 5.2, Qwen3 | 0 |
| **Put it back in order** | Shuffled pages (or paragraphs) are put back in order | Does anything carry over from page to page, as in running text? | Opus 5.5, Grok 4.7, DeepSeek V3.1, Gemini 3.1 Pro | 0 |
| **Sort the pages** | Sorts unlabelled pages into groups; scored against section, scribe hand, Currier type and quire | What makes pages differ: subject, scribe or writing order? | Opus 4.8, Fable 5.2, DeepSeek R1, Llama 3.3 | 1 |
| **Spot the fake line** | Some lines are swapped for machine-made lines; mark the fakes | Which of our text-makers comes closest, and what is it missing? | Opus 5.5, Sonnet 5.5, Gemini 3.1 Pro, Mistral Large | 1 |
| **Line-up of text types** | Sorts samples (Latin, Italian, German, ciphers, glossolalia, our fakes, the manuscript) or picks the odd one out | With memory blocked, which known kind of text does it sit with? | Opus 5.5, Fable 5, Grok 4.7 | 1 |
| **Put the line breaks back** | Line breaks are removed or moved; put them back, or tell real from random | Is the line a real unit that a reader can feel, or only where the page ran out? | Gemini 3.1 Pro, Mistral Large, DeepSeek R1 | 2 |
| **Shuffle ladder** | Picks the untouched passage from a pair, where the other is shuffled at one level (words, lines or paragraphs), with edge words held in place | At what scale does order live? | Fable 5.2, Qwen3 | 1 |

Two single ideas from GPT-5: take the spaces out and ask readers to put them back (are the word breaks governed by
rules?), and show each word forwards, reversed and inwardly shuffled (does a word have a direction?).

## What the outcomes would mean

The panel was careful here, and most models gave the same reading:

- **Readers succeed on Latin or Italian and on the manuscript:** there is structure beyond what we have measured. That is
  the side a meaningful text would be on, but it is not proof of meaning.
- **Readers succeed on Latin or Italian and fail on the manuscript:** lines (or pages, or paragraphs) are interchangeable.
  That fits a line-by-line mechanical process and our "the line is a fresh start" result.
- **Readers succeed on the manuscript only as well as on our machine-made fake:** whatever they are using, we can already
  build it.
- **Readers fail on Latin or Italian:** the test tells us nothing.

## What we will run

1. **A qualifying round first** (Grok 4.7's point, and the base of every other test): the line-up of text types, on at
   least three models, with the memory check. If readers cannot tell swapped Latin from glossolalia and from our fakes,
   no later result can be trusted.
2. **Pick the next line**, with decoys from the same page re-spelled to the page's habits, on the manuscript, on Latin
   and Italian, on a scrambled copy and on our machine-made text. It is the most-asked test and re-tests our strongest
   finding from a new side.
3. **Spot the fake line**, as a league table of our text-makers, with a counting program as the bar to beat. It tells us
   what the planned text-maker ([STATUS.md](STATUS.md), item 5) must get right.
4. **Find the seam** with page distance varied (next page, 5 away, 30 away) and spellings merged: a flat curve means
   pages are separate entries; a rising one means slow drift.

Every claim a reader makes on the way still gets a normal counted test against a shuffle. Held-back leaves stay unloaded,
and nothing here assigns a meaning to any word.

**Update:** the qualifying round and pick-the-next-line were run. The readers did not qualify; see
[BLIND2.md](BLIND2.md).

AI wrote and ran this, and no person has checked it.

## The 13 answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired.


### Opus 4.8

## Three new blind-reading tests

**Test 1 — The seam hunt (how homogeneous is the text?)**
a. Question: was the manuscript made in one pass by one process, or glued from separately-made chunks? This bears on whether "Currier A/B" are two hands/sources or one system drifting.
b. Readers get pages re-lettered with a secret substitution (blocks training memory) in three builds: (i) a real run of consecutive pages; (ii) a run with one foreign re-lettered page spliced in mid-run (positive control — we know the seam); (iii) a run spliced from two distant real sections. All share layout and page furniture.
c. Task: mark the single line where "the text changes hands." Scored as distance in lines from the true seam; report median error and hit-rate within ±3 lines against the sealed key.
d. Near-zero error on (ii) shows readers *can* find a seam, so a real hit on (iii) means A/B (or sections) are genuinely distinct products — a fact about construction, pointing neither to meaning nor nonsense. Chance-level error on (iii) despite success on (ii) means the text is one homogeneous process. Failure on (ii) too makes the whole test uninformative.
e. Fooling risk: readers cue on page-furniture or vocabulary drift, not structure. Control: the within-section control (iii) uses pages with matched section tags and word lists, so only deeper structure can give the seam away.

**Test 2 — Next-line prediction (is there memory across lines?)**
a. Question: does a line constrain the one after it (discourse/grammar), or is each line independently generated?
b. Readers get a re-lettered page with its last line removed, plus four candidate last lines: the true one, one from another page of the same section, and two line-shuffles of the true line's words. Positive control: identical setup on re-lettered period Latin prose.
c. Task: pick the true continuation. Score = accuracy over many pages vs. 25% chance, with a binomial test.
d. Well-above-chance on Latin **and** on Voynich → real cross-line structure (meaningful-text-like). At-chance on Voynich but good on Latin → each line is a fresh independent draw (mechanical), consistent with the earlier "line is a fresh start" finding. At-chance on both → test can't discriminate; uninformative.
e. Risk: readers win by surface spelling-habit matching (Test-confirmed per-page spelling), not grammar. Control: include a distractor built from the same page's words so spelling alone can't separate it from the true line.

**Test 3 — Group-the-pages (do topics exist?)**
a. Question: do pages cluster by content the way a real book's chapters do, or only by the known section layout?
b. Readers get ~30 re-lettered pages with section tags stripped. Two copies: real, and a control where each page's words are redealt within its section (kills page identity, keeps section vocabulary). Positive control: 30 re-lettered pages from three known foreign books.
c. Task: sort into the number of groups they judge natural and name each page's group. Score = adjusted Rand index against the sealed section key.
d. High index on foreign books confirms competence; high on real Voynich but near-zero on the within-section control → pages carry topic structure beyond layout (meaning-leaning). High on both real and control → "grouping" is just section vocabulary (mechanical). Low everywhere → uninformative.
e. Risk: readers cluster on illustration-driven jargon already known from the sections. Control: the within-section shuffle preserves exactly that vocabulary, so only genuine per-page coherence survives it.

**Run first:** Test 2. It directly retests the strongest prior finding (the line as a fresh start) with a built-in Latin positive control that proves the readers can succeed at all, and its binomial scoring is the cleanest number of the three.


### Opus 5.5

# Three new blind-reading tests (Round 9)

## 1. Spot the planted line

a. Question: could a copying-and-changing process have made the text? In such a process, each new line is an old line with small changes.

b. Each reader gets 20 pages. On each page, 20% of the lines are swapped for fake lines made by one of three generators:
- the slot grammar;
- copy-and-change, built from earlier lines on the same page;
- a word-pair model trained on the other pages.

Every fake line matches the line it replaces in length and in how often each sign appears. All signs are re-lettered with a secret substitution. Positive controls get the same treatment: a Latin herbal and an Italian text, both re-lettered, with the same kinds of fake lines.

c. Readers mark the lines they think are fake. Score: share of fakes caught, minus share of real lines wrongly marked, for each generator and each text.

d. If copy-and-change fakes go unnoticed in the Voynich copy but are caught in Latin and Italian, the text is consistent with copy-and-change. If Voynich copy-and-change fakes are caught as easily as Latin ones, the text has structure that near-copying cannot explain, which points towards language or cipher. If readers fail on Latin too, the test tells us nothing.

e. Risk: readers catch fakes from surface counts, not structure. Guard: a simple counting program scores the same task, and readers must beat it.

## 2. Put the pages back in order

a. Question: does anything carry over from page to page, as in running text? Or is each page a separate entry, as in a herbal?

b. Readers get runs of 8 pages from one section and one Currier hand. The pages are shuffled, re-lettered, and stripped of page names. Controls:
- an Italian chronicle, where order should be recoverable;
- a Latin herbal, where pages should be independent;
- a copy-and-change text with slow drift built in.

c. Readers put the pages in order. Score: rank agreement with the true order (Kendall's tau, from −1 for exactly reversed to +1 for perfect, about 0 for chance). A counting baseline sorts pages by how many words they share with each other.

d. Voynich near chance, like the herbal: pages stand alone. Voynich equal to the baseline: order shows only through slow drift, which a scribe's changing habits or a mechanical process could explain equally well. Voynich clearly above the baseline, as the chronicle should be: content flows on, which points to meaningful text.

e. Risk: drift alone gives the order away. Guard: the drift-only control must not beat the baseline.

## 3. Line-up of text types

a. Question: which known kind of text does the Voynich text sit closest to?

b. Labelled examples of 10 types, all re-lettered and given Voynich-like word spacing:
- Latin, Italian and German;
- a verbose cipher (one letter written as several signs);
- a code-list cipher;
- glossolalia;
- nonsense written by a person;
- slot-grammar output;
- copy-and-change output.

Then come 30 unlabelled samples, including 5 from the Voynich text and held-out samples of every known type.

c. Readers assign each sample to a type. Score: accuracy on the known samples, and whether the Voynich samples land in the same type for each reader and across all 13 models.

d. If known types score high and Voynich lands steadily with a language or cipher, that points to meaningful text. Steadily with copy-and-change or slot-grammar output points to a mechanical process. Scattered results, or low accuracy on known types, tell us nothing.

e. Risk: readers match the unusual look of the signs, not the kind of text. Guard: a decoy, Latin put through a verbose cipher tuned to look like Voynich. If readers put the decoy with Voynich, they are matching surface, not kind.

## Memory check for all three

Before the task, each reader sees one re-lettered page and is asked to name its source. Runs that name the Voynich manuscript are scored separately. Each of the 13 models is scored on its own, so models whose training differs can be compared.

## Which to run first

I would run test 1 first. Its positive controls show straight away whether readers can do the task at all. It tests the strongest mechanical idea head-on. And its result is useful either way: if copy-and-change fakes go unnoticed, that supports copy-and-change; if they are caught, that counts against it.


### Sonnet 5.5

**Test 1: Next-Line Pick.** Question: does a line depend on the lines around it, or is each line a fresh start?

- **Readers get:** Each item shows 8 consecutive lines, then 4 candidates for line 9: the true one and three real lines from the same page. Same-page decoys block the page-spelling cue found in Currier B. Items are built from four sources: real, word-shuffled, slot-grammar fake, and a real Latin and an Italian text. All are re-lettered with a secret per-reader substitution and have page names stripped. That blocks recall of the published text.
- **Task and score:** The reader picks one candidate per item. The score is the share correct, against 25% by chance and against the shuffled copy. Split the results into first-line-of-paragraph and mid-paragraph items.
- **Outcomes:** Latin and Italian should score well above chance. If real Voynich also scores well above chance and the slot-grammar fake does not, there is structure across lines. If it sits at chance like the shuffle, the line break really is a reset. If Latin sits at chance too, the readers cannot do the task, and the test tells us nothing.
- **Main risk:** Decoys may differ from the true line in length or layout. The control is to match them on word count and run a layout-only reader.

**Test 2: Fake-Line Hunt.** Question: which of our generators comes closest to the real text, and what is left over?

- **Readers get:** Real pages with 30% of lines swapped for fake lines. The fakes come from five sources: word shuffle, slot grammar, copy-and-change, a letter-frequency model, and lines from other real pages. A secret re-lettering is applied. The reader sees the same page, so page-level spelling matches.
- **Task and score:** The reader marks each line as real or fake. Score each fake source separately by AUC (the chance a random fake line is ranked more fake-looking than a random real line; 0.5 is guessing). The result is a league table.
- **Outcomes:** A source at 0.5 is something readers cannot separate from the real lines. A source near 1.0 is missing something real lines have. Ask the readers what cue they used, then test it by counting. If every source scores near 0.5, the readers are too weak, or the fakes are too good.
- **Main risk:** Fakes may be cut to the same length and made from the same page words, so readers can only use rare cues. Real lines also keep their original context lines, which the reader can use. The control is to seed other pages with known-fake lines the reader has been told about.

**Test 3: Seam Finder.** Question: is the text one process from start to finish, or are there hidden joins?

- **Readers get:** 60-page stretches made of two halves joined at a secret point.
  - Positive controls: Latin joined to Italian (re-lettered), and real Currier A joined to real Currier B.
  - Test joins: two same-section, same-Currier-tag stretches from different parts of the book.
  - Null joins: one stretch cut at a random point and re-joined, so no real seam exists.
- **Task and score:** The reader names the seam page, or says there is none. Score: the distance from the true seam as a share of length. Chance is about 33%. Also score how often readers claim a seam in the null joins.
- **Outcomes:** If positive controls are found and the same-type test joins are also found, there are hidden sub-sources inside what we treat as one section. If the test joins stay at chance while the controls are found, the text is even across a section. If the controls fail, the result is uninformative. Frequent seams in the null joins mean readers invent seams.
- **Main risk:** Page order within the book carries drift, such as scribe changes, that is not about the text's origin. The control is to join pages that are close together as well as far apart, and to compare.

**Run first:** Test 1. It has the clearest positive control (Latin and Italian), a plain number as its score, and it directly checks the earlier finding that the line is a fresh start. If it passes the control and the real text is above chance, it points to something the earlier counting missed.


### Fable 5

Three tests, each with a positive control so we know the readers can succeed at all.

**1. The line-up (what kind of thing is this?)**
a. Question: does the text's structure alone, with memory blocked, read as language, as structured non-language, or as noise?
b. Readers get six samples, each ~20 pages, every one re-lettered with its own secret substitution so nothing is recognisable: real Voynich (A and B), period Latin, period German, recorded glossolalia, output of our slot-grammar generator, and output of a copy-and-change generator tuned to match Voynich statistics.
c. Task: sort each sample into "natural language / structured but not language / random", with reasons. Score: agreement with the sealed key, as a fraction correct over readers x samples; chance is one third.
d. If readers call Latin and German "language" and Voynich sorts with them, that favours meaningful text. If Voynich sorts with the generators, that favours a mechanical process. If readers cannot separate Latin from glossolalia, the whole test is uninformative — the task is beyond blind reading.
e. Fooling risk: readers may classify by shallow character statistics. The copy-and-change generator is the guard: if its output is also called "language", the sorting is superficial and we say so.

**2. The seam hunt (is there topic flow?)**
a. Question: does anything above the line — a topic, a discourse — run through a page, or is each line independent?
b. Spliced pages: the top half of one Voynich page joined to the bottom half of another from a different section, re-lettered. Controls: spliced re-lettered Latin (positive — seams should be findable in real prose) and spliced slot-grammar output (negative).
c. Task: mark the line where the join is. Score: median distance in lines from the true seam, against chance placement.
d. Seams found in Latin but not Voynich → no topic flow → mechanical. Seams found in both → something page-level persists → worth chasing. Seams found nowhere → uninformative.
e. Fooling risk: the confirmed "a page picks its spelling" finding means a seam is detectable from spelling habits alone, with no meaning involved. Guard: a second splice set where the bottom half is re-spelled into the top half's habits before joining. A seam found only in the un-respelled set is dialect, not discourse.

**3. The missing line (does context predict content?)**
a. Question: does what comes before a line constrain what the line is?
b. Re-lettered Voynich passages with one line removed and four candidates: the true line plus three decoys from elsewhere on the same page, all re-spelled to the page's own habits (same guard as above — otherwise spelling dialect answers for us). Same task built on re-lettered Latin as positive control.
c. Task: pick the true line. Score: accuracy against 25% chance.
d. Above chance on Latin and Voynich → context carries information → meaningful-text side. Above chance on Latin only → Voynich lines are interchangeable beads → mechanical. At chance on Latin → uninformative.
e. Fooling risk: decoys differing in length or rare-sign content. Guard: decoys matched on line length and first/last-word class.

I would run test 3 first. It builds directly on the confirmed findings (lines restart, pages have spelling habits) and asks the sharpest remaining question — whether anything besides those two mechanical layers constrains a line — with a cheap, countable score and a built-in positive control.


### Fable 5.2

# Three blind-reading tests

**Shared set-up.** Every text gets a fresh secret re-lettering per reader (one sign per glyph), with page names and tags stripped. Each reader is asked "what is this text?", and readers who recognise it are scored separately. Readers come from at least four different models.

## 1. Shuffle ladder

**a. Question.** At what scale does order live, and which known kind of text has the same pattern?

**b. Readers get.** Seven text families in the same layout:
- the manuscript;
- Latin and Italian of the period;
- Latin put through a wordy cipher;
- slot-grammar fake;
- copy-and-change fake;
- glossolalia.

Each item is a pair: a passage intact, and the same passage shuffled at one level (words in a line, lines in a paragraph, paragraphs in a page). Shuffles keep line-first, line-last and paragraph-first words in place.

**c. Task and score.** Pick the intact one. The score is percent correct for each level and family, against 50%, with 60 pairs per cell.

**d. Outcomes.**
- Like Latin (above chance at all three levels): order beyond the line, which points to meaningful text.
- Like copy-and-change (line order only) or slot grammar (chance): a mechanical process.
- Uninformative if readers fail on re-lettered Latin.

**e. How it could fool us.** Edge marks could give away the intact copy without real order. The edge-keeping shuffle guards against this, and each win gets a counted re-test.

## 2. Seam hunt

**a. Question.** Is a page a unit with its own subject, or a slice of a slowly drifting process?

**b. Readers get.** Built pages: the top half of page X joined to the bottom half of page Y (same section, same Currier type). Y is the next page, 5 pages away, or 30 pages away. One third of pages have no seam. The same is built from a re-lettered Latin herbal (one plant per entry) and from both fakes.

**c. Task and score.** Mark the seam line, or say "none". The score is hits within one line, less false alarms, plotted against page distance.

**d. Outcomes.**
- Flat curve (the next page is as easy as a far one, as in the Latin herbal): pages are separate subjects.
- Rising curve (near seams invisible, far ones found): drift, as copy-and-change predicts.
- Uninformative if nothing is found, or if only the "none" pages are scored right.

**e. How it could fool us.** A page-wide spelling choice (your confirmed finding 1) could mark seams without any subject. Guard: repeat with spellings merged (-ain/-aiin, e/ee, k/t, ch/sh) and see if the curve survives.

## 3. Blind sort against rival keys

**a. Question.** What makes pages differ: subject, scribe or writing order?

**b. Readers get.** 48 re-lettered pages in random order, chosen so section and scribe hand cross (the same hand in two sections, and two hands in one section). Positive control: 48 pages from two Latin authors on three subjects.

**c. Task and score.** Sort into groups, any number. The score is the agreement (adjusted Rand index, a 0-to-1 match measure) with each sealed key: section, hand, Currier type, quire.

**d. Outcomes.**
- Groups follow section within a hand: content-driven wording.
- Groups follow hand or quire only: the maker's habit.
- Uninformative if they recover only Currier A/B, which is already known.

**e. How it could fool us.** Readers may sort by page length or layout. Guard: trim all pages to equal length and line shape.

## Run first

I would run the shuffle ladder first. It is the only one where known texts on both sides (Latin and the fakes) show whether readers can succeed at all, so every later result can be read against it. It also shows whether re-lettering really blocks memory. I'm not sure it will, because the manuscript's word shapes survive a letter swap.


### GPT-5

1) Blind Tokenization Challenge
a. Question: Are VMS word boundaries governed by stable, local rules (as in natural texts or templated morphology), or are spaces arbitrary artifacts?
b. Readers get:
- VMS-relettered: a fresh monoalphabetic substitution applied; all spaces removed; page/section tags stripped.
- VMS-shuffled control: within-page word shuffle, then spaces removed (preserves page contents but destroys order).
- Positive control: relettered 15th‑c Italian prose, spaces removed.
- Mechanical control: copy‑and‑change synthetic VMS-like text (matched length/frequencies), spaces removed.
Memory block: new substitution per reader; no page IDs or Currier tags.
c. Task and scoring: Insert spaces to tokenize each line, keeping character order. Score token-boundary F1 versus sealed gold (macro-averaged per page and corpus). Report difference VMS vs its shuffled control.
d. Outcomes:
- VMS F1 high and close to Italian, and VMS >> VMS-shuffled and >> mechanical: stable boundary rules; compatible with linguistic or rigid templatic morphology.
- VMS ≈ VMS-shuffled ≈ mechanical and all << Italian: spaces likely mechanical or weakly constrained.
- All low including Italian: task too hard; uninformative.
e. Main pitfall and guard: Memory of VMS wordforms. Guard: relettering and space removal prevent lookup; inclusion of non‑VMS corpora checks general ability.

2) Mirror Sense Test
a. Question: Does the script encode directional, affix‑like structure that is disrupted by reversing words?
b. Readers get triads per page-set (same text relettered):
- Intact VMS.
- Per‑word reversal (each word’s glyph order reversed).
- Per‑word internal shuffle (permute internal glyphs, keep first/last fixed).
Plus matched triads for: relettered Latin (positive control) and a VMS‑trained bigram Markov generator (mechanical control). Line order randomly permuted to suppress layout cues. Fresh substitution per reader.
c. Task and scoring: For each triad, pick which is the intact original; secondary: rank naturalness of the three. Score accuracy (chance = 1/3) and Spearman correlation with true ranking.
d. Outcomes:
- Above‑chance picks for VMS and Latin, but chance on Markov: directional morphology in VMS akin to language; Markov lacks it.
- Chance on VMS and Markov, above‑chance on Latin: VMS word‑internal order not strongly directional; compatible with mechanical process or symmetric template.
- All above‑chance: readers using artifacts; uninformative unless Latin >> VMS >> Markov holds.
e. Main pitfall and guard: Using line‑initial special glyphs rather than true word‑internal cues. Guard: randomize line order; analyze accuracy on single‑word lists (no line position) as a preregistered subset.

3) Hidden Paragraphs Test
a. Question: Are paragraph starts signaled by distributional cues beyond mere line mechanics?
b. Readers get:
- VMS relettered with paragraph marks removed (lines preserved).
- VMS-shuffled control: within-page word shuffle, paragraph marks removed.
- Positive control: relettered Latin prose with paragraph marks removed.
- Negative control: VMS label-only folios (no true paragraphs).
Fresh substitution per reader; no IDs.
c. Task and scoring: Mark lines that begin paragraphs. Score F1 against sealed paragraph-start list per page; compare VMS to its shuffled control and to controls.
d. Outcomes:
- VMS F1 >> VMS-shuffled and approaches Latin; labels low: genuine paragraph-initial conventions (supports meaningful structure or robust template rules).
- VMS ≈ VMS-shuffled and both << Latin: initial effects largely from line mechanics; consistent with mechanical generation.
- All low including Latin: task too hard; uninformative.
e. Main pitfall and guard: Exploiting line length/visual spacing not in transliteration. Guard: provide character‑count‑balanced variants (wrapped lines) as a preregistered subset; require consistency across both.

Which to run first and why
Run the Blind Tokenization Challenge first. It yields a clear numeric metric with strong positive and mechanical controls, is robust to memory confounds via relettering and space removal, and directly tests whether “wordhood” exists—a foundational property that constrains interpretations of every other pattern.


### Gemini 3.1 Pro

Here are three blind-reading tests designed to measure the text’s structural nature while preventing memory recall and forcing quantifiable results.

**1. The Line-Wrap Recovery Test**
**a. NAME & QUESTION:** Are lines self-contained functional units (mechanical generation) or arbitrary margins (continuous text)?
**b. WHAT READERS GET:** Text blocks with all line breaks removed, translated into a novel 1:1 character substitution to block memory. Three sets: (1) Real Voynich, (2) Real period Latin prose, (3) A Voynich copy where words were shuffled *before* breaks were removed. 
**c. THE TASK:** Readers are told how many lines the original block had. They must insert exactly *N* line breaks where the text "naturally pauses or restarts." **Scoring:** F1-score measuring exact matches between predicted and true sealed line breaks.
**d. OUTCOMES:** If models reliably restore Voynich lines but fail on Latin prose, Voynich lines are independent mechanical units (e.g., generated algorithms or discrete lists). If both fail, Voynich is wrapped continuously. A high score on the shuffled control implies models are just spotting visual length rules, not syntax. 
**e. FAILURE & CONTROL:** Models might just count tokens to create equal-length lines. *Control:* Latin poetry with varied line lengths serves as a positive control to prove the model can detect actual structural pauses without relying on character-counting.

**2. The Intruder Detection Test**
**a. NAME & QUESTION:** Does the text’s local syntax behave like natural language or mechanical gibberish? 
**b. WHAT READERS GET:** 50 re-lettered Voynich pages. Each page has exactly one "intruder" line secretly replacing a real line. Intruders are drawn from: (1) Re-lettered Latin/Italian, (2) Slot-grammar synthetic Voynich, (3) A real Voynich line from a differing dialect (Currier A placed into B). 
**c. THE TASK:** Identify the exact line number of the anomaly on each page based on syntactic rhythm. **Scoring:** Hit-rate percentage of correctly flagged intruder lines per category.
**d. OUTCOMES:** If models easily flag Latin but fail to spot slot-grammar intruders, Voynich strongly resembles mechanically generated text rather than natural language. Spotting Currier cross-pollination proves those dialects govern strict local line structures, not just page-level vocabularies. 
**e. FAILURE & CONTROL:** Intruders might be flagged merely because they contain rare characters. *Control:* All intruder texts are algorithmically constrained to exclusively use the host page's exact character set and average word lengths.

**3. The Paragraph Flow Test**
**a. NAME & QUESTION:** Is there linear narrative logic connecting sequential text blocks?
**b. WHAT READERS GET:** Re-lettered pages cut into distinct paragraphs, their order randomized. Sets include: (1) Voynich pages, (2) Latin narrative prose, (3) Latin glossaries/herbal ingredient lists.
**c. THE TASK:** Sort the paragraphs back into their original, logical sequence. **Scoring:** Kendall rank correlation coefficient (measuring distance between predicted order and the true sealed order).
**d. OUTCOMES:** A high score on Latin prose but a near-zero score on Voynich implies the manuscript lacks narrative flow, behaving instead like an unordered list of distinct labels. A high Voynich score implies a developing argument or sequential recipe.
**e. FAILURE & CONTROL:** Models might sort purely by paragraph length (e.g., shortest to longest). *Control:* A subset of the Latin positive control is edited so all paragraphs are identical in length, forcing the model to sort strictly by semantic transition.

***

**WHICH TO RUN FIRST:**
I would run the **Line-Wrap Recovery Test** first. Round 8 heavily suggested that Voynich lines act as "fresh starts," so we urgently need to test if that phenomenon is a genuine structural feature of how the text was constructed or simply a mirage caused by the models' inability to track patterns across carriage returns. Proving lines are independent units would permanently eliminate "continuous narrative prose" from our hypotheses.


### Grok 4.7

**1. Next-line pick**
a. NAME: Next-line pick. Does the stem choose the next line, past page word-stock and line shape?
b. Forty items, one secret substitution, names and tags stripped, no held-back leaves. Stem: paragraph minus last line. Four length-matched choices: true line; other same-page line; other same-section line; generator line (slot-grammar or copy-and-change) seeded only with the stem’s words. Same packet for re-lettered Italian and for within-page shuffled Voynich. Source unlabelled.
c. Pick the true line. Percent correct against 25%, by source. Use the Voynich score only if Italian beats chance and the shuffle does not.
d. Above chance and above the generator foil, Italian likewise: continuation our fakes miss — compatible with meaning, not proof. At chance while Italian succeeds: no line-to-line tie; fits a mechanical fresh start each line. Level with the foil: a dependence we can already build. Italian at chance: uninformative.
e. Fool: a rare word or unmatched shape. Guard: drop items whose candidate has a word-type missing from the stem; the same-page foil catches content-only wins.

**2. Odd text out**
a. NAME: Odd text out. With string memory blocked, does the text sit with prose, with a word-code, or with a mechanical fake?
b. Sixty triplets, equal length and line count, one shared substitution, tags removed. Two of one sealed class, one of another: single-section Voynich; period Latin; Italian; a nomenclator (word-code) of Latin; glossolalia; slot-grammar; copy-and-change; within-page shuffled Voynich. No plain substitution-cipher class: re-lettering makes it identical to Latin.
c. Mark the odd passage. Percent correct against one in three, and which pairs separate. Valid only if Latin beats glossolalia and Latin beats the nomenclator.
d. With generators or its shuffle: mechanism or inventory, not prose. With Latin or the nomenclator, against the generators: structure those fakes lack — not a reading. With the shuffle: word shape only; against the shuffle: order. Classes unseparated: uninformative.
e. Substitution blocks published strings, not memorized statistics (short repetitive suffixes). Credit only splits the statistic-matched generators do not explain. Length-match passages; splits that survive the shuffle are inventory.

**3. Page thread**
a. NAME: Page thread. Do successive pages continue, or is each page made alone?
b. One short stretch inside herbal B (not across a section break), order shuffled, secret substitution, neutral page ids, no held-back leaves. Three comparison stacks, each with its own key: those pages word-shuffled within the page; Italian narrative cut into page-sized chunks; generator pages with no cross-page state.
c. Restore order. Kendall tau against the sealed order, versus a permutation null. Trust it only if Italian beats its null and the word-shuffled stack does not.
d. Above null, controls holding: order is real and word-order-dependent — a thread, sense or procedure, unspecified. At null, Italian above: pages do not continue (separate entries or a per-page reset). Generator also above: procedure-state, not meaning. Italian at null: uninformative.
e. Fool: spelling drift sorts early from late with no local link. Also score adjacent-pair hits, and a split-half re-pair: if true halves are not preferred as neighbors, the cue is drift.

Run Odd text out first, on at least three models. A Voynich null is empty unless those readers still separate texts we understand; a one-model hit is a habit. The other tests assume this check; it also repairs last round’s memory leak.


### Mistral Large

### **1. "Line-Break Integrity Test"**
**a. Question:** *Does the text treat line breaks as meaningful boundaries (e.g., syntactic, semantic, or prosodic units), or are they arbitrary divisions of a continuous stream?*

**b. What Readers Get:**
- **Copy 1 (Real):** The full Voynich text in EVA, with original line breaks marked.
- **Copy 2 (Control):** The same text, but line breaks are randomly reassigned (same number of lines per page, but breaks inserted at random word boundaries).
- **Memory Block:** Both copies are re-lettered with a secret substitution cipher (e.g., EVA `a→x`, `b→q`, etc.) to prevent recognition. Readers see only the substituted text.

**c. Task & Scoring:**
- **Task:** Readers mark every line break they believe is "natural" (e.g., ends a thought, starts a new topic, or follows a rhythmic pattern) vs. "arbitrary" (e.g., mid-phrase, mid-word). They also guess which copy is real.
- **Scoring:** Compare marked breaks to the sealed key (original breaks = "natural" in Copy 1; random breaks = "arbitrary" in Copy 2). Score = % of correct classifications (chance = 50%). A score >70% suggests line breaks are meaningful.

**d. Outcomes:**
- **Meaningful text:** Readers consistently mark original breaks as "natural" and random breaks as "arbitrary" (score >70%).
- **Mechanical process:** No difference between copies (score ~50%), or readers prefer random breaks (suggesting line breaks are noise).
- **Uninformative:** Readers perform poorly on both (e.g., <60%), indicating the task is too hard or the signal is weak.

**e. Fool Risk & Control:**
- **Risk:** Readers might infer breaks from word length or punctuation-like patterns (e.g., `d` often ends lines). **Control:** Include a *positive control* (e.g., a re-lettered Latin text with real line breaks vs. scrambled) to confirm readers can succeed when breaks are meaningful.

---

### **2. "Slot-Grammar Fake-Out Test"**
**a. Question:** *Does the text follow a consistent "slot grammar" (e.g., fixed word classes in fixed positions, like "adjective-noun-verb"), or is word order unconstrained?*

**b. What Readers Get:**
- **Copy 1 (Real):** The Voynich text in EVA.
- **Copy 2 (Control):** A synthetic text built from a *slot grammar* trained on the Voynich (e.g., "every line starts with a `d-` word, then a `ch-` word, then a `-y` word"). Words are real Voynich words but assigned to slots randomly.
- **Copy 3 (Shuffle):** A within-page word shuffle (like the original test).
- **Memory Block:** All copies are re-lettered with a different cipher per copy.

**c. Task & Scoring:**
- **Task:** Readers sort pages into three groups: "real," "slot-grammar fake," or "shuffled." They also predict the next word in 10 randomly selected lines (given the preceding words).
- **Scoring:** Grouping accuracy (chance = 33%) and next-word prediction accuracy (chance = 1/|vocab|). A score >50% on grouping suggests slot grammar is detectable.

**d. Outcomes:**
- **Meaningful text:** Readers group real text separately from both controls (score >50%), and predict next words better in real text.
- **Mechanical process:** Readers confuse real text with slot-grammar fake (suggesting the text *is* slot-based) or with shuffle (suggesting no grammar).
- **Uninformative:** Readers perform poorly on all (e.g., <40%), indicating the task is too hard.

**e. Fool Risk & Control:**
- **Risk:** The slot grammar might accidentally match the real text. **Control:** Use a *negative control* (e.g., a re-lettered modern cipher with no grammar) to confirm readers don’t overfit.

---

### **3. "Paragraph Boundary Hunt"**
**a. Question:** *Are paragraph breaks (marked in the manuscript) aligned with shifts in topic, formula, or structure, or are they arbitrary?*

**b. What Readers Get:**
- **Copy 1 (Real):** The Voynich text with original paragraph breaks marked.
- **Copy 2 (Control):** The same text, but paragraph breaks are randomly reassigned (same number per page, but breaks inserted at random line boundaries).
- **Memory Block:** Both copies are re-lettered and presented as "Text A" and "Text B."

**c. Task & Scoring:**
- **Task:** Readers mark where they believe a paragraph *should* start (ignoring the given breaks) and guess which copy is real.
- **Scoring:** Compare marked breaks to the sealed key (original breaks = "correct" in Copy 1; random breaks = "incorrect" in Copy 2). Score = % of original breaks correctly identified (chance = 1/|lines per page|). A score >20% suggests breaks are meaningful.

**d. Outcomes:**
- **Meaningful text:** Readers mark original breaks more often than random (score >20%).
- **Mechanical process:** No difference between copies (score ~chance), or readers prefer random breaks.
- **Uninformative:** Readers perform poorly on both (e.g., <15%), indicating the signal is too weak.

**e. Fool Risk & Control:**
- **Risk:** Readers might infer breaks from visual cues (e.g., line length). **Control:** Include a *positive control* (e.g., re-lettered Italian prose with real vs. scrambled breaks) to confirm readers can succeed when breaks are meaningful.

---

### **Which to Run First?**
**Run the "Line-Break Integrity Test" first.** It’s the simplest to implement (only requires re-lettering and randomizing breaks), has a clear scoring metric, and directly tests a fundamental question: *Are line breaks meaningful?* If readers can’t distinguish real breaks from random, it strongly suggests the text is a continuous stream with arbitrary divisions—a key clue for mechanical processes. The positive control (Latin text) will also confirm the method works when breaks *are* meaningful.


### DeepSeek V3.1

a. NAME: Paragraph Cohesion Under Reshuffling. Answers: Was the text written as coherent paragraphs?
b. READERS GET: Two copies. Real: Voynich transliteration with paragraph marks (¶). Control: Each paragraph’s words are shuffled internally (destroying word order but preserving word set and paragraph boundaries). Both are re-lettered with a consistent random substitution cipher (e.g., all 'a' become 'x', 'b' become 'q') to block memory recognition.
c. TASK: Readers (multiple models) are given pairs of pages. Each pair has one real and one control paragraph (order randomized). For each pair, they choose which paragraph "hangs together better" or has more internal coherence. SCORED: Percentage of correct identifications per reader against the sealed key (which paragraph is real).
d. OUTCOME: Significantly above 50% correct suggests paragraphs are coherent units (meaningful text). Near 50% implies no paragraph-level cohesion (mechanical or nonsense generation). Significantly below 50% (preferring shuffled) would be bizarre and uninformative.
e. FOIL: Readers might bias based on raw word frequency or length distributions preserved in shuffles. CONTROL: Use a positive control: pairs from a known coherent Latin text (e.g., Thomas à Kempis) similarly treated. If readers fail on positive control, the test is invalid.

a. NAME: Page Sequence Consistency. Answers: Was the manuscript written page-by-page with intentional sequence?
b. READERS GET: Two multi-page sets. Real: 10 consecutive Voynich pages. Control: 10 pages shuffled from random parts of the manuscript. Both sets are re-lettered with a unique substitution cipher per page (e.g., page 1: a→k, b→r; page 2: a→p, b→s) to prevent cross-page pattern memory.
c. TASK: Readers are asked to reorder the 10 pages into the most logical sequence. SCORED: Compute the Kendall Tau distance between the reader’s order and the true order (for real set) or a random baseline (for control set). Score is the average distance across readers.
d. OUTCOME: Lower distance (closer to 0) for the real set than the control set indicates a meaningful narrative or thematic sequence. Similar distances suggest no page-to-page continuity (perhaps a reference work or nonsense). Higher distance for real would be uninformative.
e. FOIL: Readers might use low-level features like word reuse across pages. CONTROL: Apply the same test to a known herbal (e.g., “Latin Herbal”) as a positive control; if readers cannot sequence it, the test fails.

a. NAME: Word-Slot Grammar Detection. Answers: Was the text generated by a slot-based grammar (like "verbose" ciphers)?
b. READERS GET: Two copies. Real: Voynich transliteration. Control: Generated by a simple slot-grammar model trained on Voynich word patterns (e.g., each word replaced with a random word of same length and same common prefix/suffix, like all words starting 'qo-' become random 'qo-' words). Both are re-lettered with a uniform substitution cipher.
c. TASK: Readers are shown single lines and asked to rate (1-5) how "predictable" the next word is given the previous word. SCORED: Average rating per line type (real vs. control) compared via t-test.
d. OUTCOME: Higher predictability ratings for real lines suggest tight syntactic constraints (slot grammar). Similar ratings imply natural language or randomness. Lower for real would be uninformative.
e. FOIL: Readers might detect raw bigram frequency, not grammar. CONTROL: Use a known formulaic text (e.g., liturgical Latin) as a positive control; it should rate as highly predictable.

I would run Paragraph Cohesion first because it directly tests a foundational claim—that paragraph marks denote semantic units—and its positive control (real Latin paragraphs) is easy to implement and validates the reader’s ability. This test is simple, scalable, and its outcome (cohesion or not) sharply constrains generation theories.


### DeepSeek R1

Here are three new blind-reading tests designed to address weaknesses and probe the Voynich manuscript's structure:

**Test 1: Paragraph Integrity Test**  
a. **Question**: Are paragraphs cohesive units (e.g., thematic blocks) or just visual breaks?  
b. **Copies**:  
   - Real: Voynich transliteration (paragraphs intact).  
   - Control 1: Words shuffled *within* each paragraph (preserving line breaks).  
   - Control 2: Words shuffled *across entire text* (ignoring paragraphs).  
   **Anti-memory**: Apply a unique substitution cipher (e.g., EVA ↦ random glyphs) to all copies. Add 20% synthetic paragraphs from a slot-grammar generator.  
c. **Task & Scoring**: Readers highlight "cohesive" paragraphs (≥3 consecutive lines sharing patterns). **Score**: Ratio of real paragraphs marked cohesive vs. controls. Significance tested via chi-square.  
d. **Outcome**: Higher ratio for real → paragraphs are functional. Similar ratios → paragraphs are arbitrary. Higher in Control 1 → line-level, not paragraph-level, cohesion.  
e. **Fool Risk**: Misinterpreting repeated glyphs as cohesion. **Control**: Slot-grammar paragraphs act as negative controls (should score low).  

**Test 2: Page-Type Discrimination Test**  
a. **Question**: Are Voynich "herbal" pages linguistically distinct from "astronomical" pages?  
b. **Copies**:  
   - Real: 30 herbal + 30 astronomical pages (transliterated, labels hidden).  
   - Control: Same pages, words shuffled within sections.  
   **Anti-memory**: Pages re-lettered with substitution cipher. Mix in 20 real medieval Latin/German pages (same cipher).  
c. **Task & Scoring**: Classify each page as "herbal" or "astronomical" based on word patterns. **Score**: F1 accuracy vs. sealed labels.  
d. **Outcome**: High accuracy (e.g., >70%) → section labels reflect textual features. Near-chance (50%) → labels are arbitrary. Control accuracy > real → structure is superficial.  
e. **Fool Risk**: Guessing based on word length. **Control**: Real Latin/German pages (known content) verify reader competence.  

**Test 3: Line-Break Prediction Test**  
a. **Question**: Are line breaks semantically motivated (e.g., poetry) or layout-driven?  
b. **Copies**:  
   - Real: Voynich with original line breaks.  
   - Control: Line breaks randomly reassigned (preserving breaks/page).  
   **Anti-memory**: Substitution cipher + shuffle word order on 30% of pages.  
c. **Task & Scoring**: Readers insert "natural" line breaks in unbroken text blocks. **Score**: Levenshtein distance between predicted and true breaks (lower = better). Compare mean distance for real vs. control.  
d. **Outcome**: Lower distance for real → breaks follow textual logic. Similar distances → breaks are arbitrary. Worse for real → true breaks disrupt patterns.  
e. **Fool Risk**: Bias toward frequent line-start glyphs. **Control**: Scrambled word order pages (should yield high distance).  

**First Test to Run**: **Paragraph Integrity Test**. It directly extends the confirmed "first-line patterns" finding, uses robust controls (intra- vs. cross-paragraph shuffles), and could reveal if paragraphs are meaningful units—key to distinguishing prose from lists or ciphers. The scoring is objective and leverages prior results.


### Llama 3.3 70B

Here are three new blind-reading test proposals:

**Test 1: "Page Structure"**
a. This test answers: Is the text's page layout meaningful or arbitrary?
b. Readers get: Two copies - real Voynich pages and control pages with shuffled lines, but preserved paragraph and section structure. To block recognition-from-memory, the text is re-lettered with a secret substitution.
c. Task: Readers sort pages into groups based on perceived similarity in layout. Scored against a sealed key, where pages are grouped by section tags.
d. Outcome: If readers successfully group pages, it suggests the layout is meaningful. Failure indicates arbitrary layout. If readers group pages differently than the section tags, it may indicate a mechanical process.
e. Main way to fool us: Readers might rely on memory of page contents rather than layout. Control: Using a positive control text with known meaningful layout (e.g., a medieval manuscript) to verify readers' ability to recognize layout patterns.

**Test 2: "Language Model"**
a. This test answers: Does the text exhibit language-like properties?
b. Readers get: Two copies - real Voynich text and a control text generated by a language model (e.g., a Markov chain) trained on a similar script. To block recognition-from-memory, the Voynich text is stripped of spaces and punctuation.
c. Task: Readers predict the next line of text given a prompt. Scored against a sealed key, where the correct next line is provided.
d. Outcome: If readers perform better on the real Voynich text, it suggests language-like properties. Similar performance on both texts indicates a mechanical process. Poor performance on both texts may be uninformative.
e. Main way to fool us: Readers might overfit to the prompt and not generalize to the rest of the text. Control: Using a positive control text with known language-like properties (e.g., a modern text in a similar script) to verify readers' ability to recognize language patterns.

**Test 3: "Section Boundaries"**
a. This test answers: Are the section boundaries in the text meaningful or arbitrary?
b. Readers get: Two copies - real Voynich text with section tags and control text with shuffled section tags. To block recognition-from-memory, the text is re-lettered with a secret substitution.
c. Task: Readers mark where they think a paragraph "should" start. Scored against a sealed key, where the correct section boundaries are provided.
d. Outcome: If readers successfully identify section boundaries, it suggests meaningful boundaries. Failure indicates arbitrary boundaries. If readers identify boundaries differently than the section tags, it may indicate a mechanical process.
e. Main way to fool us: Readers might rely on memory of section tag positions rather than actual text content. Control: Using a positive control text with known meaningful section boundaries (e.g., a modern text with clear headings) to verify readers' ability to recognize section boundaries.

I would run Test 1: "Page Structure" first because it is a relatively simple task that can help establish a baseline for the readers' ability to recognize meaningful patterns in the text. Additionally, the use of a positive control text with known meaningful layout can help verify the readers' ability to succeed at the task, making the results more informative.


### Qwen3 235B

**1. NAME: "Paragraph Pulse"**  
*Question:* Does paragraph structure carry a non-local organizing principle (e.g., thematic or syntactic progression), or is it purely local?  

**b. WHAT READERS GET:**  
- Copy 1 (real): Full Voynich text with intact paragraphs, Currier tags, section labels.  
- Copy 2 (control): Paragraphs broken at random points and reassembled into fake paragraphs of same line count; intra-paragraph word order preserved, but inter-paragraph flow destroyed.  
- *Memory block:* All EVA letters substituted via fixed but secret cipher (e.g., a→x, i→q, etc.), verified to not match any known language’s letter frequency.  

**c. TASK & SCORING:**  
Readers mark where they believe *natural paragraph breaks should occur* in both copies. Score: number of correct break predictions on real vs. control, minus false positives, normalized per 100 lines. Key: original break locations.  

**d. OUTCOMES:**  
- High accuracy on real, low on control → supports meaningful, non-local structure (e.g., discourse-level syntax).  
- Equal performance on both → text generated by local rules (e.g., Markov-like word chains).  
- No reader exceeds chance → no detectable structure, or task beyond model capability.  

**e. FOOLING RISK:**  
Reader infers breaks from line-initial symbols (e.g., "p" clusters). *Control:* Control copy preserves line shapes and initial symbols—so if readers only use local cues, they’ll score similarly on both.  

---

**2. NAME: "Section Seam"**  
*Question:* Can the boundary between real sections (herbal, astro, balneological) be detected purely from linguistic flow, suggesting functional text?  

**b. WHAT READERS GET:**  
- Copy 1: Real text, with three real section transitions (e.g., herbal→astro, astro→bio, bio→pharma), each flanked by 5 pages.  
- Copy 2: Synthetic transitions made by splicing two random sections (same sections, wrong order), with same padding.  
- *Memory block:* All texts re-lettered with a different secret substitution per section, preventing cross-section recognition.  

**c. TASK & SCORING:**  
Readers identify which of six presented transitions is "most disruptive" (i.e., the seam). Score: 1 point if they pick a real transition in Copy 1, 0 if fake; 1 point if they avoid real transitions in Copy 2. Max score: 6 (3 real + 3 fake correctly handled).  

**d. OUTCOMES:**  
- High scores → sections differ in a coherent, detectable way (supports functional or semantic segmentation).  
- Scores at chance (~3) → sections are stylistically arbitrary (suggests mechanical assembly).  
- Below chance → possible overfitting or misreading of cues.  

**e. FOOLING RISK:**  
Reader uses image-adjacent cues (e.g., "astro has more circles")—but no images given. *Control:* All inputs are pure EVA text; no section names visible.  

---

**3. NAME: "Chain Break"**  
*Question:* Is word-to-word dependency limited to the line, or does it extend across lines (like real syntax)?  

**b. WHAT READERS GET:**  
- Copy 1: Real text, lines intact.  
- Copy 2: Lines shuffled *within* paragraphs (preserving paragraph shape and line length, but breaking line sequence).  
- *Memory block:* Words re-lettered via a reversible cipher trained to avoid known Voynich n-grams (tested against 10K shuffles).  

**c. TASK & SCORING:**  
Readers flag lines they believe are "out of order" in each paragraph. Score: precision (true out-of-order flags) × recall (fraction of actual shuffles caught), averaged across copies.  

**d. OUTCOMES:**  
- High precision/recall on control, low false alarms on real → supports cross-line syntax.  
- No detection → dependencies are line-bound (supports cipher or constrained generator).  
- Random performance → no readable syntax, or cipher too strong.  

**e. FOOLING RISK:**  
Reader uses line-initial token frequency. *Control:* Line-initial tokens are preserved in both copies—so this cue doesn’t help.  

---

**First to run: "Paragraph Pulse."** It tests a core assumption—whether Voynich text has long-range structure—and uses a strong memory block. A positive control (e.g., run on 15th-century Latin with same cipher) can confirm readers *can* detect real breaks, validating the method.

