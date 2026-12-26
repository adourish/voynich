# Pen refills: where does the ink turn darker?

Round 10, test 4 ([ROUND10.md](ROUND10.md)). Exploratory. No decoding. Open pages only.

## The short answer

**This test could not see pen refills.** Darker-ink jumps are more common at the start of a line than inside one,
but the same is true when each line is read backwards. So the jump comes from words at the two edges of a line
being paler than words in the middle, not from the pen being dipped. Nothing here supports or weakens the idea that
the line was the unit of writing.

## What was measured

For each paragraph word on Yale's photograph: ink strength = the shade of the parchment beside the word minus the
shade of the darkest third of its ink. The smooth change across and down each page was taken out, to remove
lighting and fading. A "refill" was a step from one word to the next that jumps darker by more than 9 in 10 steps on
that page. Program: `src/ink_run.py`. Numbers: `results/ink.json`.

## What came out

| | Currier B (48 pages) | Currier A (47 pages) |
|---|---|---|
| Steps at a line start that are refills | 16.0% | 13.4% |
| Steps inside a line that are refills | 9.3% | 9.8% |
| Line-start share with each line read backwards | 16.7% | 15.0% |
| Ink strength: first word, early, middle, late, last word | -0.9, 0.0, +0.6, +0.5, -1.6 | -0.5, -0.1, +0.8, +0.6, -1.1 |
| Ink strength against place in the line | r 0.00 | r 0.00 |

The backwards reading is the control the panel asked for. A real refill at the line start would show forwards and
not backwards. It shows both ways. There is also no steady fading along a line.

## Why it likely failed

- First and last words are paler than the middle. That may be the page curving toward the fold, the margin's
  lighting, or the kind of word that sits there (line-end words are often short). The test cannot tell these apart.
- As the panel warned, 600 years of fading and the scan's lighting change ink shade more than a pen running dry.
- A fair test would need a manuscript with known refills to set the measure on first.

## Sources and credit

- **Page photographs:** Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University,
  https://collections.library.yale.edu/catalog/2002046 . No photograph or cut-out is published here.
- **Word places:** the Voynich glyph map, https://ryanallen.com/voynich/ (CC BY 4.0), built on the word boxes of the
  Voynichese project, https://www.voynichese.com/ .
- **Typed text (line and paragraph marks):** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- **Test design:** the 13-model panel in [ROUND10.md](ROUND10.md). Full list: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
