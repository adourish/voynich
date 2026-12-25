# The real gaps between words, measured from traced ink

Follow-up 7, 24 December 2026. Exploratory. No decoding was tried. The held-back leaves were never in the
data: they were cut out of the map before this work began.

Gap widths were measured from: Ryan Allen, Voynich glyph map, ryanallen.com/voynich (CC BY 4.0), snapshot of
22 November 2026. Its own sources are listed in `SOURCES.md`.

"The tie" means: the last sign of a word tells you something about the first sign of the next word (see
`TIE.md`). Widths here are counted in small-letter heights: 1.0 is a gap as wide as a small letter is tall.

## The answer

At the spaces the typist was sure of, the "words" are whole, as far as the pen shows. `TIE.md`'s idea that the
tie is two habits, told apart by wide and narrow gaps, did not survive the measuring.

1. There are three sizes of gap, not two. Inside a word the signs stand about 0.2 apart. A sure space is
   about 1.6. An unsure space is about 0.8, in between. Only about 3 in 100 sure spaces are as narrow as an
   inside gap.
2. `y` then `q` does not sit at wide spaces. Its spaces are a little narrower than usual (about 1.4
   against 1.6), and narrower than `q` after other signs or `y` before other signs.
3. The second group does not sit at inside-word gaps. `r` then `a` at a sure space is about 1.4 wide; the
   same pair inside a word is about 0.55. These are real spaces, a little narrower than usual.
4. The whole tie is stronger where words stand closer. In Currier B it is about 0.40 bits across the
   narrowest fifth of sure spaces and about 0.07 across the widest fifth. This is true of both groups. It
   stays when each sign's usual width and each page's usual width are taken off.
5. Unsure spaces are the one place where "a word carrying on" fits. They are a real middle size. There,
   about 4 in 10 times the two pieces joined make a spelling that is also a word. At sure spaces it is about
   1 in 20.

So some "words" may be pieces of longer ones, but only at the unsure spaces, which are about 1 space in 13.
The sure spaces are real.

## How sure

| Statement | How sure | Why |
|---|---|---|
| Three sizes: inside, unsure, sure | About 9 in 10 | Same in both halves, three ways of measuring, person-checked and machine-placed ink. Others found the two outer sizes before us. |
| Sure spaces are real, full gaps on the page | About 9 in 10 | Only about 3% measure under 0.71. Some of those are the machine's misplacings. |
| `y` then `q` sits at spaces a little narrower than usual, not wider | About 8 in 10 | Held on the second half, but one of its three figures only just (range -0.30 to -0.01). |
| The second group at sure spaces is two words, not one | About 8 in 10 | Gaps about two and a half to four times the same pair's inside gap, in both halves. Width cannot say what a "word" means. |
| The tie grows as the gap shrinks | About 8 in 10 for Currier B | Both halves, three ways. In Currier A it pointed the same way in both halves, clearly only in the second. |
| Pieces at unsure spaces belong together | About 6 in 10 | The gap is in between and the joined spelling is often a word. That is not proof. |
| The scribe squeezes the last gap of a line | About 9 in 10 | Both halves, both Currier languages. |
| The scribe squeezes next to a drawing | About 6 in 10 | Narrower in three of four tests; Currier B on the first half showed nothing. |

## What held on the second half, and what did not

Nine claims with pass marks were written into `PLAN.md` and committed before the second half was measured.
Eight held. One did not.

| Claim | Result |
|---|---|
| 1. Machine-placed ink gives the same widths as person-checked ink | Held |
| 2. Three sizes, not two | Held |
| 3. The two signs say "space or no space", but not how wide | Held |
| 4. `y` then `q` does not sit at wide spaces | Held, one part narrowly |
| 5. The second group sits at somewhat narrower, but real, spaces | Held |
| 6. The tie is stronger where words stand closer | Held |
| 7. Split words lean to narrow gaps; width alone does not draw better word breaks | **Did not hold** on its last part, in Currier A |
| 8. Joining narrow spaces does not make known longer words | Held |
| 9. The scribe squeezes at line ends, and that does not change the rest | Held |

