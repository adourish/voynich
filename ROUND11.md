# Round 11: what sets a page's spelling, and how to fix the text-maker

The panel was given the day's results (strokes counted from the photographs, the scribe test, the leaf test, the
second blind reading and text-maker version 3) and asked four things. The brief is `round11_brief.txt`.

**All 13 models are in.** Seven answered first (Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2, GPT-5 and
DeepSeek V3.1). The other six (DeepSeek R1, Llama 3.3, Grok 4.7, Mistral Large, Qwen3 and Gemini 3.1 Pro) were asked a
day later, because the computer ran short of memory on the first try. They saw the same brief. Sections 1 to 4 were
written from the first seven; each now ends with what the later six add.

**One thing the panel did not know.** The brief said the two sides of a leaf agree strongly on the page settings.
After it went out we found that much of that agreement is the section of the book ([HANDS.md](HANDS.md)). Read the
answers to question 1 with that in mind.

## 1. What sets a page's spelling settings?

**All of the first seven gave versions of one answer: the state of the writing at one sitting**, not the content and not the
scribe. Pen cut and wear, how cramped the hand is, or (GPT-5) choosing longer forms to fill the line. Six of the
seven leaned on the link between narrow letters and long forms.

Their tests of it, and where we already stand:

| Test | Proposed by | Where it stands |
|---|---|---|
| Do the settings cluster by the book's section (plants, baths, stars)? If so that looks like content, which a no-message process should not produce | Fable 5 | **Run before the answers were read: they do.** Sections explain 22% to 46% of page variation ([HANDS.md](HANDS.md)). Position in the book is not separated out, and sections may also be separate writing campaigns |
| Do the two leaves of one folded sheet agree as well as the two sides of one leaf? | Fable 5.2, Opus 5.5 | Not run: needs a list of which leaves share a sheet |
| Do settings jump where the photographs show the ink or pen change? | Sonnet 5.5, Opus 5.5 | Not run. Our ink measure is too weak for it ([INK.md](INK.md)) |
| Inside one page, do narrower lines use more long forms? | GPT-5 | Not run |
| Do the same stems appear on `-ain` pages and `-aiin` pages? | Sonnet 5.5, Fable 5, Opus 4.8 | Largely answered already: [PAGETAIL.md](PAGETAIL.md) found unrelated stems on a page lean together |
| Are the two stroke-count settings linked to each other and to letter width, and the other two not? | Fable 5 | Not run |

The section result cuts against the panel's shared answer more than any of them expected. A setting that only
tracked pen wear should not differ between the plant pages and the bath pages written by the same scribe.

**The later six.** Five of them also say the writing process sets the page: ink and pen at one sitting (Gemini 3.1
Pro, Llama 3.3, Grok 4.7), or how each sheet was prepared (Mistral Large, Qwen3). **DeepSeek R1 disagrees:** it says
the scribe was copying from prepared source sheets, and the settings drift because the source did. That is the only
answer of the 13 that puts the cause in what was being copied. It fits the section result better than the pen-wear
answers do, though a section may also be a separate stretch of work. Grok 4.7 noted two weak points in the sitting
answer: `k`/`t` and `ch`/`sh` do not change a word's length, so filling the line cannot explain them; and long forms
may force a tighter hand, not the other way round.

Their tests:

| Test | Proposed by | Where it stands |
|---|---|---|
| Split each page into top and bottom halves. Do the two length settings follow letter width inside the page, and the other two not? | Grok 4.7 | Not run. Close to GPT-5's test above |
| Are lines the same measured width on pages with many long forms and pages with few? (If so, long forms are padding) | Gemini 3.1 Pro | Not run |
| Do the settings change at the joins between gatherings (bundles of folded sheets)? | Mistral Large | Not run: needs the list of which leaves share a sheet |
| Do pages on the same subject keep the same settings even when far apart in the book? | DeepSeek R1 | Partly run: the section test ([HANDS.md](HANDS.md)). Section and position in the book are not yet separated |

## 2. How can a text-maker have both heavy reuse and many words used once?

**Six of the first seven described the same mechanism**, and four named it (a Pitman-Yor process, a rich-get-richer rule with
a discount):

- Keep a count for every word used so far on the page.
- **Reuse** an existing word with weight (its count minus a discount). Words used once then have almost no pull, so
  common words are the ones repeated and doubled.
- **Otherwise make a new word by changing one slot of an existing word**, and accept it if it is slot-legal, even if
  it is not a known word. Most such words never come back, which gives the long tail of words used once.
- New words should mostly **not** feed back into the reuse pool (Sonnet 5.5: only on a second sighting).

Their diagnosis of version 3: it forced every near copy to be a real word, so every new form fed the reuse pool and
the words used once drained away. Making new words by changing real ones should also fix the too-regular slot order,
since a changed word keeps the quirks of its parent (Opus 5.5, Fable 5).

**The later six.** Five describe two separate sources: a small fixed stock of common words that supplies every
repeat, and a builder that supplies the once-only words (DeepSeek R1, Grok 4.7, Mistral Large, Qwen3, Gemini 3.1
Pro). Llama 3.3 gave a plain rich-get-richer rule with no discount. Two details are worth keeping:

- **Grok 4.7: a built word may never repeat.** If the builder makes a word that already exists, throw it away and
  build again. Near copies are one-sign edits of a recent common word, kept only if the result is new. Reuse then
  cannot drain the once-only words, which is the fault of version 3.
- **Qwen3 asked for near copies that are always real words.** That is what version 3 did, and it is what drained the
  once-only words.

