# Results

Steps 1 to 5 of `PLAN.md`, done on 24 December 2026. No decoding was tried.
The held-back leaves were not opened, counted or printed.

## The plain answer

- **Language, cipher or nonsense?** We cannot tell cipher from nonsense. It does not look like a plain language.
- **Are the spaces real?** The idea that a simple pen habit put them in did not pass our test. But it failed
  narrowly, so "not shown" is fairer than "wrong".
- **Is decoding worth trying now?** No. The plan's own entry test for decoding was not met.

## How sure

| Statement | How sure | Why |
|---|---|---|
| It is not a plain language, written letter for letter | Very sure, about 19 in 20 | Its letters are far easier to guess than in any of five old books, and its words join in a way none of them do. Others found the same. |
| Cipher or nonsense | Cannot tell | Our tools failed their own entry test (step 2). They cannot spot nonsense made by a method they have not seen. |
| If we must lean | Slightly to "no running message", about 6 in 10 | Three hints, below. Each has a way out. |
| The spaces are a simple pen habit | Not shown | No text maker passed. One came close. |

The three hints that lean away from a running message:

1. Nothing carries over a line end. Our made-up cipher with a real message in it leaked a link from one line to
   the next. The same cipher with the message scrambled did not, and nor does the book.
   Way out: a scribe who ended every line at the end of a word. We did not test that.
2. Words that are near copies of the words just before them. Only our copy-and-change nonsense made these.
   No cipher did. Way out: our ciphers are simple; the hand-made Naibbe cipher is reported to make them too.
3. Word order is weak: a quarter to a half of what the Latin book shows. Way out: it is not zero.

## The picture

![Where the manuscript lands](results/where-it-lands.png)

How to read it:

- Left to right: how hard the next letter is to guess. The book is far to the left, with the ciphers that turn
  one letter into several signs.
- Bottom to top: how much the end of one word tells you about the start of the next. The Currier B pages sit well
  above every language, cipher and nonsense text with ordinary spaces. The Currier A pages only just do.
- The hollow marks are our fakes with spaces put in by a pen habit. They reach the book's height or go past it.
  But they miss on other counts (step 5).

## Step by step

### Step 1. The measuring tools: passed

Ten measures (M1 to M10), 40 tests, all on made-up texts.

- Both pass marks were met.
- The word-pair measure (M9) passed narrowly: 0.009 against a mark of 0.01. One text of this size varies by
  about 0.03, so small differences in M9 mean little.

### Step 2. The gate: failed

Could the ten numbers tell our made-up texts apart, if we hid the label? Each text was labelled by its five
nearest neighbours, with its own book or seed taken out. Rows are what a text really is.

| Really is | Called language | Called cipher | Called nonsense | Called shuffle | Right |
|---|---|---|---|---|---|
| Language (6 texts) | 0 | 6 | 0 | 0 | 0% |
| Cipher (45) | 0 | 45 | 0 | 0 | 100% |
| Nonsense (6) | 0 | 4 | 0 | 2 | 0% |
| Shuffle (15) | 0 | 0 | 0 | 15 | 100% |

The mark was 80% right for language, cipher and nonsense. Two of three failed.

Why, as far as we can see:

- Language: a simple letter-for-letter cipher has the same ten numbers as its plain text. We wrote this in the
  plan before the run. So "language" here really means "language or simple cipher", and that group is easy to
  spot: its letters are much harder to guess than the book's.
- Nonsense: our two nonsense makers are as unlike each other as they are unlike a language. There is no single
  place called "nonsense". The tools know a nonsense text only when texts by the same maker are next to it.
- The test was also badly sized, which we saw only afterwards: three texts per nonsense maker cannot win a vote
  among five neighbours once one is taken out. With three neighbours, nonsense is 6 of 6 right when its
  brothers stay in, and 0 of 6 when the whole maker is taken out. That extra look is not a pass.

What follows: the neighbour label may not be used to choose an answer for the book. Everything below rests on
single measures and on step 5, not on that label.

### Step 3. The book's numbers (open pages, paragraph text)

Main copy, unsure spaces kept as spaces.