The miss: we claimed that no cut-off of measured width, from 0.6 to 1.5, would give fewer split words than
the typist's own breaks with unsure spaces joined. In Currier A on the second half the cut-off 1.5 gave fewer
(0.020 against 0.061). At that cut-off half of all sure spaces are joined and words are over six signs long,
so few short words are left to be the halves of anything. The claim was too broad. Its other two parts held.

## How the leaves were used, said frankly

- The halves are those of `data/tie_split.json`. Widths were measured and explored on the first half only
  (84 pages). The second half (75 pages) was measured and analysed once, with the programs unchanged.
- Follow-up 4 had already used both halves for the tie, its pairs and the unsure spaces. So the tie is not
  fresh on the second half. Only the widths are.
- Before the halves were applied, the map's word list was matched to our typed text on all open leaves. That
  used spellings and trust labels only. No width, box or ink of the second half was read.
- After the second half was run, both halves were read again only to make the picture, the small table and
  the list of places to check by eye.

## 1. The data: does it match, and can it be trusted?

Does the map match our typed text word for word? Yes, once one thing is understood. A map word is a word
of the Zandbergen-Landini file with the unsure spaces joined. So an unsure space lies inside a map word.

| Check, all open leaves | Count |
|---|---|
| Our words, unsure spaces joined | 28,127 |
| Of those, in the map | 23,029 (82%) |
| Map words that are not in our text | 0 |
| Spellings that differ | 146. About half were re-read by the map's owner; most others drop a mark our file keeps |
| Lines fully in the map / partly / not at all | 1,965 / 1,325 / 749 |
| Words a person checked | 385 |
| Map pages on a held-back leaf | 0 |

The map is a snapshot of work in progress, so one word in six is missing. Where a word is missing, the gaps
beside it are left out, and the line is cut into stretches for the word-break tests.

How far off is the machine placing? We cannot see the machine's first try for the words a person later
fixed. So the test is indirect: do gaps next to person-checked words measure the same as machine-placed gaps
between the same two signs?

| Person-checked less machine, same two signs | First half | Second half |
|---|---|---|
| Gaps inside words | 0.00 (-0.02 to 0.02), 572 gaps | 0.00, 565 gaps |
| Gaps between words | +0.05 (-0.03 to 0.12), 268 gaps | -0.01 (-0.13 to 0.12), 289 gaps |

- No shift, and the machine's widths are no more spread out than the person-checked ones.
- A weak point: nearly all those word gaps have a person-checked word on one side only. Both sides were
  person-checked for 20 gaps in the first half and 6 in the second.
- The person-checked words are not a fair sample. Many were picked because they were hard.
- Odd values in machine-placed words: about 1 inside gap in 100 measures wider than a full space, and up to
  2 sure spaces in 100 measure under 0.3. The worst are words the map places on top of each other (place 10
  in the list below). So single gaps can be badly wrong, while middles over hundreds of gaps are sound.
- 2 to 3 gaps in 100 could not be measured: one side had no ink where the small letters sit.

Could the typist's space leak into the measured gap? The word boxes and the order of letters came from
the typed copy, so this had to be ruled out. What was done:

- Only ink is measured. The width program never reads a box.
- The unsure-space mark is not in the map at all: its words join them. So the middle size of the unsure
  spaces cannot come from the map's tables. I cannot see the map-maker's tools, so I'm not sure they never
  saw the mark.
- If ink were cut off at box edges, ink would often stop exactly on an edge. It does on 4% of word sides.
  On 21% to 23% of sides the ink runs past its box.
- The map keeps "stray" ink that it gave to no letter. Counting it as ink moves the middle sure space from
  1.57 to 1.51.
- Person-checked ink gives the same widths (table above).

What is not ruled out: ink that the tracing lost everywhere. On the one page I drew from the map, the
machine-traced letters looked more broken up than the hand-traced ones. That would widen every gap a little, all kinds alike. No photograph was used, so the
widths were not checked against the page itself.

## 2. How a gap was measured

- The band. A straight line is fitted through the middles of the small letters (`a o e c i`) of each line
  of text, so slope is allowed for. The band is that line give or take half a small-letter height. Ink above
  or below it does not count. That keeps the tail of `y`, the foot of `q` and the tall signs out of it.
