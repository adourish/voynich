<!-- reader opus-5.5; first text shown: X -->

X is the original, with probability 0.85.

I counted these by reading, not by running a program. Treat the counts as rough, but every example below is quoted exactly from the text.

## 1. Patterns in both

1. The first word of a paragraph nearly always begins with `v`, `h`, `z` or `m`.
2. Words that begin with `wb` are very common (`wbzEEsr`, `wbzIFn`, `wbhEsr`).
3. Most words end in `r`, `n`, `A`, `g` or `IC`. The sign `C` almost only appears at the end of a word.
4. `E` and `F` come in runs (`EE`, `EEE`, `FF`, `FFF`). `IFFn` and `IFFFn` are frequent endings.
5. Lines after the first in a paragraph often begin with `r`, `s`, `i` or `d`.
6. A small set of words covers much of the text: `dEsr`, `eEsr`, `bzEEr`, `wbzIFn`, `IFFn`, `bA`.
7. Sheet 8 ends with a column of one- or two-word lines.
8. From sheet 6 on, many paragraphs are made of shorter lines.

## 2. Differences

1. **Words starting `vw` or `hw`.** Y has far more; X has about none.
   - Y sheet 1 has `vwbzIFn`, `hwbvdr` and `hwbzIA`. Y sheet 5 has `vwbzIFn ddr`. Y sheet 15 has `vwbzEEEr`.
2. **The first word of a non-first line is `r`, `i` or `s` followed by `wb`.** Y has more; X has about none.
   - Y sheet 2 has `rwbzIA`, Y sheet 4 has `swbsIA`, and Y sheet 6 has `iwbhEsIA` and `iwbmdsr`.
3. **`w` anywhere except at the start of a word.** Y has more.
   - Y sheet 2 has `wbhEEw`, Y sheet 4 has `bsEwwr` and `wwzEsr`, and Y sheet 14 has `rzEwEbi`.
4. **Words starting with `v` that are not the first word of a line.** Y has more.
   - Y sheet 1 has `vzIA vgdEEsr vzwA` and `vibsIFFFn`. Y sheet 7 has `wbvIFFn vbgeiEfr`.
   - X has only a few, such as sheet 1 `vdEb AbA`.
5. **Paragraph-opening words from X turn up in the middle of lines in Y.** Only Y does this.
   - `hdEbAeb` opens a paragraph in X sheet 1 and sits mid-line in Y sheet 12.
   - `vrdbAr` opens a paragraph in X sheet 3 and sits mid-line in Y sheet 8.
   - `zdEbIzIA` opens a paragraph in X sheet 2 and sits mid-line in Y sheet 14. `vbAIFFFsr` opens one in X sheet 15 and sits mid-line in Y sheet 1.
6. **Words starting with `i` that are not the first word of a line.** Y has more. In X, `i` words sit almost only at the start of a line.
   - Y sheet 2 has `iIg dEbsr iIg`, Y sheet 1 has `vsIA iIA AeEsr`, and Y sheet 9 has `bgeEEsr iIFFn`.
7. **Words starting with `r` in the middle of a line, on sheets 1–12.** Y has more.
   - Y sheet 1 has `rzIFn`, `rzer` and `rzbg`, and Y sheet 5 has `IFFn rzEn`.
8. **Neighbouring words that differ only in their last sign.** Y has more.
   - Y sheet 7 has `eEmIFFn eEmIFFd`, Y sheet 11 has `IhIA IhId`, and Y sheet 8 has `qbghesr qbghess`. Y sheet 15 has `ybtcr ywtcr`.
9. **A paragraph whose first two words are the same.** Y has three; X has none.
   - Y sheet 1 opens with `eEbi eEbi`, Y sheet 6 with `zEb zEb`, and Y sheet 7 with `vdEIg vdEIg`.
10. **The same long common word two or more times in a row.** X has more.
    - X sheet 8 has `wbzEsr wbzEsr wbzEsr wbzEsr`, X sheet 14 has `rhIFFn rhIFFn rhIFFn rhIFFn`, and X sheet 3 has `wbzEEr wbzEEr wbzEEsr`.
11. **Words starting `rh` are bunched on sheets 14–15.** X is bunched; Y is spread out.
    - X sheet 14 has many `rhIFFn`, and X sheet 15 has `rhIFFn bhIg rhIA IFFn rhIFFFg`.
    - Y sheet 14 has only a few, such as `rhIiIg` and `rhdEsr`, while Y sheet 1 already has `rhIC` and `rhEsr`.
12. **Words starting `wbzEE` are much more common on sheets 3–4 than on sheet 13.** The gap is large in X and smaller in Y.
    - X sheet 4 has `wbzEEsr wbzEEsr wbzEEsr wbhEr`, while X sheet 13 has `esIFA wbvdEEsr sIg`.
13. **Words containing `tc`.** Y has about ten; X has none that I found.
    - Y sheet 2 has `vdtcr`, Y sheet 4 has `djcr wbzEr`, and Y sheet 6 has `ybtcr`.
14. **Words containing `qc`.** Y has more; X has one (sheet 13 `eqcr`).
    - Y sheet 4 has `qcbmr` twice and `qcbmbg`, Y sheet 2 has `qcr`, and Y sheet 12 has `qcEr`.
15. **Words ending in a capital `H`, outside sheet 14.** X has none; its two are on sheet 14 (`dEbzIFFH`, `sIFFAIFFH`).
    - Y sheet 4 has `sIFFAIFFH`, and Y sheet 7 has `vdEbsIAIFFH` and `vdrbsIAIFiH`.
16. **On sheet 8, paragraph 2, line-final words end the same way as the line above (in `sr`).** X has more.
    - X has `gsr`, `bgsr`, `sIAsIAsr`, `zbgsr`, `AeEsr` and `bgsr` down the right edge. Y's lines in the same place end in mixed ways.

## 3. Which is the original?

X, with probability 0.85. Three things decided it:

1. X keeps strict rules about where a sign may sit: `i`, `r` and `v` start lines or paragraphs, and `w` only starts a word. Y breaks these rules often (differences 1–4, 6 and 7). This is what you would expect from a program that learned which signs follow which, without knowing where in the line they belong.
2. Y uses X's rare paragraph-opening words in the middle of lines (difference 5). Y also has typical machine-made repeats: a word copied with only its last sign changed, and a paragraph that opens with the same word twice (differences 8 and 9).
3. X has habits specific to each sheet, such as `rh` words on sheets 14–15, `wbzEE` words on sheets 3–4 and matching line endings on sheet 8. Y flattens these out (differences 11, 12, 15 and 16).

## 4. Memory check

Partly. The overall shape looks like a transcription of the Voynich manuscript, written in EVA (the European Voynich Alphabet, a standard way of typing it out), then re-lettered. For example, the very common `wbzEEsr` has the same shape as the common Voynich word `qokeedy`.

I'm not sure which pages these are, and I don't recognise either text as a particular passage. I did not try to decode anything.