**Since the first seven answered, we built their design** as text-maker version 4 ([LINEMAKER.md](LINEMAKER.md)). It
scored 5 of 7 hard measures on the first half, the same as version 3, so it was not scored on the second half. It
still has too few once-only words and too few near copies. Grok 4.7's rule is the one idea here that version 4 does
not already have.

## 3. The next test, and one we ran

| Test | Proposed by | Prediction |
|---|---|---|
| Do once-only words follow a commoner one-sign neighbour on the same page? | Fable 5.2 | Over 60% follow; clearly more same-page neighbours than other pages give |
| Does a word early on a page predict words far down it, once the known effects are removed? | Opus 4.8 | Little or nothing |
| Do rare words follow the pictures on the herbal pages? | Opus 5.5 | No gain beyond nearby pages |
| Does the long form become likelier near the right margin? | GPT-5 | Yes |
| Are line-first words locked to fewer forms than mid-line words? | DeepSeek V3.1 | Yes |

**We ran Fable 5.2's test** (`src/once_run.py`, `results/once.json`; Currier B, 66 pages, 2,803 once-only words of
three signs or more):

| Question | Result |
|---|---|
| Has a commoner one-sign neighbour on its own page | 34% |
| Has one on a random other Currier B page | 22% |
| Where it has one: the commoner word comes first on the page | 68.6% |
| The same if the page's words are dealt into a random order | 67.7% |

Half of the prediction held and half did not. Once-only words **are** relatives of their own page's common words,
more than of another page's. But the common word does **not** come first more than chance gives: a common word used
several times will usually have one use earlier on the page anyway. So there is no sign that a once-only word is
made by changing a word already written. It looks more like both are drawn from one family that belongs to the
page.

**The later six** proposed these:

| Test | Proposed by | Prediction | Where it stands |
|---|---|---|---|
| Does the last word of a line shape the first word of the next, more than a line start from another page with the same settings? | Grok 4.7 | No: the link falls to the level of the other page | Not run. Grok 4.7 said a link clearly above that level would cut its "no message" share hard |
| How far left or right does a near copy sit from its source in the lines above? | Gemini 3.1 Pro, DeepSeek R1 | One or two words to the right (Gemini); closer when the lines are closer (DeepSeek R1) | Partly run: [UNDER.md](UNDER.md) found near copies are not tied to the place below their source. The size of the sideways shift was not measured |
| Do near copies cluster inside a page more than across a page break? | Qwen3 | Yes | Not run |
| Do words of one family cluster on a page or sheet? | Mistral Large | Yes | Largely answered: once-only words have a same-page relative 34% of the time against 22% on another page (above) |
| Compare word lengths and word counts with known languages | Llama 3.3 | Unlike any known language | Already known from earlier work |

## 4. Where the thirteen stand

| Model | Meaningful text, unknown system | Cipher of a known language | No message | Moved most by |
|---|---|---|---|---|
| Opus 4.8 | 15% | 10% | 75% | The real text loops more than the maker |
| Opus 5.5 | 30% | 8% | 62% | Every way of adding reuse wipes out the once-only words |
| Sonnet 5.5 | 20% | 5% | 75% | The real text loops more than the maker |
| Fable 5 | 15% | 10% | 75% | Narrow letters go with long forms |
| Fable 5.2 | 25% | 8% | 67% | Near copies do not sit under their source |
| GPT-5 | 10% | 15% | 75% | Narrow letters go with long forms |
| DeepSeek V3.1 | 10% | 5% | 85% | The real text loops more than the maker |
| DeepSeek R1 | 35% | 5% | 60% | The page settings are in the ink |
| Llama 3.3 | 40% | 30% | 30% | The page settings are in the ink |
| Grok 4.7 | 10% | 15% | 75% | A leaf agrees with itself more than with the next page |
| Mistral Large | 5% | 15% | 80% | The real text loops more than the maker |
| Qwen3 | 30% | 10% | 60% | The real text loops more than the maker |
| Gemini 3.1 Pro | 5% | 5% | 90% | Only common words are doubled |

The share for "no message" runs from 30% to 90%, and the middle answer of the 13 is 75%. Grok 4.7 and DeepSeek R1
were moved most by the leaf result, which we later found is mostly the section of the book (see the note at the
top), so read their numbers with that in mind.

These are opinions, not measurements. Three models (Opus 5.5, Fable 5, Fable 5.2) made the same caution: no version
of the text-maker yet has both the heavy reuse and the long tail, so "no message" is easier to claim than to show.
Sonnet 5.5 added that heavily formulaic meaningful text would loop and drift too.

## What we will do next

1. **Asking the six missing models: done.** All 13 are in.
2. **Text-maker version 4 on the panel's design: done.** It was not ahead of version 3
   ([LINEMAKER.md](LINEMAKER.md)). The next change to try is Grok 4.7's rule that a built word may never repeat,
   with the parent word drawn from the page's family.
3. **Separate section from position in the book** for the page settings, and find a list of which leaves share a
   sheet so the folded-sheet and gathering tests can be run.
4. **Inside one page, test letter width against long forms** (GPT-5, Grok 4.7) and measured line width (Gemini 3.1
   Pro). These need only the photographs and the glyph map we already have.
5. **Test the link across the line break** against a matched line start from another page (Grok 4.7).

## Sources and credit

- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **The rich-get-richer rule with a discount** is the Pitman-Yor process from the statistics literature (Jim Pitman
  and Marc Yor, 1997).
- **The models' answers** are kept in full below. Full list of sources: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.

## The thirteen answers in full

Each model saw the same brief. Kept as written; only garbled characters were repaired, and one stray line about session housekeeping was removed from Fable 5's answer.


### Opus 4.8

## 1. Page settings