| Measure | Currier A | Currier B | Both | Published | Our five language texts (B pages) |
|---|---|---|---|---|---|
| M1 letters: how hard the next letter is to guess | 2.17 | 2.00 | 2.11 | 2.11 | 3.02 to 3.51 |
| M2 word order | -1.4% | 0.0% | 0.7% | 0.79% | 2.6% to 9.2% |
| M3 join: end of a word and start of the next | 0.133 | 0.253 | 0.199 | about 0.20 | 0.018 to 0.126 |
| M4 line end: the same join across a line end, as a share of M3 | -0.30 | -0.07 | -0.07 | about 0 | 0.70 to 1.60 |
| M5 space rule: how far the two signs around a place tell if there is a space | 0.70 | 0.77 | 0.74 | 0.73 | 0.39 to 0.51 |
| M6 split words: words also seen as two neighbours | 0.141 | 0.169 | 0.172 | 0.186 | -0.138 to 0.006 |
| M7 endings of neighbours | 0.011 | 0.014 | 0.014 | 0.027 | 0.029 to 0.095 |
| M8 words seen once | 71% | 68% | 69% | about 70% | 51% to 69% |
| M9 word pairs that come back | 0.089 | 0.082 | 0.078 | 0.071 | 0.187 to 0.829 |
| M10 near copies of recent words | 0.074 | 0.066 | 0.089 | none | -0.002 to 0.029 |

- Pass mark (within 15% of the published figures): met for eight of nine.
- M7 is the miss, 48% lower. Our M7 has a shuffle mean taken off. Before that step it is 0.032, close to the
  published 0.027. So the gap is most likely the recipe, not a bug. We could not confirm the published recipe.
- M4 for Currier A (-0.30) is an artefact. Its shuffle moves words away from line ends. A shuffle that keeps
  words at line ends gives -0.05 for A and -0.04 for B: zero, within noise.
- Against the plan's table of predictions: M1 fits "cipher" or "nonsense", not language. M2 fits "nonsense",
  but see the second agent below: that number is soft. M3 fits none of the three as predicted. M4 fits "each
  line starts afresh". M9 sits between language and nonsense.
- The neighbour label for all nine versions was "cipher". After step 2 that means nothing: nearly everything
  is called "cipher".

### Step 4. How much could be hidden: a quarter

We hid lines of a Latin cipher in copy-and-change nonsense and asked the labels to notice.

| Share of lines that are cipher | 0% | 5% | 10% | 25% | 50% | 100% |
|---|---|---|---|---|---|---|
| Noticed, out of 20 | 0 | 4 | 10 | 20 | 20 | 20 |

- The limit is 25%, as predicted. A message in fewer than a quarter of the lines could go unseen.
- This holds only for this one cipher inside this one nonsense, where texts by the same maker were among the
  neighbours. For nonsense of an unknown kind, step 2 says we would not notice at all.

### Step 5. Did a pen habit put the spaces in? Not shown

The idea: the scribe wrote a stream of signs and left a gap wherever two shapes "looked right" apart.
We built seven text makers, gave each 500 random settings, kept the ten best, and made 100 texts from each.
Fitting never looked at M3 to M7. A maker passes if the book's M4, M6 and M7 all fall inside the middle 95%
of its 100 texts, in Currier B and again in Currier A.

Short names: V = cipher of a real text. T3 = the same cipher with the message scrambled first. N = nonsense.
"a" = the space rule learned from the open pages. "b" = a random space rule.

| Maker | What it is | B: M4 | B: M6 | B: M7 | A: M4 | A: M6 | A: M7 | Passes |
|---|---|---|---|---|---|---|---|---|
| V1 | cipher, real word spaces | out | out | out | out | out | out | no |
| V2 | cipher, a space every one or two letters | out | out | out | out | out | out | no |
| V3a | cipher stream, spaces by rule | out | out | in | out | in | out | no |
| V3b | same, random rule | out | out | out | out | out | out | no |
| V4a | cipher stream, lines cut anywhere | out | out | in | out | out | in | no |
| V4b | same, random rule | out | out | out | out | out | out | no |
| T3a | V3a with the message scrambled | in | out | in | out | in | in | no |
| T3b | V3b with the message scrambled | out | out | out | out | out | out | no |
| N1 | copy-and-change words | none | out | out | none | out | out | no |
| N3a | copy-and-change stream, spaces by rule | out | out | in | out | out | in | no |
| N3b | same, random rule | out | out | in | out | out | out | no |