- Main width: the smallest clear run between the two sides, over the rows of the band. In short, the
  closest ink at the same height.
- Two other fair ways: edge to edge inside the band; and closest ink in any direction, all ink counted.
- The crude way, for comparison: edge to edge of all the ink, tails included.
- Unit: the middle height of the small letters in the line (about 22 pixels).
- The same is done between every two signs inside a word. `ch`, `sh` and the like count as one sign.

Middle widths, paragraph text. Ranges are the value give or take 1.96 standard errors, leaving out pages.

| What lies between | Closest at same height | Edge to edge in the band | Closest any direction | Crude |
|---|---|---|---|---|
| Two signs inside a word, first half | 0.23 (0.22 to 0.24) | 0.15 | 0.18 | 0.00 |
| second half | 0.22 | 0.14 | 0.17 | 0.00 |
| Unsure space, first half | 0.77 (0.74 to 0.81) | 0.67 | 0.65 | 0.50 |
| second half | 0.78 (0.74 to 0.82) | 0.67 | 0.65 | 0.50 |
| Sure space, first half | 1.57 (1.50 to 1.63) | 1.46 | 1.42 | 1.32 |
| second half | 1.57 (1.53 to 1.60) | 1.48 | 1.44 | 1.33 |
| Drawing, first half | 8.7 (6.9 to 10.5) | 8.4 | 8.3 | 8.3 |
| second half | 6.5 (4.5 to 8.4) | 6.3 | 6.1 | 6.0 |

Counts: 43,818 inside gaps, 758 unsure, 9,411 sure and 269 drawing gaps in the first half; 38,049, 635,
8,170 and 158 in the second. Some ranges are missing because widths are whole pixels and the middle value
does not move when a page is left out.

## 3. Are there two sizes of gap?

There are two clear sizes and a third between them.

| With the cut-off 0.71 found on the first half | First half | Second half |
|---|---|---|
| Inside gaps at or over it | 3.1% | 2.5% |
| Sure spaces under it | 3.0% | 2.9% |
| Unsure spaces at or over it | 60% | 62% |
| Unsure spaces wider than the middle sure space | 0.9% | 1.8% |
| Unsure spaces narrower than the middle inside gap | 1.5% | 1.3% |

- Unsure spaces are not a mix of the two sizes. They have their own hump at about 0.8 (see the picture).
- Others measured this before us (`SEARCH.md`, section 4). Zhang and Sheng report two sizes at about 0.25 and
  1.47, and that only one unsure space in four is as wide as a word space. Our outer sizes agree. A Czech
  project reports that an unsure space looks like a gap inside a word. Ours do not: they are about three and
  a half times an inside gap. I'm not sure why; their way of measuring may differ.

Can the width be told from the two signs alone? Whether there is a space, yes. How wide it is, no.

| | First half | Second half |
|---|---|---|
| "Space or no space" guessed right from the two signs alone | 94.9% | 94.5% |
| Share of the spread in sure-space widths that the two signs explain | 6% | 7% |
| Share the page explains, after the signs | 14% | 7% |
| Share the line explains, after the signs | 24% | 17% |
| Likeness of one gap to the next gap in the same line (correlation) | 0.30 | 0.22 |

- The first row repeats Feaster's finding that simple rules about the two signs put back over 95% of spaces.
- So there is more than the signs. The writer has a rhythm: tight lines and loose lines, tight pages and
  loose pages.
- Some first signs follow a narrower gap whatever comes before: `k` (about 0.3 narrower), `a` (0.2), `q`
  (0.1). Words starting with `o` follow a wider gap (0.2 wider). That `q` words sit close to whatever comes
  before was reported by others.

## 4. Where the two groups sit

Sure spaces in Currier B. "Less" means the difference of middle widths; below zero is narrower.

