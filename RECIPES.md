# Does the text behave like recipes?

Follow-up 8, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

## The answer

No. On these tests the book does not behave like recipes or remedies.

- Recipes open and close with the same few words. The book's paragraphs do not. Two of its paragraphs open
  with the same word about once in 500 tries. For the recipes it is between 1 in 4 and 9 in 10.
- Recipes repeat set phrases. About a fifth of their three-word runs come back within the next 1,500 words. In
  the book it is about 1 in 500, which is hardly more than in shuffled text.
- Recipes follow one order from start to end. In the book the place in the paragraph tells very little about
  the word, a tenth to a third of what it tells in the recipes.
- On the ten frozen measures the recipes land no nearer the book than texts we already had.
- The star paragraphs of the last section are no more recipe-like than the plant section.

Two things do fit. A paragraph of the book is about as long as a recipe. And recipes written with each step
on its own line have a tie between neighbouring words that stops at the line end, as the book has.

One version of the idea is **not** ruled out: recipes in a cipher that gives every word many spellings. Such
a cipher would hide openings, closings and set phrases alike, and then these tests see nothing.

## How sure

| Statement | How sure | Why |
|---|---|---|
| It is not plain recipes, or recipes in a cipher that keeps each word the same every time | About 19 in 20 | No set openings, no set closings and no set phrases, in both halves, in both Currier languages and in both sections. Each of these is ten to several hundred times weaker than in the recipes. |
| It is not recipes in the many-signs cipher with two spellings a letter | About 8 in 10 | That cipher hides the set phrases fully. It does not hide the openings: they still repeat 10 to 30 times more than the book's. One cipher, three keys a half. |
| It is not recipes in a cipher with many spellings for each word | Cannot say | The tests are blind there. I'm not sure how many spellings it takes; we tried only two a letter. |
| The star section is no more recipe-like than the plant section | About 8 in 10 | All five gaps are inside their ranges in both halves. The ranges are wide: about 90 to 140 paragraphs each. |
| A paragraph is about the size of a recipe | Sure, and already known | 31 to 47 words in the middle paragraph, against 51 in the middle recipe. |

One medieval cookery book in one language stands for "recipes" here. That is thin. The second roll in the
same edition and the plant list of 1753 help a little, and both point the same way.

## What was done

The recipe text is The Forme of Cury, English cookery of about 1390, from the printed edition of 1780
(`voynich` repository, `data/raw/pg8102.txt`). Both medieval rolls in it are used: the Forme of Cury itself
(195 recipes, 11,310 words) and an older roll of 1381 printed after it (91 recipes, 5,300 words). The
editor's preface, notes, numbers, contents table, index and other papers are cut away. `SOURCES.md` and
`src/recipes_make.py` say exactly how.

Three parts, as asked:

1. *The ten frozen measures* on the book (Currier A and B apart) and on seven texts: the recipes, the plant
   list and the five books. Each text was poured into the book's own lines, and also put into the recipes'
   own lines, where each recipe is its own paragraph and each step its own line. The plant list was also
   measured one entry a line, and the verse in its own verse lines.
2. *In cipher.* Every one of those texts again in the many-signs cipher with one code group a letter, with
   two code groups a letter, and shortened in the scribes' way (the "medium" rules of follow-up 6) and then
   put in the cipher. Three keys each. In the recipes' own lines every line ends where a step ends.
3. *Structure tests* on entries: a paragraph of the book, a recipe, a plant-list entry, or a paragraph of a
   prose book as its edition prints it. On the book: Currier A, Currier B, the star section and the plant
   section.

Sizes were matched. The Currier B pages were cut to 8,000 words so that the recipes could fill the layout in
each half without using a recipe twice. Every text had the same tries, and nothing was tuned after a score.

The known first signs were held still in the opening test. Each opening word was compared with what a random
word with the same first sign would give. So a paragraph opening with one of the usual tall signs counts for
nothing; only the same *word* coming back counts.

## How the leaves were used

- The open leaves were split in two as in follow-ups 4 to 7 (`data/tie_split.json`).
- Before anything was run on the book, the plan said what would count against the idea. That was committed.
- All exploring was on the first half. Then eight claims with pass marks went into `PLAN.md` and were committed.
- The second half was run once, with the same programs, new cipher keys, and the second half of each text.

To be frank about what was not fresh:

- The book's own ten measures were taken on all open leaves in steps 3 to 5, and follow-ups 4 to 6 used both
  halves for them. Fresh on the second half: where the recipes land, and every structure test.
