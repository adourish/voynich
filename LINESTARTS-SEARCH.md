# Has anyone already seen that lines avoid the first sign of the line above?

Searched on 24 December 2026. No decoding was tried. No typed copy of the book was opened, and no results file was
changed.

## The short answer

**Already known.** It was described on the Voynich Ninja forum on 8 August 2024. At least five projects then
measured it between November and December 2026, in both Currier languages.

They also checked most of what we checked: it reaches one line only, it sits in the first sign only, and it is not in
ordinary text. So we should stop calling it new. Our result is one more repeat of a known finding.

We found no sign that ordinary medieval scribes or poets do this. The best measurement, on real manuscripts with their
own line breaks, comes out at chance. One exception matters: a household account does it as strongly as the Voynich,
only because of how its entries are laid out.

Nearly all the counts are drafts or personal code pages, often written with AI help. Most use the same few typed
copies of one book, so their agreement is weaker than it looks.

## How to read this

"Read" means we opened the source and read the part that matters. "Second-hand" means another page reports it.
"Snippet" means we saw only a search result. We did not rerun anyone's numbers.

"Share of chance" means how often neighbouring lines start alike, divided by how often luck would do it. 1 is
luck. 0.5 is half as often as luck. Ours is about 0.57 (A) and 0.79 (B) on the first half, 0.27 and 0.60 on the second.

## Who found it, and when