| | First half | Second half |
|---|---|---|
| All sure spaces, middle width | 1.55 | 1.59 |
| `y` then `q`, middle width | 1.37 (970 gaps) | 1.44 (989 gaps) |
| less all sure spaces | -0.18 (-0.23 to -0.12) | -0.16 (-0.19 to -0.12) |
| less `q` after other signs | -0.22 (-0.33 to -0.12) | -0.16 (-0.30 to -0.01) |
| less `y` before other signs | -0.27 (-0.35 to -0.19) | -0.25 (-0.31 to -0.18) |
| share under 0.8 wide | 7% | 5% |
| Second group together, less all sure spaces | -0.25 (-0.31 to -0.18) | -0.21 (-0.31 to -0.10) |

The same pair of signs in three places, middle width (number of gaps):

| Pair | Inside a word | At an unsure space | At a sure space |
|---|---|---|---|
| `r` then `a`, first half | 0.56 (157) | 0.84 (77) | 1.33 (214) |
| second half | 0.55 (182) | 0.95 (71) | 1.45 (156) |
| `l` then `k`, first half | 0.37 (332) | 0.78 (57) | 1.10 (60) |
| second half | 0.37 (354) | 0.81 (39) | 1.26 (51) |
| `s` then `a`, first half | 0.50 (127) | 0.80 (16) | 1.48 (33) |
| second half | 0.55 (117) | 1.00 (20) | 1.39 (50) |
| `o` then `l`, first half | 0.31 (849) | 0.65 (23) | 1.20 (26) |
| second half | 0.30 (1,027) | 0.68 (27) | 1.27 (39) |

- Holding the shapes still this way, the answer is plain. The second group's sure spaces are two and a half
  to four times as wide as the same two signs inside a word.
- The second group is narrower than usual mostly because of its second word: words starting with `a`, `k` or
  `l` sit close to whatever comes before. `r` then `a` is no narrower than `a` after other signs (-0.10 and
  +0.08, neither clear of zero).
- `y` then `q` is different: it is narrower than both of its one-sided comparisons, in both halves.
- A figure that takes off both signs' usual widths at once was tried and dropped. It cannot work for `y`
  then `q`: that pair is four in five of all `q` gaps, so it sets the `q` level itself.

The tie by width. Currier B, sure spaces sorted into fifths by width. The tie is in bits.

| Fifth | Width, first half | Tie | `y` then `q`, seen against chance | Width, second half | Tie | `y` then `q` |
|---|---|---|---|---|---|---|
| Narrowest | up to 1.15 | 0.41 | 292 against 158 | up to 1.19 | 0.40 | 258 against 144 |
| 2 | 1.15 to 1.42 | 0.29 | 251 against 153 | 1.19 to 1.48 | 0.28 | 275 against 167 |
| 3 | 1.42 to 1.67 | 0.19 | 210 against 122 | 1.48 to 1.72 | 0.23 | 218 against 135 |
| 4 | 1.67 to 2.00 | 0.13 | 159 against 110 | 1.72 to 2.04 | 0.13 | 146 against 96 |
| Widest | over 2.00 | 0.07 | 90 against 62 | over 2.04 | 0.08 | 99 against 68 |

The tie over the narrower half of the gaps, less the tie over the wider half:

| | First half | Second half |
|---|---|---|
| Currier B, raw width | 0.22 (0.16 to 0.27) | 0.20 (0.15 to 0.24) |
| Currier B, each sign's usual width taken off | 0.11 (0.06 to 0.17) | 0.11 (0.06 to 0.17) |
| Currier B, the page's usual width taken off as well | 0.11 (0.06 to 0.15) | 0.11 (0.06 to 0.16) |
| Currier B, away from line ends and drawings | 0.14 (0.05 to 0.23) | 0.12 (0.05 to 0.19) |
| Currier A, raw width | 0.10 (0.01 to 0.18) | 0.18 (0.08 to 0.28) |
| Currier A, each sign's usual width taken off | 0.07 (-0.01 to 0.16) | 0.13 (0.04 to 0.22) |

- About half of the raw effect is the signs themselves: `q`, `a` and `k` words sit close, and they are also
  the tied words. The other half stays when that is taken off.
- So the tie is a matter of degree. The closer the scribe set two words, the more the first one's end and
  the second one's start go together.
- Even across the widest fifth the tie is not zero, and `y` then `q` is still about one and a half times as
  common as chance.

