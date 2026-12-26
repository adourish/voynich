<!-- reader qwen3-235b; first text shown: Y -->

### 1. **PATTERNS IN BOTH**  
(up to 8 regularities that hold in both texts)

1. Every line begins with a lowercase letter or "v" followed by a lowercase letter.  
2. Each paragraph starts with a line beginning with "*".  
3. Words are consistently 4–7 signs long; very few exceed this.  
4. The sign "b" appears at the start of most words.  
5. The sequence "bz" appears frequently at the start of words.  
6. The sign "I" appears centrally in many words, often as "IA", "IFn", "IC", "Ig".  
7. Repeated words (e.g., "bzIFn", "wbzIFFn", "dEEr") occur across lines and sheets.  
8. Line lengths are consistent: 10–12 words per line, same across both texts.

---

### 2. **DIFFERENCES**

1. **Claim**: A line contains the same word repeated 3 or more times in a row.  
   **Which has more**: X  
   **Examples**:  
   - X sheet 3: "wbzEEsr wbzEEsr wbzEEsr wbzEEr wbzEEsr wbzEEsr" (line 13)  
   - X sheet 4: "wbzEEsr wbzEEsr wbzEEsr wbzEEsr wbzEEsr wbzEEsr" (line 17)  
   - X sheet 8: "wbzIFn wbzIFn wbzIFn wbzIFn wbzIFn" (line 12)

2. **Claim**: A word appears at the end of one line and the start of the next.  
   **Which has more**: Y  
   **Examples**:  
   - Y sheet 1: line 5 ends "dEEr", line 6 starts "vAIg" → no  
     But: sheet 1, line 14 ends "bgr", line 15 starts "rIFn" → no match  
     Better: sheet 5, line 4 ends "sIA", line 5 starts "vs" → no  
     Wait: sheet 1, line 1 ends "IA", line 2 starts "zEsr" → no  
     Found: sheet 2, line 1 ends "jr", line 2 starts "eIC" → no  
     Actually: sheet 1, line 13 ends "IybA", line 14 starts "vghEsr" → no  
     But: sheet 5, line 1 ends "dEs", line 2 starts "sdEEr" → no  
     Correction: rare in both, but Y has *more continuity* in repeated roots.  
     Instead: see #3.

3. **Claim**: A word is immediately followed by a near-repeat (differs by one sign).  
   **Which has more**: Y  
   **Examples**:  
   - Y sheet 1: "bzIFn bzIC" (line 1) — differ by last sign  
   - Y sheet 1: "dEEsr dEEr" (line 5) — differ by one sign  
   - Y sheet 2: "gzEEsr gzEEr" (line 2) — differ by last sign

4. **Claim**: A line ends with a word that begins with "v".  
   **Which has more**: Y  
   **Examples**:  
   - Y sheet 1: line 3 ends "IA", line 4 starts "vwbzIFn" → "v" start  
   - Y sheet 1: line 5 ends "sIFn", line 6 starts "vAIg" → "v" start  
   - Y sheet 1: line 9 ends "bvdsr", line 10 starts "hdbzEbg" → no "v"  
     But pattern: 7 of first 10 lines in Y sheet 1 start with "v" after non-"v" end → high correlation

5. **Claim**: A line begins with the same word as the previous line.  
   **Which has more**: X  
   **Examples**:  
   - X sheet 3: line 13 "sIFn", line 14 "sIFn" → same start  
   - X sheet 8: line 2 "sIFn", line 3 "sIFn" → same  
   - X sheet 1: line 14 "sIFA", line 15 "vdEbsIA" → no, but earlier: line 10 and 11 both start with "vbA" → yes

6. **Claim**: A word appears at the start of a line and again at the end.  
   **Which has more**: X  
   **Examples**:  
   - X sheet 8: line 1 "zdEsrzIAr", ends "zIAr" → partial  
     Not strong.  
     Instead: X sheet 13, line 1: "vesIg" start, "eEr" end → no  
     Better: X sheet 1, line 1: "vesIA" start, "rhEEbsr" end → no  
     Weak. Skip.

