# What makes the tie between neighbouring words

Follow-up 4, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never loaded.

"The tie" means: the last sign of a word tells you something about the first sign of the next word. Its size
is given in bits; more bits is a stronger tie. In Currier B it is about 0.25 bits, in Currier A about 0.14.

## The answer

The tie is not one thing. It is at least two habits that sit on top of each other, and both need the two words
to stand side by side on the page.

1. **One pair does nearly half the work in Currier B.** A word ending in `y` is followed by a word starting
   with `q` far more often than chance (about 1,230 times where chance gives 720, in each half). This pair
   hardly ever stands together inside a word, and it sits at clear spaces. As far as our test can see, the
   `q` words are picked to follow `y`; they are not other words with a `q` added. We are only a little
   over 6 in 10 sure of "picked".
2. **A second group looks like the inside of a word carrying on over a space.** `r` then `a`, `s` then `a`,
   `l` then `k`, `o` then `l`: these pairs also like each other inside words, the words on both sides are
   short, and the tie is about twice as strong where the transcriber was unsure there is a space at all.
3. **The tie needs neighbours on the page.** It reaches one word only. It is the same at the start, middle
   and end of a line, on every page, in every section and for both scribes. It falls to about a third or
   less across a drawing in the middle of a line, and to a fifth or less across a line end.

What sort of thing makes that? Something done while writing, by looking at (or carrying on from) the word just
written. Sounds or grammar of a hidden text would not stop for a plant stalk in the middle of a line. A pen
habit, a copying habit or a cipher that looks at the last sign written would all do it.

**No maker gets everything.** We gave a copy-and-change maker and a many-signs cipher the same simple change
and the same 300 tries. Both then make the tie. Each still misses 8 of 12 other numbers.

Most of points 1 and 3 were already in print for the whole book; see "What others had already found" below.

**Corrected the same evening:** we then measured the gaps from traced ink ([GAPS.md](GAPS.md)). Point 2 is wrong for clear spaces: those
pairs stand as far apart as other words do. It may be right for the spaces the typist was unsure of. And the tie as a whole
gets stronger the closer two words stand.

## How sure

| Statement | How sure | Why |
|---|---|---|
| Several habits, not one; `y` then `q` is the biggest | About 9 in 10 | Same shares in both halves. Also reported by others. |
| It reaches one word only, and one sign on each side carries most of it | About 9 in 10 | Both halves, both Currier languages. |
| Not place in the line, page, section, scribe or drift | About 9 in 10 | Five shuffles that each hold one of these still change the tie by 0.01 or less. |
| It is cut to a third or less by a drawing in the line | About 7 in 10 | Both halves and both languages point the same way, but there are only 80 to 200 such gaps in each. |
| It stops fully at line ends | Not shown. "Cut to a fifth or less" is what we can say | The second half of Currier B showed a small leftover (see claim 3). |
| Words are picked to fit, not changed to fit | A little over 6 in 10, for `y` then `q` only | Crude changing is ruled out. The one realistic change rule gives numbers close to picking, and our range reaches it. |
| The second group is word-insides carrying on over narrow gaps | About 6 in 10 | It fits three separate facts, but we did not measure gap widths. I'm not sure it is the only reading. |
| Neither of our two makers gets everything | Sure, for these two makers | Says little about other people's makers, which we did not run. |

## How the leaves were used

- The open leaves were split in two by page labels only, with a fixed seed (`data/tie_split.json`).
- First half: 36 Currier B pages (9,416 words) and 44 Currier A pages (4,919 words). All exploring was done here.
- Then eight claims with pass marks were written into `PLAN.md` and committed.
- Second half: 30 B pages (9,298 words) and 40 A pages (3,308 words). Run once, with the same programs.
- To be frank: the overall size of the tie and its stop at line ends had already been measured on all open
  leaves in steps 3 to 5. The second half was fresh only for the finer questions asked here.

Every number below has a range: the value give or take 1.96 standard errors, found by leaving out one page at
a time. "First" and "second" mean the two halves.

## What held on the second half, and what did not

| Claim | Result |
|---|---|
| 1. Several habits, two big ones | Held |
| 2. Last sign and first sign carry nearly all; one word only | Held |
| 3. Stops at drawings and line ends; stronger at unsure spaces | **Did not hold** on its line-end part in Currier B. The rest held. |
| 4. Chosen, not changed, as far as the test can see | Held, narrowly on its fine part |
| 5. Not place, page, scribe or drift | Held |
| 6. Two kinds of pair | Held |
| 7. The edge sign is most of the story in the book | Held |
| 8. Neither maker gets everything | Held |

