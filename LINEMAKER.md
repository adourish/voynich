# The line maker: the panel's making process, built and scored

**Short answer: a text-maker with no message, made line by line, hits 6 of the 7 hard measures in Currier B on pages
it never saw (version 2, lower down). Version 1 hit 4. Our best cipher hit 1.** It still misses near copies and is a
little too free in word shape, so it is not a match for the book.

## What it is

In round 8 the 13-model panel described how the text might have been made ([ROUND8.md](ROUND8.md)). This is that
procedure as a program (`src/line_make.py`). It has **no message**: nothing is enciphered. Everything it knows is counted
off the first half of the Currier B pages.

1. **Page settings.** Each made page takes the four spelling leanings (`-ain`/`-aiin`, one e or two, k or t, ch or sh) of
   one real page ([PAGETAIL.md](PAGETAIL.md)).
2. **Words.** A new word is either a real word, drawn by how common it is, or a word built sign by sign, each sign
   chosen from what follows the sign before it in real words ([BLIND3.md](BLIND3.md)).
3. **Reuse.** Sometimes the next word is a word already written on the page.
4. **Copy.** Sometimes it is the word at the same place in the line above, often with one sign changed.
5. **The tie.** A few candidate words are made and one is picked by how well its first sign suits the last sign of the
   word before. This starts afresh on every line ([LINEBREAK.md](LINEBREAK.md)).
6. **Dressing, last.** A tall sign in front of a paragraph's first word; p or f along its first line; d, y or s in front
   of other line-first words; an m ending on some line-last words. The rates are counted, not fitted.

Five numbers were fitted on the first half (240 tries, on the same six quick measures used for the cipher search): the
share of built words 0.63, reuse 0.11, copy from above 0.19, tie strength 1.68, candidates 4. Fit loss 8.0; our best
cipher reached 28 to 45 ([VERBOSE.md](VERBOSE.md)).

## First half: every measure

Five made texts against the book's own range. "Hit" means the ranges overlap. Script `src/line_run.py`; numbers
`results/line_full_explore_B.json`.

| Measure | Book (range) | Line maker | |
|---|---|---|---|
| **The tie** | 0.26 (0.23 to 0.29) | 0.27 to 0.29 | Hit |
| **Tie across line ends** | −0.02 (−0.06 to 0.01) | −0.01 to 0.01 | Hit |
| **Words seen once** | 0.68 (0.67 to 0.70) | 0.68 to 0.69 | Hit |
| **Slot order** | 0.27 (0.23 to 0.27) | 0.26 | Hit |
| **Split words** | 0.13 (0.09 to 0.17) | 0.04 to 0.08 | Miss |
| **Near copies** | 0.064 (0.059 to 0.069) | 0.048 to 0.055 | Miss |
| **Period finder** | not flagged | flagged | Miss |
| Share of the tie left at line ends | −0.11 (−0.25 to 0.02) | −0.11 to 0.04 | Hit |
| Endings of neighbours | 0.014 (0.006 to 0.022) | 0.003 to 0.010 | Hit |
| Pairs come back | 0.09 (−0.12 to 0.30) | −0.06 to 0.03 | Hit |
| Signs in a word | 4.65 (4.53 to 4.77) | 4.54 to 4.65 | Hit |
| Share of the tie in its biggest pair | 0.42 (0.39 to 0.44) | 0.36 to 0.41 | Hit |
| Letters | 2.00 (1.97 to 2.02) | 2.20 to 2.22 | Miss |
| Word order | −0.013 (−0.020 to −0.006) | −0.006 to 0.000 | Miss |
| Space rule | 0.78 (0.76 to 0.79) | 0.72 to 0.74 | Miss |
| Tie two words away | 0.009 (0.004 to 0.014) | −0.002 to 0.003 | Miss |
| What the whole first word adds | 0.059 (0.037 to 0.080) | 0.000 to 0.027 | Miss |

