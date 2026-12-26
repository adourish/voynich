# What other models say

Most of this project was done by Anthropic's models. To get a wider view, we keep an ongoing brainstorm running across
**thirteen AI models**, from eight labs:

- **Anthropic:** Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5, Fable 5.2
- **OpenAI:** GPT-5
- **DeepSeek:** DeepSeek V3.1, DeepSeek R1
- **Meta:** Llama 3.3 70B
- **xAI:** Grok 4.7
- **Mistral:** Mistral Large
- **Qwen:** Qwen3 235B
- **Google:** Gemini 3.1 Pro

(Rounds 1-3 below were run before the last five joined.)

So far, five rounds:

1. One outside model read our public [SUMMARY.md](SUMMARY.md) and gave a plain critique.
2. All eight proposed new tests and critiqued the pool blind, without being told whose idea was whose. (The first six
   critiqued the first six sets; the two newest models critiqued all eight.)
3. All eight read a digest of a much larger outside audit (Reddit user lit1337's Evidence Ledger) and proposed the next
   test again, with near-unanimous agreement. See [ROUND3.md](ROUND3.md).
4. All thirteen (the full panel) read the near-copy result and the Currier A versus B disagreement and proposed the test to
   settle it, moving as one toward "meaningless but structured". See [ROUND4.md](ROUND4.md).
5. All thirteen were seeded with how six *other* documents were actually deciphered (Linear B, the Rosetta Stone, the
   Copiale cipher, the Zodiac Z340, an MIT neural method, and the Indus entropy tests) and asked which could help here. They
   turned the methods into tests, not a decode: port Kober's grid or a verbose-cipher solver aimed at our slots and tie, try
   the zodiac labels as a crib with a held-out-text gate, and rule out the MIT cognate method. See [ROUND5.md](ROUND5.md).
   The first of these, the grid test, has now been run: most of the tie is a single-sign boundary rule, with a real but
   smaller word-level part (about a quarter to a third) that is local and resets at line ends. See [GRID.md](GRID.md). The
   crib route has been checked too, by first asking whether the picture labels behave like names: they do not. A label word
   turns up in its own picture-section's text no more than in a random section's, so the crib attempt is not supported. See
   [LABELREF.md](LABELREF.md).
6. All thirteen then audited our own finished tests. They caught a page-drift confound in the grid test (now corrected — the
   word-level part is about a third smaller but holds, and Currier A's wider-word part is only marginal), flagged the same
   check for the geometry test, and set a shared bar: a second transliteration and sign-grouping, effect sizes with
   confidence ranges, multiple-testing correction, more shuffles, and wording kept to what we measured. See
   [ROUND6.md](ROUND6.md).

**Where we are:** the top test — stacked repeats — has been run (a modest yes, strongest in Currier A; see
[STACK.md](STACK.md)), and so has round 3's pick, the near-copy test, which came back weak (see [NEARCOPY.md](NEARCOPY.md)).
In round 4 all thirteen models read that weak result and moved toward "meaningless but structured", and agreed the next
test must score the copying signal against a **slot-grammar null** — fake pages built from the slot-code model — not just a
word shuffle, with a geometry-and-distance map that tells copying apart from fixed slots and resolves the A/B split. See
[ROUND4.md](ROUND4.md). That geometry test has now been run: look-alike words sit aligned one line up a little more than
chance (about 1.1 to 1.3 times) and fade with distance — a light layer of copying from nearby lines in both hands, sharper
in Currier A, on top of a very repetitive word-stock. See [GEOMETRY.md](GEOMETRY.md).

**This is AI, and no person has checked it.** It cost under a dollar of API credit. None of it decodes anything; it only
suggests how to tell what kind of text this is.

## What they pushed back on

- **It all rests on one transliteration.** Our split into letters and words comes from one reading of the script, so
  "not a language, about 19 in 20" really means "not a language *as we split it up*." Repeat the main tests on other
  transliterations and other ways of grouping the signs.
- **"No repeating key" is narrower than it sounds.** It leaves the stateful ciphers we never built: digraphic (Playfair),
  fractionation (Bifid, Trifid), autokey or running-key, or a key that resets at each line.
- **The tie may not be special** — it could be ordinary within-word patterns plus where the spaces fall.
- **Running text and labels are mixed**, and should be measured apart.

## The tests they voted for, best first

The models ranked the whole pool. The top ones nearly all attack the one thing still open: whether the book is a text that
copies itself (self-copying nonsense, or a cipher with many spellings).

1. **Are repeated bits stacked on top of each other?** *(every model's top pick)*
   Find repeated runs of signs on a page and check whether the copies sit directly above or below each other more than
   chance.
   - Stacked in columns: copying by eye from the line above. Strong against both language and cipher.
   - Not stacked: weakens the self-copying idea a lot. Uses only positions already in the data.

2. **Are words shrunk to fit the space left on the line?** *(the one test where cipher and nonsense disagree)*
   See whether the last words on a line get shorter as the line fills up.
   - They shrink to fit: a writer free to pick any word, so nonsense.
   - They don't (the line just breaks): fixed content, so language or a cipher. Run it on a real manuscript too, since
     scribes do abbreviate at line ends.

3. **Does meaning follow the subject, or just the page order?** *(new, and a top pick for the newer models)*
   For every pair of pages, measure how much their word lists overlap, then see what predicts it: sharing a picture
   section (plants, stars, bathing figures) or sitting close together in the book. (A partial Mantel test holds one fixed
   while it checks the other.)
   - Section still predicts the overlap once nearness is held fixed: pages share words because they share a subject, so
     meaning.
   - Nearness does all the work: words come from copying nearby pages, so filler.

4. **Does merging signs bring back hidden repeats?** *(the one direct test of a many-spellings cipher)*
   Search for a way to fold the signs into fewer classes that most raises the count of repeated word-runs, fitted on half
   the pages and checked on the other half.
   - A big jump above a shuffled baseline: phrases the cipher split come back together, so a cipher with many spellings.
   - No jump: no hidden repeats of that kind.

5. **How far does memory reach?**
   Measure how much one word tells you about a word far ahead (starting two words apart, to keep the tie out), within a
   section.
   - A slow, long fall-off: real content (language, or a cipher of one).
   - A sharp drop after a line or two, then flat: local copying.

Also raised: whether the word-boundary pattern carries from one scribe to another (done within one dialect, since scribe
and topic overlap); the label tests, since labels have no line above to copy; whether the word list is built from a tight
template; and whether the A/B split is a sharp two-way break or a smooth drift.

## What this changes for us

- **Fill the cipher gap.** Add Playfair, Bifid, Trifid and autokey as made-up controls.
- **Say the scope.** Where we say "ruled out", add "as we split the text up".
- **Run the stacking test first** (test 1): it is cheap, needs only data we have, and could catch self-copying outright.

Every idea in full, and each model's critique of the whole pool, is in [BRAINSTORM.md](BRAINSTORM.md).
