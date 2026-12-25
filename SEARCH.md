# What others have found about the link between words

Searched on 24 December 2026, forums and blogs first. No decoding was tried.

"The link" here means: the last sign of a word is tied to the first sign of the next word. "Bits" are the unit for
its strength; more bits means a stronger tie. "Split words" means: words also seen as two neighbours.

## The short answer

- The link has been known since 1976. The stop at line ends was measured by several groups between October and
  December 2026.
- **The stop at line ends is not a sign of nonsense.** Medieval verse, written one verse to a line, does the same. This
  is the most important thing we found, and it takes away most of what was left of our hint 1.
- Our claim that nobody's method makes the link is out of date. At least three public methods now claim to make both
  the link and the stop. One of them is a cipher that can be read back. None has been shown to fit everything.
- Of our two "possibly new" points, the first is mostly taken. The second is half taken.
- There is a free set of measured gaps, taken from the page photos, that we could use.

Almost all of the 2026 work is drafts or personal code pages. Other experts have not checked it, and several say that
AI programs wrote the code. Agreement between them is weaker than it looks, because most use the same typed copy.

## How to read this

"Read" means we opened the source and read the parts that matter here. "Snippet" means we saw only a search result.
We did not rerun anybody's numbers.

## 1. Who described the link, and what causes were suggested?

### Who saw it first

