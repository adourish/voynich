# Counting the strokes from the ink

Round 10, test 1 ([ROUND10.md](ROUND10.md)). Exploratory. No decoding. Pages on held-back leaves were never downloaded.

## The short answer

**In Currier B (one of the book's two writing styles), the page lean to `-ain` or `-aiin` is in the ink.** A simple
counter that looks only at the page photographs finds the same pages leaning the same way as the typed files do.
So this half of the page settings ([PAGETAIL.md](PAGETAIL.md)) is not a typist's habit.

**The same holds for one e against two** (added later the same day, below).

In Currier A the `-ain` counter is not good enough to say anything, and there are too few pages for the e test.

## Why this was checked

All 13 panel models named the page spelling settings as the finding most likely to come from the typists and not
the book. `-ain` and `-aiin` differ by one short upright stroke, and a person typed which it was, by eye.

## What was measured

For every paragraph word that the typed file ends in `-ain` or `-aiin` (3,135 words on the open pages):

1. Cut the end of the word out of Yale's photograph of the page, from the last "a" to the end of the ink.
2. Mark ink as the pixels clearly darker than the parchment in that cut-out.
3. Draw level lines through the middle third of the small letters. On each, count the separate runs of ink the line
   crosses. Take the middle value. One more stroke should give one more crossing. Slanted strokes do not matter.

The typed ending is not used in the count. Programs: `src/strokes_run.py`, `src/strokes_test.py`.

## What came out

**Does the counter work?** In Currier B, yes.

| Typed ending | Words | Commonest ink count | Mean ink count |
|---|---|---|---|
| `-ain` | 945 | 5 | 4.94 |
| `-aiin` | 1,369 | 6 | 5.91 |

The gap is one, as it should be. Word by word, the ink count and the typed ending agree 79% of the time. On the 50
words a person had checked in the glyph map, the means are 4.85 and 5.85.

**Is the page lean in the ink?** Currier B, the 41 pages with 15 or more of these words:

| Check | Result | Reading |
|---|---|---|
| Page lean from typing against page lean from ink | r 0.70 | Shuffled pages reach this 1 time in 2,000 |
| Spread of the ink page leans | 0.179, against 0.093 expected from the mix of word stems and chance (z 7.6) | Pages differ in the ink alone, with no typed ending used |
| Same, with page darkness taken out | r 0.68 | Fading does not explain it |
| Inside one typed ending, does the ink count follow the page lean? | r -0.25 (`-ain`), -0.03 (`-aiin`) | No sign that typists pushed unclear words toward the page's majority |

**Currier A:** word-by-word agreement is only 62%, and the two typed endings share the same commonest count. The
counter does not separate them there, so the A result (no link, r 0.06) says nothing either way. The typed finding
was weak in A to begin with.

## One e or two (added 26 December 2026)

Same method (`src/strokes_e.py`). For words ending `-edy`, `-eedy`, `-ey` or `-eey`, the photograph is cut between the
letter before the run of e and the letter after it, and the ink crossings are counted.

| Currier B | Result |
|---|---|
| Words measured | 2,316 typed with one e, 1,550 with two |
| Mean ink count | 0.94 for one e, 1.56 for two. Mean width 1.01 against 1.66 letter-heights |
| Word-by-word agreement with the typing | 77% |
| Page lean from typing against page lean from ink, 38 pages | r 0.57; shuffled pages reach this 1 time in 2,000 |
| Spread of the ink page leans | 0.077 against 0.050 expected from stem mix and chance (z 4.2) |
| With page darkness taken out | r 0.56 |

So the page lean to one e or two is also in the ink. Two cautions. The counter sees only one crossing in nearly half
of the words typed with two e, most likely because the two are joined, so it is a blunt tool. And where to cut
depends more on the glyph map's letter places here than in the `-ain` test, and those places were made from the
typed reading. Currier A has only 7 usable pages (r 0.39, not clear of chance).

## The counter on made-up cut-outs (added 26 December 2026)

The panel asked for a check where the answer is known. `src/strokes_fake.py` draws rows of 2 to 5 slanted strokes on
a parchment-like ground, joined at the foot, blurred and with noise, and runs the counter unchanged. No manuscript
pixel is used.

| Made-up cut-outs | Counted right | Wrong in which direction |
|---|---|---|
| Clear strokes | 96% to 97% | Always one too few, never too many |
| Cramped, faint and blurred | 10% to 24% | Too few, often by more than one |

So the counter is sound on clear writing and fails by joining strokes when the writing is cramped. It never adds a
stroke. That matters for the page test: a cramped page would be pushed toward the short form in the ink count.

**Does cramped writing explain the result? No.** As a measure of how cramped a page is we took the middle width of
its "o" letters against their height. With that taken out, the typed and ink page leans still agree: r 0.72 for
`-ain` / `-aiin` and 0.49 for one e / two e.

**A lead that came out of this.** Pages with narrower letters are typed with more of the long forms (r -0.55 for
`-aiin`, -0.50 for two e, Currier B). The spelling setting of a page goes with how its letters were written. That
points toward a scribe's habit, and makes the test against the five scribe hands the next thing to run. It is a
lead, not a result: letter widths come from the glyph map's machine-placed boxes.

## What this does and does not show

- It shows the typed `-ain` / `-aiin` page lean in Currier B matches what is on the page.
- It does not show what the lean is for. A scribe's habit of hand and a spelling choice both fit. The next check is
  whether the lean follows the five scribe hands.
- 79% agreement means about one word in five is counted differently from the typing. Most of that is likely the
  counter (joined or faint strokes), but it has not been split out.

## Limits, said plainly

- **The first counter failed and was replaced.** It summed ink in each pixel column and saw one stroke nearly
  everywhere. The second one was judged by its agreement with the typed endings, word by word, before the page test
  was run. The page test was run once.
- **Where to cut uses the glyph map**, whose letter places are mostly machine-made from the typed reading. Only the
  place of the last "a" and the band of small letters are taken from it; the count itself is from the photograph.
- **The dividing line between "short" and "long"** (5.5 crossings) was set from the typed endings.
- **Not yet done:** whether the
  counts form two clean humps for each stem; Currier A with a better counter.
- One transliteration and one set of photographs.

## Sources and credit

- **Page photographs:** Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 . Used for research; no photograph or cut-out is published
  here.
- **Word and letter places:** the Voynich glyph map, https://ryanallen.com/voynich/ (CC BY 4.0), which builds on the
  word boxes of the Voynichese project, https://www.voynichese.com/ .
- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- **Test design:** the 13-model panel in [ROUND10.md](ROUND10.md). Full list of sources: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