## 5. Word breaks drawn by measured width

Only stretches of line where every gap could be measured are used, so these are not the whole text. Currier
B; first half, then second half.

| How the breaks are drawn | Signs in a word | Tie | Split words (M6) | Words seen once (M8) |
|---|---|---|---|---|
| Typist, unsure spaces as spaces | 4.65, 4.59 | 0.27, 0.26 | 0.12, 0.13 | 68%, 70% |
| Typist, unsure spaces joined | 5.01, 4.95 | 0.21, 0.22 | 0.05, 0.07 | 73%, 73% |
| Width alone, cut-off 0.6 | 4.21, 4.22 | 0.58, 0.52 | 0.31, 0.32 | 70%, 70% |
| Width alone, cut-off 0.8 | 4.73, 4.66 | 0.44, 0.40 | 0.29, 0.28 | 73%, 72% |
| Width alone, cut-off 1.0 | 5.08, 5.00 | 0.38, 0.36 | 0.23, 0.21 | 76%, 75% |
| Width alone, cut-off 1.2 | 5.68, 5.52 | 0.35, 0.34 | 0.17, 0.12 | 80%, 79% |
| Width alone, cut-off 1.5 | 6.97, 6.70 | 0.34, 0.32 | 0.11, 0.08 | 86%, 84% |

Standard errors: about 0.015 to 0.04 for the tie and 0.015 to 0.06 for split words.

- Width alone draws worse word breaks than the typist. It makes more split words and a stronger tie at
  every cut-off up to 1.2. The reason is noise: about 1 to 2 inside gaps in 100 measure wide, mostly from
  badly placed letters, and each one cuts a word in two.
- So a fairer test was added while exploring: keep the typist's breaks and only join the narrow spaces. It
  is compared with joining the same number of spaces picked at random.

| Currier B: typist's spaces, joined where narrower than | Tie | Tie, same number joined at random | Words seen more than once | The same, joined at random |
|---|---|---|---|---|
| 0.8 (about 8% of spaces) | 0.24, 0.24 | 0.27, 0.26 | 76%, 77% | 75%, 76% |
| 1.0 (about 15%) | 0.22, 0.23 | 0.27, 0.26 | 72%, 74% | 71%, 73% |
| 1.2 (about 27%) | 0.18, 0.20 | 0.27, 0.26 | 64%, 67% | 63%, 66% |
| 1.5 (about 47%) | 0.14, 0.16 | 0.27, 0.25 | 52%, 56% | 51%, 55% |

- Joining narrow spaces takes the tie away much faster than joining at random. That is point 4 of the
  answer again: the tie lives at the narrower spaces.
- But the joined words are no more familiar than words joined at random (one point of difference). If the
  narrow spaces hid whole longer words, we would expect them to turn up again elsewhere. They do not.
- Currier A says the same: joined under 1.0, the tie is 0.10 and 0.11 against 0.13 and 0.15 at random.

Do the split words live at narrow gaps? A "split word" here is two neighbours whose joined spelling is
also a word somewhere in the same half.

| | B first | B second | A first | A second |
|---|---|---|---|---|
| Share of sure spaces that are split words, narrowest fifth | 5.5% | 7.2% | 8.9% | 10.9% |
| the same, widest fifth | 3.0% | 1.9% | 2.7% | 2.9% |
| Share at all sure spaces | 3.7% | 4.3% | 4.6% | 5.2% |
| Share at unsure spaces | 36% | 41% | 30% | 46% |
| Middle width, split words less other sure spaces | -0.14 | -0.22 | -0.29 | -0.37 |

- Yes, they lean to narrow gaps, two to four times as common in the narrowest fifth as in the widest.
- But most of them live at the unsure spaces. At sure spaces, even in the narrowest fifth, at most about 1
  pair in 10 is one.

## 6. Does the scribe squeeze?

Sure spaces, lines of six words or more, each sign's usual width taken off.

