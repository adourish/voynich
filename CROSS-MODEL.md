# What models from other companies say

All the rest of this project was done by models from one company. To get an independent voice, we asked several top
models from **three other companies** to look at the work. We kept them unnamed here, the same way we don't name the
models that did the main work. Two rounds:

1. One model read our public [SUMMARY.md](SUMMARY.md) and gave a plain critique and a list of tests to try.
2. Three models (one from each of the three other companies) each proposed new tests, then each critiqued the others'
   ideas without being told whose was whose.

**This is AI, and no person has checked it.** It cost about 30 cents of API credit. None of it decodes anything; it only
suggests how to tell what kind of text this is.

## What they pushed back on

Fair challenges to how sure we are:

- **It all rests on one transliteration.** Our split into letters and words comes from one reading of the script. So
  "not a language, about 19 in 20" really means "not a language *as we split it up*." We should repeat the main tests on
  other transliterations and other ways of grouping the signs.
- **"No repeating key" is narrower than it sounds.** It rules out a simple repeating key, not the stateful cipher
  families we never built: digraphic (Playfair), fractionation (Bifid, Trifid), autokey or running-key, or a key that
  resets at each line. Our own line-start habit is exactly what a key that resets each line would look like.
- **The tie may not be special.** It could be ordinary within-word sign patterns plus where the spaces happen to fall,
  rather than a real link across words. We should test that head on before leaning on it.
- **Running text and labels are mixed.** Labels and text around the drawings have different statistics; they should be
  measured apart from the running text.

## The tests they suggested, best first

Ranked by how the models voted and by how new they are to us. For each: what to compute, and what each outcome would
argue for.

1. **Does the text have a direction?** *(new, top vote)*
   Train a sign-prediction model forwards and backwards and compare how well each predicts. A real language reads better
   one way than the other (prefixes and suffixes differ). A simple nonsense generator is reversible, so both directions
   score the same.
   - Forward much better than backward: language, or a cipher of one.
   - Both the same: points to a machine-made text, against language.

2. **Is the tie real, or an accident of the spaces?** *(overlaps the outside review; attacks our open problem)*
   Take the spaces out, put them back at random to match the word lengths, and see if the real word-to-word link beats
   that. Also check whether the tie survives after allowing for ordinary within-word patterns.
   - Real link beats the random version: the tie is real and the boundaries carry something.
   - It does not: much of the tie is an artefact, which weakens our headline problem.

3. **Is the word list built from a tight template?** *(new)*
   Build the smallest machine that spells exactly the set of words, and measure how simple it is, against real languages
   and against our nonsense makers.
   - Very simple, few branches: a tight template, which fits a generator or a cipher, not organic word-building.
   - As rich as a real language's: fits language.

4. **Do common words clump, the way meaning makes them?** *(new)*
   For each common word, measure how bunched its appearances are, against a shuffle that keeps the same counts.
   - Clumped more than the shuffle: fits meaning (language, or a cipher of one).
   - Spread out like random: against a meaningful text.

5. **Which sign pairs are banned only at line breaks?** *(extends our line-start work)*
   Compare sign pairs within a line, across words in a line, and across a line break, and find pairs blocked only at the
   break.
   - A sharp ban on certain pairs only at the break: a layout rule or a cipher tied to the page.
   - A soft, general drop: more like ordinary writing.

## What this changes for us

- **Fill the cipher gap.** Add Playfair, Bifid, Trifid and autokey as made-up controls. These make links across words and
  odd line starts on their own, and we never built them, so "none of our controls fits everything" may just mean we
  never tried the right family.
- **Say the scope.** Where we say "ruled out", add "as we split the text up". That is the honest limit.
- **Run tests 1 and 2 first:** they go straight at whether the text has direction and whether the tie is real, which are
  the heart of the open problem.

The full ideas and the models' critiques of each other are kept with the project notes.