- That paragraphs open with a few tall signs and that first lines are special is well known. It was held
  still, not counted.
- That the book has few repeated runs of words is in print, once already with recipes beside it (see
  "What was known before").
- The second half of the recipes is a different mix from the first: the end of the Forme of Cury and the
  whole older roll, which opens with "nym" and "tak" as well as "take". So the recipes' own numbers moved.

## What held on the second half

Five of eight claims held.

| Claim | Chance we gave | Result |
|---|---|---|
| 1. No recipe text is the nearest to the book | 65% | Held |
| 2. Recipes miss on word order, pairs that come back and words seen once | 70% | **Did not hold**, by one text in twelve |
| 3. Recipes in their own lines have the tie and its stop at line ends | 75% | Held |
| 4. No set openings | 75% | Held |
| 5. No set closings | 80% | Held |
| 6. No fixed order of words by place; a small drift of first signs | 65% | **Did not hold** on two of its three parts |
| 7. No set phrases, and what a cipher could hide | 75% | Held |
| 8. The star section is no more recipe-like than the plant section | 75% | **Did not hold** on its second mark |

The three misses:

- *Claim 2.* Eleven of twelve recipe texts met all three marks. One, shortened and then in cipher, in the
  book's lines for Currier A, had word pairs coming back only 0.17 above the book where the mark was 0.2.
  Word order and words seen once missed the book in all twelve.
- *Claim 6.* We claimed the book's order by place would stay under 0.02 and under a quarter of the recipes'.
  In the second half the book came out higher (0.011 to 0.020, all four parts clear of zero) and the recipes
  lower (0.069). Currier A missed both marks by a hair.
- *Claim 6, its third part.* With the first fifth of each paragraph left out, the star section's first
  signs drift as much as the recipes' do (0.014 against 0.016).
- *What that means.* There is a small order by place in the book. It is real, it was understated on the
  first half, and it is far below plain recipes.
- *Claim 8.* All five gaps between the star section and the plant section were inside their ranges, as
  claimed. But the second mark said no gap may be more than a quarter of the recipes' value, and the recipes
  score so low on first signs (0.024) that a gap of 0.012 broke it. In the first half the same gap had the
  other sign. The mark was badly made; by its letter the claim failed.

## 1. Openings and closings

"Chance" is the chance that two entries, picked at random, open (or close) with the same word. "Sign held" is
what is left once the first (or last) sign is held still; zero means the edge sign explains it all. The
ranges are the value give or take 1.96 standard errors.

| Text | Open alike, first half | Open alike, second half | Sign held, first half | Sign held, second half |
|---|---|---|---|---|
| The book, Currier A | 0.002 | 0.001 | -0.001 (-0.003 to 0.002) | -0.001 (-0.003 to 0.002) |
| The book, Currier B | 0.002 | 0.002 | -0.015 (-0.029 to -0.001) | -0.021 (-0.040 to -0.001) |
| The book, star section | 0.002 | 0.003 | -0.011 (-0.029 to 0.007) | -0.006 (-0.013 to 0.001) |
| The book, plant section | 0.001 | 0.001 | -0.002 (-0.005 to 0.002) | -0.002 (-0.006 to 0.002) |
| Recipes | 0.92 | 0.23 | 0.71 (0.65 to 0.77) | 0.18 (0.10 to 0.25) |
| Plant list 1753 | 0.062 | 0.056 | 0.045 (-0.014 to 0.104) | 0.046 (0.021 to 0.071) |
| Latin travel book | 0.012 | 0.035 | 0.007 (-0.001 to 0.015) | 0.031 (0.006 to 0.056) |
| Italian chronicle | 0.163 | 0.227 | 0.151 (0.113 to 0.189) | 0.213 (0.164 to 0.262) |
| German building book | 0.040 | 0.187 | 0.030 (0.021 to 0.039) | 0.166 (-0.003 to 0.335) |
| Hebrew philosophy | 0.021 | 0.020 | 0.016 (0.005 to 0.027) | 0.015 (0.005 to 0.025) |
| Finnish verse | 0.091 | 0.090 | 0.090 (-0.006 to 0.186) | 0.089 (0.007 to 0.171) |

- The book is at the bottom, below every other text, in both halves. Its three commonest opening words
  cover 5% to 8% of paragraphs. In the recipes they cover 83% to 98%; in the prose books 16% to 64%.
- With the sign held the book is at or below zero. In Currier B it is clearly below: paragraph-first words
  repeat *less* than chance. They are mostly one-off words.
