# Round 8, test 1: are first-line p words the page's t and k words in disguise?

**Short answer: partly, and differently in the two styles.** In Currier A the p mostly takes the place of a t or k. In
Currier B it is mostly an extra sign added on top, and the "swap" works only a little better than chance.

## The claim

A blind reader ([READING.md](READING.md)) said the first line of a paragraph is full of words with p or f, and that these
look like the page's ordinary t and k words with p put in (`qopchedy` for `qotchedy`). Ten of 13 panel models chose this
as the first thing to test ([ROUND8.md](ROUND8.md)).

## What we counted

For every word holding exactly one p-type sign (p, f, cph, cfh), we put t or k in its place and asked whether the result
is a word found on the same page in ordinary lines (lines that are not a paragraph's first line). The first word of
every line was left out, because it has its own dressing. Script: `src/swap_run.py`; numbers: `results/swap.json`.

| What | Currier B | Currier A |
|---|---|---|
| p or f words on first lines (not line-first) | 592 | 247 |
| p or f words on other lines | 156 | 79 |
| Swap to t or k gives a word of the same page: first lines | 18% | 18% |
| The same for p or f words on other lines | 13% | 20% |
| First-line swap, looked up on a random other page instead | 14% | 8% |
| Swap to d, l, r or s instead (per sign) | 4% | 2% |
| p or f simply taken out gives a word of the page | 16% | 7% |
| For comparison: an ordinary t or k word whose t/k twin is on the page | 37% | 13% |
| For comparison: an ordinary first-line word (no p or f) found on the page | 44% | 26% |

Tall signs per word:

| | Currier B first lines | Currier B other lines | Currier A first lines | Currier A other lines |
|---|---|---|---|---|
| p-type | 0.17 | 0.01 | 0.20 | 0.01 |
| t- or k-type | 0.48 | 0.50 | 0.29 | 0.43 |
| all tall signs | 0.65 | 0.51 | 0.49 | 0.45 |

## What it shows

- **The first line really is packed with p and f**: about 14 times the rate of other lines, in both styles. That part of
  the claim is solid.
- **Currier A: the p mostly replaces a t or k.** First lines have fewer t and k signs by about as much as they have more
  p signs, so the total of tall signs hardly changes. The swapped word is a word of its own page more than twice as
  often as of another page (18% against 8%), and more often than an ordinary t/k twin is (13%).
- **Currier B: the p is mostly added.** First lines keep their full share of t and k and carry the p signs on top. The
  swap lands on a word of the page only a little more than on another page (18% against 14%), far less than an ordinary
  t/k twin does (37%), and simply taking the p out works nearly as well (16%).
- **It is not special to the first line.** The few p and f words on other lines behave the same way under the swap. The
  first line just has many more of them.
- **t and k are the right partners** in both styles: swapping to d, l, r or s lands on a page word far less often.

So the panel's picture needs a correction: "p for t or k along the first line" fits Currier A; in Currier B the p looks
like an added mark, and most p words there (about 8 in 10) are not a simple swap or removal away from a word of the page.

## Caveats

- No shuffle test was run on these rates. By a rough count the Currier B gap between same page and other page (18%
  against 14% of 592 words) is about three standard errors; the Currier A gap is clearer.
- "A word of the page" depends on page length. Currier B pages are longer, which lifts every Currier B rate.
- One transliteration, one way of grouping signs.
- AI wrote and ran this, and no person has checked it.