The miss: we claimed the habit would show nothing across line ends in the second half. In Currier B it showed
0.09 bits (range 0.02 to 0.16), about a fifth of what shows across a sure space. The first half had shown
-0.03. So "the tie is gone at line ends" is too strong for our data. "Cut to a fifth or less" is fair.

## 1. Which sign pairs carry it

Share of the whole tie, Currier B. Shares can add to more than 100%, because other pairs count against.

| Word ends in, next starts with | First half | Second half | Seen, against chance (second half) |
|---|---|---|---|
| `y` then `q` | 44% | 44% | 1,219 against 725 |
| `r` then `a` | 27% | 23% | 271 against 78 |
| `n` then `ch` | 12% | 16% | 405 against 231 |
| `n` then `o` | 12% | 10% | 446 against 321 |
| `l` then `k` | 11% | 8% | 109 against 38 |
| `s` then `a` | 8% | 12% | 91 against 15 |
| `o` then `l` | 6% | 8% | 71 against 14 |

- Pairs that are avoided, in both halves: `y` then `ch`, `y` then `sh`, `y` then `o`, and `n`, `l` or `r` then `q`.
- How many separate habits: 4 stand clear of chance in both halves. The biggest one holds about 60% of the
  pattern, the first two about 79%.
- Take the five heaviest signs away one after another (first signs `a`, `q`, `l`, `k`, `r`): the tie among the
  pairs that are left falls from 0.25 to 0.079 (0.063 to 0.095), second half. So there is a broad remainder
  too, not only a few big pairs.
- Currier A is different and less steady. No pair holds more than about a fifth. `y` then `q` is 20% and 18%.
  `r` then `a` was the top pair in the first half (87 seen) and nearly absent in the second (14 seen).

## 2. What carries it

Currier B, in bits. "Extra" is what a bigger piece of the word adds once the edge sign is known.

| What is looked at | First half | Second half |
|---|---|---|
| Last sign of the first word, first sign of the second (the tie) | 0.262 (0.237 to 0.288) | 0.251 (0.226 to 0.276) |
| Extra from the last two signs | 0.023 (0.010 to 0.036) | 0.040 (0.030 to 0.050) |
| Extra from the whole first word | 0.061 (0.039 to 0.084) | 0.079 (0.052 to 0.106) |
| Extra from the first two signs of the second word | 0.025 (0.012 to 0.038) | 0.032 (0.020 to 0.044) |
| Extra from the whole second word | 0.021 (-0.002 to 0.043) | 0.036 (0.014 to 0.058) |
| Two words away | 0.008 (0.000 to 0.015) | 0.008 (0.000 to 0.017) |
| Three words away | -0.003 (-0.014 to 0.007) | 0.005 (-0.004 to 0.013) |

- One sign on each side carries most of it. The whole first word adds about a quarter to a third more. Part
  of that is word length: short words are followed differently.
- It does not reach two words away. In Currier A the same holds (two words away: 0.009 and -0.010).
- Real texts are the other way round. Cut to the book's size, the whole second word adds 0.31 bits (Finnish
  verse) and 0.85 bits (Latin plant list) beyond its first letter. In the book it adds 0.02 to 0.04. In real
  text the tie between edge letters is a small shadow of a tie between whole words. In the book the edge sign
  is nearly the whole story.

## 3. Drawings, sure spaces, unsure spaces, line ends

The "habit score" asks: how much of the habit seen at sure spaces, learned on the other pages, shows across
this kind of gap? Before scoring, the pairs are compared with the same words dealt out again among gaps of
that kind. That keeps the special signs near line starts and line ends from fooling us.

| What lies between the words | B first | B second | A first | A second |
|---|---|---|---|---|
| Sure space | 0.46 (0.43 to 0.48) | 0.44 (0.42 to 0.47) | 0.18 (0.15 to 0.20) | 0.19 (0.16 to 0.22) |
| Unsure space | 0.92 (0.84 to 1.00) | 0.82 (0.71 to 0.92) | 0.62 (0.49 to 0.73) | 0.74 (0.59 to 0.88) |
| Drawing in the line | 0.08 (0.01 to 0.20) | 0.16 (0.08 to 0.23) | 0.04 (-0.06 to 0.13) | 0.04 (-0.07 to 0.12) |
| Sure spaces in those same lines | 0.46 (0.35 to 0.54) | 0.47 (0.34 to 0.63) | 0.16 (0.09 to 0.21) | 0.23 (0.16 to 0.30) |
| Line end | -0.03 (-0.08 to 0.02) | 0.09 (0.02 to 0.16) | 0.02 (-0.04 to 0.10) | 0.03 (-0.05 to 0.09) |

