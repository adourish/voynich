# Do repeated runs sit stacked on top of each other?

This was the brainstorm's top pick, and the first of its tests we have run.

## Why this test

If the book was made by looking at the line above, copying a run of signs and changing it a
little, then the same run of signs should turn up **directly above or below itself** far more
often than chance. A real language does not do this. Nor does an ordinary cipher. So a big
"yes" would be strong evidence of copying by eye, and a clean "no" would weaken the one idea
still left open: that the book copies itself.

## What we did

For each open page on its own:

- We took the paragraph lines in the order they are written. Each line became a row of signs
  (ch, sh, cth and the like count as one sign each). A sign's **column** is how many signs in
  from the start of its row it sits. We have no pixel positions, so the column is a stand-in
  for where a sign falls across the page. The paragraphs are written from the left, so it is a
  fair guide.
- We found every run of signs (we tried runs of 5, 6 and 7) that appears two or more times on
  the page.
- For each pair of places the same run appears, we measured how many rows apart and how many
  columns apart they are. A pair is **stacked** when it is within one row and one column of
  straight above or below.

Then the test. We kept the rows exactly as they are, but slid each run to a random column in
its own row, and counted the stacked pairs again — two thousand times. If copying by eye is
real, the true count sits well above these shuffled counts.

Currier A and B are measured apart, as everywhere here. The held-back leaves are never loaded.
The code is `src/stacking_run.py`; the picture is `src/stacking_plot.py`.

## What we found

![How many times more stacked than chance](results/stacking.png)

| Group | Run length | Places | Stacked | Chance | Times chance | p |
|---|---|---|---|---|---|---|
| Currier B | 6 | 26,664 | 302 | 261 | 1.16 | 0.004 |
| Currier B | 7 | 16,796 | 136 | 123 | 1.11 | 0.13 |
| Currier A | 6 | 3,330 | 63 | 42 | **1.51** | 0.002 |
| Currier A | 7 | 1,425 | 33 | 16 | **2.04** | 0.0005 |
| All open pages | 6 | 30,098 | 365 | 304 | 1.20 | 0.0005 |

Repeated runs **do** sit stacked more than chance, and the effect is real (it beats a shuffle
of where each run falls in its own row). But the extra is **small** — about one in ten to one
in two more than chance — not the overwhelming column-after-column stacking you would expect if
the whole book were copied line from the line above.

The clearest result is the split between the two styles. **Currier A stacks more than Currier
B**, up to twice chance for the longest runs, even though Currier B has the stronger word-to-
word "tie" (see [TIE.md](TIE.md)). So whatever makes A line up is not the same thing that makes
B's words lean on each other.

## What it means

- This is a **modest yes**, strongest in Currier A. It nudges the self-copying idea along
  rather than settling it. The one open escape route (a book that copies itself) gets a small
  positive signal, not the clean "no" that would have closed it.
- It is **not** a smoking gun. If most of the text were copied by eye, the ratios would be far
  higher than 1.2.
- The A-versus-B difference is new to us and worth chasing: A shows the page-layout habit, B
  shows the word-boundary habit.

## Fair warnings

- The column is the sign number from the start of the line, not a real position on the page.
  Signs are not all the same width, and a line may be indented, so the column is only a guide.
  A test on the page images themselves would be sharper.
- We used paragraph lines only, and counted a pair as stacked within one row and one column.
  Looser or tighter limits would give different numbers; the shape of the result (a small,
  real excess, biggest in A) holds across the run lengths we tried.
- "New to us" means only that we did not find it in our search.

## What next

Two follow-ups suggest themselves: measure the same thing on the page images, where the real
across-page position is known; and look into why Currier A lines up more than Currier B.