Most likely: the four settings are **by-products of the physical act of writing each leaf, not of content**. A leaf (both sides) was written in one sitting with one pen, one ink mix, and one slowly-drifting state of the hand; the alternations (-ain/-aiin, e/ee, k/t, ch/sh) are the same target glyph executed with more or fewer strokes depending on that state. The leaf-level agreement, the slow drift, the near-absence of a scribe effect, and the letter-width correlation (narrower hand → more long forms, i.e. more room) all point at a graphical/motor cause, not a linguistic or scribal one.

Test that could kill it (transliteration only): partial correlation. Does a page's word-type composition predict its -aiin/ee rate **after** removing the leaf and letter-width effects? The physical story predicts a near-zero residual. If which words are present still strongly predicts the setting, the setting is tracking content and the explanation is wrong.

## 2. The maker's trade-off

Use a **single rich-get-richer process with a discount** (Pitman-Yor / Chinese-restaurant), not fixed-probability sampling. Keep a running table of words with counts. At each slot:

- with weight proportional to `(count_w − d)`, **reuse** an existing word `w`;
- with weight proportional to `(α + d·K)`, **mint** a fresh word from the slot grammar (K = words seen so far).

The discount `d` (0–1) sets the hapax tail directly — a high `d` keeps minting new words, giving the long "used-once" tail (0.70). The concentration `α` and the `count_w` term make a handful of common words recur heavily, giving the line-overlap and doubling. Restrict **doubling and line-above copying to high-count words only**, and let minted words rejoin the table with low weight. One process, two knobs, both behaviours at once — instead of v3's blunt "reuse everything" which crushed the hapax count.

## 3. Next test

Test for **long-range topical dependence**: after removing the known line-local neighbour rules and the page-setting effect, does a word early on a page predict a distant word many lines later (or on the facing leaf) better than chance?

Prediction: little to no residual. The only long-range signal will be the already-known "favourite words bunched on sheets," which is a shallow page-level reuse effect, not topic structure — consistent with a message-free generator that already matches 6–7 hard measures.

What would change my mind: a genuine long-range dependency not explained by page setting or illustration section — word A reliably pulling word B far downstream. That is the one thing a positional/line generator cannot fake, and it would push me hard toward real content (meaning or cipher).

## 4. My prior

**(a) meaningful text in an unknown system ~15% · (b) cipher of a known language ~10% · (c) no message ~75%.** Moved me most: result 6 — the real text *out-loops* the maker (6.5% line-above overlap, words returning within their own line, low type count) and **doubles only common words**. That is the signature of a generation procedure, not of a vocabulary carrying meaning; the maker had to be made *more* loop-like to approach it. The sliver I keep for (a)/(b) is because the long hapax tail and sheet-specific favourites are richer than a pure loop produces.


### Opus 5.5

## 1. Page settings

The most likely explanation is that the settings drift slowly with writing time. The leaf matters only because its front and back are the one pair of pages that are surely next to each other in time.

The current binding is known to be partly out of order. So the back of one leaf and the front of the next may not have been written one after the other, and that would explain why that pair agrees less. The link between letter width and long forms fits the same idea: one sitting, one pen cut, one way of writing.

Test that could prove it wrong:

- From the four settings alone, find the page order that keeps similar pages together.
- Check that order against evidence that has nothing to do with the text: which leaves are two halves of one folded sheet, quire marks (the numbers on each gathering of sheets), ink that rubbed off onto the facing page, and stains that pass through several leaves.
- Prediction: leaves from one folded sheet, and pages that left ink on each other, sit close together in the order the settings give.
- It is wrong if those pairs agree no better than random pairs from the same section.
- It is also wrong if, on pages where the photographs show a clear mid-page break in ink or pen, the settings do not change at that line.

## 2. One mechanism that gives both heavy reuse and a long tail

Two separate branches, each with its own dial:

1. **Reuse branch, with chance p.** Draw a whole word from a page-wide store, weighted by count raised to a power above 1, so common words win even more often. Repeat a word straight away only if its count is above a cut-off, so only common words get doubled.
2. **New-word branch, with chance 1 − p.** Take a word from this line or the line above and change one sign in it. Keep the result if it passes the slot rules, even when it is not a known word. Most of these new words never come back, which gives the words used once. A new word joins the store with a count of 1, so a few of them catch on and grow.

The power controls how heavy the common words are. The value of p controls the share of words used once (target 0.70).

The new words copy the quirks of the word they were made from. That should fix version 3's new words being too tidy in slot order. Version 3 made one trade-off dial do two jobs, and this design splits it in two.

## 3. Next test

Do rare words follow the pictures?

- On herbal pages, have people sort the plant drawings into groups by look without seeing the text (root shape, leaf shape).
- Take out what we already explain: the four page settings, words reused on the same page, and words shared with nearby pages.
- Then ask whether pages with similar drawings share rare words more than pages with different drawings.

My prediction is no gain beyond what nearby pages and the settings explain. That fits a text-maker with a page store and no message.

What would change my mind: a clear link between drawings and rare words between pages that are far apart, with different settings and in different quires. A procedure with no message has no reason to know what is drawn, so that would move me well toward (a).

## 4. My prior

(a) meaningful text in an unknown system 0.30 · (b) cipher of a known language 0.08 · (c) text with no message 0.62.

Result 7 moved me most, a little toward (a). Every way of building in reuse so far wipes out the words used once, and the book has both. Until a text-maker matches that, (c) is not proven.


### Sonnet 5.5

**1. Page settings**

Most likely explanation: a slowly drifting state of the writing act itself, set once per sitting and not once per scribe. By "state" I mean pen cut, hand tempo or how cramped the hand is. Narrow letters going with long forms (-aiin, ee) fits this. The two sides of a leaf were probably written in one sitting, and later sittings drift away from it. It also explains why two scribes can share the same overall rate but swing page by page. I'm not sure about the direction of cause: the cramped hand may cause the long forms, or the choice of long forms may make the hand look cramped.