| | First half | Second half |
|---|---|---|
| Last gap of the line, less the middle gaps, Currier B | -0.27 (-0.35 to -0.19) | -0.30 (-0.37 to -0.24) |
| the same, Currier A | -0.32 (-0.55 to -0.09) | -0.29 (-0.38 to -0.20) |
| Second-last gap, all text | -0.05 (-0.12 to 0.02) | -0.03 (-0.10 to 0.03) |
| First gap of the line, all text | 0.01 | 0.00 |
| Gap next to a drawing, less all other gaps, all text | -0.14 (-0.24 to -0.04) | -0.17 (-0.23 to -0.12) |
| the same, Currier B alone | +0.02 (-0.18 to 0.23) | -0.17 (-0.29 to -0.05) |
| Gaps inside the last word of a line, less other words | +0.04 | +0.02 |

- Yes, at the line end. The last gap of a line is about a fifth narrower than the rest. Only the last
  gap: the one before it is normal. The signs inside the last word are not squeezed.
- Probably, next to a drawing, by about a tenth. Not steady in Currier B.
- It does not change the findings above. With the last two gaps of every line and all lines with a
  drawing left out, the tie is still stronger at narrower gaps (0.14 and 0.12 in Currier B, both clear of
  zero).
- Whether letters get smaller near a line end was not tested. One letter height is used for a whole line.

## What this changes in `TIE.md`

`TIE.md` itself was not edited. These are the changes it needs.

| Where | It says | It should say |
|---|---|---|
| The answer, point 1 | `y` then `q` "sits at clear spaces" | True, they are full spaces. But they are a little narrower than usual, not wider. |
| The answer, point 2 | The second group "looks like the inside of a word carrying on over a space" | At sure spaces, no: those are real spaces, two and a half to four times the same pair's inside gap. At unsure spaces it may be so. |
| The answer, new point | | The whole tie is stronger where words stand closer, for both groups, sign shapes and page allowed for. |
| How sure, "the second group is word-insides carrying on over narrow gaps" | About 6 in 10 | About 2 in 10 for sure spaces. About 6 in 10 for unsure spaces only. |
| How sure, "several habits, not one" | About 9 in 10 | Unchanged as a count of pairs. But gap width does not split them into two kinds. |
| What would settle it, item 1 | Gap widths: "if the second group sits at narrow gaps and `y` then `q` at wide ones, the two-habit reading is confirmed. If not, it is wrong." | Done. It is not confirmed. Both sit a little narrow. |
| Point 3, the tie needs neighbours on the page | Made while writing | Stronger now: the tie follows how close the pen set the two words. |

What stays as it was: which pairs carry the tie, that it reaches one word only, that it drops at drawings
and line ends, and the picked-against-changed result.

## What others had already found

From `SEARCH.md`. We did not rerun their work.

| Our finding | Already in print? |
|---|---|
| Two clear sizes of gap, about 0.25 and 1.5 | Yes: Zhang and Sheng |
| Unsure spaces are narrower than sure ones, same two signs held | Yes: Rozanova and Temerev; Zhang and Sheng |
| "Space or no space" follows from the two signs about 95% of the time | Yes: Feaster |
| `q` words sit close to what comes before | Yes: incrediblecrab; quimqu reports more `q` where words are close |
| Unsure spaces are a size of their own, three to four times an inside gap | Partly. One project reports them as like inside gaps; ours differ |
| The whole tie falls steadily as the gap widens, signs and page allowed for | Not found in our search. I'm not sure it is new |
| The second group's sure spaces are full spaces | Not found in our search |
| The last gap of a line is squeezed by about a fifth; inside-word gaps are not | Not found in our search. I'm not sure it is new |

## Ten places for a person to check by eye

Picked by fixed rules from machine-placed words on open pages (`src/gaps_plot.py`); the list is also in
`results/gaps_places.txt`. Word numbers are those of the Zandbergen-Landini file with unsure spaces joined.