- Taking the first sign off every word, in place of holding it, gives the same picture: the book -0.011 to
  -0.003, the recipes 0.90 and 0.20.
- The first two words together almost never repeat in the book (0.000). In the recipes they do a little
  (0.015 and 0.007).
- The recipes fell from 0.92 to 0.23 because the older roll has three opening words where the Forme of Cury
  has one. Taken apart on the second half: the rest of the Forme of Cury 0.75, the older roll 0.32.
- Even ordinary prose opens alike far more than the book. The chronicle starts its chapters with one of a
  few set words.

Closings, last sign held:

| Text | First half | Second half |
|---|---|---|
| The book, Currier A | 0.005 (-0.007 to 0.017) | 0.011 (-0.007 to 0.029) |
| The book, Currier B | -0.002 (-0.003 to -0.001) | -0.003 (-0.005 to -0.001) |
| The book, star section | -0.002 (-0.005 to 0.001) | -0.002 (-0.004 to 0.000) |
| The book, plant section | 0.002 (-0.006 to 0.010) | 0.007 (-0.007 to 0.021) |
| Recipes | 0.23 (0.12 to 0.34) | 0.30 (0.23 to 0.36) |
| Plant list 1753 | 0.022 (0.014 to 0.030) | 0.025 (0.017 to 0.033) |
| Five books | -0.006 to 0.012 | -0.002 to 0.114 |

- Nothing in the book is clear of zero. The recipes end "... and serve it forth" and score 0.23 to 0.30.
- Currier A and the plant section lean a little above zero in both halves (their three commonest last words
  cover 15% to 20% of paragraphs, against 6% to 8% in Currier B). It is inside the noise. If anything in the
  book closes in a set way, it is there, and it is at most a twentieth of the recipes' habit.

## 2. A fixed order inside entries

How much the place in the entry (in fifths) tells about the word standing there, in bits. The first and last
word of every entry are left out, and a shuffle inside each entry is taken off. Zero means no order.

| Text | The 50 commonest words, first half | Second half | First signs, first half | Second half |
|---|---|---|---|---|
| The book, Currier A | 0.005 (-0.008 to 0.018) | 0.020 (0.003 to 0.038) | 0.015 (0.007 to 0.023) | 0.019 (0.009 to 0.029) |
| The book, Currier B | 0.007 (-0.001 to 0.015) | 0.011 (0.006 to 0.016) | 0.010 (0.005 to 0.016) | 0.009 (0.002 to 0.016) |
| The book, star section | 0.005 (-0.006 to 0.016) | 0.016 (0.000 to 0.031) | 0.013 (0.006 to 0.020) | 0.023 (0.014 to 0.031) |
| The book, plant section | 0.004 (-0.008 to 0.016) | 0.016 (0.005 to 0.028) | 0.020 (0.013 to 0.027) | 0.010 (-0.001 to 0.022) |
| Recipes | 0.104 (0.077 to 0.131) | 0.069 (0.042 to 0.096) | 0.041 (0.032 to 0.050) | 0.024 |
| Recipes, two-groups cipher | 0.029 to 0.031 | 0.019 to 0.022 | | |
| Plant list 1753 | 0.274 (0.194 to 0.354) | 0.401 (0.327 to 0.475) | 0.086 | 0.108 |
| Five books | 0.001 to 0.031 | 0.000 to 0.046 | 0.001 to 0.014 | 0.000 to 0.014 |

- For words, the book is a tenth to a third of the recipes and far below the plant list. In the first half
  it was not clear of zero; in the second half it was. Taken together it is small but probably real.
- It sits about where four of the five prose books sit or a little above, and below the German building
  book, which is itself a book of entries.
- For first signs the book is clear of zero nearly everywhere. This is the known habit that some signs like
  the first line of a paragraph. Leave out the first fifth of every paragraph and most of it goes (-0.002 to
  0.014, where the recipes keep 0.028 and 0.016).
- A limit: in the book, place in the paragraph and place in the line are mixed, and line-first words are
  known to be special. So even the small order found may not be about the paragraph at all.
- A point for honesty: recipes in a cipher with two spellings a letter score 0.02 to 0.03, about what the book
  scores in the second half. So on this one test the book cannot be told from blurred recipes.

## 3. Set phrases

The share of three-word runs that are seen again within the next 1,500 words, less the same share in
shuffled text.