Test (page photographs plus transliteration):
- Find the places where the photographs show a clear ink or pen change, such as a sudden tone or stroke-width shift between consecutive lines or pages.
- Compare the four settings just before and after each change with the same measure at matched random line breaks.
- If settings jump at ink changes, the explanation holds. If they jump no more than at random breaks, or they drift smoothly through visible ink changes, it is wrong. The state would then be in the generating process, not the pen.

**2. Getting both reuse and a long tail**

The usual cause is that every word, new or old, goes back into the same reuse pool. Rare words then get reused too, so the once-only words disappear.

A mechanism a programmer could build:
- Each page has a small favourites pool of about 10 to 15 words.
- At each position, with probability r, pick from the pool by popularity (rich get richer). Otherwise make a fresh word from the slot grammar.
- Add a fresh word to the pool only on a second sighting, or with a small probability q (around 0.05). A word seen once almost never becomes a favourite.
- Near copies are one-sign edits of recent words. Never add them to the pool.
- Draw fresh words from the real slot-order statistics, including irregular orders, so they are less regular than at present.

The pool gives the heavy doubling of common words and the bunching of favourites on particular sheets. The strict admission rule keeps the words used once at about 0.70. Fit r and q to the hapax fraction (words used exactly once) and the 304-per-1000 distinct-word rate.

**3. Next test**

Test whether the stems carry the page settings.
- Take stems that occur on at least 20 pages. For each page, take the stem's ending (-ain or -aiin) and compare it with the page's lean.
- Ask whether the stem's identity predicts its ending beyond the page lean. Also compare the stem sets of high-lean and low-lean pages.
- I predict the stem sets overlap heavily and the stem adds little. The settings would then be spelling dressing laid over a shared vocabulary, as in the maker.
- I'd change my mind if stems separate by setting beyond chance, with different vocabularies on -aiin pages and -ain pages. That would point to topic or lexical content, so something is being said.
- A second change of mind: the maker's page settings fail to reproduce the leaf pairing (r 0.52 to 0.66) once the setting is a hidden per-sitting variable.

**4. Prior**

(a) meaningful text in an unknown system 20%, (b) cipher of a known language 5%, (c) no message 75%.

The result that moved me most is 6, in its counted form: the real text is more repetitive and loop-like than the maker, with doubled common words and favourites bunched on sheets. Next is 2 and 3 together, where the page settings are not the scribe's and are shared by the two sides of a leaf. That looks like a production state, not content.

I'd weigh the AI-reader result (4 of 8 right) as chance-level, not as evidence. The line-break tie result already weakens (b), because wrapped plaintext should carry across lines.

I'm not sure (c) is safe from "meaningful but heavily formulaic text", which would also loop and drift.


### Fable 5

**1. Page settings.** Most likely: the four pairs are free variants of the same underlying forms, and the page lean is a writing-session state — chiefly the condition of the pen (cut, wear, ink flow) at the sitting that produced that leaf. This fits every fact at once: it's in the ink, it barely differs between scribes (the pen, not the hand, sets it), both sides of a leaf were written in one sitting so they agree, adjacent leaves agree less, and it directly explains result 4 — a narrow nib and more minim-like extra strokes (-aiin, ee) come from the same physical cause. Test that could show it wrong: within single pages, check whether specific word stems or line positions systematically prefer -ain vs -aiin regardless of the page's overall lean. If the choice is conditioned by what the word is, not where on the page it is, the pen story fails. A second photograph test: letter width should drift down a page as a pen wears; if width is flat within pages but jumps exactly at leaf boundaries, instrument wear is wrong and something like "state of mind per sitting" or "section of an exemplar" fits better.

**2. The maker's trade-off.** Use a two-parameter reuse rule (a Pitman-Yor process, in programmer terms): with probability proportional to (count of word w, minus a discount d), emit a word already used on this page/recent lines; otherwise generate a new word — but generate it by taking a sampled existing word and editing one slot, rather than sampling all slots fresh. The discount d > 0 is what gives both behaviours at once: the head of the distribution gets reused heavily (common words repeat, doubled words are common ones), while the "new word" branch fires often enough to keep a long singleton tail, and single-slot edits of real words are each individually unlikely to recur — so they stay hapaxes. This also kills v3's slot-order regularity, because new words inherit the slot quirks of their parents instead of a grammar's average.

**3. Next test.** Correlate the four settings with each other and with measured letter width, page by page. Prediction: the two "length" pairs (-aiin, ee) correlate with each other and with width (they share a physical cause); k/t and ch/sh move independently of width. If instead all four settings track one hidden variable including width, that's a single production-state knob — strong support for a mechanical process with no message. What would change my mind the other way: if k/t and ch/sh cluster by subject-matter section (plants vs stars vs baths) after controlling for position in the book, that looks like content-driven variation, which a no-message process shouldn't produce.

**4. Prior.** Roughly (a) meaningful unknown system 15%, (b) cipher of a known language 10%, (c) no message 75%. Moved most by result 4: in a meaningful text, spelling choices should not be predicted by how wide the letters are — a correlation of about −0.5 between pen width and word forms smells of production mechanics, not language. Result 7 cuts slightly the other way: three versions in, a careful generator still can't hit the singleton tail, so "no message" remains easier to claim than to demonstrate.


### Fable 5.2

**1. Page settings**

Most likely: each sheet (the folded piece of parchment that makes two leaves) was written in one sitting, before binding, and the setting is the state of the hand in that sitting. A finer pen or tighter hand makes extra short strokes cheap, so -aiin and ee become more common. The writer then keeps echoing forms already used in that sitting, which hardens the lean. This fits ink not typist, sitting not scribe, front and back agreeing, and slow drift.

