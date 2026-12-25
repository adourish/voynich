# How to count

Look at each scan in `scans/` listed in `trial.json`. Count from the drawing only. Don't read or describe the writing.
Zoom in: crop with Pillow and enlarge if it is installed, otherwise just look at the page. Look at each flower at least twice.

For each page write one line of CSV with these columns:

page, flowers, petals, petals_sure, leaves, leaves_sure, roots, roots_sure, note

- flowers: how many flower heads you can see, buds included (0 if none).
- petals: petals on the clearest open flower seen from the front or side. If flowers differ, use the one with the most
  clearly separate petals and say so. Leave empty if you can't tell, or there are no petals. Don't guess.
- leaves: separate leaf blades on the main plant. A leaf cut into lobes is one leaf. Leave empty if they can't be separated.
- roots: main root branches leaving the base of the stem. Leave empty if it can't be told.
- *_sure: 3 = sure to the exact number, 2 = within one or two, 1 = a rough count.
- note: in a few words, what made it hard.

Leaving a box empty is better than a guess.