| Text | First half | Second half |
|---|---|---|
| The book, Currier A | 0.001 (-0.002 to 0.004) | 0.001 (-0.002 to 0.004) |
| The book, Currier B | 0.002 (0.000 to 0.004) | 0.003 (0.001 to 0.005) |
| The book, star section | 0.001 (-0.001 to 0.003) | 0.001 (0.000 to 0.003) |
| The book, plant section | 0.001 (-0.001 to 0.003) | 0.001 (-0.001 to 0.003) |
| Recipes | 0.205 (0.174 to 0.236) | 0.177 (0.152 to 0.202) |
| Recipes, two-groups cipher | 0.000 to 0.001 | 0.001 |
| Plant list 1753 | 0.224 (0.141 to 0.307) | 0.220 (0.169 to 0.271) |
| Latin travel book | 0.008 | 0.008 |
| Italian chronicle | 0.043 | 0.038 |
| German building book | 0.213 | 0.095 |
| Hebrew philosophy | 0.023 | 0.020 |
| Finnish verse | 0.072 | 0.083 |

- The book has next to none: 3 to 8 times fewer than the plainest prose book, 60 to 200 times fewer than the
  recipes.
- Runs of two words do come back a little in the book (0.02 to 0.05 above shuffled text). That is the bottom
  of the prose range (0.03 to 0.28) and far below the recipes (0.23 to 0.24).
- The two-groups cipher wipes the recipes' set phrases out. So this test speaks against plain recipes and
  one-for-one ciphers only.
- The openings survive that cipher better. Recipes in it still open alike 0.054 to 0.063 of the time (first
  half) and 0.021 to 0.023 (second half), against 0.001 to 0.003 for the book.
- "Repeated amounts" had no test of its own. Without reading the text, an amount cannot be told from any
  other repeated word. A text full of "take two ounces of" would show up here as set phrases, and it does not.

## 4. Is the star section more recipe-like than the plant section?

No. Star section less plant section, with the range of the gap:

| Number | First half | Second half |
|---|---|---|
| Openings, sign held | -0.009 (give or take 0.018) | -0.004 (0.008) |
| Closings, sign held | -0.004 (0.009) | -0.008 (0.014) |
| Order, commonest words | +0.002 (0.016) | -0.001 (0.019) |
| Order, first signs | -0.007 (0.010) | +0.012 (0.014) |
| Runs of three come back | 0.000 (0.003) | +0.001 (0.002) |

Every gap is inside its range in both halves, and the only one that came near (first signs) changed sign
between the halves. The star paragraphs are shorter (31 to 35 words in the middle one, against 43 to 44) and
that is all that sets them apart here. Others have noted that where a paragraph ends in that section is
often unsure; a wrong break would blur openings and closings there, but not set phrases.

## 5. The ten frozen measures

"Distance" and "hits" are worked out as in follow-ups 5 and 6. The bar is the nearest text we already had.

| | First half, A | First half, B | Second half, A | Second half, B |
|---|---|---|---|---|
| The bar | published copy-and-change sample, 2.38, 5 hits | the same, 1.54, 4 hits | the same, 1.56, 5 hits | German building book, 1.59, 0 hits |
| Nearest recipe text | two-groups cipher, own lines, 2.61 (2.59 to 2.64) | two-groups cipher, 1.71 (1.65 to 1.75) | two-groups cipher, book's lines, 1.96 (1.94 to 2.05) | plain, book's lines, 1.67 |
| Its hits out of 10 | 3 | 2 to 3 | 1 | 0 |
| Most hits by any recipe text | 5 | 3 | 3 | 4 |
| Most hits by any of the other six texts | 5 | 5 | 6 | 6 |

- No recipe text beats the bar, in A or B, in either half. As in follow-up 5 the distance is crude: in the
  second half of B the bar is a text with no hits at all.
- Among the seven texts given the same treatment, the recipes are steadily the nearest in one case only:
  the two-groups cipher, where they beat the five books and the plant list in both layouts, both languages
  and both halves. The reason is small: they keep a little of their tie (0.05 to 0.09) where the others
  keep none. They still hit only 1 to 4 of ten there. In every other treatment one of the books is nearer,
  but for one case by a hair (second half, B, one-group cipher: 1.72 against 1.75).

The recipes' own numbers beside the book's, second half, Currier B. Plain rows show the range from leaving
out page groups; cipher rows show the middle key.