Test: compare the two leaves of the same sheet, which sit far apart in reading order within a gathering. If I am right, they agree about as strongly as the front and back of one leaf (r about 0.5), and more than leaves that are neighbours in reading order but on different sheets. If they agree no better than any two pages equally far apart, the sitting explanation is wrong and the drift follows text order instead.

One caution: result 4 may be partly a counting effect, if narrow letters make strokes easier to split. Check it on the typed text alone.

**2. The maker's trade-off**

Use two tiers with a "discount" (a Pitman-Yor style process, where new forms start with less than full weight):

- Keep a count for every word used so far on the sheet, plus a small weight for book-wide counts.
- With probability about 0.6, copy an existing word exactly, chosen in proportion to (count − 0.6). Words used once have little pull, so common words get reused and doubled and rare ones do not.
- Otherwise, pick a source word from the recent few lines, weighted by count, and change one or two slots. The result need only be slot-legal, not an already-seen word.
- The new form enters with count 1, so the discount makes it almost never chosen again.
- About 5% of changes should be irregular (drop a slot, or join two words), to break the too-tidy slot order.

Version 3 forced near copies to be real words, so every new form fed back into the reuse pool. Here the changed forms are mostly dead ends, which gives the long tail without weakening the head.

**3. Next test**

Run a direction test on once-only words. For each word used once, find its one-sign neighbours on the same page and ask whether the commoner neighbour comes before or after it. Compare against the same count on pages with word order shuffled, and against neighbours on other pages matched for the four settings.

I predict that over 60% of once-only words follow a commoner neighbour on the same page, and that they have clearly more same-page neighbours than matched other pages give.

What would change my mind: a 50/50 split in order, with no more same-page neighbours than other pages give. That would mean the rare words come from an independent stock, not from changing nearby words, and I would move about 15 points from (c) to (a).

**4. My prior**

(a) 25%, (b) 8%, (c) 67%.

Result 5 moved me most, together with result 7. Near copies do not sit under their source, and the fit turned off copying from the line above. So the simple "copy what your eye sees above" account is wrong. Any no-message process has to work from the writer's memory of a sheet's favourite words. That is a harder story to tell, and it cost (c) a few points.


### GPT-5

1) PAGE SETTINGS
Most likely: a leaf-level “expansion bias” tied to writing mechanics and layout, not content. The scribe selects long vs short allographs (aiin/ain, ee/e, t/k, sh/ch) to manage line fill and page grey: a narrower nib/ductus yields narrow letters, so the scribe compensates with more long forms to reach the right margin and keep texture even. That bias persists across recto–verso (same pen, same session), drifts across the quire (nib wear/ink flow), and is largely shared by different B scribes (they follow the same page-state rule). One e/two e and ch/sh show some scribe idiolect, but the dominant page setting is mechanical/leaf-state.
One falsifying test (photos or transliteration): within-page, line-by-line test. From photos, estimate mean letter width per line (e.g., total inked width/character count) and correlate it with that line’s long-form rate. Prediction under the hypothesis: within the same page, narrower lines should show higher long-form rates. If there is no within-page correlation (or the opposite), the “layout/width compensation” explanation is likely wrong.

2) THE MAKER’S TRADE-OFF
Mechanism a programmer can build to get both heavy reuse of common words and many one-offs:
- State: page has a small active lexicon L seeded from a global pool according to the four switches; maintain a recency-weighted Zipf over L. Keep a short sliding buffer of recent tokens.
- Generation per token:
  a) With probability p_top, sample from top-K of L by recency-weighted Zipf. Allow immediate doubling/repetition only if the chosen word is in top-q% of page frequency; otherwise forbid.
  b) With probability p_mut, pick a recent word (from last R tokens or last U lines) and apply a 1-edit mutation (add/remove/flip a slot) constrained to a valid word shape under the current page switches. If the mutant already exists on this page, add it to L (eligible for reuse). If truly new, emit it as a nonce and mark “non-promotable” unless hit again by future mutation (very low promotion probability).
  c) With probability p_new, sample a fresh slot pattern by page settings and fill it; emit as a nonce with zero initial weight and immediate decay so it will not be resampled unless independently re-created.
- Decay: per line, downweight low-frequency items; keep top-K sticky.
This yields a fat head (sticky top items reused, permitted doubling only for common words) and a long tail (many nonces that rarely enter L).

3) NEXT TEST
Test: right-margin pressure vs expansion. For each line, measure pixel gap to the right margin in the photos and identify candidate sites with long/short choices. Model the probability of choosing the long variant as a function of remaining space and position in line, controlling for word identity and neighboring glyphs.
Prediction: expansion probability increases near the right margin and on lines otherwise short; effect persists across pages and is stronger on narrow-letter pages.
Change my mind: If long/short choices are independent of margin pressure (no positive effect within lines), I would shift probability away from a layout-driven process toward a linguistic/cipher constraint.

4) PRIOR
(a) meaningful unknown system 10%, (b) cipher of a known language 15%, (c) no message 75%. Most persuasive today: the tie between letter width and long-form rate plus recto–verso agreement, anchoring “settings” in mechanics and page state rather than scribe or content.


### DeepSeek V3.1

1. **PAGE SETTINGS.** The most likely explanation is that the spelling variations are tied to the physical act of writing, specifically the spacing and morphology of signs conditioned by the available line width and the scribe's immediate motor patterns, not conscious choice. The correlation with letter width supports this: narrower letters may facilitate longer suffixes due to reduced spatial constraints. A test: if spelling settings are motor-habit driven, they should correlate with specific glyph combinations or stroke sequences within words. Using high-resolution photographs, measure the lateral compression of individual signs (e.g., compare width of ‘a’ in words with ‘-ain’ vs. ‘-aiin’) on pages with different settings. If no systematic difference in sign morphology is found, the motor-habit explanation is weakened.

