# The label-reference test: do the labels behave like names?

This is the brainstorm's round-5 pick for the crib route (see [ROUND5.md](ROUND5.md)). A **crib** is a
known word that unlocks a cipher, the way "Cleopatra" unlocked Egyptian hieroglyphs. The panel wanted to try
the manuscript's picture **labels** as a crib: the short words written next to the nymphs, stars, jars and plant
parts in the drawings.

But a crib only makes sense if the labels **refer to something** — if a label word is tied to the thing it sits
on, the way a name is. So before any crib we ask the prior question: do labels behave like names at all?

## The idea

If labels carry meaning, a label word should turn up in the writing that goes with its own picture — the
running text and the ring text on its own page, and in its own picture-section (plants, stars, bathing figures,
and so on) — **more than in writing picked at random**. If labels are just more of the same filler, they will
appear everywhere at the same base rate, and matching them to their own page or section will be no better than
matching them to a random other one.

- **label** — a line whose kind is a label (the words written next to a drawing).
- **context text** — every other line: paragraphs, and the text written around circles and along radial spokes.
  This is the writing that goes with the pictures.

We measure how often a label word is found in a block of context text, counting both an exact match and a
**near match** (within one sign, since a cipher or a loose speller need not repeat a name letter-for-letter).
Two levels, each against its own shuffle test:

- **By picture-section.** Is a label word in its own section's context text more than chance? The shuffle test
  reassigns each label to a random section, keeping every section's text and the label word-list fixed.
- **By page.** Is a label word in its own page's context text more than chance? The shuffle test moves labels
  between pages **within the same section**, so each section's base rate is held fixed.

Currier A and B are kept apart. Held-back leaves are never read. 2000 shuffles.

![Labels do not name their picture-section; there is only a small same-page lift](results/labelref.png)

## The result

| Level | Group | label word in its own text (near) | in a random other one (chance) | ratio | more than chance? |
|---|---|---|---|---|---|
| By picture-section | all open pages | 0.71 | 0.71 | 0.99× | no (p 0.68) |
| By picture-section | Currier B | 0.77 | 0.77 | 0.99× | no (p 0.71) |
| By picture-section | Currier A | 0.54 | 0.50 | 1.08× | no (p 0.05) |
| By page | all open pages | 0.49 | 0.44 | **1.11×** | yes (p 0.0005) |
| By page | Currier B | 0.67 | 0.60 | **1.10×** | yes (p 0.0005) |
| By page | Currier A | 0.33 | 0.29 | 1.13× | borderline (p 0.06) |

(Exact matches tell the same story: by section 0.98–0.99× and not above chance; by page 1.18× for all open
pages, p about 0.004. Counts: 802 label words across all pages, 325 in Currier B, 148 in Currier A.)

Two things.

**Labels do not name their topic.** At the picture-section level a label word lands in its own section's text no
more than in a random section's — the bars sit on top of the chance line in both hands. If labels named the thing
they sit on, the topic is where meaning would show up, and it does not.

**There is only a small same-page lift.** At the page level a label word is a little more likely to appear in the
text on its **own page** than on another page of the same section (about 1.1 times chance, solid in Currier B and
across all pages). That is the footprint of **same-page word reuse** — the same small word-stock recycled down a
page — which is exactly the local copying our other tests keep finding. It is not reference to meaning: if it
were, it would also show at the section level, and it does not.

## What it means

The crib gate does not open. Labels behave like the rest of the text: a repetitive word-stock reused locally,
not a set of names tied to the pictures. So trying the labels as a crib is not supported — a crib needs the label
to mean its picture, and this test says it does not.

This also closes off the name-crib attempt that round 5 sketched as the next step. On top of the result here,
that attempt was already blocked for a plain reason: the readable zodiac month names ("March", "April", and so
on) are written in a **later hand in the Latin alphabet** and are not part of the script we measure, so there is
no known name to anchor a crib to in the first place.

Like the stacking, near-copy, geometry and grid tests, the label-reference test leaves us with the same picture:
a tightly structured text whose structure is mostly mechanical and **local**, with only thin real signals on top
— here, a faint same-page reuse of words, and nothing that behaves like a name.

## Caveats

- "Found in the text" means an exact or one-sign match of the whole word. A cipher that spells one name several
  different ways could hide a real reference from this test; the near match softens that but does not remove it.
- Zodiac label words have no running paragraph on their own page, so their context is the ring and spoke text of
  the same diagram; they still contribute to the section-level test.
- Some sections have far more context text than others, so a label word is easier to "find" in a big section.
  The shuffle test controls for this, because it draws from the same pool of sections.
- AI wrote and ran this, and no person has checked it. The code is `src/labelref_run.py`.