| When | Who | What they measured | Seen |
|---|---|---|---|
| 1976 | [Prescott Currier](https://www.voynich.nu/extra/curr_main.html) | Words ending in the sign typed `y` are followed about four times as often by words starting with `qo`. Strong in Currier B, close to chance in A. Separately, he called the line a unit. | Read |
| 18 March 2003 | [Vladimir Sazonov](http://voynich.naobum.de/syntax1.htm) | Tables of which word endings go with which word starts. He called the tie very strong. | Read |
| 14 August 2017 | [Emma May Smith, with counts by Marco Ponzi](https://agnosticvoynich.wordpress.com/2017/08/14/last-first-combinations-and-transformation-theory/) | 21 pairs of words that differ only by a first `o`. After a word ending in `n`, the form with `o` was commoner in all 21. | Read |
| 2018 draft, 2019 paper | [Smith and Ponzi](https://agnosticvoynich.wordpress.com/wp-content/uploads/2019/06/glyph-combinations-across-word-breaks-in-the-voynich-manuscript-preprint.pdf) | The whole book, two typed copies, with and without unsure spaces. They left line ends out on purpose. | Draft read; [paper](https://doi.org/10.1080/01611194.2019.1596998) is behind a paywall |
| 18 December 2022 | [Patrick Feaster, forum](https://www.voynich.ninja/thread-3640-post-53237.html) | `y` then `q`: 3,291 found. Chance gives 1,940, or 1,976 once place in the line is allowed for. So place explains very little. | Read |
| August 2026 | [Rozanova and Temerev](https://arxiv.org/abs/2608.17096) | 0.197 bits. Nearly half of it is the one pair `y` then `q`. | Read in part |
| October 2026 | [Zhang and Sheng](https://arxiv.org/abs/2610.34499) | 0.204 bits inside lines and about 0 across line ends. Place in the line gives about one hundredth of it. | Section 4.5 read in full |

Zhang and Sheng is the earliest direct measurement of the stop that we found. We are not sure it is the first. Currier
noticed both halves, the link and the closed line, but did not join them in the text we read.

At least four other public projects then found the same stop. They are
[Voynich Swarm](https://voynichswarm.com/x/F-010.html) (25 November),
[a code page by "incrediblecrab"](https://github.com/incrediblecrab/voynich-manuscript/blob/HEAD/YQ-MECHANISM-PROTOCOL.md)
(1 December), [Kummervold](https://arxiv.org/abs/2612.17262) (14 December) and
[a page by "mucoucah"](https://github.com/mucoucah/voynich-falsification-relay) (20 December).

### What causes were suggested

| Suggested cause | Who | What the evidence says |
|---|---|---|
| Sounds changing between spoken words, as in Welsh, or "a pear, an apple" in English | Smith and Ponzi (their favourite); a listener in Currier's 1976 talk | It fits a rule that changes the start of the same word. It must also explain the stop at line ends. Currier doubted that any language does this so strongly. |
| The "words" are really syllables, letters or digits | Currier 1976; [Nick Pelling defends this on the forum](https://www.voynich.ninja/thread-2808-page-3.html), June 2019 | A suggestion. Not tested by them. |
| A clash rule: two signs that never meet inside a word are also kept apart across a space, by adding a sign | ["quimqu", forum](https://www.voynich.ninja/thread-6265.html), 3 November 2026 | About two thirds of the clashes get the extra sign. They say the line end resets it. They cannot tell language from procedure. |
| Copying: the pen follows the last shape written | [Torsten Timm on the forum](https://www.voynich.ninja/thread-2808-page-2.html), June 2019 | Ponzi replied that Timm's own sample text shows no such link. We measured the same. |
| The spaces are not real, so the link is just the inside of a word | Discussed by many | Weak as the only cause. Smith and Ponzi note that `y` then `q` is common across spaces and almost absent inside words. Yet Zhang and Sheng find that pairs liked inside words tend to be liked across spaces too. |
| Handwriting or squeezing | Several | One pen test found nothing: a deep tail on `y` does not go with a following `q` ([incrediblecrab, mechanism tests](https://github.com/incrediblecrab/voynich-manuscript/blob/HEAD/MECHANISMS-PROTOCOL.md), 1 December). |
| The line is a closed unit: a verse, a list entry, a recipe step, or a process that starts again | Currier for the line; [Andreas Jäger](https://doi.org/10.5281/zenodo.24963905), 8 December 2026, for this link | The best supported explanation for the stop. It does not explain the strength of the link. |

The same mechanism page also tested three other ideas and dropped them: swapping between signs that mean the same,
fixed pairs of code words, and copying from the line above. What survived is a rule on the word itself: the same word
gets a `q` in front 5.7 times as often after `y`.

The link reaches only the next word, and it stops at drawings in the middle of a line too. The drawing count is small,
so that part is not firm.

### The verse finding

Jäger's draft is five pages long, and we read all of it. He repeated Zhang and Sheng's measurement on
texts in their own lines. The number is the share of the link that is left across a line end.

| Text | Share left across line ends |
|---|---|
| Voynich, two typed copies | -0.01 |
| 41 verse manuscripts, French, Latin and Italian | -0.11 to 0.09 |
| Troubadour songs, in their own lines | 0.11 |
| The same songs, cut into the Voynich's line lengths | 0.94 |
| French and Latin prose manuscripts, split words set aside | 0.94 and 0.99 |

So the comparison texts everyone used, ours included, were prose poured into lines at arbitrary places. That is why the
link always ran on.

[A second code page](https://github.com/Tessio22/voynich-statistical-tests) (24 November 2026) had already reported the
same for two poems. A Latin poem gave 0.26 bits inside lines and 0.01 across. Dante gave 0.16 and 0.02. Dante cut every
nine words gave 0.135 and 0.140.

Two cautions. In Jäger's verse the link inside lines is weaker than the Voynich's (0.03 to 0.15 bits), though the Latin
poem above is as strong as Currier B. And he does not say that the Voynich is verse. Feaster doubted a verse explanation, because lines seem to break wherever the
drawings leave room ([forum](https://www.voynich.ninja/thread-4869.html), 3 September 2025).

## 2. Has any generator or cipher been claimed to make the link?

Yes, several, all since October 2026. All of these are the makers' own claims.

| Method | Kind | What was measured | What was missing or not measured |
|---|---|---|---|
| [STRING, by Zhang and Sheng](https://arxiv.org/abs/2610.34499) | Copying strings of signs, starting again at each line | Link 0.08 to 0.68 bits; share left at line ends -0.01 to 0.35. Both ranges hold the book. | Fails on the spaces and on split words. The authors reject it. |
| [Line-reset Naibbe, by "Lexxx-Pro"](https://github.com/greshko/naibbe-cipher/issues/2), 12 December | **A cipher of real Latin.** The last sign written picks the next table. It starts again at each line. | Link 0.260 against the book's 0.243; across lines 0.002; letters 2.06 against 2.00. The maker says it can be read back. | One Latin text, Currier B only. Too few split words. It hits 10 of 12 targets that its maker chose. No answer from the Naibbe author when we looked. |
| [Markelov, "Copying is all you need"](https://doi.org/10.5281/zenodo.25258711), 15 December | Copying with a habit memory that breaks at each line | Link 0.132 against 0.123; across lines 0.002 against -0.001. All 19 of his measures fit. | Only the herbal pages in Currier A by one scribe, where the link is weak. How well spaces can be predicted is not among the 19. He says earlier versions were tried on the test half. |
| [Shea's line models](https://github.com/Bripdog/voynich-line-engine-benchmark), 19 December | Tables from word ending to next word, with a line reset | Link gain 0.12 to 0.25 bits inside lines, about 0 across. | Built from the book's own tables, so the link is put in, not explained. Best score 11 of 15. |
| Resetting chain, [Voynich Swarm](https://voynichswarm.com/x/F-010.html), 25 November | A plain chain of signs that starts again at each line | Gap between inside and across: 0.151 against the book's 0.173. | Only this fact is shown on the page. |

[Another code page, by "coforfe"](https://github.com/coforfe/voynich-decipherment-tests) (20 December), says its best model is
a cipher whose key starts again on every line, with some copying. It reports 9 of 12 features. We did not see whether
the link itself is one of them.

Methods that do **not** make it, by other people's measurements:

- The ordinary Naibbe cipher: 0.006 bits (Rozanova and Temerev) and 0.002 (Lexxx-Pro).
- Every cipher in Zhang and Sheng: under 0.07 bits, once place in the line is allowed for.
- Timm and Schinner's published sample: a faint link only. Kummervold's test can just detect it; it is far too weak.
- Rugg's card method, in Zhang and Sheng's version: it stops at line ends, but the link is two and a half to three
  times too strong.

What this means: a line reset gives the stop almost for free. That is as true of a cipher as of nonsense. So neither the
link nor the stop can decide between them. The spaces and the split words remain the hard part.

## 3. Were our "new" points already done?

### (a) One spacing rule on a cipher and on nonsense, side by side

Mostly taken. We found all the pieces, but not our exact pairing.

- Zhang and Sheng (October 2026) took the spaces out of copied nonsense and put them back by a rule from the book.
- [Voynich Swarm, step P-G-016](https://voynichswarm.com/x/P-G-016.html) (25 November 2026) did it to running Latin and
  Italian. The link came out at 0.14 to 0.33 bits, against the book's 0.23. It did not stop at line ends.
- That Latin was not enciphered. But by our own step 2, a letter-for-letter cipher gives the same numbers as its plain
  text. So this already covers the simple-cipher case.

What we did not find elsewhere is the same rule on a many-signs-per-letter cipher and on nonsense, with equal fitting.
That is a small gap, and our answer for both was "does not pass".

One related claim needs softening. We wrote that a random rule overshoots the link at least twice over. That is true
of our random two-sign rules. The Swarm's simple rules landed near the book, while
[Lexxx-Pro's random re-spacing](https://github.com/Lexxx-Pro/voynich-boundary-analysis) gave 0.534 bits, about twice
too much. It depends on the rule.

### (b) A cipher of running text leaks across line ends, its scrambled twin does not

Half taken.

- That running text leaks was shown for plain text by Zhang and Sheng (October) and for re-spaced plain text by the
  Swarm (25 November).
- Kummervold (14 December) put ciphers of running text through a line-end test and saw a leak. He also wrote that a
  cipher would have to start again at every margin to pass.
- The scrambled twin beside it, on this measure, is the part we did not find anywhere. Zhang and Sheng do scramble
  messages under a fixed code, but to test code-breaking programs, not the line ends.

The meaning we gave it is too strong. The line-end number does not "see the message". It sees whether the text runs on
from one line to the next.

A message in closed lines, such as verse, a list or a cipher that resets, should also show no
leak. For the cipher case that last step is our reasoning, not a measurement.

### (c) Split words depend on the transcriber's unsure spaces

Confirmed in direction, but not new.

- Feaster showed the root of it on [24 August 2020](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/):
  the sign pairs written sometimes together and sometimes apart are also the pairs with the most unsure spaces.
- Lexxx-Pro (12 December 2026) measured it directly on a close cousin of our number, in Currier B. Joining the unsure
  spaces takes it from 7.95% to 5.44% of neighbours.
- By our own sum, the part above chance falls by about a third there. We found about half, with a different recipe. So
  say "a third to a half, depending on how it is counted".
- The other part stays. Their split words remain 2.16 times as common as chance, either way.

## 4. Are the spaces real?

Partly. The gaps are real marks on the page, but there seem to be two kinds, and the signs around a gap nearly decide
which kind it is.

### What the page photos show

- Zhang and Sheng measured 82,672 gaps without using the typed text. They fall into two sizes, about 0.25 and 1.47
  times the height of a small letter. So a "word space" is a real thing on the page.
- Only about one in four of the unsure spaces is as wide as a word space (1,635 measured).
- Rozanova and Temerev found the same direction in 176 of 179 pages that have both kinds. It holds when the same two
  signs stand on either side.
- [A Czech project's tables](https://voynich.rfox.eu/site/d/docs/FAKTA.html) put the middle width at 0.411 for sure
  spaces, 0.127 for unsure ones and 0.111 for the widest gap inside a word. So an unsure space looks like a gap inside a word.
- quimqu reports that, after a clash, 82% of `o` words carry a `q` when the words are close, but 34% when the gap is
  wide. incrediblecrab found that `q` words sit close to whatever comes before them, not only after `y`
  ([gap test](https://github.com/incrediblecrab/voynich-manuscript/blob/HEAD/YQ-GAP-PROTOCOL.md)).

### What the typed copies show

- Feaster could put back over 95% of the spaces from seven simple rules about the two neighbouring signs.
- Two typists who both mark unsure spaces agree on 93.1% of labels. Because unsure ones are rare, that is only fair
  agreement once luck is allowed for (0.31, where 1 is perfect).
- The link survives when unsure spaces are joined: 0.170 bits in Zhang and Sheng, 0.162 in Rozanova and Temerev.
- The `y` then `q` pair is hardly ever at an unsure space (1.2% of cases, against 8.1% of all spaces). So hidden joins
  are not the main cause of the link.

Against "the spaces are just decoration": Smith and Ponzi point out that labels, which stand alone, are built like the
words in the text. Feaster's 2020 page disagrees, and says labels do not look like ordinary words. Not settled.

### Data we could use

| Set | What it holds | Terms |
|---|---|---|
| [Ryan Allen's glyph map](https://ryanallen.com/voynich/glyph-map.html), 22 November 2026 | A traced box for every word and letter, in photo pixels, tied to our main typed copy | Creative Commons BY 4.0 (free, credit needed). Mostly machine-placed; it marks which parts a person checked. |
| [voynich-units](https://github.com/lrozanova/voynich-units), August 2026 | Rough word boxes, plus the code and comparison texts | Code: MIT licence |
| [Voynichese project](https://github.com/voynichese/voynichese) boxes, 2014 | The source of those rough boxes, on a 3-pixel grid | Two later projects say Apache 2.0. We did not find a licence file in the repository itself. |
| [vms-spatial](https://github.com/eo777/vms-spatial) | Word boxes, ink measures and a table of gaps to the line above | Code MIT, boxes Apache 2.0 |

**All of these cover the whole book, held-back leaves included.** Any use must drop those leaves by page name before
a single row is read or counted. Nothing was downloaded into the project.

The incrediblecrab page has gap tables too, but no licence is set for the repository as a whole. Treat them as not free
to use.

## What this changes for us

These were suggestions when written. `RESULTS.md` and `KNOWN.md` have since been corrected.

1. **Hint 1 should not count towards "no running message".** It rules out text that runs on across lines. It does not
   rule out a message in closed lines. Two weaker hints remain, so the small lean gets smaller still.
2. "The join is the thing nobody's method explains" should become: several methods now claim to make it, none fits the
   spaces as well, and none is confirmed.
3. "It makes no join between words at all" should be "almost none", for the published copying sample.
4. `KNOWN.md` says the tie carries on in every real text. That is true of prose poured into other lines, not of verse.
5. "Same rule on both" is no longer a strong claim to be first. The scrambled twin is the only part of (b) we could
   not find elsewhere.
6. Our Currier A link (0.133) is ordinary. A quarter of 109 medieval manuscripts reach that page's figure for A, 0.114
   ([incrediblecrab](https://github.com/incrediblecrab/voynich-manuscript), 1 December 2026). Currier B is the odd one.

Our main answer stands: we cannot tell cipher from nonsense, and nothing here is a reason to start decoding.

## The two most useful tests, no decoding needed

Test 1: a cipher of closed lines. Take one verse text. Encipher it three ways with the same settings: in its own
lines, cut at arbitrary places, and scrambled. If the leak vanishes in the first and returns in the second, hint 1 is
gone for good. We found no one who has done this on a cipher. It needs no Voynich pages beyond the numbers we have.

Test 2: use the measured gap, not the typist's guess. On the open pages only, sort the spaces by their width in the
photo. Then see how the link and the split words change from narrow gaps to wide ones. If split words live only at
narrow gaps, they are a typing problem. If they stay at wide gaps, they are a real feature that every maker must match.
Others have done parts of this for `q`. We found no one who did it for split words.

Both should be written into the plan, with a pass mark, before they are run.

## What we looked for and did not find

- A cipher and its scrambled twin compared at line ends.
- One spacing rule on a many-signs cipher and on nonsense together.
- Any peer-reviewed paper on the stop at line ends.
- A post by Pelling on his own blog about this link, or by Brian Cham about signs across spaces. Cham's
  [curve-line page](https://briancham1994.com/2014/12/17/curve-line-system/) (2014) treats the spaces as given.
- Anything on this link in HistoCrypt, or in the 2022 conference papers beyond Feaster's paper on place in the line. We
  searched for these; we did not open every paper.
- The old mailing list's own posts on this. We found only later mentions.

## What we could not open

- **Most forum replies.** The forum now hides everything after the first post of many threads unless you log in. This
  hits the thread on the clash rule, the one on modelling line effects and the one on spaces. We did not log in.
- In the 2019 thread on Smith and Ponzi's paper we could read pages 1 to 4. The later page numbers gave page 1 again.
  One member there says he published the same finding years earlier; the link to it is hidden.
- Jorge Stolfi's pages at unicamp.br refused us. From a snippet only: he found that signs around line breaks look much
  like signs around word spaces, and took it that lines break between words.
- All Cryptologia papers: the publisher's site shows a robot check. We did not try to get past it.
- Two more Voynich Swarm pages were down. The two we cite opened at first, then the whole site stopped answering.

## Papers worth getting

1. Smith and Ponzi 2019, the final version: https://doi.org/10.1080/01611194.2019.1596998
2. Greshko 2025, the Naibbe cipher: https://doi.org/10.1080/01611194.2025.2566408
3. The September 2026 paper on a many-signs code of Latin: https://doi.org/10.1080/01611194.2026.2697318
4. Timm and Schinner 2019, how their program picks the next sign: https://doi.org/10.1080/01611194.2019.1596999
5. Timm and Schinner 2023, a review of ideas on how the text was made: https://doi.org/10.1080/01611194.2023.2225716

The first is the least urgent, because its draft is free.

## A note on the held-back leaves

We did not open the list of held-back leaves or any typed copy of the book. But the public sources above measure the whole
book, and a few print short examples from named pages. We did not check which leaves those were, and copied none of them
here. So our held-back pages are unseen by our own programs, but not by the published work we now know about.
