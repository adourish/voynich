<!-- reader gpt-5; first text shown: Y -->

1) PATTERNS IN BOTH
- A high share of words end with the four-letter suffix “EEsr” (e.g., wbzEEsr, gzEEsr, bzEEsr) and with “EEr”.
- The digram “wbz-” is a very common word-beginning; many lines contain several wbz* words.
- Paragraphs start with “*”, and both texts have the same paragraphing and line/word counts.
- Short function-like tokens recur: IA, IC, AIC, IFFn, IFn, etc.
- Immediate repetitions (the same word appearing twice in a row) occur occasionally.
- Many lines end in “sr” or “r”.
- “rh-” initial words (e.g., rhIFFn, rhEEr) appear throughout both texts.
- Sheets show internal motif reuse (e.g., a word pattern dominating a run of lines).

2) DIFFERENCES
1. Claim: The exact word “wbzEEsr” occurs more frequently (absolute count).
   More in: X
   Examples:
   - X, sheet 4: “seEbg wbzEEsr wbzEEsr dEr wbzEEsr wbzEsr eEtr gzEsr wbhEEsr bhIC”
   - X, sheet 4: “sIFn eEsIFn wbzEsIA bgzEEsr wbzEEsr eEsr dEsIA dEsr bhEEsr wbzIC”
   - Y, sheet 5: “… dEsrwbzIC wbzIC … wbzEEsr wbzEEsIC …” (present but less frequent overall)

2. Claim: The exact word “wbzEEr” occurs more frequently (absolute count).
   More in: X
   Examples:
   - X, sheet 11: “wbzEEr gdEtEsr wbzIgr ibgzIFFn dtr wbzIFFn”
   - X, sheet 4 (large block): “… eEr wbg dEEzEEr gdl … wbzEEr … wbzEEr …”
   - Y, sheet 2: “sgeEsr wbzdsr wbzEEr wbIdsr …”

3. Claim: Lines containing at least one immediate duplicate word token (word i == word i+1) are more numerous.
   More in: X
   Examples (duplicates shown):
   - X, sheet 4: “seEbg wbzEEsr wbzEEsr dEr …”
   - X, sheet 10: “wbzEEsr wbzEEsr wbhIFn ibg dEsr …”
   - Y, sheet 4: “… bzEeri bzEeri reEsIFFn …” (occurs, but fewer such lines overall)

4. Claim: Lines that contain 5 or more tokens beginning with the prefix “wb” are more numerous.
   More in: X
   Examples:
   - X, sheet 10: “wbhEEsr wbzdEr wbhr geEr wbzIFn eEr wbAdEsr” and the next lines include many more wbz*; several lines in this paragraph exceed 5 wb* tokens.
   - X, sheet 4 (block) has many lines densely packed with wbzEEsr / wbzEEr / wbzEsr.
   - Y, sheet 4 has wbz* bursts, but long runs with ≥5 wb* per line are rarer.

5. Claim: Words starting with “rh” (e.g., rhIFFn, rhEEr, rhIA, rhdsr) are more frequent (absolute count).
   More in: X
   Examples:
   - X, sheet 15 (multiple lines): “… rhIA … rhEEr … rhIFFn … rhIA … rhEEr …”
   - X, sheet 14: “rhIFFn rhIFFn rhIFFn rhIFFn … rhIC … rhEEEr …”
   - Y, sheet 1: “rhIC” appears, and Y has scattered rh*, but the density in X (sheets 14–15) is much higher.

6. Claim: One-word lines (exactly one token on the line) occur more often.
   More in: X
   Examples:
   - X, sheet 8, the final block includes several single-word lines such as “rdhr”, “iIFnb”, “iIgsr”, “sIFnr”.
   - X, sheet 7: “bAbA” and similar very short lines occur within compact lists.
   - Y, sheet 8 has a brief list too (“IFFn”, “rbzr”), but fewer one-word lines overall.

7. Claim: Words containing the substring “ww” (double w) occur more often.
   More in: Y
   Examples:
   - Y, sheet 4: “… wwzEsr wwzEsr …”
   - Y, sheet 15: “… wwgr …”
   - In X, such “ww” internal bigrams are rare to absent.

8. Claim: Words starting with the letter “y” occur more often.
   More in: Y
   Examples:
   - Y, sheet 4: “ybtcr …”
   - Y, sheet 5: “ybtcr ywtcr …”
   - X: “y*” starts are scarce; the closest frequent starts in X are “wb”, “rh”, “vb”, etc.

9. Claim: Tokens containing the substring “IAIA” (four-letter run) occur more often.
   More in: Y
   Examples:
   - Y, sheet 15: “… iIAIA Ig …”
   - Y, sheet 13: “… hIAIA bhEsr …”
   - X: instances of exactly “IAIA” inside a single token are uncommon.

10. Claim: Entire lines that are dominated by the alternation of “wbzEEsr” and “wbzEEr” (each appearing at least twice in the same line) are more numerous.
    More in: X
    Examples:
    - X, sheet 4 (central block): lines where wbzEEsr and wbzEEr both recur multiple times in the same line (e.g., “wbzEEsr … wbzEEr … wbzEEsr … wbzEEr …”).
    - X, sheet 10: repeated wbzEEsr and wbzEEr within single lines of the opening paragraph.
    - Y has mixed runs, but fewer lines where both forms recur ≥2 times together.