2. **THE MAKER'S TRADE-OFF.** A concrete mechanism to generate both high reuse of common words and a long tail of hapaxes is a *two-layer process*: first, a core lexicon of common words is generated through a repetitive, formulaic process (e.g., using high-probability slot sequences); second, a constrained randomisation or copying-with-error process is applied, where a common word can be mutated by a single sign change (insertion, deletion, substitution) according to strict positional rules, creating a hapax. This mutation must be context-aware, only producing valid slot sequences. A programmer could build this by defining a probabilistic finite-state automaton for word generation, then applying a mutation function with a high bias toward generating new words from high-frequency bases.

3. **NEXT TEST.** The most useful test is a *detailed analysis of line-initial and line-final word distributions* compared to line-medial words. Predict that line-initial words will show significantly less spelling variation (e.g., locked into one ‘e/ee’ setting) and will be from a more restricted set of word types, acting as "triggers" for the line's spelling and reuse patterns. A result that would change my mind: if line-initial words are as variable and diverse as medial words, it would undermine the model of a line-based generative process and suggest a more holistic text composition.

4. **YOUR PRIOR.** (c) 85%, (a) 10%, (b) 5%. Result #6 moved me most: the human AI readers’ failure to distinguish real text, and their specific observation that it "loops like a program," strongly reinforces the case for a non-linguistic, procedurally generated text.



### DeepSeek R1

**1. PAGE SETTINGS**
*   **Likely Explanation:** The settings primarily reflect scribal transcription from prepared exemplars (source sheets/text blocks). Settings drift because separate sections of the exemplar material had inherent spelling dialect variations or were created at different times by someone(s) with shifting preferences. The strong agreement on both sides of a single leaf suggests the scribe was working from a physical section laid out before them, copied sequentially (front then back). The weaker agreement across leaves/cords supports that different sections of the exemplar were used per gathering/quaternion.
*   **Testable Prediction:** Analyze word sign frequencies/spellings within specific diagrams/illustrations across different pages (e.g., multiple "star" pages, zodiac images). If settings *within* similarly labeled/represented subjects vary *with* the page drift, the exemplar-source-drift hypothesis holds. If settings *within* subjects remain constant *despite* page drift, it weakens the hypothesis (favoring serialized inscription based on page layout constraints per session instead).

**2. THE MAKER'S TRADE-OFF**
*   **Mechanism:** Implement a two-tiered generation process using predefined common-word clusters and context-specific rare substitutions.
    *   **(a)** Define a dictionary/core lexicon including high-frequency root elements and common suffix/prefix variations relevant to different page contexts (e.g., plant, recipe, zodiac).
    *   **(b)** Constrain line generation to largely build from chains derived from a small subset (<100) of these common elements/clusters, allowing heavy repetition *within* a line/page.
    *   **(c)** Allow key positions in the common-chain structure (e.g., the 2nd "slot" in a line-initial word pattern) to be replaced probabilistically with substitutes from a separate, large set of contextually-tagged complex words (many likely to be hapaxes). This injects variability without disrupting the common framework. Programmer builds dictionaries, clusters, positional rules, and substitution probabilities.

**3. NEXT TEST**
*   **Test:** Measure the *horizontal displacement (x-offset)* of "near copy" words from their suspected source words at varying vertical distances (1-3 lines vs 6-10 lines). Specifically, calculate the mean absolute difference in starting x-position for each source-near-copy pair grouped by row separation.
*   **Prediction:** Near copies at 1-3 lines vertical separation will show *significantly less* horizontal variation (tighter x-offset clustering) than near copies at 6-10 lines separation. This would indicate pattern repetition is spatially constrained, aligning with human copying behavior or deliberate template use.
*   **Mind-changer:** If there is *no significant difference* in horizontal displacement variation between near copies near/far row-wise, it strongly weakens hypotheses involving scribal memory, visual copying, or structured templates at the line-by-line level, pointing towards purely positional or statistical generation rule sets less constrained by 2D page layout.

**4. YOUR PRIOR**
**(a) Meaningful (Unknown System): 35% (b) Cipher (Known Language): 5% (c) No Message: 60%.** Result #1 (Settings in ink, leaf coherence, interleaf drift) moved me most. It affirms physical production dynamics over perceptual/performer effects and strengthens the case for source material exhibiting systematic drift, consistent with meaningful production over time, not episodic ciphering.


### Llama 3.3

Here are my answers to the four questions:

1. PAGE SETTINGS. The most likely explanation is that the page settings are a result of a physical or material property of the writing process, such as the ink or quill used. A test that could show this wrong is to analyze the page settings in relation to the handwriting of the scribes, specifically looking for any correlation between the settings and the scribes' handwriting styles or flourishes. If a strong correlation is found, it would suggest that the page settings are more related to the scribe's habits or preferences rather than a physical property of the writing process.

2. THE MAKER'S TRADE-OFF. A concrete mechanism that could give both heavy reuse of common words and a long tail of words used once is a "preferential attachment" model, where new words are added to the text with a probability proportional to the frequency of existing words. This would allow common words to be reused frequently, while still allowing for the introduction of new, rare words. A programmer could implement this by maintaining a list of word frequencies and using these frequencies to determine the probability of selecting each word when generating new text.

