# Does a near copy sit under its source?

Round 10, test 3 ([ROUND10.md](ROUND10.md)). Exploratory. No decoding. Open pages only.

## The short answer

**No.** A word one sign away from a word above it is no closer to that word, left to right, when the source is 1 to
3 lines up than when it is 6 to 10 lines up. So there is no sign that the writer glanced up and altered the word
sitting just above. The book's extra near copies need another explanation.

## Why this was checked

Our line maker ([LINEMAKER.md](LINEMAKER.md)) makes about a third fewer near copies than the book has. One idea from
the panel: the writer looked up the page and copied a nearby word with one sign changed. If so, the copy should
often sit close below its source. A typed file cannot show that; the places of words on the page can.

## What was measured

- A near copy: a word of three or more signs that is one sign away (one changed, added or dropped) from a word in
  a line above, same page, paragraph lines.
- Its place: the middle of the word's box on Yale's photograph, from the glyph map.
- "Close": the two middles are within 150 pixels sideways, about one word's width. Fixed before the run.
- Two comparisons: places dealt at random among the words of each line (500 times), and sources 6 to 10 lines
  above, too far for a glance but with the same habits of place in a line.

Program: `src/under_run.py`. Numbers: `results/under.json`.

## What came out

| Currier B | Pairs | Share close | If places were dealt at random |
|---|---|---|---|
| One sign away, source 1 to 3 lines above | 8,712 | 19.2% | 16.3% |
| One sign away, source 6 to 10 lines above | 10,722 | 18.4% | 15.7% |
| Exact repeat, source 1 to 3 lines above | 2,385 | 20.0% | 16.2% |
| Exact repeat, source 6 to 10 lines above | 2,835 | 20.4% | 15.9% |

Like words do sit a little closer than random places would give (about 3 points). But the gain is the same for
sources far above. That is what a habit of place gives: some word shapes prefer the start of a line, some the end.
It is not what glancing up gives. Currier A shows the same pattern with smaller numbers (20.4% and 21.2% against
18.6% and 18.4%).

## Limits

- Only sideways place was tested. Copying from memory, from a separate sheet, or from the word just written would
  not show here.
- The 150-pixel line was chosen by judgement; other widths were not tried.
- Whether near-copy pairs look alike as handwriting (the panel's other version of this test) is not done.
- Word boxes are from the glyph map, mostly machine-placed.

## Sources and credit

- **Word places:** the Voynich glyph map, https://ryanallen.com/voynich/ (CC BY 4.0), built on the word boxes of the
  Voynichese project, https://www.voynichese.com/ , fitted to the photographs of Beinecke MS 408, Beinecke Rare Book
  and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 .
- **Typed text:** the Zandbergen-Landini transliteration, https://www.voynich.nu/transcr.html .
- **Test design:** the 13-model panel in [ROUND10.md](ROUND10.md). Full list: [SOURCES.md](SOURCES.md).

AI wrote and ran this, and no person has checked it.
