# What is already known

Looked up on 24 December 2026. **Read** says how much of each source was read, so you know how far to trust
the line. "arXiv" papers are drafts put online by their authors; most have not been checked by other experts yet.

## 1. The short version

- Nobody has read it. No claimed solution has been accepted.
- The text is far more predictable, letter by letter, than any known language.
- A plain letter-for-letter code of a European language is ruled out.
- Copy-and-change nonsense fits many of the facts. So do some complicated codes.
- **No program made so far fits everything.** The hardest facts are about the joins between words.

## 2. Has someone already done our plan? Mostly, yes

| Work | What it did | Read |
|---|---|---|
| [Zhang and Sheng, Oct-Nov 2026](https://arxiv.org/abs/2610.34499) | Fitted nonsense makers and ciphers with equal effort, judged them on numbers not used in the fitting, and tested solvers on known codes first. Found "little trace of language", but **could not settle it**. A two-key code that mixes whole words and letters stays possible for Arabic and Hebrew. | About two thirds: sections 1 to 5, part of 6, 7 to 10 and the limits |
| [Schwartz, Oct 2026](https://bootloops.ai/voynich.pdf) | Fitted 130 "readings" in 18 languages on half of each scribe's pages and scored them on the other half. None held up where the test had power. It has no power for Naibbe-type codes. The author calls it preliminary. | About a third: opening, section 5.4 on, conclusions |
| [Rozanova and Temerev, Aug 2026](https://arxiv.org/abs/2608.17096) | Tested whether signs are letters, words are words and spaces are spaces. Answer: do not assume any of these. Ran one cipher and one nonsense maker through the same tests. | About two thirds: methods, two result sections, discussion |
| [Kummervold, Dec 2026](https://arxiv.org/abs/2612.17262) | Kept 125 of 226 pages shut until the end. Says the text is made by eye to fit the page, and starts afresh at every line. | Summary and a few passages |
| [Chunaev, Dec 2026](https://arxiv.org/abs/2612.21159) | Edited copies of nearby words are far more common than in 11 languages. The Naibbe cipher shows this too. | Summary |
| [Parisel, Mar-Jun 2026](https://arxiv.org/abs/2604.19762) | Neither a word-part maker nor a card-and-table maker passes four tests at once. | Summary |
| [A "statistical Turing test", May 2026](https://doi.org/10.21203/rs.3.rs-9755825/v1) | 18 text makers, 8 tests. None passed all eight. | Summary |

**What would still be new.** Those studies agree that the open puzzle is the join between words (section 3,
last three rows). Zhang and Sheng put spaces in by rule, but only in *nonsense* texts. We found no one who tried
the same rule on a *cipher* and on nonsense side by side. That is step 5 of `PLAN.md`. A later, deeper
search found that most of this had been done: see `SEARCH.md`.

## 3. The strongest findings about the text

| Finding | Number | Source and how much was read |
|---|---|---|
| Letters are very predictable ("h2": how unsure you are of the next letter, in bits; lower is easier) | 2.11, against 2.77 to 6.14 in 311 Wikipedia languages | [Lindemann and Bowern 2020](https://arxiv.org/abs/2010.14697): the parts on entropy and the tables |
| Word counts follow the usual language curve (Zipf's law: a few words are very common, most are rare). Nonsense can do this too. | - | [Reddy and Knight 2011](https://aclanthology.org/W11-1511.pdf): opening and word-order section; [Gaskell and Bowern 2022](https://ceur-ws.org/Vol-3313/paper4.pdf): summary |
| A word tells you almost nothing about the next word | under 1% of the uncertainty, against 2 to 10% in normal texts | Rozanova and Temerev, above |
| Words repeat straight after each other, and many neighbours differ by one sign | repeats above all 64 invented-script language texts tested | Zhang and Sheng, above |
| Word pairs that share a line come back elsewhere only weakly | 0.071; the weakest of 28 real texts scored 0.139 | Zhang and Sheng, above |
| Signs prefer places in the line, and the line acts as a unit | - | Currier 1976, as reported by the papers above; not read |
| Two "languages", A and B (two styles, not real languages) | told apart on unseen pages 89% of the time | [Parisel 2026](https://arxiv.org/abs/2604.25979): summary. One paper [disagrees](https://doi.org/10.1080/01611194.2024.2414128): summary |
| Five scribes, from the handwriting | - | [Davis 2020](https://doi.org/10.1353/mns.2020.0011): start of summary. [Backed by a computer test on three of them](https://ceur-ws.org/Vol-3313/paper5.pdf): summary. Timm argues for one scribe: second-hand |
| Word choice follows scribe and picture subject together | - | [Sterneck and others 2021](https://arxiv.org/abs/2107.02858): summary |
| The skin was made 1404 to 1438 (95% sure) | - | [voynich.nu](https://www.voynich.nu/extra/carbon.html): opening |
| **The last sign of a word is tied to the first sign of the next** | 0.20 bits; up to 0.144 in 29 real texts | Zhang and Sheng; Rozanova and Temerev |
| **That tie stops at the end of the line.** In prose cut into the book's lines it carries on. In verse kept in its own lines it stops too | about 0 | Zhang and Sheng; [Jäger 2026](https://doi.org/10.5281/zenodo.24963905) |
| **The two signs around a gap nearly tell you if there is a space** | 73% of the uncertainty gone, against 21 to 47% in real texts | Zhang and Sheng |

## 4. The main ideas, for and against

**A real language, written plainly**
- For: word counts look normal; words cluster by topic
  ([Montemurro and Zanette 2013](https://doi.org/10.1371/journal.pone.0066344): summary and introduction).
- Against: letters far too predictable, almost no word order. 64 real texts in invented scripts all sat far away.

**A cipher of a language**
- For: turning one letter into several signs lowers the letter figure to the right level
  ([Bowern and Gaskell 2022](https://ceur-ws.org/Vol-3313/paper6.pdf): first pages). The hand-made
  [Naibbe cipher](https://github.com/greshko/naibbe-cipher) (November 2025: project page only, the
  [paper](https://doi.org/10.1080/01611194.2025.2566408) was blocked) turns Latin and Italian into very
  Voynich-like text that can still be read back. A [September 2026 paper](https://doi.org/10.1080/01611194.2026.2697318)
  also says a many-signs-per-letter code of Latin fits closely (a forum's copy of the summary only).
- Against: Naibbe text has almost no tie between neighbouring words (0.006 to 0.009 bits against 0.197) and too few
  one-off words. Its maker does not claim it is the real method. Solvers that read test ciphers find nothing here.

**Nonsense made by copying and changing earlier words** ("self-citation")
- For: [Timm 2014](https://arxiv.org/abs/1407.6639) (first page) and
  [Timm and Schinner 2019](https://doi.org/10.1080/01611194.2019.1596999) (summary) explain the near-twin words, and
  the slow drift through the book. In Zhang and Sheng's test it beat every one-key cipher.
- Against: does not give the ties between words, the spaces, or enough one-off words.

**Nonsense made with a table and a card with holes** ("grille")
- For: quick, and copies the word-length and word-count patterns
  ([Rugg and Taylor 2016](https://doi.org/10.1080/01611194.2016.1206753): summary).
- Against: in 2026 tests it did worse than copying. The card device is from the 1500s, later than the skin.

**Nonsense made up by feel**
- For: 42 volunteers writing gibberish matched most measures (Gaskell and Bowern 2022, above).
- Against: those samples were short, so the book-wide patterns were not tested.

## 5. Why past "solutions" failed

Many readings have been claimed since 1921. None has been accepted.

**The shared mistake:** too much freedom, no unseen pages, and no check on whether the method also "reads" nonsense.

## 6. The text copies

All use EVA, an alphabet that gives each pen shape a Latin letter. It is not a guess at the sound.

| Copy | Notes |
|---|---|
| Zandbergen-Landini (ZL 3b, May 2025) | Most complete; marks unsure spaces. **Our main copy.** |
| Takahashi (IT 2a) | Older full copy; used for the published letter figure. **Our second copy.** |
| Reference (RF), Claston's v101 (GC), Currier (CD), First Study Group (FG) | Also at [voynich.nu](https://www.voynich.nu/transcr.html). Not downloaded. v101 splits signs differently, so it is a good later check. |

Terms: the site offers the transliterations under [Creative Commons CC0](https://www.voynich.nu/roadmap.html),
meaning free for any use. It asks for a mention as good manners.