| When | Who | What they measured | What they suggest | Seen |
|---|---|---|---|---|
| 8 August 2024 | [tavie, forum summary of a Voynich Day talk](https://www.voynich.ninja/thread-4343.html), "Vertical Impact Effect" | Lines starting with `o` under `o` are very rare in Currier A herbal pages: 1 found, over 40 expected. `q` under `q` is rare for two scribes. `o` then `q`, and `q` then `ch` or `sh`, are too common. `s` under `s` is not avoided. | Asks if scribes dislike repeating a sign just below itself. Leaves it open. | First post read |
| 24 November 2026 | [glenviddich, study 4](https://github.com/glenviddich/voynich-analyse/tree/HEAD/studies/04-line-initial-glyphs) | 0.38 in A, 0.59 in B. First sign only. Not caused by drawings or place in the paragraph. Also a soft order: `d` or `o`, then `q`, then `y`, `ch` or `sh`. | A writing rhythm or a procedure that moves on each line. Not decided. | Read |
| 7 December 2026 | [Flo's Lobster](https://github.com/lobsterflo/voynich-manuscript/pull/8) | 0.45 in A (51 pairs, 113 expected), 0.61 in B (100, 164 expected). Same in four typed copies. One line deep. Rules were fixed before the count. | A choice made while writing, with the page in view. Habit or information: not decided. | Report read |
| 14 December 2026 | [Kummervold, draft, version 2](https://arxiv.org/abs/2612.17262) | A line starting `qo` cuts `qo` on the next line from 19.8% to 6.3%. None of 198 comparison texts is as extreme. | One of several habits tied to page layout. | Relevant parts read |
| 15 December 2026 | [Jeffares, draft](https://doi.org/10.5281/zenodo.25258491) | 7.1% against 13.8% expected. | Put into his text maker as a rule. | Figure second-hand, from [this discussion](https://github.com/alxbouchard/voynich-research/issues/32); only the summary page opened |
| 20 to 21 December 2026 | [coforfe](https://github.com/coforfe/voynich-decipherment-tests), tests 39 and 47 to 76 | 6.0% against 14.3% in A, 9.8% against 15.7% in B. Tie of 0.16 and 0.09 bits. Stops at each paragraph. | A rule of the margin, shared by the scribes, not a hidden message. | Read |

The last project first called it new, then corrected itself and credited the 2024 post. We are in the same position.

Smaller mentions:

- [A forum post of 1 July 2026](https://www.voynich.ninja/thread-5864.html) lists the effect as something people there
  already know. Read.
- [A forum post of 1 October 2026](https://www.voynich.ninja/thread-6139.html) credits tavie and MarcoP. It adds that
  `d`, `q` and `y` follow each other in one direction 63% of the time. First post read.
- [quimqu's text maker](https://github.com/quimqu/voynich-scribe) has "avoids the first glyph of the line above" as
  one of its rules. Read.
- A claim on X, dated 1 September 2026, said 9 to 13 times rarer than luck.
  [A recount](https://github.com/alxbouchard/voynich-research/issues/32) (20 December) got about 1.6 times. Second-hand.
- Casey Handmer's project is reported to find 0.54 on pages kept aside. Second-hand; his page did not show it to us.

**Who came closest:** tavie for the finding itself, Flo's Lobster for a test most like ours. The same researcher gave
a talk, "Method to the Madness: Hidden Vertical Patterns in the Voynich Manuscript", at the
[University of Malta conference](https://www.um.edu.mt/events/voynich2026/programme/) on 9 December 2026. We saw only
the title.

### Was it known before 2024?

We found nothing earlier that says it. On the 2024 thread, Emma May Smith is quoted as saying she had never seen it
discussed. Another member there remembers an older thread about the order of first signs, but could not find it.

Near misses:

| Source | What it covers | This pattern? |
|---|---|---|
| [Currier 1976](https://www.voynich.nu/extra/curr_main.html) | Lines act as units; line starts use different signs | No. Read through a summary tool. |
| Pelling, [2010](https://ciphermysteries.com/2010/03/20/voynich-cipher-crib-thoughts) and [2013](https://ciphermysteries.com/2013/03/09/this-week-a-talk-at-stanford-on-the-voynich-manuscript) | Suggests a "vertical key" in the first signs of lines | No rate for neighbouring lines. Summary tool. |
| [Timm 2014](https://arxiv.org/abs/1407.6639) | Words copied from nearby lines | We searched the text and did not find it. Copying predicts the opposite. |
| [Smith, 17 January 2017](https://agnosticvoynich.wordpress.com/2017/01/17/word-position-in-quire-20/) | Line starts, with Pelling explaining vertical keys in the comments | No |
| [Anton, 28 March 2021](https://www.voynich.ninja/thread-3515.html) | Lost word order. Later posts give an order for first signs: `k y d ch o q s sh` | Close, but not avoidance. First post read; the order is second-hand. |
| [Feaster 2020](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/), [2021](https://griffonagedotcom.wordpress.com/2021/08/18/rightward-and-downward-in-the-voynich-manuscript/) and [2022](https://ceur-ws.org/Vol-3313/paper12.pdf) | Drift along lines and down paragraphs; likeness between stacked words | Not found by word search |
| [Zhang and Sheng](https://arxiv.org/abs/2610.34499), [Parisel](https://arxiv.org/abs/2509.10573) | Line starts in general; reading direction | Not found by word search |
| [Ryan Allen's tests](https://ryanallen.com/voynich/evidence.html) | Letters down the margin, and whether two lines open with the same word | Not this test. Nearest is whole words: 0 to 0.7%, about what luck gives. |

## Is it normal in other old books?

No, on the evidence we found.

| Text | Lines starting alike | Seen |
|---|---|---|
| 21 folders of Latin manuscripts, 12th to 16th century, real lines | 6.2% against 5.6% by luck | [coforfe, test 62](https://github.com/coforfe/voynich-decipherment-tests/blob/HEAD/informe_voynich.md), read |
| Dante, in verse lines | 5.6% against 8.0%: a mild avoidance | Same |
| Nibelungenlied, German verse | 19.5% against 18.9% | Same |
| Troubadour songs | 10.3% against 10.4% | Same |
| Many recipe books, letters and Latin manuscripts | Middle value 1.02 of chance; the Voynich 0.46 to 0.81 | [glenviddich, study 16](https://github.com/glenviddich/voynich-analyse/tree/HEAD/studies/16-real-manuscript-baselines), 22 December 2026, read |
| **14th-century household accounts** | **0.51 of chance**, as strong as the Voynich | Same |
| 83 Latin manuscripts | Slightly more alike than luck | Kummervold, read |

The accounts do it because a line of text and a line with a sum take turns. Without the short lines the figure is 0.80.

We found no rule telling medieval scribes or poets to avoid it. Two related ideas exist, neither with a rate:

- Copyists can lose their place when two lines start alike.
  [Thaisen's 2012 summary](https://manuscriptevidence.org/wpme/abstracts/thaisen-2012-congress/) says English scribes
  kept the original spelling at line starts, perhaps to avoid this. It does not say they changed how lines start.
- Modern typesetting advice warns against neighbouring lines that start with the same word or letters
  ([a typesetting package's guide](https://ctan.csail.mit.edu/macros/latex/contrib/impnattypo/impnattypo.pdf)).

Poets often do the reverse on purpose, starting several lines alike for effect.

## Dull explanations to rule out

The likeliest come first. Most have been tested by others, but not all by us.

1. **Lines of two kinds taking turns**, as in the accounts. Rerun ours without the short last lines of paragraphs.
   Study 16 did much the same: scribes 1 and 2 stayed at 0.50 and 0.59, but scribe 3 rose to 0.81.
2. **A few signs doing all the work.** `o` and `q` hardly ever repeat; `s` shows no avoidance. Give our figure sign by
   sign, and again without `q`. It may be a rule about `q` and `o`, not a general habit.
3. **Paragraph first lines.** They start with special tall signs. Leave them out and shuffle only inside a paragraph.
   Others did, and the effect stayed.
4. **Lines that break only between words.** Neighbouring words tend to differ a little anyway. In French and Latin this
   gives 0.87 to 0.94, so it explains only a small part.
5. **An extra sign put in front of the first word.** About one line in five may have one. Study 4 found the avoidance in
   the *other* lines, but its own check on that was too weak to settle it.
6. **One part of the book.** It is weak in the star pages: 0.78 in one count, near luck in another. "Both Currier
   languages" is true, but "all through the book" is too strong.
7. **How the copy was typed**, such as `ch` as one sign or two. Tested by others; little change.

Copying from the line above is not a dull explanation. It pushes the other way: a copying program tested by
[Flo's Lobster](https://github.com/lobsterflo/voynich-manuscript/pull/14) (16 December) repeats the sign above about 1.6
times as often as luck. In Kummervold's test, Timm and Schinner's sample also repeats too often.

On "one line only": two sources see lines two apart starting alike *more* than luck. Flo's Lobster shows that
avoiding the line above makes this happen by itself. So it is not a second pattern.

## What this changes for us

These are suggestions. We did not edit the other files.

- `IDEAS.md` says "one thing new turned up", and its last table says "not found, and not searched for". Both should now
  say: known since August 2024, repeated here.
- "A habit of the eye" is a fair guess, already made in 2024 and still not shown. The one-way order (`o` then `q` is
  common, `q` then `o` is not) does not fit a plain wish to avoid repeats. Look at that before claiming a cause.
- We did not find our planted margin text, used for scale, elsewhere in this exact form. coforfe ran a close cousin, a
  planted acrostic (a message spelt in first letters), and reached the same reading: the book has a third to a
  fifth of its strength.

## What we could not open

- Most replies in the 2024 thread, including tavie's spreadsheet. The forum hides them unless you log in. We did not.
  An earlier mention could be there.
- The 2026 Malta talk: title only.
- Jeffares's full draft, and Vogt's 2012 paper on the line as a unit. We did not reach either file.
- The X posts, and Handmer's list of experiments.
- Schinner's 2007 paper and the old mailing list were not checked for this.

## A note on the held-back leaves

We copied no text of the book here and named no page. The public counts above mostly cover the whole book, held-back
leaves included, and some pages we opened print short examples from named pages.