11. Claim: The single-letter word “g” appears more often.
    More in: Y
    Examples:
    - Y, sheet 1: “… g uBcbg …”
    - Y, sheet 5: multiple lines have a standalone “g” among other short tokens (e.g., “… wbg dg Ig …”).
    - In X, standalone “g” is less common; short-letter words there more often include “A”, “IA”, “IC”.

12. Claim: Words beginning with “qc” or “qb” (q-initial clusters) are more frequent.
    More in: Y
    Examples:
    - Y, sheet 4: “qcbmr Abi”, later “qcbmbg”
    - Y, sheet 10: “qbghesr qbghess”
    - X has far fewer q-initial tokens; e.g., X, sheet 13: “eqcr” appears, but q* starts are sparse overall.

13. Claim: Words ending with the literal letter “q” (e.g., “IFFFq”) appear more often.
    More in: Y
    Examples:
    - Y, sheet 1: “… IFFFq zIFA …”
    - Y, sheet 10: none in the cited block, but “IFFFq” is present in Y; in X this tail “q” form is not observed.

14. Claim: Lines with three or more occurrences of tokens matching the regex ^[b|g|w]zEEsr$ (e.g., bzEEsr, gzEEsr; not counting wbzEEsr) are more numerous.
    More in: X
    Examples:
    - X, sheet 4: lines include “gzEEsr … bzEEsr … gzEEsr …” alongside the pervasive wbzEEsr.
    - X, sheet 11: “gzEEsr” and “bzEEsr” recur in the same lines (e.g., “… gzEsr … gzEEsr …”).
    - Y: these forms occur but not clustered as densely in one line.

15. Claim: Lines whose last word is exactly “wbzEEsr” occur more often.
    More in: X
    Examples:
    - X, sheet 10: several lines in the first paragraph end with “wbzEEsr”.
    - X, sheet 4 (block): multiple lines end with wbzEEsr or wbzEEr; end-of-line wbzEEsr is frequent.
    - Y: line-final wbzEEsr exists but is rarer.

16. Claim: Lines with ≥2 rh-initial tokens (e.g., rhEEr, rhIFFn, rhIA) occur more often.
    More in: X
    Examples:
    - X, sheet 15: “rhIA rhEEr … rhIFFn …” (multiple rh* in one line)
    - X, sheet 14: “rhIFFn … rhIFn … rhIC …” within single lines.
    - Y: rh* appears, but multi-rh lines are less common.

17. Claim: Lines consisting of a compact list of very short tokens (average token length ≤3 in the line) occur more often.
    More in: X
    Examples:
    - X, sheet 8 (the trailing mini-list): “rdhr”, “iIFnb”, “iIgsr”, “sIFnr” (several 4–5 chars, and some 2–3-char lines nearby) forming a concentrated block of tiny lines.
    - X, sheet 7 includes lines like “bAbA” and similar compact items.
    - Y has a short list (sheet 8), but fewer such minimal lines.

18. Claim: Lines with both an immediate duplicate and another same-token repeat later in the same line (e.g., word A word A … word A) are more numerous.
    More in: X
    Examples:
    - X, sheet 4: “wbzEEsr wbzEEsr … [other words] … wbzEEsr”
    - X, sheet 10: recurrence of the same wbzEEsr both adjacently and non-adjacently in one line.
    - Y: immediate duplicates (e.g., “wwzEsr wwzEsr”) exist but often without a third repetition later in the same line.

19. Claim: Lines with ≥3 occurrences of “wbzEEr” in the same line occur more often.
    More in: X
    Examples:
    - X, sheet 11: “wbzEEr … wbzEEr … wbzEEr …”
    - X, sheet 4 block: lines with wbzEEr repeatedly interleaved with other tokens.
    - Y: “wbzEEr” occurs but seldom thrice in the same line.

20. Claim: Lines where ≥50% of tokens are from the closed set {wbzEEsr, wbzEEr, gzEEsr, bzEEsr} occur more often.
    More in: X
    Examples:
    - X, sheet 4: multiple lines in the long central block are dominated by these four forms.
    - X, sheet 10: opening paragraph has lines where these forms take over the majority of tokens.
    - Y: these forms are frequent, but lines rarely cross the 50% threshold.

3) WHICH IS THE ORIGINAL?
- Answer: Y
- Probability: 0.8
- Most decisive points:
  1) Lexical diversity vs. templating: Y shows more varied rare forms (e.g., ybtcr, qcbmr, wwzEsr, IFFFq, oIA, ybtcr/ywtcr) and fewer monotone lines; X overuses a small toolkit (wbzEEsr/wbzEEr/gzEEsr/bzEEsr), producing long lines dominated by these tokens.
  2) Repetition pathology: X has many immediate duplicates and dense, formulaic repetitions (wbzEEsr wbzEEsr, multi-wbzEEr lines), suggestive of a mimic model amplifying common patterns; Y uses repetition but more sparingly and irregularly.
  3) Structural variety: Y has more idiosyncratic micro-patterns (double-w “ww…”, IAIA in-token, q-initial clusters, stray single-letter tokens like “g”) that look like organic anomalies of an original text rather than the homogenized, over-regularized distributions seen in X.

4) MEMORY CHECK
I do not recognize this writing or either full text from my training. I have no specific prior knowledge of these exact strings or their source.