# How to continue the work

You don't need to be an expert, and you don't need our permission. Copy the project and try something. If you find a
mistake, that's as useful as a new result: open an issue.

## Start here

1. Read `RESULTS.md` down to "Step by step".
2. Install and test:

       pip install -r requirements.txt
       python -m unittest discover -s tests

3. Read `PLAN.md` before changing a test. The ten measures, M1 to M10, are explained in step 1.

## The one rule that matters most

**Don't look at the held-back pages.** We hid 25 leaves, about a fifth of the words, for one last test. They only work
as a test if nobody has used them to get an idea.

- `load()` leaves them out for you. The list is in `data/holdout.json`.
- The raw files in `data/transliteration/` do hold those pages, so don't read those files by eye.
- `src/sanity_check.py` counts the whole book. You don't need to run it.
- If you already know the manuscript well, you have seen these pages. That's fine: just say so with your result.

## How we try to stay honest

- Write down what you'll test, your guess and what counts as a pass. Commit that before you run it.
- Don't move a pass mark after seeing a number.
- Add a row to `TRIED.csv` for everything you try, above all the failures.
- Give codes and nonsense the same number of tries.
- Don't pick out words that happen to fit. A reading has to be a method that runs on every line.
- Never call it solved.

## What to try next

1. **Explain how strong the tie between words is.** The stop at line ends also happens in verse, so it isn't the hard part.
   `SEARCH.md` lists the explanations and methods so far.
2. **Run Timm and Schinner's own program.** We only measured the one sample they published. It needs Java:
   https://github.com/TorstenTimm/SelfCitationTextgenerator
3. **Try the Naibbe cipher** through the same measures: https://github.com/greshko/naibbe-cipher
4. **Fix the line-end measure.** Ours mixes the first words of paragraphs with the first words of other lines. See
   follow-up 2 in `RESULTS.md`.
5. **Use more books.** We have one book for each language. A second one would show how much depends on the book.
6. **Encipher a poem three ways:** in its own lines, cut anywhere, and scrambled. Does the tie stop at line ends only when
   the lines are kept?
7. **Look at the gaps by eye.** `GAPS.md` lists ten places where the typist and the ink disagree. Are they one word or two?
8. **Count the leaves and petals** on the open plant pages, then compare the counts with the text. The rules and a ten-page
   trial are in `counts/`, and the four comparisons to make are in `IMAGES.md`.
9. **Build a number code in the book's own sign order.** Plain numbers don't fit (`NUMBERS.md`), but this version is still
   open.
10. **Try a code with many spellings for each word.** It could hide the set phrases that recipes have (`RECIPES.md`).
11. **Explain a known habit.** A line tends not to start with the same sign as the line above. Others found it first
    (`LINESTARTS-SEARCH.md`). What causes it, and does it point to a code, to nonsense or to neither?

## Running the steps again

| Command | What it does |
|---|---|
| `python src/step2.py measure`, then `label` | Can the measures tell made-up texts apart? |
| `python src/step3.py controls`, then `manuscript` | Measure the open pages |
| `python src/step4.py` | How much hidden message could we miss? |
| `python src/step5.py all`, then `table` | The pen-habit test. Takes an hour or more |
| `python src/followup.py run f1 B` (also `f1 A`, `f2 B`, `f2 A`), then `table` | The follow-up checks. Takes an hour or more |
| `python src/followup.py sample` | Measure the published nonsense sample |
| `python src/plot_where.py` | Draw the picture |

Running a step writes over its files in `results/`.

## Test your own text

Save this as a file in the main folder and run it:

```python
import sys
sys.path.insert(0, "src")
from measures import from_words, measure_all

lines = [line.split() for line in open("my_text.txt", encoding="utf-8") if line.strip()]
pages = [lines[i:i + 30] for i in range(0, len(lines), 30)]     # one character is one sign
print(measure_all(from_words(pages)))
```

Use at least 10,000 words, and compare with the tables in `RESULTS.md`. Small texts give unsteady numbers.

## Sending changes

Open an issue or a pull request. Say what you changed, what you found and what you're not sure of. Say if an AI did the
work. Only add texts that are free to share, and list them in `SOURCES.md`.
