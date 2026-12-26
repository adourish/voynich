# Round 9, follow-up: what gives our machine-made text away, and a first league of text-makers

**Short answer: the readers named the faults, counting confirmed them, and a maker that fixes the first fault is no
longer told apart from the real text in short passages.**

In the first run ([BLIND2.md](BLIND2.md)) readers told real Currier B from our slot-table text 7 times in 10. Here we
asked them what they saw, counted it, built better makers and asked again.

## 1. What the readers said

Three readers (Opus 5.5, Sonnet 5.5, Fable 5.2) were shown 10 labelled pairs, a real passage and its slot-table rebuild,
under one secret sign swap, and asked to list what the machine gets wrong as things a program could count. Their lists
are in `results/blind/cues_*.md`. All three said the same three things:

1. **Signs sit next to the wrong signs inside a word.** In the real text some signs only ever follow one partner. The
   slot-table maker fills each place in the word on its own, so it breaks these pairings and doubles signs the real text
   never doubles.
2. **The real text reuses whole words all the time**; the machine text almost never does.
3. **Some signs belong at the start of a line** in the real text and turn up anywhere in the machine text.

## 2. Counting it

Four makers against real Currier B (46 pages), script `src/blind_league.py`:

- **slot:** each place in the word filled on its own (the maker used before).
- **chain:** each sign chosen from what follows the sign before it in real words.
- **stock:** every word swapped for a real Currier B word of the same length, drawn from the whole book's stock.
- **shuffle:** the page's own words dealt at random into the same lines.

| Count | Real | slot | chain | stock | shuffle |
|---|---|---|---|---|---|
| Sign pairs inside words that the real text almost never uses, per 100 | 0.5 | 26.3 | 0.4 | 0.5 | 0.5 |
| Same sign twice in a row (not e or i), per 100 pairs | 0.1 | 4.6 | 0.1 | 0.1 | 0.1 |
| Words that are real Currier B words | 100% | 19% | 76% | 100% | 100% |
| Words whose form comes at least twice on the page | 54% | 14% | 48% | 51% | 54% |
| Words the same as the word before | 0.9% | 0.1% | 0.6% | 0.5% | 0.6% |
| Lines starting with one of the 4 commonest line-first signs | 57% | 34% | 31% | 36% | 31% |

The readers were right on all three points. One in four sign pairs in the slot-table text is a pair the real text almost
never writes, and it reuses words a quarter as often.

## 3. Asking again: can readers still tell?

Odd one out, three passages of 8 lines, 12 items per maker, four readers (Opus 5.5, Sonnet 5.5, GPT-5, DeepSeek V3.1).
Luck gives 16 of 48.

| Maker | Told apart from real | Verdict |
|---|---|---|
| slot | 28 of 48 | Told apart (p 0.0003) |
| stock | 26 of 48 | Told apart (p 0.002) |
| shuffle | 20 of 48 | Not above luck |
| chain | 18 of 48 | Not above luck |

- **The chain maker passes.** Choosing each sign from what may follow the one before is enough to fool these readers in
  8 lines. So the within-word "which sign follows which" rule is most of what a reader sees at this scale.
- **The stock maker is told apart even though every one of its words is real.** Its words come from the whole book, not
  from the page. That fits the finding that a page has its own spelling settings and its own stock
  ([PAGETAIL.md](PAGETAIL.md)): a passage mixed from all pages looks wrong. I'm not sure of this reading, because the
  chain maker also ignores the page and still passed; most of the stock result came from one reader (Opus 5.5, 9 of 12).
- **Readers still cannot see word order** (the shuffle passes), as in the first run.
- **No maker dresses the line start**, and the count shows it (about 33% against 57%). Readers did not catch that in
  short passages, but a text-maker should fix it.

## What this means for the text-maker we plan to build

The maker in [STATUS.md](STATUS.md) item 5 should: choose signs in a chain, not place by place; reuse words on the page
at the real rate; draw from the page's own stock and settings; and dress line starts. Then it should be scored by
counting, on held-back pages, since readers at this scale cannot judge word order.

## Caveats

- 12 items per maker and reader; short passages.
- "Not told apart by readers in 8 lines" is a low bar. It is not a match on our measures.
- Opus 5.5 and Sonnet 5.5 know what the text is ([BLIND2.md](BLIND2.md)), so they are not blind readers.
- AI wrote and ran this, and no person has checked it.