Drawing gaps counted: 120 and 80 in B, 202 and 164 in A. Few, as the task warned.

- **Drawings:** the tie falls to about a sixth to a third of its usual size (B), and to about a fifth (A). The
  sure spaces in the very same lines keep the full tie, so it is the drawing, not the kind of line.
- Words right after a drawing look partly like line-first words: their first signs score between those of
  middle words and those of line-first words, in both halves and both languages. So a drawing acts like a soft
  line break.
- **Unsure spaces:** the tie is about twice as strong there. The pairs found there are `r` then `a`, `l` then
  `k`, `o` then `l`, `s` then `a`, between short words (about 3 signs, against 4.8). `y` then `q` is rare there.
- **Place in the line:** the first pair of a line, the last pair and the middle pairs all score the same
  (B second half: 0.50, 0.49, 0.43).
- What this means: if the tie crossed a drawing, a pen habit would be unlikely. It does not cross, or only
  weakly. So layout matters, and a cause that lives in the hand and eye of the writer stays possible.

Is the tie just the order of signs inside words, carried over a space? Partly. A table of which signs like to
stand together inside words also "likes" the pairs that meet across sure spaces (0.69 and 0.41 bits in B, both
clear of zero) and much more so across unsure spaces (1.90 and 1.66). But the pairs split in two:

| Liked inside words too | Not found together inside words |
|---|---|
| `r` then `a`, `l` then `k`, `s` then `a`, `o` then `l` | `y` then `q`, `n` then `ch`, `n` then `o` |

## 4. Choosing or changing

Two ideas. *Changing:* a word alters its first sign to suit the word before (same core, different edge).
*Choosing:* a word that already fits is picked.

What each predicts, for `y` then `q`: take the `q` words that stand after a `y` word. If they were picked,
they are the same mix of `q` words as anywhere else. If other words were changed into them, part of them must
look like changed copies of other words. We fit one number, the "changed share", and compare it with made-up
texts where we know the cause: 8 where words were picked, 8 where they were changed.

Currier B, `y` then `q`, second half (first half in brackets):

| Change rule tested | The book | Texts where words were picked | Texts where words were changed |
|---|---|---|---|
| First sign swapped for `q` | 0.00 (0.01) | 0.00 to 0.02 | 0.38 to 0.43 |
| `q` put in front of any word | 0.02 (0.05) | 0.00 to 0.05 | 0.32 to 0.40 |
| `q` put in front of a word starting with `o` | 0.27 (0.25) | 0.19 to 0.31 | 0.36 to 0.45 |

- The two crude rules are ruled out.
- The fine rule is the realistic one, since nearly every `q` word starts `qo`. The book sits where the
  "picked" texts sit, in both halves. But the book's own range (0.22 to 0.46) reaches the "changed" texts. The
  two causes are hard to tell apart here because `qo` words and `o` words have nearly the same bodies.
- So: leaning to "picked", a little over 6 in 10. Not settled.
- A published figure says the same word gets a `q` in front 5.7 times as often after `y`. That number cannot
  tell the two ideas apart: picking `q` words more often after `y` gives the same ratio for every word.
- For the other pairs, and for the first word of each pair, the crude rules are ruled out too. The rule "first
  sign dropped" (for example `daiin` becoming `aiin` after `r`) could not be tested: texts where words were
  only picked already score high on it.
- A first test, built on what the rest of the word knows about its neighbour, could not tell the two ideas
  apart at all. Made-up texts showed that, so it was dropped. It is in `TRIED.csv`.

## 5. Place in the line, page topic, scribe, drift

The tie in Currier B, when the shuffle used for comparison holds one thing still:

| Held still | First half | Second half |
|---|---|---|
| Nothing | 0.264 | 0.253 |
| The page (so also topic, scribe and drift) | 0.262 | 0.251 |
| The page and the place counted from the line start | 0.261 | 0.249 |
| The page and the place counted from the line end | 0.262 | 0.250 |
| The line | 0.251 | 0.241 |

Each has a range of about 0.025 either way. None of these explains the tie. Currier A says the same (0.150,
0.144, 0.139, 0.143, 0.132 in the second half).

By section and scribe, second half of B: bath pages 0.25, herbal 0.26, star pages 0.26; scribe 2 0.24, scribe
3 0.27. All clear of zero. In the first half the bath pages were higher (0.34) and herbal lower (0.20).

## 6. The simplest change that adds the tie to a text maker

The same change for both makers: the writer looks at the last sign just written and lets it sway what comes
next. At the start of a line there is no last sign, so every line starts fresh.