| Text | Letters (M1) | Word order (M2) | Tie (M3) | Share left at line ends (M4) | Space rule (M5) | Split words (M6) | Endings (M7) | Seen once (M8) | Pairs come back (M9) | Near copies (M10) |
|---|---|---|---|---|---|---|---|---|---|---|
| The book | 1.96 (1.91 to 2.01) | -0.02 (-0.02 to -0.01) | 0.25 (0.23 to 0.27) | -0.04 (-0.27 to 0.18) | 0.78 (0.77 to 0.80) | 0.12 (0.09 to 0.14) | 0.01 (0.01 to 0.01) | 0.70 (0.68 to 0.72) | 0.02 (-0.08 to 0.13) | 0.07 (0.06 to 0.09) |
| Recipes, poured into the book's lines | 2.97 | 0.10 | 0.28 (0.25 to 0.31) | 0.89 (0.51 to 1.28) | 0.59 | 0.01 | 0.22 | 0.56 | 0.45 | 0.00 |
| Recipes, each step its own line | 2.97 | 0.10 | 0.31 (0.29 to 0.34) | -0.22 (-0.44 to 0.01) | 0.60 | 0.01 | 0.24 | 0.56 | 0.60 | 0.00 |
| The same, one-group cipher | 2.61 | 0.10 | 0.15 | -0.12 | 0.40 | 0.01 | 0.14 | 0.56 | 0.58 | 0.00 |
| The same, two-groups cipher | 2.94 | 0.02 | 0.05 | -0.02 | 0.30 | 0.00 | 0.06 | 0.79 | 0.11 | 0.01 |
| The same, shortened then cipher | 2.37 | 0.09 | 0.11 | -0.21 | 0.41 | 0.01 | 0.11 | 0.56 | 0.57 | 0.00 |

What it says:

- *The tie and its stop.* Plain recipes have a tie as strong as the book's or stronger (0.28 to 0.43 over
  the two halves). Poured into the book's lines it runs on over the line end. With each step on its own
  line it stops there, as in the book. This is the best point for the idea, in both halves. It says the
  book's lines could be units of sense, like steps. It is the same thing verse in its own lines showed in
  follow-up 4, so it does not point to recipes in particular.
- *Word order.* Recipes have a great deal (0.09 to 0.14). The book has none by this measure.
- *Pairs that come back.* Recipes 0.35 to 0.69; the book 0.02 to 0.17.
- *Words seen once.* Recipes 51% to 59%; the book 69% to 72%. A recipe book uses a small stock of words again
  and again. The book does not.
- *Endings of neighbours* are far too alike in the recipes (0.07 to 0.39 against 0.01).
- *Letters, the space rule, split words and near copies* are missed as every language text misses them.
- The two-groups cipher fixes word order, words seen once and pairs coming back, and loses the tie.
  Shortening changes little.
- In Currier A on the second half the share left at line ends came out at -1.0 to -3.4 for the recipes in
  their own lines. That text is only 3,300 words; the figure is unsteady there and should not be read.

## What fits the idea, and what does not

Fits:

- Paragraphs are about the size of recipes, and the last section marks each one with a star.
- Lines behave as units. Recipes with one step a line have a tie that stops at line ends.
- A recipe text has a strong tie between neighbouring words to begin with.
- A small order by place inside paragraphs, mostly in first signs and first lines.

Does not fit:

- No set openings. Paragraph-first words repeat less than chance once the first sign is held.
- No set closings.
- Almost no set phrases, where recipes and lists are full of them.
- Word order far too weak, too many words seen once, too few word pairs that come back.
- The star section is no different from the plant section on any of this.
- No recipe text, plain or in cipher, lands nearer the book than what we had.

## What was known before

Four web searches, 24 December 2026. Only the search summaries were read; no page was opened.