No maker passed. The plan says what that means: the idea, as we built it, is wrong. Say so. We say so, with
four things you should know.

1. It was close for one maker. T3a missed only M6 in B and only M4 in A.
   - The M4 miss in A is the artefact from step 3.
   - The M6 miss in B hangs on the transcriber's unsure spaces. Without them the book's M6 in B drops from
     0.169 to 0.074, and T3a then holds all three in B. We looked at this after seeing the result, so it
     is a lead, not a pass.
2. T3a has no message in it. It is common sign groups in random order, spaced by habit. So the closest fit is
   a kind of nonsense, not a cipher. But it makes no near copies (M10), and its letters are a little too hard
   to guess.
3. No maker fitted even the numbers it was allowed to fit. Ciphers could not make near copies. Copy-and-change
   nonsense could not make letters as easy to guess as the book's (3.0 against 2.0). Both families are poor
   stand-ins, so a fail here says as much about our makers as about the book.
4. A random two-sign rule makes the join far too strong: 0.5 to 1.8, against the book's 0.13 to 0.25. The rule
   learned from the book lands near the book in B, where it is partly built in, but too high in A (0.18 to 0.83
   against 0.13). And every rule-made text has spaces that are less predictable than the book's (M5 0.2 to 0.7
   against 0.70 to 0.77). The book's spaces follow a tighter rule than ours.

How the plan's predictions did:

| Prediction | Result |
|---|---|
| V1, V2 and N1 fail | Right |
| V4 fails on M4 | Right. (Our note of 24 December, that V4 might pass after all, was wrong.) |
| V3 and N3 both reach M4 | Wrong. Neither did. Only the scrambled twin T3a did, in B. |
| M6 is the hard one; 50% that neither V3 nor N3 passes it | Neither passed it in B. V3a held it in A, with a very wide range. |

Most ranges are wide. By the plan's own rule (more than three times the gap between A and B) the M6 and M7
ranges are "weak" for nearly every maker, so an "in" on those two is weak support.

## What the second agent found

A second agent, not told our results, repeated nine measures with its own code and then tried to break them.
Its code and output are in `check/`.

It agreed with us on:

- Every number, to about 0.01.
- The join inside lines is real and sturdy. It stays between 0.21 and 0.28 in Currier B whatever is changed:
  the other transliteration, unsure spaces ignored, two other ways of cutting words into signs, each section,
  each scribe, the first and last word of each line left out, equal sample sizes. It is weaker in Currier A
  (about 0.13) in every cut. Mixing A and B makes nothing new.
- The join is gone across line ends (-0.02 to -0.01, inside noise of about 0.02).
- Its own small version of step 5 (8 kinds of fake, 20 each) found the same as ours: no kind matched the split
  words, and cipher streams made the join 2 to 6 times too strong.

It disagreed with us, or went further, on:

| Point | What it said | Settled by looking |
|---|---|---|
| M2 word order | Our figure for the book (about 0%) is an artefact of the count. Counted another way the book shows some word order. | It was right. With the 200 commonest words, and a shuffle that leaves line-first and line-last words in place, the book gives 1.1% to 2.2%. Latin gives 4.2%, a shuffled text 0.2%. So word order is weak, not absent. The plan's M2 undersold it. |
| M6 split words | Half of it comes from the unsure spaces. | It was right, and our own table showed it (B: 0.169 with them, 0.074 without). M6 is the softest of the join numbers. This matters for step 5, above. |
| Line cuts | Cutting lines anywhere brings the line-end link back. | It was right, and our own V4 showed the same. Our note written before step 5 had guessed the opposite. |
| The control texts | Weak as a yardstick: one book per language; the many-signs cipher keeps the plain text's spaces; no control has line habits; the nonsense makers are simple stand-ins. | Agreed. Nothing to settle. It is a limit on every comparison here. |