- **Maker C, copy-and-change.** The words, in order, are the text that Timm and Schinner publish as the output
  of their own program. The change: the writer looks at the next few words and picks one, swayed by how its
  first sign suits the last sign written.
- **Maker V, many-signs cipher.** Each plain letter has several code groups. The change: for the first letter
  of a word, the writer picks the code group that suits the last sign written. It can still be read back.

"Suits" is a table taken from the first half of the book. So the size of the tie is put in, not explained.
The test is everything else. Each maker had 300 settings; the ten best were frozen and gave 100 texts. Fitting
used only the letters, the size of the tie and word length. Second half of Currier B:

| Number | The book | Maker C (middle 95%) | Maker V (middle 95%) |
|---|---|---|---|
| *Fitted:* how hard the next letter is to guess (M1) | 1.99 | 2.00 to 2.04 | 2.38 to 2.80 |
| *Fitted:* the tie | 0.251 | 0.227 to 0.294 (in) | 0.227 to 0.306 (in) |
| *Fitted:* signs in a word | 4.59 | 4.20 to 4.26 | 2.72 to 4.39 |
| Space rule (M5) | 0.77 | 0.65 to 0.67 | 0.30 to 0.51 |
| Split words (M6) | 0.128 | -0.016 to 0.024 | -0.017 to 0.067 |
| Endings of neighbours (M7) | 0.012 | 0.004 to 0.021 (in) | 0.011 to 0.108 (in) |
| Words seen once (M8) | 70% | 54% to 55% | 11% to 40% |
| Near copies (M10) | 0.068 | 0.106 to 0.124 | -0.008 to 0.006 |
| Tie across line ends, bits | -0.004 | -0.015 to 0.028 (in) | 0.016 to 0.242 |
| Tie two words away | 0.008 | 0.001 to 0.028 (in) | 0.001 to 0.022 (in) |
| First sign with first sign | 0.065 | 0.013 to 0.029 | 0.012 to 0.085 (in) |
| Extra from the whole first word | 0.081 | -0.001 to 0.028 | 0.091 to 0.249 |
| Extra from the rest of the second word | 0.053 | -0.005 to 0.028 | 0.084 to 0.198 |
| Share of the tie in its biggest pair | 39% | 49% to 81% | 7% to 16% |
| Inside-word liking across spaces | 0.54 | -0.12 to 0.18 | 0.20 to 0.64 (in) |
| **Missed, of the 12 not fitted** | | **8** | **8** |

- Maker C: the tie comes easily, stops at line ends, and the letters stay as easy to guess as the book's (0.03
  above). It keeps the published sample's own misses (space rule, split words, words seen once, near copies).
  It adds new ones: its tie is too much one pair, and the whole word tells too little. The sample has too few
  `q` words to carry `y` then `q` at the book's rate (429 in 10,832 words).
- Maker V: the tie comes easily, but the letters do not get as easy to guess as the book's, and it leaks
  across line ends. The leak is the message running on from line to line, not the picking.
- On the first half C missed 10 and V missed 9. The book's own line-end value was a little below zero there,
  just outside C's narrow range.
- Limits: one published sample, made to look like one part of the book; Currier B only, because that sample is
  B-like; Latin and Italian only; one design round for each maker.

## 7. Real texts with their own line ends

| Text | Tie inside lines | Tie across its own line ends | The inside habit, across line ends |
|---|---|---|---|
| Finnish verse 1849, printed verse lines, 40,000 words | 0.065 (0.057 to 0.073) | 0.004 (0.000 to 0.007) | 0.00 (0.00 to 0.01) |
| Latin plant list 1753, one entry a line, 17,853 words | 0.42 (0.39 to 0.46) | 0.25 (0.19 to 0.31) | 0.00 (-0.06 to 0.07) |
| The book, Currier B, second half | 0.251 | 0.011 (-0.026 to 0.049) | 0.09 (0.02 to 0.16) |

- Verse in its own lines loses the tie at line ends. This repeats what Jäger and another page had reported.
- The plant list keeps its entries apart in the raw file, so its line ends are real. Its inside habit does
  not cross an entry end at all. But a different tie of its own appears there (0.25 bits), because entries
  follow each other in a fixed order. The book shows nothing like that at its line ends.
- So a list stops the habit as verse does, but it leaves a mark of its own that the book lacks.

**A cipher of verse, three ways.** The pass mark was written first. Finnish verse, many-signs cipher, 20 keys.

| Version | Share of the tie that leaks across line ends (middle of 20 keys) |
|---|---|
| Verse in its own lines | 0.05 |
| Same words, lines cut at arbitrary places | 0.96 |
| Letters scrambled first | no tie at all, inside or across |