The seven in bold are the "hard" measures. **Hard: 4 of 7. All: 9 of 17.**

## What the misses say

- **Split words and near copies:** the maker copies and splits too little. Its copying is one rule (the word above, one
  sign changed); the book's is richer.
- **Period finder:** the maker has a repeating beat the book does not have. The likely cause is copying from exactly the
  same place in the line above.
- **Letters and space rule:** the built words are a little too free. A chain that looks only one sign back is not the
  whole rule for word shape.
- **Tie two words away, and what the whole first word adds:** the maker's tie is only between the last and first sign of
  neighbours. The book's tie has a real word-level part ([GRID.md](GRID.md)), and this maker does not have it.

## Our guess for the second half, written before it was run

The setting is frozen. On the second half of the Currier B pages, with new page shapes and the book's own ranges there:

- Hard measures hit: **3 to 5 of 7**. The tie, the tie across line ends and words seen once should hit again.
- Split words, near copies and the period finder should miss again.
- All measures: 7 to 10 of 17.
- If it hits 2 or fewer of the hard seven, the first-half score was a fit to that half and the maker is no better than
  what we had.

## Second half: the result

Run once, after the guess above was published (commit `4470c3d`). The setting was frozen; the maker learned only from
the first half and was given the second half's page shapes. Numbers: `results/line_full_check_B.json`.

| Measure | Book, second half (range) | Line maker | |
|---|---|---|---|
| **The tie** | 0.25 (0.22 to 0.27) | 0.25 to 0.27 | Hit |
| **Tie across line ends** | 0.00 (−0.05 to 0.04) | −0.01 to 0.01 | Hit |
| **Words seen once** | 0.70 (0.68 to 0.71) | 0.68 to 0.70 | Hit |
| **Slot order** | 0.27 (0.23 to 0.27) | 0.25 to 0.26 | Hit |
| **Split words** | 0.13 (0.09 to 0.16) | 0.03 to 0.06 | Miss |
| **Near copies** | 0.068 (0.056 to 0.080) | 0.046 to 0.054 | Miss |
| **Period finder** | not flagged | flagged | Miss |
| Share of the tie left at line ends | −0.08 (−0.29 to 0.12) | −0.12 to 0.00 | Hit |
| Endings of neighbours | 0.012 (0.008 to 0.017) | 0.002 to 0.008 | Hit |
| Pairs come back | 0.07 (−0.05 to 0.19) | −0.05 to 0.08 | Hit |
| Signs in a word | 4.59 (4.52 to 4.66) | 4.56 to 4.68 | Hit |
| Share of the tie in its biggest pair | 0.39 (0.35 to 0.44) | 0.38 to 0.40 | Hit |
| Tie two words away | 0.008 (−0.001 to 0.017) | −0.003 to 0.003 | Hit |
| Letters | 1.99 (1.96 to 2.01) | 2.20 to 2.21 | Miss |
| Word order | −0.013 (−0.019 to −0.007) | −0.003 to 0.000 | Miss |
| Space rule | 0.77 (0.76 to 0.78) | 0.73 to 0.74 | Miss |
| What the whole first word adds | 0.081 (0.060 to 0.103) | 0.000 to 0.025 | Miss |

**Hard: 4 of 7. All: 10 of 17.** The guess held: 3 to 5 of the hard seven, the same four hits, the same three misses.

| Maker (Currier B) | Hard measures hit, of 7 |
|---|---|
| Many-spellings cipher, best of 800 settings ([VERBOSE.md](VERBOSE.md)) | 1 |
| Line maker, first half | 4 |
| Line maker, second half (never fitted) | 4 |

## What this means

- **The picture from the last rounds holds up as a recipe.** Page settings, sign-chain words, a tie that restarts each
  line, copying from above and dressing by place together reproduce the tie, its stop at the line end, the share of
  once-only words and the slot order, on pages the maker never saw.
