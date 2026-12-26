# A blind reading of the whole text, to find patterns worth testing

The idea came from the project owner: let a language model read the whole text at once and say what it notices, then use
what it finds as leads. A model will happily "see" things in anything, so the reading was set up as a blind test, and it
produces **patterns to count, not readings**. No word is given a meaning anywhere in this.

## How it was done

- **Two copies of the open pages** (171 pages, about 40,000 words; held-back leaves were not loaded). One is the real
  transliteration. In the other, each page's words were dealt at random into the same line shapes, so the page's contents
  and layout are kept and word order and position are destroyed. The copies had neutral names and the key was sealed.
- **Six fresh readers** (Fable 5.2), three per copy. None was told which copy it had. Each read the whole file, ran no
  code, and wrote 30 to 50 testable claims, each with examples, a way to count it and what would kill it. One reader on
  each copy read generally, one looked at structure above the line, one at word families.
- Each reader also guessed whether its copy was real.

The six reports are kept in full in [reading/](reading/): `out_K1.md` to `out_K3.md` read the real copy and `out_R1.md`
to `out_R3.md` read the scrambled one.

## Could the readers tell real from scrambled?

Yes, all six. The three with the real copy gave it 90%, 94% and 95% to be real; the three with the scrambled copy gave it
3%, 5% and 7%. What gave it away was the same each time: in the scrambled copy nothing marks the starts and ends of lines
and paragraphs, and a line does not echo the line above.

A weakness to be plain about: four readers said part of their judgement came from remembering the published text (for
example how the first page opens), so the test was not fully blind.

## What they found: 277 claims, sorted

**Did the readers invent order where there was none?** No. The three readers of the scrambled copy made about 25 claims
about order and position, and every one was a claim that nothing is there ("the first word of a paragraph is an ordinary
word", "words ending in m are not drawn to the line end"). That is the right answer for that copy.

**Patterns seen in both copies.** The scramble kept each page's words, so these are facts about what a page contains, not
about order. Most were already known.

| Pattern | Readers who found it | New to us? |
|---|---|---|
| "-edy" words fill Currier B and are missing from Currier A | 6 of 6 | Known |
| Labels start with "o" and almost never with "qo" | 6 of 6 | Known |
| Words starting l- (and r-) grow through Currier B | 6 of 6 | Known in part |
| Currier A has an early "cho" stock and a late "cheo" stock | 5 of 6 | Known in part |
| Each page has its own favourite ending or word; neighbours share it | 5 of 6 | Known in part |
| **"-ain" against "-aiin" is chosen page by page, and the chosen tail then follows every front part** | 4 of 6 | **Not measured by us** |
| The same page-by-page lean for one e or two, k or t, ch or sh | 3 of 6 | Not measured by us |
| Rare signs (b, g, x, v) and words ending in m bunch on a few pages | 5 of 6 | Known in part |

**Patterns seen only in the real copy.** These depend on order or position.

| Pattern | Readers (of 3) | New to us? |
|---|---|---|
| Paragraph's first word starts with a gallows sign | 3 | Measured: [OPENER.md](OPENER.md) |
| Words ending in m sit at the line end | 3 | Known |
| Same word several times in a row; neighbours one sign apart | 3 | Measured: [NEARCOPY.md](NEARCOPY.md) |
| A lone "aiin" follows a tiny word ending in r or s; strings written both joined and split | 3 | Known in part (split words) |
| Line-first words are ordinary words with d, y or s put in front | 3 | Measured in part: [LINESTARTS.md](LINESTARTS.md) |
| **The whole first line of a paragraph is packed with p and f words, and they look like the page's t and k words with p swapped in** | 3 (swap: 1) | **The swap is not measured** |
| **A form rare on its page comes in a tight run of neighbouring lines, then stops** | 1 | **Not measured** |
| **The same last word ends two or three lines running** | 3 | **Not measured** |
| **In long bath-section paragraphs a p-line comes back every few lines** | 2 | **Not measured** |
| Around "qok-" words, sh- words come before and ch- words after | 1 (confidence 40) | Not measured |

## What this gives us

- **Most of what a careful reader notices, we or others had already measured.** That is a useful check on the project: the
  reading did not turn up a large hidden structure that the numbers had missed.
- **One picture ties the new items together.** Words look like a front part plus a tail; a page settles on its tails; and
  the place of a word (start of a paragraph, first line, start of a line, end of a line) changes how it is dressed. If that
  is right, undoing the dressing by rule should shrink the stock of distinct words a good deal.
- **Five things are new enough to test:** the page-level choice of tail; the p-for-t/k swap along first lines; runs of a
  rare form over neighbouring lines; the same word ending lines in a row; and hidden paragraph starts inside long
  paragraphs.

These went to the 13-model panel as round 8 (brief: `round8_brief.txt`); see [ROUND8.md](ROUND8.md).

## Caveats

- The readers are all one model, and it has seen writing about this manuscript in training. Agreement between them is not
  independent proof; it is a list of leads.
- "Readers who found it" counts readers who wrote the claim down, not a measurement.
- Nothing in this page has been counted yet. Every "new" item is a claim until it survives a test against a shuffle.
- AI wrote and ran this, and no person has checked it.
