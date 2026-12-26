Here are the differences, strongest first.

1. **Word endings.** REAL words overwhelmingly end in "fa", and most of the rest end in "IbbD", "IbD", "KY" or "IT". MADE ends words in many other ways, such as "rba", "ba", "rD", "fD", "KD", "uD", "Ya", "ID", "B" and "Y".
   - Examples: REAL "HKcrrfa HKcrrfa" in pair 2 and "HKcrfa HKcrfa HKcrfa" in pair 10. MADE "Kccbba rYba" in pair 2 and "aYrrba YrIB KrrrD" in pair 3.
   - Count: the share of words whose last two signs are "fa".
   - Direction: REAL has more.

2. **Exact repeats.** REAL repeats whole words, often several times in a row or on the same line. MADE almost never does.
   - Examples: REAL pair 10 "HKcrfa HKcrfa HKcrfa HKcrfa" and pair 2 "HKcrfa HKcrfa HKcrfa HKcrfa". MADE pair 10 has no word twice in a row.
   - Count: the share of words that are identical to the previous word, and the share of tokens that are the most common word types.
   - Direction: REAL has more. REAL also has far fewer distinct words for its length.

3. **Doubled signs.** MADE often has the same sign twice in a row, apart from "rr" and "bb". REAL rarely does.
   - Examples: MADE "KKcIba", "Kccbba", "uuurD" and "KKrrra". REAL "HKUrrfa" and "IbbD" only.
   - Count: adjacent identical pairs other than "rr" and "bb", per 100 signs.
   - Direction: MADE has more.

4. **Where "b" and "D" appear.** In REAL, "b" almost only follows "I" (as "Ib", "IbD", "IbbD"), and "D" almost only comes after "b" at the end of a word. MADE puts "b" after "r", "f", "u" and "K", and "D" after "r", "f", "K" and "u".
   - Examples: REAL "KcIbbD". MADE "HKcrbD", "uBrrba", "Krra" and "urrD".
   - Count: the share of "b" signs not preceded by "I" or "b", and the share of word-final "D" not preceded by "b".
   - Direction: MADE has more.

5. **Word starts.** In REAL, the sign after an initial "H" is nearly always "K", and the start "HKc" or "HKU" is very common. MADE starts words with "Hu", "HI", "Hr", "Hb", "Hc" and "Hg" much more often.
   - Examples: REAL "HKcrrfa". MADE "HcUfa", "Hrcbba" and "HIcDba".
   - Count: among words starting with "H", the share whose second sign is "K".
   - Direction: REAL has more.

6. **Rare signs.** MADE uses signs that are very rare in REAL, such as "Q", "N", "k" and "F", and uses "P", "m", "J" and "W" in more places.
   - Examples: MADE "Q" in pair 3 and "KIN" in pair 9. MADE "uucBrbIa" and "Kcfa cIrfU" in pair 10.
   - Count: the frequency of each sign that is under 0.2% of REAL.
   - Direction: MADE has more.

7. **Middle of the word.** REAL words are built from a small set of repeated patterns such as "Kcrr", "HKcr" and "KYcr". MADE mixes the signs more evenly, so the pattern "cr" followed by "r" or "I" is less steady.
   - Examples: REAL "KYcrrfa". MADE "gKIrfD" and "UcrKD".
   - Count: the entropy of the sign at each position, and the share of words that contain "cr".
   - Direction: MADE is higher in entropy; REAL has more "cr".

8. **Short words.** REAL's short words come from a small, repeated set such as "ura", "fa", "KY", "IT" and "gra". MADE's short words are less often repeated.
   - Examples: REAL "KY" and "ura" in pair 8. MADE "IK" and "Hra".
   - Count: the number of distinct word types among words of 2 to 3 signs.
   - Direction: MADE has more distinct short words.

9. **Capital letters.** In MADE a capital sits in the middle or at the end of a word, such as "RrrfD", "gUB" or "aKcrrIa". In REAL, capitals sit mostly in the first or second place.
   - Count: the share of words with a capital in the last three places.
   - Direction: MADE has more.

10. **Capital "K" in the middle.** REAL words often have "K" as the second sign ("HK", "aK", "RK", "UK"). MADE moves "K" to the end and middle of words.
    - Examples: MADE "aKcIKY", "KKrrra" and "IIKa".
    - Count: the share of "K" signs that sit in a word's second place.
    - Direction: REAL has more.