- **It is not a match.** Three hard measures still miss, and the miss on "what the whole first word adds" is large: the
  book's word-level tie is real and this maker has none.
- **What to build next is clear from the misses:** richer copying (to lift split words and near copies), copying from a
  nearby place instead of exactly the same place (to remove the beat the period finder sees), a word-level part in the
  tie, and a stricter rule for word shape.

## Caveats

- A maker with no message that matches more measures does not show the book has no message. It shows these measures can
  be met without one.
- The maker draws real words from the first half. On the second half it must do without that half's own words.
- ## Version 3 (27 December 2026)

Built from the faults eight AI readers found when they read real sheets beside version 2's sheets
([BLIND4.md](BLIND4.md)). Program: `src/line_make3.py`. Versions 1 and 2 are left as they were.

**What changed**

- New words come only from words seen inside lines, so marks that belong to a place (line start, line end, a
  paragraph's first line) are not carried to other places.
- A line-start or paragraph-start sign is not added to a word that already begins with one.
- A changed copy must be a real word one sign away, not a word with a random sign dropped in.
- A word can be taken unchanged from earlier in its line or from the line above, common words favoured.
- The fit now also aims at two reuse numbers: the share of a line's words found in the line above, and how often a
  word comes back later in its own line.

**Fitting, said plainly.** The first search (450 tries) gave a setting that scored 4 of 7 hard measures on the first
half: words too short and the tie too weak. A longer search (1,200 tries) found a better one, loss 2.2 against
version 2's 4.6, though the two losses are not the same sum, since version 3's has two more terms. Both fits are
kept (`results/line3_fit_B_first.json`, `results/line3_fit_B.json`). All of this used the first half only.

Setting: new words by chain 0.70, same line 0.01, line above 0.00, near copy 0.11, page reuse 0.14, split 0.008,
tie strength 2.1, choices 4. The search turned whole-word reuse from the line and the line above almost off, and
got the reuse numbers from near copies and page reuse instead.

**First half:** hard 5 of 7, all 13 of 17. It hits the tie, the line-end tie, split words, near copies and the period
finder. It misses words seen once (too few) and slot order. Version 2 scored 6 of 7 here but missed near copies.

**Our guess for the second half, written before the run:** hard 5 of 7, with the same two misses (words seen once,
slot order), and 12 of 17 overall. If near copies turn into a miss on the second half, the fix did not carry over.

The second half has been used twice before (versions 1 and 2), so this score is weaker proof than a first use.

**Result on the second half (run once, after the guess was published):** hard 5 of 7, all 13 of 17. The guess held
(5 of 7; we guessed 12 of 17 overall).

| Hard measure | Version 2 | Version 3 |
|---|---|---|
| The tie | hit | hit |
| Tie across line ends | hit | hit |
| Split words | hit | hit |
| Near copies | miss | **hit** (book 0.068, made 0.051 to 0.062, book's range 0.056 to 0.080) |
| Words seen once | hit | **miss** (book 0.70, made 0.58 to 0.59) |
| Slot order | hit | **miss** |
| Period finder | hit | hit |

Version 3 is not better on the score: 5 of 7 against version 2's 6 of 7. It trades one miss for two. It is the first
version to get near copies right, and it does so by copying real words one sign away. The price is too much reuse
overall: too few words are used only once.

**The readers' claims, counted again** (`results/read2/counts_v3.json`). Of the 22 counted claims in
[BLIND4.md](BLIND4.md), version 2 was inside the book's value on 4. Version 3 is inside on 11.

| Claim | Real | Version 2 | Version 3 |
|---|---|---|---|
| q away from the start of its word, per 1,000 words | 1.1 | 15 to 22 | 0.3 to 1.6 |
| Two tall signs side by side, per 1,000 words | 0 | 7.5 to 12 | 0 |
| Line-first word starting with two of y, d, s, per 1,000 | 3 | 29 to 58 | 0 to 4.6 |
| p or f words outside a paragraph's first line, per 1,000 | 11 | 64 to 74 | 12 to 20 |
| Words ending in m that are not last in the line | 18% | 47% to 58% | 18% to 31% |
| Share of a line's words also in the line above | 6.5% | 2.0% to 2.9% | 5.1% to 6.2% |
| A word comes back later in its line, per 1,000 words | 35 | 11 to 18 | 25 to 35 |
| Different words per 1,000 words | 304 | 393 to 414 | 258 to 278 |
| Share of words used once | 21% | 28% to 30% | 15% to 17% |
| Doubled words that are among the ten commonest | 59% | 19% to 44% | 14% to 48% |

The rule-breaking is fixed. Reuse from the line above is nearly right. But the stock of words went from too large
to too small, and when version 3 doubles a word it still doubles rare ones where the book doubles common ones.

**What to try next.** Keep version 3's clean marks and real-word near copies. Make new words a little more often
(to bring back words seen once), and let reuse favour common words more strongly. The slot-order miss needs a look
of its own: the chain that builds new words now makes them too regular.

## Version 4: tried on the first half only (27 December 2026)

Built on the design six of seven panel models gave in round 11 ([ROUND11.md](ROUND11.md)). Program:
`src/line_make4.py`.

- A running count of every word written on the page. An existing word is reused with weight (its count minus a
  discount), so words used once have little pull. Words in this line or the line above get a small extra weight.
- Otherwise a new word is made: sometimes by changing one slot of a word already on the page (kept only if every
  step in it is a step seen in real words), otherwise fresh as before.
- Marks by place, page settings and the tie are as in version 3.

Fitted on the first half (900 tries, loss 4.9; version 3's was 2.2). Setting: new-word weight 461, discount 0.56,
local 0.42, change-a-word 0.22, chain 0.85, split 0.013, tie strength 2.2, choices 4.

**First half: hard 5 of 7, all 11 of 17.**

| Hard measure | Version 2 | Version 3 | Version 4 |
|---|---|---|---|
| The tie | hit | hit | hit |
| Tie across line ends | hit | hit | hit |
| Split words | hit | hit | hit |
| Near copies | miss | hit | miss (book 0.064, made 0.029 to 0.039) |
| Words seen once | hit | miss (0.60 to 0.63) | miss, but closer (0.62 to 0.64; book 0.68) |
| Slot order | hit | miss | hit |
| Period finder | hit | hit | hit |

**We did not score version 4 on the second half.** It does not beat version 2 or 3 on the first half, and the
second half has already been used three times. Spending it again on a version that is not ahead would only wear it
out.

**What this tells us.** The panel's mechanism did what they said for slot order (new words made from real ones are
less tidy) and moved words seen once the right way. But it lost near copies again, and its letters are too evenly
mixed. Four versions in, each one fixes a miss by opening another. No version has heavy reuse, a long tail of
once-only words and the right number of near copies all at once. The book does.

That is a result in its own right, and it should temper the "no message" reading: a text-maker that matches 6 of 7
measures is not the same as one that matches the text.

AI wrote and ran this, and no person has checked it.

---

# Version 2

Version 1 is kept above as it was. Version 2 (`src/line_make2.py`) changes four things, each aimed at one miss:

| Change | Aimed at |
|---|---|
| Built words look two signs back, not one | Letters, space rule |
| The next word's start is fitted to the whole word before when that word is common, else to its last two signs, else to its last sign | What the whole first word adds |
| A copy comes from near the same place in the line above, or from the last three words of the same line | Near copies, the period finder's beat |
| Sometimes a word is written as two, cut where real words are cut | Split words |

It still has no message. Eight numbers were fitted on the first half (450 tries). The fit chose: built words 0.26,
reuse on the page 0, copy from the line above 0, copy from the last three words 0.06 (nearly always with a sign
changed), split 0.02, tie strength 2.05, candidates 4. Fit loss 4.6 (version 1: 8.0).

**The fit switched off copying from the line above and reuse on the page.** With the page's spelling settings, a deeper
tie and a little copying of the word just written, they were not needed to match these measures.

## Version 2, first half

**Hard: 6 of 7. All: 13 of 17.** Numbers: `results/line2_full_explore_B.json`.

| Hard measure | Book (range) | Version 2 | |
|---|---|---|---|
| The tie | 0.26 (0.23 to 0.29) | 0.27 | Hit |
| Tie across line ends | −0.02 (−0.06 to 0.01) | −0.01 to 0.02 | Hit |
| Words seen once | 0.68 (0.67 to 0.70) | 0.69 to 0.70 | Hit |
| Slot order | 0.27 (0.23 to 0.27) | 0.24 to 0.25 | Hit |
| Split words | 0.13 (0.09 to 0.17) | 0.14 to 0.17 | Hit |
| Period finder | not flagged | not flagged | Hit |
| Near copies | 0.064 (0.059 to 0.069) | 0.034 to 0.043 | Miss |

Also hit now: what the whole first word adds (0.057 to 0.075 against 0.059) and the tie two words away. Still missed:
near copies, letters (2.18 against 2.00), space rule, word order.

## Our guess for the second half, written before it was run

This is the second time the second half is used (version 1 was scored on it once), so it is no longer untouched; the
setting was still fitted on the first half only.

- Hard measures hit: **5 or 6 of 7**. Near copies should miss again. Split words is the one most likely to slip,
  because the fit pushed it to the top of the book's range.
- All measures: 11 to 14 of 17. Letters and space rule should miss again.
- If it hits 4 or fewer of the hard seven, version 2 is no better than version 1 on unseen pages.

## Version 2, second half: the result

Run once, after the guess above was published (commit `1200f1a`). Numbers: `results/line2_full_check_B.json`.

| Hard measure | Book, second half (range) | Version 2 | |
|---|---|---|---|
| The tie | 0.25 (0.22 to 0.27) | 0.24 to 0.28 | Hit |
| Tie across line ends | 0.00 (−0.05 to 0.04) | −0.03 to 0.02 | Hit |
| Words seen once | 0.70 (0.68 to 0.71) | 0.69 to 0.70 | Hit |
| Slot order | 0.27 (0.23 to 0.27) | 0.24 to 0.27 | Hit |
| Split words | 0.13 (0.09 to 0.16) | 0.10 to 0.15 | Hit |
| Period finder | not flagged | not flagged | Hit |
| Near copies | 0.068 (0.056 to 0.080) | 0.040 to 0.047 | Miss |

**Hard: 6 of 7. All: 12 of 17.** The guess held (5 or 6 of 7, near copies missing). One measure slipped that the guess
did not name: what the whole first word adds (0.03 to 0.05 against the book's 0.06 to 0.10). The maker learns that part
of the tie from the first half's common words, and it carries over only partly to other pages.

| Maker (Currier B) | Hard measures hit, of 7, on pages it never saw |
|---|---|
| Many-spellings cipher, best of 800 settings | 1 |
| Line maker, version 1 | 4 |
| Line maker, version 2 | 6 |

## Where this leaves us

- **A text with no message, made line by line, now meets 6 of our 7 hard measures on unseen Currier B pages.** No cipher
  we built came close.
- **It is still not a match.** It misses near copies (the book has about half as many again), its words are a little too
  free in shape (letters, space rule), and its word order is too flat.
- **Copying from the line above was not needed.** The fit set it to zero. What mattered was the page's spelling settings,
  a tie that looks at the whole word before, and a restart on every line.
- **This does not show the book has no message.** It shows that everything these measures see can be produced without
  one. A real text or a cipher that happened to have these habits would score the same.
- **Next:** find what makes the book's near copies (they are not copies of the word above or the word before, or the
  fit would have used those); tighten word shape; then build the same maker for Currier A, where pages have no clear
  spelling settings and the result could differ.