It also saw that the book repeats a word straight after itself about as often as chance would (1.0%), where
the language texts avoid doing so (0.1% against 0.6% by chance).

## What is new, and what others already found

"New" means only: we found nobody who did it in our search (`KNOWN.md`). The forums were not searched in depth.

Already known, and repeated here on pages we chose:

- Letters far too easy to guess for a plain language (Lindemann and Bowern 2020).
- The join between words, its stop at the line end, and spaces that the two signs nearly give away
  (Zhang and Sheng 2026; Rozanova and Temerev 2026).
- Lines behave as units (Currier 1976; Kummervold 2026).
- Near copies of recent words (Timm and Schinner 2019; Chunaev 2026).
- No text maker fits everything (Parisel 2026, and others).
- Tools like these cannot settle cipher against nonsense (Zhang and Sheng 2026).

New here, as far as we found:

- The same space rule tried on a cipher and on nonsense side by side. Result: it does not pass for either.
- A cipher of running text, written as a stream, leaks a link across line ends (0.00 to 0.61 of the in-line
  join in B). Its scrambled twin does not (-0.11 to 0.00). The book has -0.07. So the line-end number sees
  the message, not only the method. The plan had expected the opposite.
- A random two-sign space rule overshoots the join at least twice over. The book's join is weaker than such a
  rule gives, while its spaces are easier to predict.
- The split-words number hangs on the transcriber's unsure spaces, by about half. The published tables show
  the two copies differ (0.186 and 0.101); we did not find it said that the unsure spaces are the cause.

## What we tried, counted