Own lines leaked less for 19 of 20 keys. The mark was met. So a message in closed lines, put through a cipher,
shows no leak. A thin result all the same: the tie to leak was only 0.013 bits.

## What others had already found

From `SEARCH.md`. These are other people's reported numbers for the whole book. We did not rerun them.

| Our finding | Already in print |
|---|---|
| `y` then `q` is nearly half the tie in B | Yes: Currier 1976; Rozanova and Temerev 2026 |
| It reaches only the next word | Yes |
| It stops at line ends | Yes: Zhang and Sheng 2026 and at least four others |
| It stops at drawings in a line | Yes, reported as not firm because the count is small |
| Place in the line explains very little | Yes: Feaster 2022; Zhang and Sheng 2026 |
| `y` then `q` is rare at unsure spaces | Yes |
| Pairs liked inside words tend to be liked across spaces | Yes: Zhang and Sheng 2026 |
| Verse in its own lines stops the tie | Yes: Jäger 2026 and one code page |
| A line reset gives the stop almost for free, in a cipher or in nonsense | Yes: several makers claim it |

Not found in that search, so possibly new. I'm not sure, since the forums could only be read in part:

- The picked-against-changed test with made-up texts of known cause, and the point that the published
  "5.7 times" figure cannot tell the two apart.
- The split of the tie into pairs that are liked inside words and pairs that are not, with the sizes of each.
- The contrast with real text: there the whole word tells far more than its edge letter; in the book it does not.
- A many-signs cipher of verse three ways (the search named this as not yet done).
- The same simple change given to the published copy-and-change sample and to a cipher, with equal tries.
- The plant list's own tie across entry ends, which the book lacks.

## What would settle it

1. **Gap widths from the page photos.** Free tables exist (`SEARCH.md`, section 4). If the second group of
   pairs sits at narrow gaps and `y` then `q` at wide ones, the two-habit reading is confirmed. If not, it is
   wrong. They cover the whole book, so the held-back leaves must be dropped by page name first.
2. **More drawing gaps.** We had 80 to 200 in each half. The whole book has several times that. A clear
   "stops at drawings" would nearly rule out any cause that lives in the hidden text.
3. **Timm and Schinner's own program** with the picking step built into how it chooses a word to copy. Our
   maker C only re-orders one finished sample.
4. **Picked against changed** needs a place where `qo` words and `o` words differ more, or a much larger
   count. The whole book would halve the range.

## One question for a Voynich expert

Where a line of text is broken by a drawing, did the scribe write straight across, word after word, or write
the text on each side of the drawing as its own block? What on the page shows which (ink flow, the level of
the line, the spacing)?

Why this one: the tie drops sharply across drawings. If the scribe wrote straight across, the tie is about
what the eye and hand meet on the page, not about a hidden text. If each side was written as its own block,
those pairs were never neighbours and the drop means nothing.

## What was tried, counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` (91 to 109) | 19 |
| Tools dropped after they failed a check | 3: one error range, one test, one table |
| Different numbers measured, per Currier language and half | about 150 |
| Maker settings tried | 600: 300 for each maker |
| Maker texts fully measured | 400: 100 for each maker, on each half |
| Made-up texts with a known cause, for checking the tests | about 1,800 |
| Enciphered verse texts | 60 |
| Real texts measured | 2, in 5 versions |
| Claims written before the second half | 8: 7 held, 1 did not |
| Times the held-back leaves were loaded | 0 |

## What failed or is weak

- Claim 3, on line ends in Currier B.
- The first picked-against-changed test, and the "first sign dropped" rule in the second: no power.
- An error range made by drawing pages again with replacement: it pushed every tie upward. Replaced.
- The cipher maker never got the letters right, so it was not a fair match for the copy-and-change maker on
  that count. Step 5 had the same trouble.
- Currier A: fewer words, wider ranges, and its top pairs changed between the halves.
- The verse cipher test had very little tie to leak.

## Files

| File | What it is |
|---|---|
| `src/tie.py` | The split, the loader for each half and the new measures |
| `src/tie_explore.py` | Techniques 1 to 5 and the real texts |
| `src/tie_more.py` | Picked against changed, the inside-word table, the verse cipher |
| `src/tie_makers.py` | The two makers |
| `src/tie_plot.py` | The picture |
| `results/tie_*.json` | Every number, for each half |
| `results/tie.png` | The picture |

![The tie: which pairs carry it, and where it holds](results/tie.png)

How to read the picture. Left: each pair's share of the tie in Currier B; circles are the first half, squares
the second. Right: how much of the usual habit shows across each kind of gap; triangles are Currier A. The
bars are the likely range. Zero means no habit at all.
