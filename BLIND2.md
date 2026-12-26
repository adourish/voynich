# Round 9, first run: a qualifying round and "pick the next line"

**Short answer: the readers did not qualify, so this run cannot say whether the manuscript's lines are linked.** Two
things did come out clearly: swapping the signs does not hide the manuscript from most models, and readers tell our
machine-made text from the real thing at once.

This is the first run of the tests the panel designed in [ROUND9.md](ROUND9.md). It is kept in full because a test that
fails its own check is a result too.

## What was run

149 items, each re-lettered with its own secret key (every sign swapped for a letter). Held-back leaves were not loaded.
Builder: `src/blind_make.py`; reader runs: `src/blind_ask.py`; scoring: `src/blind_score.py`; items, key, answers and
scores: `results/blind/`.

- **Memory check (5 items):** "what is this text?"
- **Qualifying round (48 items):** three passages of 8 lines, two of one kind and one of another; pick the odd one. Luck
  gives 1 in 3.
- **Pick the next line (96 items):** six lines in a row, then four candidates: the true next line and three other lines
  of the same page with about the same number of words. Luck gives 1 in 4.

Readers: Opus 5.5, Sonnet 5.5, GPT-5 and DeepSeek V3.1. Gemini 3.1 Pro did the memory check only; it was stopped because
it cost too much. GPT-5 left 21 items unanswered and was finished at low reasoning effort to save money.

## 1. Memory check: the swap does not hide the manuscript

| Reader | Re-lettered manuscript passages (3) | Re-lettered Latin and Italian |
|---|---|---|
| Opus 5.5 | Named the manuscript, all 3 | Named both, and guessed the Italian author |
| Sonnet 5.5 | Named the manuscript, all 3 | Named both languages |
| Gemini 3.1 Pro | Named the manuscript, all 3 | Named both, and named the Italian work |
| GPT-5 | "unknown" | "unknown" |
| DeepSeek V3.1 | "unknown" | "unknown" |

Three of five models saw through the swap. The shapes of the words give the text away, as Fable 5.2 warned in round 9.
So swapping signs is not a memory block for these models; only GPT-5 and DeepSeek V3.1 were blind in this run.

## 2. Qualifying round: readers see kinds of text, not word order

| Pair | Right, all readers | By luck | Verdict |
|---|---|---|---|
| Latin against Italian | 25 of 30 | 10 | Clear |
| Manuscript (Currier B) against slot-table text | 21 of 29 | 10 | Clear |
| Latin against shuffled Latin | 13 of 32 | 11 | Not above luck |
| Italian against shuffled Italian | 6 of 31 | 10 | Not above luck |
| Manuscript against its shuffled copy | 11 of 31 | 10 | Not above luck |
| Currier B against Currier A | 9 of 31 | 10 | Not above luck |

- **The readers could not tell real Latin or Italian from the same words shuffled**, in passages of 8 lines. That is the
  check this round was for, and it failed. So their failure to tell the manuscript from its shuffled copy means nothing
  here.
- **They told the manuscript from our slot-table text 7 times in 10.** That maker builds each word from the right signs
  in the right places and keeps the page layout, and readers still see it is not the real thing. Whatever they see is
  what our planned text-maker has to get right.
- **They did not tell Currier A from Currier B** in short passages, which is odd given how different the two word stocks
  are. With a fresh key per passage, the readers cannot use which signs appear, only the shapes.

## 3. Pick the next line: the check passed only weakly

| Source | Right, all readers | Share | By luck 25% |
|---|---|---|---|
| Latin | 23 of 61 | 38% | A little above (p 0.02) |
| Italian | 21 of 63 | 33% | Not clearly above (p 0.09) |
| Manuscript, Currier B | 18 of 63 | 29% | Not above |
| Manuscript, Currier A | 11 of 63 | 17% | Not above |
| Slot-table text | 12 of 63 | 19% | Not above |
| Shuffled manuscript | 6 of 63 | 10% | Below luck |

- On Latin and Italian, where the true next line really does follow, readers were right only a little more than luck.
  The task is too hard in this form: six re-lettered lines and decoys from the same page of running prose.
- With the check that weak, the manuscript's score at the level of luck **cannot be read as "lines are
  interchangeable"**. Our counted result that the tie stops at the line break ([LINEBREAK.md](LINEBREAK.md)) stands on
  its own; this run neither adds to it nor takes from it.
- The shuffled copy scored below luck (6 of 63). There is no reason for that in how the items were built, and with six
  sources tested it may be a fluke. It is flagged, not explained.

## What we learned about the method

1. **A sign swap is not enough.** To block memory we need readers that do not know the text (GPT-5 and DeepSeek V3.1
   here), or a stronger disguise, such as changing word shapes by rule in a way that keeps the structure under test.
2. **Short passages do not carry word order for these readers.** The next version must make the known-language check
   easy before the manuscript is tried: longer passages, the reader's own working-out of the swap allowed for Latin, or
   decoys that are less like the true line.
3. **Readers are good at "what kind of text is this".** The line-up of text types and "spot the fake line" tests play to
   that, and the slot-table result says they will be informative.
4. **Cost.** The outside readers cost about 1.50 dollars for this run; Gemini 3.1 Pro alone was on course for several
   dollars. Reader choice has to fit the budget.

## Next

- Ask the readers who separated the manuscript from the slot-table text **what they saw**, then count it. This is the
  most useful lead from this run.
- Rebuild "pick the next line" so that Latin and Italian score well above luck, and only then run it on the manuscript.
- Run "spot the fake line" with the copy-and-change text-maker added.

## Caveats

- Small numbers: 8 items per pair and reader, 16 per source and reader.
- GPT-5's answers were given at two effort levels, and 21 of its items are missing.
- The Anthropic readers knew what the text was, so they were not blind.
- AI wrote and ran this, and no person has checked it.
