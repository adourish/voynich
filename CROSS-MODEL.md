# What other models say

Most of this project was done by one company's models. To get an independent view, we ran a brainstorm across **six
models**: three from the company that did the main work, and three from three other companies. We keep them unnamed here,
the same way we don't name the models that did the main work.

Two rounds:

1. One outside model read our public [SUMMARY.md](SUMMARY.md) and gave a plain critique.
2. All six models each proposed new tests, then each critiqued the whole pool of ideas without being told whose was whose.

**This is AI, and no person has checked it.** It cost about 30 cents of API credit. None of it decodes anything; it only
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

3. **Does the writing system follow the hand or the subject?**
   Fit the sign rules and the tie on one scribe's pages, test on another's.
   - Travels across scribes: one shared system (language or cipher).
   - Each scribe has their own: a personal habit, which points to nonsense.

4. **Is the word list built from a tight template?**
   Build the smallest machine that spells exactly the set of words, against real languages and our nonsense makers.
   - Very simple: a template (generator or cipher). As rich as a language: language.

5. **How far does memory reach?**
   Measure how much one word tells you about a word far ahead, within a section.
   - A slow, long fall-off: real content (language, or a cipher of one).
   - A sharp drop after a line or two, then flat: local copying.

Also raised: labels have no line above them to copy, so they are a natural check on the copying idea; merging signs to see
if hidden repeats come back, which targets the many-spellings cipher; and testing whether the text has a direction
(predicting signs forwards vs backwards).

## What this changes for us

- **Fill the cipher gap.** Add Playfair, Bifid, Trifid and autokey as made-up controls.
- **Say the scope.** Where we say "ruled out", add "as we split the text up".
- **Run the stacking test first** (test 1): it is cheap, needs only data we have, and could catch self-copying outright.

The six models' full ideas and their critiques of each other are kept in the project's notes.