| What | Count |
|---|---|
| Rows in `TRIED.csv` | 48 |
| Measures built, and tests | 10 and 40 |
| Control texts measured (step 2, then again cut to A and B pages) | 143, then 142 |
| Ways of labelling tried in step 2 (3 planned, 10 with one measure dropped, 4 extra) | 17 |
| Versions of the book measured | 9 |
| Hidden-message fakes (step 4) | 120 |
| Settings tried in step 5 (112 could not make a text) | 9,000 |
| Texts made and fully measured in step 5 | 2,200 |
| Second agent: setups and fakes | about 60 and 160 |
| Decoding ideas tried | 0 |
| Times the held-back leaves were loaded in these steps (the log's 7 entries are from the setup) | 0 |

`src/sanity_check.py` was not run in these steps, because it counts the whole book, held-back leaves included.
The step 5 run for Currier A went on beside the run for Currier B, as a second small process, to save an hour.

## What failed

- The gate (step 2), for language and for nonsense.
- The M7 match with the published figure.
- M4 as a measure for Currier A: its shuffle is unfair to short texts.
- M2 as a measure: it changes sign with the way it is counted.
- Every text maker in step 5.
- Two of our own guesses written into the plan on 24 December (that V4 might pass M4; that V3 and N3 would
  reach M4).
- The fit itself: no maker matched the book on the four numbers it was fitted to.

## What we could not have seen

- A message in fewer than a quarter of the lines (step 4), and that only inside nonsense of a known kind.
- Any cipher that works on whole words or whole lines. Our ciphers work letter by letter.
- Anything that depends on the pages we held back, on labels, or on text outside paragraphs.
- Whether one book per language is fair to that language.

## Which opening guesses were right

| Guess in the plan | Chance given | What happened |
|---|---|---|
| We cannot tell cipher from nonsense, but learn something about the spaces | 60% | This one. |
| Nonsense fits clearly best | 25% | No. A slight lean at most. |
| A cipher with rule-made spaces fits clearly best | 12% | No. |
| A plain language fits best | 2% | No. |
| A decoding idea passes the last test | 1% | Not tried. |

## Is decoding worth trying?

Not on this evidence.

- The plan allows step 6 (try to read it, ignoring the spaces) only if the cipher stream V3 passed step 5,
  alone or together with N3. It did not.
- The one maker that came close has no message in it.

Cheaper things to do first, if you want to go on:

1. Run step 5 again with unsure spaces ignored and with a line-end shuffle that keeps words in place, both
   written into the plan before the run. That tests the lead from T3a properly.
2. Add a cipher maker whose lines end only at the end of a plain-text word. If its line-end link is also zero,
   hint 1 at the top falls away.
3. Replace our stand-in nonsense with Timm and Schinner's own program before saying anything about what
   copy-and-change can or cannot do.

## Appendix: the full step 5 tables

The book's value, then the middle 95% of each maker's 100 texts. "(in)" means the book's value is inside.
"not given" means the join was too weak to work M4 out. Files: `results/step5_ranges.csv`,
`results/step5_texts.csv`, `results/step5_settings.csv`.

**Currier B**

| Maker | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| the book | 1.995 | -0.000 | 0.253 | -0.065 | 0.771 | 0.169 | 0.014 | 0.682 | 0.082 | 0.066 |
| V1 | 2.453 to 3.075 | 0.021 to 0.053 | 0.039 to 0.067 | 0.487 to 1.244 | 0.353 to 0.431 | -0.001 to -0.000 | 0.016 to 0.029 | 0.624 to 0.756 (in) | 0.143 to 0.257 | 0.014 to 0.030 |
| V2 | 1.820 to 2.301 (in) | 0.037 to 0.190 | 0.031 to 0.397 (in) | 0.476 to 1.149 | 0.492 to 0.753 | -0.000 to 0.004 | 0.029 to 0.396 | 0.347 to 0.704 (in) | 0.129 to 0.606 | -0.001 to 0.017 |
| V3a | 2.076 to 2.491 | 0.027 to 0.102 | 0.280 to 0.696 | 0.004 to 0.605 | 0.277 to 0.537 | -0.134 to 0.118 | 0.011 to 0.076 (in) | 0.539 to 0.757 (in) | 0.064 to 0.303 (in) | -0.002 to 0.012 |
| V3b | 2.226 to 2.734 | 0.062 to 0.219 | 1.054 to 1.655 | 0.039 to 0.201 | 0.354 to 0.606 | -0.167 to 0.085 | 0.068 to 0.358 | 0.565 to 0.788 (in) | 0.112 to 0.361 | 0.000 to 0.013 |
| V4a | 1.890 to 2.835 (in) | 0.019 to 0.110 | 0.225 to 0.935 (in) | 1.269 to 4.937 | 0.391 to 0.685 | -0.230 to 0.037 | 0.010 to 0.070 (in) | 0.581 to 0.808 (in) | 0.082 to 0.333 (in) | -0.002 to 0.011 |
| V4b | 2.249 to 2.747 | 0.031 to 0.153 | 0.779 to 1.636 | 0.452 to 0.999 | 0.311 to 0.594 | -0.077 to 0.056 | 0.023 to 0.308 | 0.513 to 0.788 (in) | 0.088 to 0.280 | -0.003 to 0.013 |
| T3a | 2.082 to 2.509 | 0.000 to 0.031 | 0.174 to 0.644 (in) | -0.106 to 0.003 (in) | 0.280 to 0.528 | -0.129 to 0.078 | 0.005 to 0.064 (in) | 0.616 to 0.857 (in) | -0.033 to 0.090 (in) | -0.004 to 0.005 |
| T3b | 2.272 to 2.794 | 0.025 to 0.133 | 0.868 to 1.585 | -0.050 to 0.007 | 0.364 to 0.611 | -0.199 to 0.039 | 0.020 to 0.319 | 0.677 to 0.880 (in) | 0.036 to 0.229 (in) | -0.002 to 0.007 |
| N1 | 3.044 to 3.520 | -0.004 to 0.005 (in) | -0.003 to 0.003 | not given | 0.027 to 0.099 | -0.013 to 0.013 | -0.002 to 0.006 | 0.432 to 0.845 (in) | -0.120 to 0.135 (in) | 0.047 to 0.087 (in) |
| N3a | 3.089 to 3.327 | 0.003 to 0.038 | 0.154 to 0.365 (in) | 0.025 to 0.576 | 0.296 to 0.503 | -0.105 to 0.012 | 0.006 to 0.041 (in) | 0.784 to 0.870 | -0.091 to 0.163 (in) | 0.050 to 0.087 (in) |
| N3b | 3.042 to 3.376 | 0.010 to 0.077 | 0.477 to 1.024 | -0.003 to 0.270 | 0.218 to 0.611 | -0.105 to 0.011 | 0.012 to 0.127 (in) | 0.738 to 0.883 | -0.167 to 0.240 (in) | 0.054 to 0.097 (in) |

**Currier A**

| Maker | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| the book | 2.168 | -0.014 | 0.133 | -0.297 | 0.704 | 0.141 | 0.011 | 0.711 | 0.089 | 0.074 |
| V1 | 2.460 to 3.181 | 0.009 to 0.035 | 0.048 to 0.075 | 0.502 to 1.621 | 0.357 to 0.428 | -0.000 to 0.000 | 0.015 to 0.033 | 0.659 to 0.795 (in) | 0.143 to 0.329 | 0.012 to 0.028 |
| V2 | 1.818 to 2.405 (in) | 0.030 to 0.187 | 0.062 to 0.403 (in) | 0.473 to 1.329 | 0.486 to 0.760 (in) | -0.000 to 0.014 | 0.025 to 0.399 | 0.300 to 0.723 (in) | 0.101 to 0.609 | -0.006 to 0.021 |
| V3a | 1.874 to 2.826 (in) | 0.013 to 0.118 | 0.376 to 0.828 | -0.006 to 0.539 | 0.268 to 0.606 | -0.027 to 0.219 (in) | 0.014 to 0.128 | 0.565 to 0.828 (in) | -0.036 to 0.336 (in) | -0.005 to 0.012 |
| V3b | 2.235 to 2.736 | 0.023 to 0.103 | 1.055 to 1.808 | 0.019 to 0.199 | 0.341 to 0.607 | -0.131 to 0.097 | 0.035 to 0.334 | 0.662 to 0.805 (in) | 0.079 to 0.378 (in) | -0.002 to 0.013 |
| V4a | 2.385 to 3.036 | -0.002 to 0.024 | 0.214 to 0.731 | 0.701 to 3.684 | 0.269 to 0.539 | -0.050 to 0.042 | 0.008 to 0.054 (in) | 0.711 to 0.864 (in) | -0.029 to 0.333 (in) | -0.004 to 0.012 |
| V4b | 2.318 to 2.857 | 0.012 to 0.113 | 0.782 to 1.711 | 0.411 to 1.000 | 0.197 to 0.596 | -0.098 to 0.012 | 0.040 to 0.244 | 0.570 to 0.837 (in) | 0.074 to 0.365 (in) | -0.005 to 0.014 |
| T3a | 1.914 to 2.898 (in) | 0.004 to 0.035 | 0.206 to 0.712 | -0.176 to 0.085 | 0.266 to 0.577 | -0.067 to 0.163 (in) | 0.007 to 0.058 (in) | 0.740 to 0.873 | -0.115 to 0.298 (in) | -0.007 to 0.006 |
| T3b | 2.268 to 2.795 | 0.008 to 0.083 | 0.863 to 1.800 | -0.043 to 0.024 | 0.329 to 0.606 | -0.158 to 0.056 | 0.013 to 0.304 | 0.750 to 0.869 | 0.029 to 0.297 (in) | -0.005 to 0.007 |
| N1 | 3.097 to 3.479 | -0.005 to 0.004 | -0.005 to 0.006 | not given | 0.045 to 0.142 | -0.028 to 0.016 | -0.005 to 0.006 | 0.428 to 0.847 (in) | -0.222 to 0.209 (in) | 0.045 to 0.098 (in) |
| N3a | 2.968 to 3.293 | 0.000 to 0.041 | 0.176 to 0.491 | -0.004 to 0.614 | 0.164 to 0.449 | -0.052 to 0.045 | 0.011 to 0.072 (in) | 0.746 to 0.859 | -0.158 to 0.381 (in) | 0.045 to 0.107 (in) |
| N3b | 2.928 to 3.357 | 0.003 to 0.078 | 0.473 to 1.064 | -0.025 to 0.314 | 0.230 to 0.611 | -0.080 to 0.014 | 0.011 to 0.153 | 0.714 to 0.901 | -0.248 to 0.444 (in) | 0.050 to 0.092 (in) |
