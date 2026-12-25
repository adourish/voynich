# The task

The Voynich manuscript is a book in a script nobody can read. In it, the last sign of a word is statistically tied to
the first sign of the next word on the same line. Across a line end the tie is gone. Nobody has a good explanation.

Work out what kind of thing makes this tie. You are a second pair of eyes: work it out for yourself from the data here.
Do not look in any other folder on this computer and do not use the internet. Other people have worked on this; we want
to see whether you reach the same place on your own.

What is here
- `src/loader.py`: `load()` gives pages, lines, words and gaps; `glyphs(word)` splits a word into signs. Gap "." is a
  sure space, "," an unsure one, "-" a drawing between the words. `page.language` is Currier A or B: two styles, so keep
  them apart. Use paragraph text only (line kinds starting with "P").
- `data/transliteration/`: two copies of the text. 25 leaves have been taken out on purpose; don't try to get them back.
- `data/compare/`: real old books, cleaned, for comparison. Their line ends are not kept.

How to work
1. Split the leaves in two halves with a fixed seed. Explore on the first half only. Before you open the second half,
   write in `PREDICTIONS.md` what you expect there and what would prove you wrong, for each claim you want to keep.
2. Try several different techniques, not one. Good questions: which sign pairs carry the tie, and is it a few or many?
   Does more than the last sign matter? Does the word change its spelling to suit its neighbour, or is a word that fits
   chosen? Does the tie cross a drawing in the middle of a line, or an unsure space? Is any of it an effect of the place
   in the line, or of the page? What is the simplest made-up text that has the tie, the stop at the line end, and
   letters as predictable as the book's?
3. Use shuffles that keep what they should keep, give an error range for each number, and say how many things you tried.
4. Test your best explanation against at least one rival that could also be true.

Limits: Python with numpy only; install nothing; one process at a time, little memory; no single run over 20 minutes.
No decoding, and never say it is solved.

Write `REPORT.md` in plain words: the answer first, what you found with numbers and ranges, what held on the second half
and what did not, what you could not tell, what you tried that failed. Keep your code in `src/` and output in `results/`.
