# Reader K3: words and their relatives (file copy_K.txt)

I read the whole file once, start to finish (about 4,380 lines). No code was run and no other file was opened.

No meanings are given anywhere below. Every claim is about the shape of words, where they sit and how they repeat.

How to read the entries:

- "Relative" means a word that differs from another by one sign (for example `qokedy` and `qokeedy`, or `otar` and `okar`).
- "Within-line shuffle" means mixing the order of words inside each line. "Within-page shuffle" means mixing all words of a page. "Line shuffle" means keeping each line whole but mixing the order of lines on a page. "Page shuffle" means moving words between pages of the same section.
- Spots are given as page.line, for example f75r.13.
- Confidence is my honest 0 to 100 that the claim would survive its test.

---

## A. Repeats and near-repeats side by side

### K3-01
- claim: The same word is written two, three or four times in a row far more often than chance would give.
- examples: f75r.13 `qokedy qokedy qokedy qokedy`; f86v3.3 `ytaiin ytaiin ytaiin`; f104v.27 `sheol sheol sheol`; f108v.40 `qokeedy qokeedy qokeedy`.
- test: Count neighbouring pairs of identical words. Compare with 1,000 within-page shuffles (which keep each page's word stock).
- decides: Confirmed if the real count is at least 1.5 times the shuffle average and above every shuffle. Killed if it is inside the shuffle range.
- confidence: 85
- reach: neighbouring words

### K3-02
- claim: Neighbouring words differ by exactly one sign much more often than chance.
- examples: f75r.38 `qokeedy qokeedy qokedy qokedy qokeedy`; f2v.6 `dor chol chor chol`; f58v.1 `ypar ypal opal opaldaiin`; f88r.19 `qoekol qoekol qockhol okol cheol`.
- test: Count neighbouring pairs one edit apart (add, drop or swap one sign; identical pairs left out). Compare with within-page shuffle.
- decides: Confirmed at 1.3 times or more above the shuffle average. Killed if within 5 percent of it.
- confidence: 85
- reach: neighbouring words

### K3-03
- claim: A word starting `qok` or `qot` often sits next to the same word without the `q` (the `ok` or `ot` twin).
- examples: f40r.5 `lokar qokar okar okol`; f33r.2 `okaldy qokaldy ... qotar otar otardam`; f111r.23 `okechedy qokechedy`; f58v.5 `yqokaly okal qokaly okaly`.
- test: For every `qo`-word, check whether the word before or after is the same word minus `q`. Compare with within-page shuffle.
- decides: Confirmed at twice the shuffle rate. Killed if under 1.2 times.
- confidence: 70
- reach: neighbouring words

### K3-04
- claim: Twins that differ only by `k` versus `t` sit next to each other (`okal otal`, `qotedy qokedy`).
- examples: f33r.5 `okal otal chdal`; f84v.3 `otedy qotedy otedar`; f75r.44 `okedy qokedy otedy okoldy otar otam`; f86v5.10 `otam ytam`.
- test: Count neighbouring pairs that become identical when `k` and `t` are treated as the same sign. Compare with within-page shuffle.
- decides: Confirmed at 1.3 times shuffle or more. Killed if equal to shuffle.
- confidence: 70
- reach: neighbouring words

### K3-05
- claim: Twins that differ only by `ch` versus `sh` sit next to each other.
- examples: f29v.6 `chaiin shaiin`; f4v.3 `sho sho chaiin shaiin daiin`; f77r.12 `chedaiin chedy shedaiin`; f3r.11 `pcheol shol sols sheol shey`.
- test: Count neighbouring pairs identical after treating `ch` and `sh` as one sign. Compare with within-page shuffle.
- decides: Confirmed at 1.3 times shuffle or more. Killed if equal.
- confidence: 65
- reach: neighbouring words

### K3-06
- claim: Neighbouring words share the same ending more often than the page's stock alone would give (ending chains such as `-ol -ol -ol`, `-ar -ar`, `-edy -edy`).
- examples: f17v.16 `okcheol chol okeol cthol otcheolom`; f58r.5 `otar otar char ar al char ar ary`; f89r2.13 `chol daiin chol cheol koldam olcheol dol cheol`; f78r.7 `otedy qokedy qokedy dal qokedy qokedy`.
- test: Take the last two signs of each word. Count neighbouring pairs with the same ending. Compare with within-page shuffle.
- decides: Confirmed if at least 10 percent above the shuffle average and outside its range. Killed if inside.
- confidence: 70
- reach: neighbouring words

### K3-07
- claim: Short words of the `d` family (`dal`, `dar`, `dol`, `dor`, `dam`, `dy`) come in little runs where each one changes by a sign.
- examples: f7v.7 `dol dol dor aiin`; f7v.9 `dor deol dy dol daiin`; f78v.2 `dal dal dol oty dal`; f24r.16 `dal dam dal`.
- test: Count lines holding three or more of these six words. Compare with within-page shuffle.
- decides: Confirmed at 1.5 times shuffle. Killed at 1.1 times or less.
- confidence: 65
- reach: within a line

### K3-08
- claim: The stand-alone word `dy` is repeated in runs and bunches on a handful of early herbal pages (f10r to f16r).
- examples: f14v.6 `dy dy dy`; f10r.3 `yty dy dy`; f14r.10 `dol dy dy okchydy`; f14r.9 `sho ty dy`.
- test: Count stand-alone `dy` per page. Compare the spread with a page shuffle inside the herbal section.
- decides: Confirmed if the page-to-page spread is at least twice the shuffle's. Killed if similar.
- confidence: 65
- reach: across a page

---

## B. Which word may follow which

### K3-09
- claim: After a word ending in `y`, the next word starts with `q` much more often than after other endings.
- examples: f75r.40 `shedy qokain shedy`; f77v.12 `qokedy okal chedy qokal shedy chedy qol`; f78r.7 `otedy qokedy qokedy dal qokedy`; f108v.38 `qokeedy qokeedy chey qokeedy qokedy`.
- test: Table of last sign of a word against first sign of the next. Compare the `y` then `q` cell with within-line shuffle.
- decides: Confirmed if the cell is 1.3 times the shuffle value. Killed if within 5 percent.
- confidence: 80
- reach: neighbouring words

### K3-10
- claim: The word `aiin` standing alone is nearly always preceded by a tiny word ending in `r` or `s` (`or aiin`, `ar aiin`, `s aiin`, `r aiin`).
- examples: f39v.3 `or aiin qokaiin`; f33r.7 `dar chos aiin or aiin`; f86v5.21 `oar ar aiin okaiin`; f76v.38 `r al r aiin dl`.
- test: For each stand-alone `aiin` or `ain`, record the word before it. Compare the share that are `or`, `ar`, `s`, `r` with within-page shuffle.
- decides: Confirmed above 60 percent with shuffle under 25 percent. Killed if under 35 percent.
- confidence: 85
- reach: neighbouring words

### K3-11
- claim: On the bath-picture pages (section "balneological"), `qokain` or `qokaiin` is very often followed by a word of the `chckhy` family (`chckhy`, `checkhy`, `sheckhy`, `shckhy`).
- examples: f75r.8 `qokain chckhy lshedy`; f75r.10 `qokain chckhy dy`; f75r.14 `qokain chckhy qokain`; f77r.30 `qokaiin chckhey`.
- test: Share of `chckhy`-family words whose previous word ends in `ain` or `aiin`. Compare with within-page shuffle.
- decides: Confirmed at twice shuffle. Killed under 1.2 times.
- confidence: 70
- reach: neighbouring words

### K3-12
- claim: The pair "`ol` or `qol` then a `ch`/`sh` word" is a stock pair that is reused many times on the same page, also written joined as one word.
- examples: f75v.44 `ol chedy qol chedy qol keey qolchedy`; f78v.11 `qol chedy qol okeey ykal ol chdy`; f78v.22 `ol shedy okal okchey okeol ol chedy qol`; f77r.13 `qol sheedy ... qolal chedy`.
- test: Share of `ol` and `qol` tokens followed by a `ch` or `sh` word. Compare with within-page shuffle.
- decides: Confirmed at 1.4 times shuffle. Killed under 1.1.
- confidence: 75
- reach: neighbouring words

---

## C. Place in the line

### K3-13
- claim: The first word of a line is very often an ordinary word with one extra sign put in front (`d`, `y`, `s` or `t`): `dshedy`, `ychedy`, `sshedy`, `tchedy`.
- examples: f75r.31 `dshedy`; f77v.28 `ychedy`; f76v.2 `sshedy`; f77v.9 `dcheol` (plain `cheol` later in the same line).
- test: Share of words starting `dch`, `dsh`, `ych`, `ysh`, `ssh`, `tch`, `tsh` that are first in their line. Compare with within-line shuffle.
- decides: Confirmed above 60 percent with shuffle near 12 percent. Killed under 25 percent.
- confidence: 92
- reach: within a line

### K3-14
- claim: Words ending in `m` (`am`, `dam`, `otam`, `qokam`, `olkam`) sit at the end of the line far more than anywhere else.
- examples: f86v5.9 to .11 end `alkam`, `ytam`, `olkam`; f75r.17 ends `qokam`; f3r.2 ends `cham`; f108r.17 ends `tedam`.
- test: Share of `m`-final words that are last in their line. Compare with within-line shuffle.
- decides: Confirmed above 50 percent with shuffle near 12 percent. Killed under 25 percent.
- confidence: 92
- reach: within a line

### K3-15
- claim: Lines next to each other often end in the same short word.
- examples: f77r.15, .16, .17 all end `lol`; f75r.5, .6, .7 all end `qoky`; f84v.17 and .18 both end `koldy`; f82v.23 and .24 end `oll` and `ll`.
- test: Count neighbouring line pairs with the same last word. Compare with a line shuffle within each page.
- decides: Confirmed at 1.5 times shuffle. Killed under 1.15.
- confidence: 60
- reach: across lines

### K3-16
- claim: A word tends to resemble the word standing at about the same place in the line above.
- examples: f75r.37 to .39 (`qokedy dy sheety qokedy qokeedy` over `qokeedy qokeedy qokedy qokedy qokeedy` over `yshedy qokeedy qokeedy olkeedy`); f108r.48 to .49 (`qokedy qokeedy qokeedy lchdy` over `qokeedy qokeedy qokeo lchedy`); f84v.7 to .8 (`okedy qoky okchdy qokey` over `qokedy okedy qokeedy okeedy`).
- test: For each word, look at the three words nearest the same position in the line above. Count identical or one-edit matches. Compare with a line shuffle within the page.
- decides: Confirmed at 1.2 times shuffle and outside its range. Killed if inside.
- confidence: 55
- reach: across lines

### K3-17
- claim: `daiin` is the first word of a line far more often than its overall share would give, most of all on the star-paragraph pages.
- examples: f108v lines 21, 22, 24, 35, 36 and 40 all start `daiin`; f113v lines 16, 19, 31, 34 and 44 start `daiin` or `daiiin`; f1r.9 `daiin shos cfhol shody`.
- test: Share of `daiin` tokens that are line-first. Compare with within-line shuffle.
- decides: Confirmed at 2.5 times shuffle. Killed under 1.3.
- confidence: 75
- reach: within a line

### K3-18
- claim: The `y`-start twin of a word (`ykaiin`, `ytaiin`, `ykeey`) prefers the start of a line, while the `o`-start twin (`okaiin`, `otaiin`, `okeey`) prefers the middle.
- examples: f9v.3 `ykey chor ykaiin daiin ... otaiin oky`; f108r.10 to .13 start `taiin`, `teodeey`, `tshey`, `ykeey` while `okeey` sits mid-line; f113v.23 starts `ykaiin` with `okain`, `qokaiin` after it.
- test: Share line-first for `yk`/`yt` words against `ok`/`ot` words.
- decides: Confirmed if the `y` share is at least twice the `o` share. Killed if under 1.3 times.
- confidence: 75
- reach: within a line

### K3-19
- claim: In the herbal pages of the first "hand" (Currier A), a lone `s` sits at the end of a line or just before `aiin`.
- examples: f3v.7 `cfham s`; f3v.12 `kcham s`; f93r.7 `cheodaiin s`; f93r.28 `chodaiin s`.
- test: Share of lone `s` tokens that are line-final or followed by `aiin`/`ain`. Compare with within-line shuffle.
- decides: Confirmed above 50 percent. Killed under 25 percent.
- confidence: 60
- reach: within a line

---

## D. Paragraph starts and the rare tall signs

### K3-20
- claim: The first word of a paragraph nearly always starts with `p`, `t`, `k` or `f`, and what is left after taking that sign off is usually a common word of the page.
- examples: f79r.7 `polchedy` (`olchedy` is common); f82r.20 `posalshy` with `salshey` in the next line; f77v.16 `tedal`; f26v.7 `pchedy`.
- test: Strip the first sign from every paragraph-first word. Share of remainders found as words elsewhere. Compare with the same stripping on mid-line words that start `p`, `t`, `k`, `f`.
- decides: Confirmed if paragraph-first remainders are found at least 1.5 times as often. Killed if equal.
- confidence: 75
- reach: across lines

### K3-21
- claim: Words containing `p` or `f` crowd into the first line of a paragraph.
- examples: f76r.1 `potchokor chcfhdy opshdy qolp chcphy chcphdy opshey qofshy opchdy`; f9v.1 `fochor oporody opy ... qopchypcho qofol shol cfhol`; f34v.1 `chefchy shdy qopchdy ... ypchdy chcthdy spaiin`; f86v6.30 `polkeey tshed qopchey paroiin chefchy qopar qopchedy qopydaiin qopary`.
- test: Share of all `p`/`f` words (first word of the paragraph left out) that fall in paragraph first lines. Compare with a line shuffle within the page.
- decides: Confirmed above 50 percent with shuffle near 20 percent. Killed under 30 percent.
- confidence: 92
- reach: within a line

### K3-22
- claim: The `p` words of first lines are the page's ordinary `t` and `k` words with `p` put in their place (`qopchedy` for `qotchedy`/`qokchedy`, `opchey` for `otchey`, `opar` for `otar`).
- examples: f104r.1 `qopchedy ocphedy qopchedy`; f82r.11 `qopol qotedor chopchedy qotal`; f86v5.7 `qoteedy opchey qopor otol kshdy qopcheey`; f58v.1 `opaiin opaiin ... ypar ypal opal`.
- test: Swap `p` for `t` and for `k` in every `p` word. Share that turn into a word found elsewhere. Compare with swapping `p` for a random other sign.
- decides: Confirmed above 60 percent with the control under 20 percent. Killed under 35 percent.
- confidence: 80
- reach: across pages

### K3-23
- claim: Paragraph-first words are very often one-off forms (seen once in the whole book), much more than other line-first words.
- examples: f1r.1 `fachys`; f52r.1 `tdokchcfhy`; f84r.20 `psholpchcfhdy`; f76r.44 `poleedaran`.
- test: Share of once-only words among paragraph-first words, other line-first words, and mid-line words.
- decides: Confirmed if paragraph-first is at least twice the mid-line rate. Killed under 1.3 times.
- confidence: 85
- reach: across pages

### K3-24
- claim: A small stock of openers is reused, and the opener matches the page type: `pchedy`, `pchedar`, `pchedal` on the second-hand (Currier B) pages; `pchor`, `pcheol`, `pchocthy` on first-hand (A) pages.
- examples: `pchocthy` opens f10r.1, f16v.7 and f20r.5; `pchedar` opens f34v.6, f75v.1, f94r.7 (line start), f104r.27; `pchedy` opens f103r.37 and starts f75r.7, f75r.13, f81r.8; `pcheol` opens f3r.11 and f52v.7.
- test: For each opener starting `pch`, strip the `p` and check whether the remainder is among the 20 commonest words of that page type (A or B) and not of the other.
- decides: Confirmed above 70 percent matching own type. Killed near 50 percent.
- confidence: 75
- reach: across pages

### K3-25
- claim: One-word lines that end a block of text take line-start shapes (they begin `y`, `d`, `s`, `o`), not label shapes.
- examples: f84v.42 to .51 `okar`, `ydairol`, `ychckhy`, `dshedy`, `okchdy`, `solchey`, `dair oldy`, `darchy`; f75r.49 to .53 `sols dara`, `ychty`, `saino`, `saldy`, `dainy`; f1r.6 `ydaraishy`; f1r.28 `dchaiin`.
- test: First-sign counts for one-word text lines, set against first-sign counts for labels and for ordinary line-first words.
- decides: Confirmed if they are closer to line-first words than to labels (labels are mostly `o`). Killed if closer to labels.
- confidence: 55
- reach: across lines

---

## E. Families that fill one page, or one stretch of pages

### K3-26
- claim: Words ending in `-edy` (`chedy`, `shedy`, `qokedy`, `qokeedy`, `otedy`) are almost missing from first-hand (A) pages and are the commonest words on second-hand (B) pages.
- examples: none in f1r to f25v; f26r.4 `qokedy cheos ytedy qokedy ytedy chekedy` (first B page); f75r.38; rare A exceptions f27v.6 `okeedy` and f89r2.6 `cholkeedy qokedy`.
- test: Rate of `-edy` words per 100 words for each page, grouped by the A or B tag.
- decides: Confirmed if B is at least 15 times A. Killed if under 5 times.
- confidence: 97
- reach: across pages

### K3-27
- claim: Words starting with `cth` (`cthy`, `cthol`, `cthor`, `cthey`) are common on early herbal A pages and nearly vanish on the bath pages, where the same sign sits inside words instead (`chckhy`, `chcthy`).
- examples: f1r.2 `cthar cthar`; f10r.6 `cthy chor cthaiin qoctholy`; f15v.3 `cthor daiin`; f75r.9 `chcthy` (inside only).
- test: Rate of `cth`-first words per page against rate of words with `cth`/`ckh` inside, by section.
- decides: Confirmed if the first-to-inside ratio is at least 4 times higher in herbal A than in the bath section. Killed under 1.5.
- confidence: 80
- reach: across pages

### K3-28
- claim: Inside the first-hand (A) pages there are two word stocks: early herbal pages use `cho`/`sho` words (`chol`, `chor`, `shol`), while the jar-picture ("pharmaceutical") pages and late herbal A pages use `cheo`/`sheo` words (`cheol`, `cheor`, `sheol`, `okeol`, `qokeol`).
- examples: f2v.6 `dor chol chor chol keol chy chty`; f15v.9 `otchol octhol chol chol chody`; f89r2.13 `okeol okey okeeol ... cheol ... olcheol dol cheol`; f101r.5 `ctheol cheol okor or aiin cheol ... okol okeol`.
- test: For each A page, the ratio of `cheol`+`sheol`+`okeol` to `chol`+`shol`+`okol`. Look for two clear groups of pages.
- decides: Confirmed if pages split into two groups with few in between (ratio under 0.3 or over 1). Killed if the ratios form one smooth hump.
- confidence: 80
- reach: across pages

### K3-29
- claim: The choice between `-ain` and `-aiin` is made page by page, not word by word: some pages write `qokain`, `otain`, `okain` throughout, others `qokaiin`, `otaiin`, `okaiin`.
- examples: f75r lines 13 to 24 `qokain` over and over; f111v lines 14 to 24 `qokain`, `otain`, `lkain`; f107r lines 21 to 40 `okaiin`, `lkaiin`, `qokaiin`; f77r lines 11 to 23 `qokaiin`.
- test: Per page, the share of `-ain` among `-ain` plus `-aiin` words. Compare the page-to-page spread with a page shuffle inside each section.
- decides: Confirmed if the spread is at least twice the shuffle's. Killed if similar.
- confidence: 85
- reach: across pages

### K3-30
- claim: The choice between one `e` and two (`qokedy` or `qokeedy`, `otedy` or `oteedy`) also leans by page and by stretch of lines.
- examples: f78r lines 3 to 15 mostly `qokedy`, `otedy`, `okedy`; f77r lines 11 to 23 mostly `qokeedy`, `qoteedy`; f108r lines 31 to 33 `qokedy okedy otedy`; f108v lines 38 to 52 `qokeedy`, `qokeey`.
- test: Per page share of `-eedy` among `-edy` plus `-eedy`. Spread against page shuffle. Also check whether the next such word in the text has the same number of `e` more often than the page share predicts.
- decides: Confirmed if spread is 1.5 times shuffle. Killed if similar.
- confidence: 75
- reach: across pages

### K3-31
- claim: Words ending in `m` flood a few pages instead of being spread evenly.
- examples: f3r (`cham`, `dam`, `chom`, `otaldam`, `sheoldam`, `cholcthom`, `otolom`); f24r.16 to .20 (`sham`, `dam`, `otam`, `shom`, `sam`); f88r.8 to .11 (`sheom`, `sam`, `om`, `otam`, `okeom`, `cheom`, `cheojam`); f52r.7 `qockhom ... shodaim tcham ... daig am`.
- test: Count of `m`-final words per page. Spread against a page shuffle inside each section.
- decides: Confirmed if spread is twice shuffle. Killed if similar.
- confidence: 80
- reach: across pages

### K3-32
- claim: The `-al`, `-aly`, `-alal` family fills f58r, f58v and f70r2 and is thin elsewhere in the same hand.
- examples: f58r.14 `ytchaly dalchal ykal okalal oly chal`; f58r.19 `chaly dal qokaldy otary okalal`; f58v.5 `yqokaly okal qokaly okaly`; f70r2.8 `ytals alal dalam dal`.
- test: Rate per page of words ending `al`, `aly`, `alal`. Compare f58r/f58v with other pages of the same section and hand.
- decides: Confirmed if these pages are at least 3 times the median page. Killed under 1.5.
- confidence: 85
- reach: across a page

### K3-33
- claim: The `yt-` family (`ytaiin`, `ytar`, `ytam`, `ytal`, `ytain`) fills f86v5 and f86v3 and is thin on neighbouring pages.
- examples: f86v3.3 `taiin ytaiin ytaiin ytaiin or ar ytas am`; f86v5.10 `ykaiin otam ytam`; f86v5.20 `ytaly otaiin ykaiin otal ytar aiin ytaiiil`; f86v5.31 `ytchdy chol ytedy ytain qodaiin ytody`.
- test: Rate of `yt`-first words per page. Compare these two pages with all other B pages.
- decides: Confirmed at 3 times the median. Killed under 1.5.
- confidence: 85
- reach: across a page

### K3-34
- claim: Words starting `lk` (`lkaiin`, `lkeey`, `lkar`, `lkchedy`) belong to the late star-paragraph pages (f107r to f115v) and are scarce before them.
- examples: f113r.13 `lkeches l keeol lkcheol lkchedy`; f115v.39 `qokain lkaiin lkchey lkain lror`; f107r.35 `lkeeol lchedy qokor lkaiin`; f108v.3 `lkedy lkeedy chedalkedy lkeedy`.
- test: Rate of `lk`-first words per page, by section.
- decides: Confirmed if the star section is at least 4 times the bath section and 10 times herbal B. Killed under 2 times.
- confidence: 85
- reach: across pages

### K3-35
- claim: Words starting with `l` plus `ch` or `sh` (`lchedy`, `lshedy`, `lchey`), and words starting with `r` (`rchedy`, `rshedy`, `rol`, `raiin`, `ral`), belong to the bath and star pages of the second hand and are nearly missing from herbal pages of either hand.
- examples: f76r.19 `lshedy qolchedy`; f82r.27 `rsheal daldy qokeedy rshedy`; f82v.11 `rol qotedy rol`; f82v.14 `lchey rol rol cheey`.
- test: Rate per page of `lch`, `lsh` and `r`-first words, by section and hand.
- decides: Confirmed if bath plus stars is at least 8 times herbal. Killed under 3 times.
- confidence: 88
- reach: across pages

### K3-36
- claim: `qol` and `ol` glued to the front of a word (`olkeedy`, `olshedy`, `olchedy`, `qolchedy`, `olkain`) rise and fall together with the free word `ol` on the same page.
- examples: f78v.5 `qor olkeey olkain ol chsey ol cheeky dar okal dal olchedy`; f75v.47 `qokain olshey qokain dar ol shedy`; f79r.37 `lcheol ol ol sheey olsheey sholkeey`; f81r.5 `qol cheol okeey ol ol olaiin ol or ain`.
- test: Across B pages, correlate the rate of free `ol` with the rate of `ol`-first longer words.
- decides: Confirmed if the correlation is 0.5 or more. Killed under 0.2.
- confidence: 75
- reach: across a page

### K3-37
- claim: Long words are often two common words written as one, and the joined and the split version appear close together.
- examples: f77v.20 and .21 `salchedy` twice, with `sal shedy` at f77v.10; f82v.9 `solshedy lchedy dolshedy`; f75v.44 `qol chedy ... qolchedy`; f58v.24 `qokal cham qokalcheal`.
- test: For each word of 7 signs or more, test whether it splits into two words that each occur at least 5 times. Then count how often the two parts also stand side by side as separate words on the same page. Compare with a page shuffle.
- decides: Confirmed if same-page split partners are 1.5 times shuffle. Killed if equal.
- confidence: 65
- reach: across a page

### K3-38
- claim: Uncommon word forms (3 to 10 uses in the book) keep to one page or two pages next to each other.
- examples: `kalkal` at f107r.48, f107v.20 and `ykalkal` f107r.28; `lkl` at f107r.50, f107v.18, f113v.23, f115v.42; `qoekol` twice at f88r.19 with `qoekeor` at f88r.31; `oteotey` at f70v2.21 and f71r.10 with `oteoteotsho` at f70v2.1.
- test: For every word with 3 to 10 uses, check whether all uses fall within two neighbouring pages. Compare with a page shuffle inside the section.
- decides: Confirmed if the real share is at least 3 times shuffle. Killed under 1.5.
- confidence: 85
- reach: across pages

### K3-39
- claim: A single page can be built around one front part. f56r is built on `chok-`.
- examples: f56r.2 `chokchey chol choly korchy chykey choty shokaiin`; f56r.3 `chokchol chey keey qokeey chokeey choksy`; f56r.4 `chokor chkor`; f56r.17 `chokeey qokcheey`.
- test: For each page find its most over-used three-sign word start compared with its section. Compare the size of that over-use with a page shuffle.
- decides: Confirmed if the median page's top over-use is 1.5 times the shuffle's. Killed if equal.
- confidence: 70
- reach: across a page

### K3-40
- claim: The rare `qe-` start (`qekeey`, `qetedy`, `qeedy`, `qeey`, `qepchedy`) bunches on a few bath pages.
- examples: f77v.6 `qetedy`; f77v.14 `qeedy qeedeey ... qedy` (three in one line); f77r.17 `qeey`, f77r.32 `qeteiiin`, f77r.44 `qepchedy`; f76v.36 `qeedy`.
- test: Count `qe`-first words per page. Compare with an even spread (Poisson) over B pages weighted by page length.
- decides: Confirmed if the spread is over 2.5 times what an even spread gives. Killed under 1.3.
- confidence: 60
- reach: across pages

---

## F. Rare signs

### K3-41
- claim: The sign `b` comes only after `ee` or `eee` at the very end of a word, and nearly all cases are on early herbal A pages.
- examples: f4v.8 `oleeeb`; f7v.4 `choteeeb` and f7v.7 `okshodeeeb`; f14r.12 `oeeeb`; f29v.9 `ykeeb`. Late strays: f88r.11 `cheeb`, f86v6.6 `sheeeb`.
- test: List every word with `b`. Share with `e` just before it and `b` last. Share on herbal A pages.
- decides: Confirmed above 90 percent for the shape and above 70 percent for herbal A. Killed under 60 and 40.
- confidence: 88
- reach: across pages

### K3-42
- claim: The sign `g` is almost always the last sign of a line, and it bunches: f23r and f23v carry many, f3r and f17r several.
- examples: f23v.2 `otchg`, f23v.3 `qotcholg`, f23v.7 `ylg`, f23v.9 `chees g` (all line ends); f23r.2 and .3 end in a lone `g`; f3r.1 `daimg`; f17r.6 `cheteg`.
- test: Share of `g`-final words that are line-final. Per-page count against an even spread.
- decides: Confirmed above 65 percent line-final and spread over twice even. Killed under 35 percent.
- confidence: 80
- reach: across a page

### K3-43
- claim: The sign `x` is missing from the first-hand (A) pages, lives in second-hand and diagram pages, and comes in twos on a line or in heaps on one sheet.
- examples: f55r.8 `xar odas xaloeees`; f115v.19 `lxor xoiin`; f66r.62 `axor` and .65 `chxar`; the big fold-out (fRos) `dxar`, `xdar`, `xar`, `xoltedy`, `opalxy`, `xasashe`.
- test: Count `x` per page by hand. For lines with one `x`, share with a second `x`. Compare with a page shuffle.
- decides: Confirmed if A has under 5 percent of all `x` and the two-on-a-line share is 3 times shuffle. Killed if A holds its fair share.
- confidence: 70
- reach: across pages

### K3-44
- claim: Lists of single signs exist and repeat as a fixed series, and they are where the rarest signs (`v`, `x`, `m` alone) gather.
- examples: f57v.3 the series `o l d r v x k m f v t r y` written four times with small changes (`f` becomes `p` in the last two); f57v.5 `o v l r m aiin d c f s y l k x l r`; f66r.16 to .49 a column of single signs (`y o s sh y d o f x ...`).
- test: Share of all lone `v` and lone `x` in the book that fall on f57v and f66r.
- decides: Confirmed above 70 percent. Killed under 30 percent.
- confidence: 90
- reach: across a page

---

## G. Labels

### K3-45
- claim: Labels start with `o` (mostly `ot` or `ok`) far more often than text words do.
- examples: f68r1.8 to .36 (`okodaly`, `odchecthy`, `otcheody`, `okoaly`, `otol`, `otor`, `okoldy`); f70v2.2 to .20 (`otalalg`, `otar?`, `oty`, `otody`, `otald`, `otaldar`); f88r.1 to .6 (`otorchety`, `osal`, `orald`, `oldar`, `otoky`, `otaly`).
- test: Share of label first words that start with `o`, against the share for text words on the same pages.
- decides: Confirmed if labels are over 55 percent and at least twice the text share. Killed under 1.3 times.
- confidence: 92
- reach: across pages

### K3-46
- claim: Labels almost never start with `qo`, even on pages where one text word in five does.
- examples: f82v.39 to .48 (ten labels, none with `qo`, beside text full of `qokain`, `qokal`); f77v.1 to .5 and .43 to .45 (none); the few cases are f75v.25 `qokal`, f75v.33 `qoted`, f75v.56 `qotedy`, f73v.21 `qokeoly`.
- test: Share of labels starting `qo` against share of text words starting `qo`, by section.
- decides: Confirmed if the label share is under a quarter of the text share. Killed if over half.
- confidence: 90
- reach: across pages

### K3-47
- claim: Bath-page labels are mostly ordinary words of the nearby text, while jar-page and fold-out labels are more often long one-off forms.
- examples: f82v labels `olkeedy`, `okain`, `okol`, `oteedy` (all common in text); f84r labels `okedy`, `otedy`, `dshedy`; against f100r labels `chosaroshol`, `sochorcfhy`, `dakocth`; f89r1.5 `ararchodaiin`; f89r2.4 `saloiinsheol`.
- test: For each section, share of label word forms that also occur as text words anywhere in the book.
- decides: Confirmed if the bath section is at least 20 points higher than the jar section. Killed if within 8 points.
- confidence: 60
- reach: across pages

### K3-48
- claim: On the twelve-ring ("zodiac") pages, labels form families that differ by an ending: `ot` + `al` or `ar` + a tail.
- examples: f70v2 `otaly`, `otald`, `otaldar`, `otaldy`, `otalar`, `otalam`, `otar am`, `otar al`; f71r `otalsar`, `otalaly`, `otaleky`, `otaldar`; f71v `otalody`, `otalaiin`, `otar shar`; f70v1 `otaly`, `otalaiin`, `okalal`.
- test: Count label pairs on the same page that are within two edits. Compare with labels shuffled among the twelve-ring pages.
- decides: Confirmed at 1.4 times shuffle. Killed if equal.
- confidence: 65
- reach: across a page

### K3-49
- claim: The same label is used more than once on a page or on facing pages.
- examples: f73r.1 and .6 `otaly`; f73v.28 and .31 `ykey`; f67r2.63 and .67 `okodar`; fold-out (fRos) `otedy` at .111 and .130, `otchdy` at .50 and .108, `opy` at .64 and .81.
- test: Count repeated labels within a page. Compare with drawing the same number of labels at random from the section's whole label stock.
- decides: Confirmed at twice the random figure. Killed under 1.3.
- confidence: 65
- reach: across a page

### K3-50
- claim: Ring text on the twelve-ring pages is built from the `oteo-`/`okeo-` family (`oteody`, `oteos`, `okeody`, `oteey`), which is much thinner in running bath text, and ring lines begin with an `o` word like labels do.
- examples: f71r.1 starts `olkeeody okody okeeedy` and carries `okeodar`, `oteody`, `oteeeodar`; f70v1.1 `oteoshey ... oteodaiin ykeody oteody ... oteedy ... oteeody`; f70r1.2 starts `oteody`; f73r.22 starts `oteey`.
- test: Rate of words starting `oteo`/`okeo` per 100 words in ring lines against bath text. Share of ring lines whose first word starts with `o`.
- decides: Confirmed if the rate is 4 times higher and over 60 percent of ring lines start with `o`. Killed under 2 times and under 40 percent.
- confidence: 80
- reach: across pages

---

# Closing answers

## 1. Real text or scrambled control?

My probability that this file is the **real** transliteration: **95 percent**.

The three things that drive it most:

1. Neighbour patterns a word shuffle would wipe out are all here: the same word three and four times in a row (f75r.13, f86v3.3), one-sign twins side by side (K3-02 to K3-05), and fixed pairs such as `or aiin` and "`-y` then `q-`" (K3-09, K3-10).
2. Position inside the line and paragraph is strongly ordered: paragraph openers in `p`/`t`/`k`/`f`, the `p` and `f` words packed into first lines, `m`-final words at line ends, and prefixed forms such as `dshedy` at line starts (K3-13, K3-14, K3-21). A scramble of words inside lines or pages would flatten these.
3. Lines echo the lines next to them: shared last words on neighbouring lines (three lines ending `lol` at f77r.15 to .17) and matching words stacked one above another (f75r.37 to .39). A scramble that kept each line whole but moved lines around would break this while keeping point 2.

Two honest cautions. First, a control that moved only whole paragraphs or whole pages inside a section would look the same to me; my claims about page-level families (K3-29 to K3-34) would be the place to catch it, and they look intact. Second, the opening lines look familiar to me from published copies of the text, so my reading is not fully blind. I have not leaned on that, but I cannot rule out that it nudged me.

## 2. Five strongest claims

K3-21, K3-13, K3-14, K3-26, K3-38.

## 3. If this is the real text, what way of making it do the patterns suggest?

The patterns fit a writer who built each new word by looking at what was already on the page, most often the word just written or the one above it, and changing one small part: adding or dropping a `q`, swapping `k` for `t` or `ch` for `sh`, doubling an `e`, changing the tail. That would give the runs of twins, the endings that chain along a line, the stacked look-alikes on neighbouring lines, and the way uncommon forms stay on one or two pages. On top of that sits a layer tied to the layout, not to the words: a tall sign put on the first word of a paragraph, `p` and `f` used in place of `t` and `k` along the top line, an extra `d`, `y` or `s` on the first word of a line, and `m` or `g` closing a line. The stock of parts drifts slowly through the book (from `cho` words to `cheo` words to `-edy` words, then `l`-first and `lk`-first words), and small habits such as `-ain` against `-aiin` are settled a page at a time, which suggests work done in sittings, each with its own current habits. Labels look like a separate, simpler routine: start with `o`, add `t` or `k`, add a tail, and never use the `qo` start. None of this says whether there is content underneath; it only says that the choice of each word's form depends heavily on nearby words and on its place on the page.