- The last section is called the "recipes" section for its starred short paragraphs
  ([voynich.nu, quire 20](https://voynich.nu/q20/)). Tiltman studied it, and Petersen wrote each paragraph
  on one line to look for a shared structure.
- Stolfi compared the starred paragraphs with a Chinese book of remedies, entry by entry: 328 entries of
  about 32 words against 357 of about 36
  ([Note 061](https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/061/Note-061.txt),
  [Note 077](https://ic.unicamp.br/~stolfi/voynich/Notes/063/077/Note-077.txt)). He also notes that
  paragraph breaks in that section are often unsure
  ([Note 086](https://ic.unicamp.br/~stolfi/voynich/Notes/086/model-report.html)).
- A 2026 draft counts four-word runs that come back in three or more paragraphs: none in the book, 54 in a
  Latin cookery book, 213 in English recipes of the 1300s
  ([arXiv 2609.20835](https://arxiv.org/pdf/2609.20835)). So our set-phrase result repeats theirs.
- Timm counts only 35 runs of three or more words that come three times or more
  ([arXiv 1407.6639](https://arxiv.org/pdf/1407.6639)).
- Paragraphs open with a few tall signs (Tiltman; measured by scribe in a
  [2022 paper](https://ceur-ws.org/Vol-3313/paper13.pdf)), words in first lines are longer (Timm), and signs
  drift down a paragraph (Feaster 2022).

Not found, so possibly new here. I'm not sure, since four searches is a small net:

- Opening and closing words scored with the edge sign held still, beside a recipe text, a list and prose.
  The finding that paragraph-first words repeat less than chance.
- A place-in-paragraph test with first and last words left out.
- The star section set against the plant section on these numbers.
- Recipes with one step a line showing the tie's stop at line ends.
- How much of each recipe habit a two-spellings cipher hides.

## The best next step

Test the one version left open, with the opening word as the handle.

A cipher with many spellings a word hides set phrases. But a recipe book still opens most entries with one
word. So the first words of paragraphs should fall into a few families of spellings that are all ways of
writing the same thing: the same length, the same count of code groups.

- Build recipes in ciphers with 2, 3, 4 and 6 spellings a letter.
- Measure how the family pattern fades as the spellings grow.
- See where the book's paragraph-first words fall on that curve.

If they look like one word in many spellings, the idea is alive. If they look like many different words,
which is what "less than chance" hints at now, recipes are out in cipher too.

Two smaller ones:

- A second recipe text in another language (a Latin or German book of remedies), so that "recipes" is not
  one cookery book. None may be downloaded under this step's rules.
- The same structure tests with the line as the entry. If lines are the units of sense, set words should
  show at line starts and line ends. Those places are known to be special in the book; nobody we found has
  set them beside one-step-a-line recipes.

## What was tried, counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` (152 to 164, 181 to 188) | 21 |
| Texts measured with the ten measures, both halves | about 650, plus about 520 for ranges |
| Structure runs, both halves | 22 plain texts with ranges, 126 cipher texts |
| Different structure numbers for each text | 22 |
| Cutter rules changed before any score | 2 |
| Tests or settings changed after a score on the book | 0 |
| Claims written before the second half | 8: 5 held, 3 did not |
| Web searches | 4 |
| Times the held-back leaves were loaded | 0 |

## What failed or is weak

- Claims 2, 6 and 8, as set out above.
- One recipe book, one language. The older roll is a second text of a sort, by other hands, but it is still
  English cookery.
- The steps are cut at the printed edition's points. Some are the editor's, not the roll's.
- The shortening rules are Latin ones. Most were also used by English scribes, but they bite less on English,
  and they do nothing to Hebrew.
- The prose books' paragraphs are the printed edition's, with some headings left in. That makes prose look
  a little more set than it is, which works against the book looking recipe-like, not for it.
- The Finnish verse has only 27 or 28 long entries in each half, so its ranges are very wide.
- The order test mixes place in the paragraph with place in the line for the book.
- The second half of the recipes is a different mix from the first, so the recipes' numbers moved between
  the halves more than the book's did.
- The distance used for "nearest" is crude, as in follow-up 5.
- The share left at line ends is unsteady in texts of about 3,000 words.
- Only two spellings a letter were tried for the cipher that blurs words.

## Files

| File | What it is |
|---|---|
| `data/raw/pg8102.txt` | The printed edition, unchanged, with Project Gutenberg's own terms |
| `src/recipes_make.py` | Cuts out the recipes; gives every text as entries |
| `src/recipes_tests.py` | Openings, closings, order and set phrases |
| `src/recipes_run.py` | Runs one half |
| `src/recipes_claims.py` | Reads the results and scores the claims |
| `src/recipes_plot.py` | The picture |
| `tests/test_recipes.py` | Hand-worked checks on made-up texts |
| `results/recipes_structure_*.json` | Every structure number, each half |
| `results/recipes_measures_*.csv` | The ten measures for every text, each half |
| `results/recipes.png` | The picture |

![Does the book behave like recipes](results/recipes.png)

How to read the picture. Each mark is one text. Stars are the book, squares are the recipes, diamonds the
plant list, circles the prose books, the triangle is verse. Large filled marks are the second half of the
leaves; small hollow marks are the first half. Left: how often two entries open with the same word (left to
right) and how often a run of three words comes back (bottom to top). The book sits alone in the bottom left
corner. Right: how much the place in an entry tells about the word there. The bars are the likely range.