| | Where | Words | Measured | The question |
|---|---|---|---|---|
| 1 | f108r, line 6, words 8 and 9 | `otedy` `qotey` | 0.44 | A sure space, `y` then `q`, as narrow as an inside gap. Is it really a space? |
| 2 | f112r, line 15, words 3 and 4 | `otedy` `qokeedy` | 0.48 | The same question. |
| 3 | f86v6, line 27, words 3 and 4 | `dal` `kshd` | 0.36 | A sure space of the second group, very narrow. One word or two? |
| 4 | f106v, line 40, words 6 and 7 | `dair` `air` | 0.43 | The same question. |
| 5 | f103r, line 12, words 4 and 5 | `oteey` `qokeolkeedy` | 2.50 | `y` then `q`, very wide. Is the ink of both words all there? |
| 6 | f112v, line 30, word 4 | `sal` `aiin` | 1.51 | An unsure space as wide as a full space. Would you call it sure? |
| 7 | f113v, line 47, word 9 | `qopchedy` `ldy` | 0.21 | An unsure space as narrow as an inside gap. Is there a space at all? |
| 8 | f66r, line 78, word 6 | `cheed` then `y` | 1.50 | Inside a word, yet as wide as a full space. A missed space, or ink the machine lost? |
| 9 | f23r, line 7, words 10 and 11 | `daiin` `alg` | 0.50 | The last gap of a line, squeezed. Is the scribe running out of room? |
| 10 | f86v3, line 31, words 4 and 5 | `otchedy` `qokal` | -18.8 | The map puts these two words on top of each other. Has the machine misplaced one? |

Places 1 to 4 matter most. If those gaps are real and narrow, some sure spaces are doubtful after all. If
they are the machine's mistakes, the sure spaces are even cleaner than we report.

### What one person said

One person, not an expert, looked at photos of five of these places, without being told the typist's choice or the width.
They said: place 1, two words; place 2, two words; place 4, one word; place 6, two words; place 7, one word. So they agreed
with the ink where the typist was unsure (6 and 7), and with the typist on both `y` then `q` places. At place 4 they saw one word
where the typist put a space. Five odd places picked on purpose prove nothing, but they are worth a fairer test.

## What failed or is weak

- Claim 7, on its last part, in Currier A.
- No photograph was used. Every width rests on the map's traced ink.
- Only 385 words were checked by a person, and almost no gap has a person-checked word on both sides.
- One word in six is missing from the map, so the word-break tests use stretches of lines, not whole lines.
- Word breaks by width alone could not be tested fairly: a few badly placed letters swamp them.
- The "joined at random" comparison is one random draw for each cut-off, not many.
- Currier A has fewer gaps and wider ranges; its second group has under ten sure spaces for each pair in the
  second half.
- Width shows that the scribe left a gap. It cannot show that what stands between two gaps is a unit of
  meaning.

## What was tried, counted

| What | Count |
|---|---|
| Rows added to `TRIED.csv` for this follow-up | 26 |
| Ways of measuring a width | 6: one main, two fair checks, one crude, two side checks |
| Gaps measured, paragraph text | about 82,000 inside words, 1,400 unsure, 17,600 sure, 430 at drawings |
| Cut-offs tried for word breaks | 9 by width alone, 2 more with the second way of measuring, 5 joining narrow spaces, 5 joining at random |
| Tools dropped after they failed a check | 3: a spread sum, the "both signs at once" figure, word breaks by width alone |
| Claims written before the second half | 9: 8 held, 1 did not |
| Times the second half was measured | 1 |
| Times the held-back leaves were loaded | 0 |

## Files

| File | What it is |
|---|---|
| `src/gaps.py` | Measures every gap from the traced ink, one page at a time |
| `src/gaps_explore.py` | All the tables above, for each half |
| `src/gaps_plot.py` | The picture, the small table and the list of places |
| `results/gaps_explore.json`, `results/gaps_check.json` | Every number, first and second half |
| `results/gaps_table.csv` | One measured width for each gap between words: page, word ids, width. Credit in its first line |
| `results/gaps_places.txt` | The ten places |
| `results/gaps.png` | The picture |

![Gap widths by kind, and the tie by gap width](results/gaps.png)

How to read the picture. Left: how wide the gaps are, for the three kinds of gap; the marks under the axis
are the middle widths in each half. Right: the tie across sure spaces in Currier B, from the narrowest fifth
of gaps to the widest; circles are the first half, squares the second; hollow marks have each sign's and each
page's usual width taken off first.