3. NEXT TEST. The most useful test to run next would be to analyze the distribution of word lengths and word frequencies across the entire manuscript, and compare it to the distribution of word lengths and frequencies in known languages. I predict that the test will show that the Voynich manuscript has a unique distribution of word lengths and frequencies that is distinct from known languages. A result that would change my mind about the text is if the distribution is found to be similar to that of a known language, which would suggest that the text may be a cipher of that language.

4. YOUR PRIOR. My current probability split is 40% (a) meaningful text in an unknown system, 30% (b) a cipher of a known language, and 30% (c) text with no message. Today's result that moved me most is the finding that the page settings are in the ink and not just a typist's habit, which suggests that there may be a physical or material aspect to the writing process that is not yet fully understood.


### Grok 4.7

1. Page settings

Most likely they are knobs on the writing process, set for a sitting and then left alone. A sitting is usually both sides of one leaf; the knobs drift from leaf to leaf. They are not a language’s spelling, and for -ain/-aiin and k/t they are not which scribe wrote the page. Length is doing extra work: a narrower hand goes with more -aiin and ee, so those two knobs may be line-filling rather than free choice. k/t and ch/sh are the same length either way, so filling the line cannot be the whole story. e/ee is the awkward one: 41% of its page variation sits between the two scribes, which a pure session-knob story does not eat.

This beats topic or a running plaintext, because the next page in reading order agrees less than the other side of the same leaf. It beats “Currier’s transcription,” because the lean is in the ink. It does not beat reverse causation on width: long forms may force a tighter hand, rather than a tight hand inviting filler strokes.

Test that can kill it. From the photographs, split each Currier B page into top and bottom and measure mean letter width in each half. From the transliteration, compute all four rates on the same halves, and separately on labels (short text that does not fill a ruled line) versus the body of that page. The account above requires that -ain/-aiin and e/ee move with within-page width, that k/t and ch/sh do not, and that labels still match the leaf on k/t and ch/sh. It is wrong if the length rates ignore within-page width and the recto–verso correlation dies once page-mean width is partialled out, or if k/t and ch/sh track half-page width as tightly as the length rates.

2. The maker’s trade-off

Use two sources, and never let the second one repeat.

At each page start, lock the four settings and pick a few favourites from a fixed list of about 100–150 common words. For each word, with probability s, copy a list-word already used in this line or in the line above, chosen by line distance, not by horizontal position. Exact repeats can come only from that list. Otherwise build a word from slots, conditioned on the page settings and on the previous word’s last sign, and clear that condition at the line break. Accept the string only if it has not occurred before; if it has, resample. With a smaller probability, start from a common word in the last three lines, change one sign, and accept only if the result is a legal unseen word. That is the near copy, and it will not sit under its source. Do not use a fixed slot template: drop or double an interior slot at a noisy rate, so new words are legal but not regular.

Exact reuse then cannot touch the tail, and the tail cannot be re-copied. Version 3 bought near copies by reusing whole words. This buys them by one legal edit that is thrown away if it is not unique.

3. Next test

Measure, in the transliteration, sign dependence between the last word of line n and the first word of line n+1, after masking exact repeats of common words and pairs one sign apart. Compare that with the same measure inside a line, and with a control that pairs a line end with a line start from a different page that has the same four settings.

Prediction: inside the line, dependence stays high; across the line break it falls to the different-page control. That is a line-reset procedure, not a stream broken only by the margin.

What would change my mind: cross-line dependence reliably above that control. That is what wrapped language, or a cipher of one, should leave behind. I would then cut (c) hard. A pretty reading of one page would not move me.

4. Prior

(a) 10% (b) 15% (c) 75%. Result 3 moved me most: the leaf agrees with itself more than reading order does, which a language or a running cipher should not do, and which scribe identity does not explain. A cipher that pads lines with nulls is the live rival; the test in 3 is what separates it from no message.


### Mistral Large

1. **PAGE SETTINGS**: The most likely explanation is that the settings are a *production constraint* tied to the physical preparation of each bifolio (leaf). The scribe adjusted letter forms to fit the available space or ink properties (e.g., viscosity, quill sharpness) on a given sheet, which naturally varied slightly during production. The drift across leaves suggests gradual changes in materials or technique, while the strong recto-verso correlation implies the bifolio was prepared as a unit (e.g., ink mixed in one batch, parchment stretched uniformly).

   **Test**: If the settings are production-related, pages with similar letter widths should cluster in *physical quire structure* (e.g., adjacent bifolios in the same gathering). Check whether the -ain/-aiin or e/ee rates correlate with quire boundaries (visible in the manuscript’s collation). If settings jump *within* a quire or align with scribal shifts (e.g., ink color changes), the hypothesis fails.

---

2. **THE MAKER’S TRADE-OFF**: A *two-tiered generator* could reconcile reuse and novelty:
   - **Tier 1 (Reuse)**: A "cache" of the last *N* words (e.g., 50) is maintained, with common words (e.g., top 20% by frequency) given a 50% chance to repeat if drawn again. This ensures heavy reuse of high-frequency forms.
   - **Tier 2 (Novelty)**: For words not in the cache or rare (bottom 80%), generate new words by *slot perturbation*: take a cached word, randomly alter one slot (e.g., change a suffix or prefix), and add it to the cache. This creates near copies and a long tail of hapax legomena. To avoid over-regularity, perturb slots in *reverse order* (e.g., alter the last slot first) or bias perturbations toward less common slots.

   **Key**: The cache decays (e.g., 10% of words drop out per line), forcing gradual turnover while preserving local consistency.

---

3. **NEXT TEST**: *Measure word-family clustering by physical proximity*. Predict that words sharing a root (e.g., differing only in suffixes) will cluster *within* a page or bifolio but not across distant pages. A positive result would show that the text’s "vocabulary" is *locally coherent* (supporting a generative process) rather than globally consistent (as in a cipher or language). A negative result—random distribution of word families—would favor a cipher or meaningful text, as natural languages and ciphers both exhibit global lexical structure.