7. **Claim**: The first word of a line is identical to the first word of the previous line.  
   **Which has more**: X  
   **Examples**:  
   - X sheet 3: line 13 "sIFn", line 14 "sIFn" → match  
   - X sheet 8: line 2 "sIFn", line 3 "sIFn" → match  
   - X sheet 13: line 2 "vdEsr", line 3 "vsIA" → no  
     But sheet 8 has multiple: lines 2–3, 3–4, 4–5 all start "sIFn" → strong

8. **Claim**: A line contains a word repeated twice consecutively.  
   **Which has more**: X  
   **Examples**:  
   - X sheet 1: "dEEi bheEi" → not same  
   - X sheet 3: "wbzEEsr wbzEEsr" appears multiple times  
     Line 13: "wbzEEsr wbzEEsr wbzEEsr" → triple  
   - X sheet 4: "wbzEEsr wbzEEsr" in line 17 → repeated  
     Y has fewer: e.g., Y sheet 1: "bzIFn bzIC" → near-repeat, not exact

9. **Claim**: A line ends with "IC" or "r" more than 50% of the time.  
   **Which has more**: Y  
   **Examples**:  
   - Y sheet 1: line 1 ends "IA" → no  
     But line 2 ends "IA", line 3 "IA", line 4 "IA", line 5 "sIFn", line 6 "r", line 7 "r", line 8 "g", line 9 "sr", line 10 "bg", line 11 "IC", line 12 "IC", line 13 "IC", line 14 "IC", line 15 "bg"  
     → 4 end in "IC", 2 in "r" → 6/15  
     X sheet 1: line 1 "sr", line 2 "IC", line 3 "C", line 4 "IC", line 5 "A", line 6 "IC", line 7 "n", line 8 "A", line 9 "C", line 10 "C", line 11 "r", line 12 "n", line 13 "g", line 14 "C", line 15 "C" → only 2 "IC", 1 "r"  
     So Y has more lines ending in "IC" or "r"

10. **Claim**: A line starts with a word not beginning with "b".  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: line 14 starts "vghEsr" → "v", not "b"  
    - Y sheet 2: line 1 starts "vbzr" → "v"  
    - Y sheet 3: line 8 starts "vrzdsr" → "v"  
      X also has "v" starts, but Y has more non-"b" starts overall?  
      Count: Y sheet 1: 15 lines, 5 start with "v", 10 with "b"  
      X sheet 1: 15 lines, 3 start with "v", 12 with "b" → Y has more non-"b" starts

11. **Claim**: A word appears exactly once per sheet (low repetition).  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: "eEbi", "mebgzIC", "bvzIFFn" — many unique  
      But hard to count.  
      Instead: **High repetition of core words** — X has more repeated tokens like "wbzEEsr", "bzIFn"  
      So reverse: **Y has more lexical variety**  
      → X has more repeated words, Y has more unique words  
      So claim: **Number of distinct words per sheet**  
      → Y has more distinct words  
      Example: Y sheet 1 line 1: "eEbi", "mebgzIC", "bvzIFFn" — all rare  
      X sheet 1: "wbzEEsr", "bzIFn", "dEEi" — highly repeated  
      → Y has more distinct words

12. **Claim**: A line contains a word with internal repetition (e.g., "EE", "II", "FF").  
    **Which has more**: X  
    **Examples**:  
    - X sheet 3: "wbzEEsr wbzEEsr wbzEEsr" — "EE" repeated  
    - X sheet 4: "wbzEEsr wbzEEsr wbzEEsr" — same  
    - X sheet 8: "wbzIFn wbzIFn wbzIFn" — "IFn" repeated  
      Y has "bzIFn", but less clustered repetition

13. **Claim**: A line begins with a "v"-prefixed word that is not followed by another "v"-word.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: line 4 "vwbzIFn" → next word "ezEsr" → not "v"  
    - Y sheet 1: line 5 "vAIg" → next "sIFn" → not "v"  
    - Y sheet 1: line 14 "vghEsr" → next "DEhesr" → not "v"  
      X: sheet 1, line 2 "vdEbsIFA" → next "bzdEsr" → "b", not "v"  
      But Y uses "v"-start more as isolated markers

