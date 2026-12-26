# Round 8, test 2: does a page pick its word-ending?

**Short answer: yes in Currier B, clearly. In Currier A, barely.** In Currier B a page leans to `-ain` or to `-aiin`, and
that lean shows up across different words on the page at once. It is a setting of the page, not a property of each word.

## The claim

Four of six blind readers ([READING.md](READING.md)) said that a page writes `qokain`, `otain`, `dain` or it writes
`qokaiin`, `otaiin`, `daiin`, and that the chosen ending follows every word-start. Three said the same of one e or two
(`qokedy` / `qokeedy`), k or t, and ch or sh.

## What we counted

Four two-way choices ("switches"). For each word that has one of the two forms, the rest of the word is its "stem".
Script: `src/pagetail_run.py`; numbers: `results/pagetail.json`. Pages with fewer than 15 such words were left out.

- **Spread:** how much the page rates differ, against 1,000 shuffles that deal the two forms at random among the uses of
  the same stem. The shuffle keeps each stem's own lean and removes any page effect.
- **Together:** across pages, does one stem's lean move with the lean of all the other stems on that page? Each stem's
  own overall rate is taken out first.
- **Neighbours:** are pages next to each other in the book alike?

| Switch | Style | Page rates run from | Spread of page rates | Spread the shuffle gives | Stems move together | Neighbouring pages alike |
|---|---|---|---|---|---|---|
| `-ain` / `-aiin` | B | 8% to 100% | 0.20 (z 34) | 0.08 | r 0.65 (z 8.5) | r 0.43 (z 1.8) |
| one e / two e | B | 7% to 58% | 0.12 (z 12) | 0.08 | r 0.48 (z 8.1) | r 0.43 (z 3.0) |
| k / t | B | 9% to 61% | 0.10 (z 15) | 0.06 | r 0.41 (z 8.3) | r 0.31 (z 1.2) |
| ch / sh | B | 4% to 54% | 0.12 (z 25) | 0.06 | r 0.48 (z 7.9) | r 0.55 (z 2.7) |
| `-ain` / `-aiin` | A | 56% to 96% | 0.10 (z 2.7) | 0.08 | r 0.13 (z 0.9) | r 0.07 (z 0.8) |
| one e / two e | A | 17% to 65% | 0.15 (z 2.1) | 0.11 | r 0.22 (z 1.1) | r 0.33 (z 0.1) |
| k / t | A | 14% to 83% | 0.16 (z 10) | 0.11 | r 0.20 (z 1.7) | r 0.12 (z 0.4) |
| ch / sh | A | 7% to 57% | 0.11 (z 6.7) | 0.08 | r 0.34 (z 3.9) | r 0.17 (z 0.8) |

("z" is how many shuffle-widths the real value stands above the shuffles. Above about 3 is clear.)

## What it shows

- **Currier B pages have settings.** For all four switches the pages differ far more than the mix of words can explain,
  and different stems on a page lean the same way. For `-ain` against `-aiin` the word mix and chance explain only about
  15% of the page-to-page difference; some pages are nearly all one form.
- **The readers' claim "the page picks the tail and it follows every front part" holds in Currier B.**
- **Currier A is different.** Pages differ somewhat in k against t and ch against sh, but stems do not clearly move
  together, apart from a modest effect for ch against sh. There is no clear page setting for the ending.
- **The four switches are mostly independent of each other** (links between them across pages are near zero), as Sonnet
  5.5 predicted. One exception in Currier B: pages that lean to `-aiin` lean away from sh (r −0.49 over 53 pages).
- **Drift from page to page is only weakly supported**: neighbouring pages are alike for one e / two e and for ch / sh
  (z about 3), not clearly for the other two.

## What it does and does not mean

A setting that moves unrelated words together looks like a habit of writing (or of the day's work), not something each
word carries. That is the "mechanical" side of the panel's decision rule.

It does not prove the text is meaningless. Spelling in real books of the 1400s also changes by scribe and by sitting, and
Currier B is known to come from more than one hand. A page setting could be a scribe's spelling. The next check is
whether the settings follow the known scribe hands or cut across them.

## Caveats

- One transliteration. `-ain` against `-aiin` rests on counting short strokes, which transcribers find hard; a
  transcriber's habit per page could add to the effect. A second transliteration should be run.
- The "stem" is a simple cut of the word, not a tested unit.
- AI wrote and ran this, and no person has checked it.