---

4. **PRIOR**: 5% (a) meaningful text, 15% (b) cipher, **80% (c) text with no message**.
   *Today’s mover*: **Result 6** (AI readers’ "loops like a program" observation). The real text’s *bunched favorite words* and *line-level reuse* strongly suggest a procedural, non-semantic origin, while the failure of the maker to replicate hapax legomena rates hints at a more complex generative process than previously modeled. The cipher hypothesis is weakened by the lack of global structure (e.g., no consistent word-length patterns or entropy shifts).


### Qwen3

1. **PAGE SETTINGS**. The most likely explanation is that the four settings (-ain/-aiin, e/ee, k/t, ch/sh) were determined by a *preparatory step before writing began on a leaf*, such as template marking, ink preparation, or a mechanical guide (e.g. a ruler or stamp) that subtly influenced form choice per side. This accounts for the strong front-back leaf agreement and weak inter-leaf correlation. A test: *Use high-resolution photographs to measure consistent micro-alignment (e.g. baseline tilt, letter spacing regularity) across both sides of each leaf. If settings correlate with physical layout features unique to each leaf, it supports a shared physical setup; if not, the hypothesis fails.*

2. **THE MAKER'S TRADE-OFF**. Implement a *two-tier word selection system*: (1) A *core lexicon* of ~150 high-frequency words, drawn with Zipfian frequency, but subject to *contextual reuse rules* (same line, previous line, same page). (2) A *generative periphery*: new words are built *only* by applying allowed near-copy mutations (one slot change) to recently used real words on the same page. This reuses common forms heavily while generating rare variants that still obey observed constraints. Crucially, *only mutations that result in pre-existing words in the full Voynich word list are allowed*, preserving lexical realism. This balances reuse and rarity without over-generating one-offs.

3. **NEXT TEST**. *Compare the rate of near-copy pairs within a page versus across page boundaries, using only words within 3-line windows.* Prediction: *Near copies cluster within pages more than between adjacent pages.* A result showing *equal or higher near-copy rates across page breaks* would challenge the idea of page-level lexical control and suggest either a broken generative model or a non-local organizing principle (e.g. thematic sections), shifting weight toward meaningful structure.

4. **YOUR PRIOR**: (a) 30%, (b) 10%, (c) 60%. *Today’s result 6 (AI readers detecting unnatural looping in real text, and version 3’s failure to balance reuse and rarity) moved me most—real text behaves like a constrained generative system with local memory, not a cipher or pure language.*


### Gemini 3.1 Pro

**1. PAGE SETTINGS**
**Explanation:** The settings are an artifact of the physical writing process—specifically, the ink batch, quill sharpness, and the scribe’s sitting schedule, combined with a drive to maintain visual rhythm. A scribe likely prepared a batch of ink and cut a quill to write a single physical leaf (front and back) in one sitting. A sharper quill or specific ink viscosity naturally produced narrower letters. To maintain the manuscript's highly uniform line justification and visual density without changing the underlying "text" rules, the scribe unconsciously compensated for these narrower letters by selecting the elongated slot-variants (-aiin instead of -ain, ee instead of e). As the quill degraded or new ink was mixed for the next leaf, the settings drifted. 
**Test:** Measure the physical width of the text block (in millimeters, from photographs) on pages with high long-form rates versus low long-form rates. If this "spatial compensation" hypothesis is wrong, the physical line lengths will be noticeably shorter on pages with narrow letters and high long-form rates. If it is correct, the physical line lengths will remain constant, proving the long forms were used as mechanical padding.

**2. THE MAKER'S TRADE-OFF**
**Mechanism:** A "Cache and Construct" algorithm. To get both heavy reuse of common words and a long tail of hapaxes (words used once), the programmer must decouple the generation of the two. 
Create two pathways for word generation. Pathway A is a "Cache": a small, static array of 10–20 highly frequent, valid slot-combinations. Pathway B is a "Constructor": a generative slot-machine that builds words by randomly selecting from all available prefixes, roots, and suffixes. 
For each word generated, the program rolls a weighted die (e.g., 60% chance for Pathway A, 40% for Pathway B). If Pathway A is chosen, it pulls a common word, allowing for the frequent doubling of *only* common words. If Pathway B is chosen, it generates a novel combination. Because the combinatorial space of the slots is large, Pathway B will naturally produce a massive, unrepeated tail of single-use words, while Pathway A ensures the text still "loops like a program."

**3. NEXT TEST**
**Test:** Analyze the exact horizontal offset of vertical word-sharing. We know from Result 5 that near-copies do not sit directly beneath their source (0 offset). We must map the horizontal distance (measured in word counts: +1, +2, -1, etc.) between a word and its exact or near-copy in the 1–3 lines immediately above it.
**Prediction:** I predict a consistent diagonal rightward shift (e.g., +1 or +2 words to the right). This would match the physical mechanics of a scribe whose eye tracks back to the left margin, catching a word from the line above, holding it in short-term memory, and writing a variation of it a moment later as their pen moves rightward.
**Mind-changer:** If the horizontal distribution of shared words from the line above is completely random, I would abandon the idea of a line-by-line mechanical copying process and concede that the page was generated from a page-level "bag of words" or a more complex, non-linear drafting method.

**4. YOUR PRIOR**
(a) Meaningful text: 5% | (b) Cipher of a known language: 5% | (c) Text with no message: 90%. 
*Mover:* Result 6 (doubling *only* common words and bunching favorites on sheets) moved me most, as it perfectly mimics a mechanical generator with a limited, sheet-specific working memory rather than the linguistic distribution of a cipher.
