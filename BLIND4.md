# Blind reading 2: fifteen sheets, real against machine-made, read by several models

The project owner asked: can several models each be given many sheets at once, as an encoded string, and look for
patterns? This is that test. Exploratory. No decoding, no meanings. Only pages from the first half of the open pages
were used; held-back pages were never loaded.

## The short answer

**The readers could not reliably tell the real text from our machine-made one: 4 of 8 picked right.** The four who
picked wrong all gave the same reason: the real text repeats itself so much that it looked like the machine.

**But what they noticed was accurate.** We counted 22 of their claims on the real sheets and on 20 runs of the line
maker. Eighteen hold. They give a clear list of what the line maker still gets wrong, in two groups: it breaks rules
about where signs may sit, and it does not repeat itself the way the book does.

## How it was done

- **Two texts with the same shape.** Fifteen Currier B sheets (6,099 words), and the line maker's version 2
  ([LINEMAKER.md](LINEMAKER.md)) asked for the same sheets, lines and words per line.
- **Re-lettered.** Every sign became a letter under one secret key, the same for both texts, so a reader cannot match
  spellings to the published transliteration. Which text was "X" and which "Y" was drawn at random and sealed.
- **Nine readers were asked; eight gave a usable answer:** Opus 5.5, Sonnet 5.5, Fable 5.2, GPT-5, DeepSeek V3.1,
  Qwen3 235B, Mistral Large and Grok 4.7. Gemini 3.1 Pro used up its allowance thinking and gave no answer. Grok's
  answer came in after the first write-up and was added. The outside models cost about $1.08 in all.
- Each reader saw both texts (which came first alternated), ran no code, and had to list differences that a program
  could count, then say which text is the original.
- **Then we counted.** Each claim was counted on the real sheets and on 20 made texts with other seeds, so a
  difference has to hold against the maker in general, not against the one text the readers saw.

Programs: `src/read2_make.py`, `src/read2_ask.py`, `src/read2_count.py`. The two texts, the key, the question and
every answer are in [results/read2/](results/read2/).

## Could they tell which was real?

| Reader | Picked | Sure | Right? | Said it recognised the writing? |
|---|---|---|---|---|
| Opus 5.5 | real | 85% | yes | Yes, as the Voynich manuscript; no particular page |
| Fable 5.2 | real | 90% | yes | Yes, as the Voynich manuscript; no particular page |
| DeepSeek V3.1 | real | 85% | yes | No |
| Mistral Large | real | 85% | yes | No |
| Sonnet 5.5 | made | 70% | no | No |
| GPT-5 | made | 80% | no | No |
| Qwen3 235B | made | 85% | no | No |
| Grok 4.7 | made | 82% | no | No |

Four of eight is what coin-tossing gives. The two who recognised the manuscript both picked right, so their vote is
not blind. Sonnet 5.5, GPT-5, Qwen3 and Grok 4.7 all reasoned the same way: one text has runs like the same word four times in
a row and lines built from one family of words, "a program looping", so the other one must be the original. The text
with the loops is the real one.

## What the counts say

"Made" is the lowest and highest value over 20 runs of the line maker.

**The maker breaks rules the book keeps** (first seen by Opus 5.5 and Fable 5.2)

| Claim, in the usual transliteration letters | Real | Made |
|---|---|---|
| q somewhere other than the start of its word, per 1,000 words | 1.1 | 15 to 22 |
| q not followed by o, per 1,000 words | 4.3 | 11 to 14 |
| p or f words outside a paragraph's first line, per 1,000 words | 11 | 64 to 74 |
| Two tall signs side by side in one word, per 1,000 words | 0 | 7.5 to 12 |
| Line-first word starting with two of y, d, s, per 1,000 line starts | 3 | 29 to 58 |
| Words ending in m that are not last in the line | 18% | 47% to 58% |

These are faults in how the maker dresses words: it sticks a line-start or paragraph-start sign onto a word that
already has one, and it lets first-line words be copied into later lines.

**The book repeats itself in ways the maker does not** (seen by all eight)

| Claim | Real | Made |
|---|---|---|
| Different words per 1,000 words | 304 | 393 to 414 |
| Share of words used once | 21% | 28% to 30% |
| A word comes back later in its line, not next to itself, per 1,000 words | 35 | 11 to 18 |
| Share of a line's words also found in the line above | 6.5% | 2.0% to 2.9% |
| Same word twice in a row, per 1,000 pairs | 9.9 | 5.9 to 9.2 |
| Of those doubles, share that are one of the ten commonest words | 59% | 19% to 44% |
| Of those doubles, share that are a rare word (3 uses or fewer) | 0% | 8% to 24% |
| Same word three times in a row | 5 | 0 to 2 |
| Two lines in a row ending with the same word, per 1,000 line pairs | 10.9 | 0 to 9.4 |
| Twenty commonest words: share of uses on the busiest sheet | 21% | 14% to 18% |

The book reuses a small stock hard, inside a line and from the line above, and its favourite words bunch on
particular sheets. The maker spreads a larger stock evenly. When the maker does double a word it doubles rare ones;
the book doubles only common ones.

**Claims that did not hold against 20 runs**

| Claim | Real | Made |
|---|---|---|
| Neighbouring words one sign apart, per 1,000 pairs | 42 | 35 to 47 |
| Two lines in a row starting with the same word | 7.8 | 0 to 9.4 |
| Sheet-to-sheet swing between -ain and -aiin | 0.25 | 0.11 to 0.26 |
| Words with three e in a row | 15.6 | 10 to 16.6 |

## What this means for the line maker

Earlier the maker's one hard miss was "near copies". These counts say the miss is wider and simpler: **the book
re-uses whole words from the same line and the line above about twice as often as the maker does, and from a
smaller stock.** That is a concrete change to try: more whole-word reuse from close by, weighted to common words,
with fewer one-off words. The rule-breaking faults are plain bugs in how the maker adds its marks, and can be fixed
directly.

One caution on our own earlier result. The maker "hit" the share of words seen once when scored on the whole first
half. On these 15 sheets it does not. A measure that fits over a long text can still miss sheet by sheet.

## Limits

- **Eight readers, one pair of texts.** The 4 of 8 is too small to say readers cannot do this; it says they did not
  here.
- **Not fully blind:** two readers recognised the manuscript despite the re-lettering.
- **The readers saw one made text; we counted against 20.** A claim true of that one text and not of the maker in
  general shows as "did not hold".
- **We chose which claims to count** (22 of roughly 120), favouring ones several readers made and ones a program can
  count without judgement. Vague claims and a few wrong ones (for example about upper-case letters, which are only
  our re-lettering) were left out.
- The sheets come from the half of the open pages the maker was fitted on. That favours the maker, and it still
  shows these gaps.
- Many measures were counted and no correction for that was made.

## Sources and credit

- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html , of Beinecke MS 408,
  Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **The idea of comparing with a self-copying text-maker:** Torsten Timm and Andreas Schinner's published work on
  self-citation, credited in [SOURCES.md](SOURCES.md).
- **Readers:** the AI models named above. Their answers are kept in full, as written.
- **The idea for this test:** the project owner.

AI wrote and ran this, and no person has checked it.