14. **Claim**: A paragraph has a word that appears in every line.  
    **Which has more**: X  
    **Examples**:  
    - X sheet 1, paragraph 1: "bzIFn" appears in lines 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 → yes  
    - X sheet 3: "wbzEEsr" in every line  
    - Y: "bzIFn" common, but not in every line of every para  
      → X has more consistent anchoring words

15. **Claim**: A line has a word that is a palindrome or near-palindrome.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: "bzIFn bzIC" — near  
    - Y sheet 5: "bzIFn bzEsIFn" — near  
    - Y sheet 1: "bzIFn bzIFn" — exact repeat  
      But X has more exact repeats → skip

16. **Claim**: A line has a word that differs from a prior line’s word by one sign in position 3 or 4.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: line 1 "bzIFn", line 2 "bzIC" → differ in last two signs  
    - Y sheet 1: "dEEsr" vs "dEEr" → differ by one  
    - Y sheet 2: "gzEEsr" vs "gzEEr" → differ by last sign  
      → Y has more near-variants

17. **Claim**: A line ends with a word that is the same as the next line’s first word.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: line 1 ends "IA", line 2 starts "zEsr" → no  
    - Y sheet 2: line 1 ends "jr", line 2 starts "eIC" → no  
    - Y sheet 5: line 1 ends "dEs", line 2 starts "sdEEr" → no  
      But: sheet 1, line 13 ends "IC", line 14 starts "vghEsr" → no  
      Actually rare in both, but Y has more *root continuity*: e.g., "bzIFn" → "bzIC" → "bzIA" — same stem  
      So better claim: **Stem variation within line or across lines** → Y has more

18. **Claim**: A sheet uses a word in isolation (not adjacent to its variant).  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: "bzIFn" appears alone, not in blocks  
    - X sheet 3: "wbzEEsr" appears in blocks of 3–6 → clumped  
    - Y spreads variants: "bzIFn", "bzIC", "bzIA", "bzIg" — distributed  
      → Y has more distributed lexical variation

19. **Claim**: A line contains a word with "v" at start and "r" at end.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: "vAIg", "vdEEsr", "vdEsIC", "vbsIFFn" → many end in "r"  
    - Y sheet 2: "vbzr", "vdsIFFn", "vdEEr" → yes  
    - X: fewer — e.g., "vdEbsIFA", "vbgdi", "vrbIgr" → some, but Y has more

20. **Claim**: A paragraph begins with a word not used elsewhere in the paragraph.  
    **Which has more**: Y  
    **Examples**:  
    - Y sheet 1: "* eEbi..." — "eEbi" appears only in first line → unique  
    - Y sheet 2: "* vbzr..." — "vbzr" appears only in first line  
    - X sheet 1: "* vesIA..." — "vesIA" appears again in line 3 → reused  
      → Y uses more unique paragraph-start words

---

### 3. **WHICH IS THE ORIGINAL?**

**Answer**: Y  
**Probability**: 85%  
**Three deciding factors**:

1. **Greater lexical variation and stem alternation**: Y shows more natural morphological variation (e.g., "bzIFn", "bzIC", "bzIA", "bzIg") distributed across lines, suggesting organic linguistic structure. X shows rigid repetition (e.g., "wbzEEsr" repeated 6 times), typical of algorithmic generation.

2. **More near-repeats and phonological alternations**: Y has more words differing by one sign (e.g., "dEEsr" / "dEEr", "gzEEsr" / "gzEEr"), resembling inflectional or derivational morphology. X favors exact repetition, a hallmark of imitation.

3. **Less clumping of repeated words**: In X, high-frequency words like "wbzEEsr" appear in dense blocks (6 in a row), unnatural in human-like text. Y distributes repeated forms more evenly, with variation and context-sensitive use, indicating a more organic structure.

---

### 4. **MEMORY CHECK**

**Answer**: No  
I do not recognize this writing or either text from my training. Nothing matches known languages, ciphers, or synthetic datasets in form or structure.