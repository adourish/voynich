# Reader K1: pattern claims from copy_K.txt

I read all 4,381 lines of the file with the Read tool only. No code was run on it, no other file was opened, and nothing here says what any word means.

How to read the examples: "f75r.13" means page f75r, line 13. Words are quoted as typed in the file.

"Within-line shuffle" means: keep every line's words, mix their order inside the line. "Line shuffle" means: keep each line whole, mix the order of lines inside a page. "Page shuffle" means: mix words between pages of the same section.

---

## A. Place in the paragraph and the line

### K1-01
- claim: The first word of a paragraph almost always starts with one of the four tall signs p, t, k or f.
- examples: f1v.1 "kchsy"; f1v.5 "potoy"; f9v.1 "fochor"; f79r.7 "polchedy". Exceptions exist: f30v.1 "chschain", f35r.1 "choo".
- test: count paragraph-first words that start with p, t, k or f. Compare with the first words of all other lines, and with a within-line shuffle.
- decides: confirmed if over 70% of paragraph-first words start this way and under 20% of other line-first words do. Killed if the two rates are within 10 points.
- confidence: 97
- reach: across lines

### K1-02
- claim: Words holding p or f (including cph and cfh) pile up along the whole first line of a paragraph, not only in its first word.
- examples: f9v.1 "fochor oporody opy shor daiin qopchypcho qofol shol cfhol daiin"; f76r.1 "potchokor chcfhdy opshdy qolp chcphy chcphdy opshey qofshy opchdy"; f111r.36 "polal shedal pchedy qofchedy pykeor cheefy qopchey opchedal lfchedy pchal"; f34v.1 "ke'chdy chdy chefchy shdy qopchdy shdydy chdalchdy ypchdy chcthdy spaiin".
- test: share of words (leaving out the first word) that contain p or f, on paragraph-first lines against all other lines. Control: line shuffle within the page.
- decides: confirmed if the first-line rate is at least 4 times the other-line rate. Killed if under 1.5 times.
- confidence: 95
- reach: within a line

### K1-03
- claim: Lines that do not start a paragraph begin with a small set of first signs (y, d, s, q, o), and y-, d- and s- starts are much more common there than in the middle of lines.
- examples: f3r.2 "ycheor", f3r.6 "ychtaiin", f3r.8 "ysheor", f3r.10 "ydar"; f9r.4 "yshy", f9r.5 "daiin"; f108v.21 "daiin", f108v.33 "sain".
- test: first-sign spread of line-first words against the same spread for words in positions 2 and later. Control: within-line shuffle.
- decides: confirmed if y-initial words are at least 3 times as common at line start as elsewhere. Killed if under 1.5 times.
- confidence: 95
- reach: within a line

### K1-04
- claim: A common word often appears at line start with one extra sign (d, y, s, o or l) stuck on its front, and that longer form is rare anywhere else in the line.
- examples: "dshedy" starts f75r.16, f75r.31, f75r.42, f78r.8; "sshedy" starts f76v.2, f77r.16, f75r.45; "dchor" starts f4r.2, f9v.2, f22r.8; "ycheor" starts f3r.2, f3r.20, f11v.7.
- test: take pairs X and d+X, y+X, s+X where X is a common word (chor, chol, shedy, chedy, cheol, sheey). Measure how often each form is line-first.
- decides: confirmed if the prefixed forms are line-first over 50% of the time and the plain forms under 15%. Killed if the two rates are within 15 points.
- confidence: 92
- reach: within a line

### K1-05
- claim: In Currier B text, the short s-words sain, saiin, sol, sor, sar and sal are mostly line-first words.
- examples: f76v.27-33 (lines start "daiin", "saiin", "sar", "tchedy", "sair", "tain", "saiin"); f76v.38-41 ("saiin", "sshey", "sol", "sol"); f108v.33, 37, 39, 46, 49, 52 ("sain", "sain", "sain", "saiin", "saiin", "saiin").
- test: share of these six words that sit in line-first place, against within-line shuffle.
- decides: confirmed if over 45% are line-first (chance is about 10%). Killed if under 20%.
- confidence: 90
- reach: within a line

### K1-06
- claim: The word daiin leans to the end of the line in early herbal A pages and to the start of the line in the stars section (Currier B).
- examples: line-final on f37v.2 "dor chol cthor orchochor daiin", f37v.4, f37v.8, f37v.11, f2v.2, f2v.3; line-first on f108v.21, f108v.22, f108v.24, f108v.35, f103v.2, f103v.7.
- test: for daiin, compute share line-first and share line-last, split by herbal A and stars B. Control: within-line shuffle.
- decides: confirmed if line-last share in herbal A is over twice its line-first share, and the reverse holds in stars B. Killed if both sections lean the same way.
- confidence: 65
- reach: across pages

### K1-07
- claim: Words ending in m (dam, am, otam, okam, oram and the like) sit at the end of the line far more than anywhere else.
- examples: f86v5.2 "...otam otam", f86v5.9 "alkam", f86v5.10 "otam ytam", f86v5.11 "olkam"; f112r.4 "taim oram", f112r.8 "dairam"; f104v.1 "dam", f104v.2 "oram".
- test: share of m-final words that are the last word of their line, against within-line shuffle.
- decides: confirmed if over 50% are line-last (chance about 10 to 12%). Killed if under 25%.
- confidence: 95
- reach: within a line

### K1-08
- claim: Words ending in g are also end-of-line words, and they cluster on a few herbal A pages.
- examples: f23r.2 "dain g", f23r.3 "cth? g"; f23v.2 "otchg", f23v.3 "qotcholg", f23v.7 "ylg", f23v.9 "chees g"; f14r.12 "chodalg"; f3r.16 "soleeg".
- test: share of g-final tokens that are line-last, and how many pages hold half of them.
- decides: confirmed if over 50% are line-last and fewer than 15% of pages hold half of them. Killed if under 25% are line-last.
- confidence: 85
- reach: within a line

### K1-09
- claim: In Currier B, short words made of r, l, o and a (ror, rol, ral, ram, rar, lol, lor, lo, ro, oly, ldy) gather at the end of the line.
- examples: f75r.2 "...chekeedy ror", f75r.25 "lchedy ram", f79v.13 "qokeedy ror", f84v.36 "qokeey ror", f115v.9 "lchey ror", f115r.19 "qofchedy ram".
- test: share of these words in line-last place, against within-line shuffle.
- decides: confirmed if over 40% are line-last. Killed if under 20%.
- confidence: 80
- reach: within a line

### K1-10
- claim: The same last word tends to end two or three lines in a row.
- examples: f77r.15, 16, 17 all end "lol"; f79r.31, 32, 33 all end "ol"; f75r.5, 6, 7 all end "qoky"; f84v.17, 18 both end "koldy".
- test: count pairs of neighbouring lines with the same last word. Control: line shuffle within the page (this keeps every line's last word but breaks the neighbours).
- decides: confirmed if the real count is at least 1.5 times the shuffled mean and outside 99% of shuffles. Killed if inside the shuffled range.
- confidence: 70
- reach: across lines

### K1-11
- claim: Lines ending in an m-word also come in runs of neighbouring lines.
- examples: f86v5.9, 10, 11 ("alkam", "ytam", "olkam"); f112r.4, 6, 7, 8 ("oram", "oteeyoram", "oteedyram", "dairam"); f86v3.3, 4, 5 ("am", "am", "ytam").
- test: count neighbouring line pairs that both end in an m-word, against line shuffle within the page.
- decides: confirmed if at least 1.3 times the shuffled mean and outside 95% of shuffles. Killed otherwise.
- confidence: 55
- reach: across lines

### K1-12
- claim: The last line of a paragraph is shorter than the lines before it.
- examples: f1r.6 "ydaraishy" (1 word after lines of 6 to 10); f1r.10 "dain os teody"; f1r.21 "otol daiiin"; f3r.10 "ydar cholcthom".
- test: mean word count of the last line of each paragraph against the mean of the other lines in the same paragraph. Control: line shuffle within the page.
- decides: confirmed if last lines average under 70% of the other lines' length. Killed if over 90%.
- confidence: 92
- reach: across lines

### K1-13
- claim: On many herbal A pages the lines get shorter down the page.
- examples: f4r.5 to f4r.13 (4 words falling to 2); f22v.6 to f22v.16; f93r.5 to f93r.32 (about 30 lines of 3 to 4 words after long opening lines); f35v.1 to f35v.21.
- test: for each page, the link (rank correlation) between line number and word count. Compare herbal pages with stars pages, and with line shuffle.
- decides: confirmed if the herbal mean correlation is below minus 0.2 and the stars mean is near zero. Killed if both are near zero.
- confidence: 65
- reach: across a page

### K1-14
- claim: In the stars section, the first line of a paragraph ends in an m-word more often than later lines do.
- examples: f104v.1 "dam", f104v.12 "chedam", f104v.15 "ram", f104v.32 "am", f104v.35 "am", f104v.37 "arodam" (all paragraph-first lines).
- test: share of paragraph-first lines ending in an m-word against the share for other lines, stars pages only. Also check after matching for line length.
- decides: confirmed if the first-line rate is at least 1.5 times the other-line rate after matching length. Killed if the gap vanishes.
- confidence: 50
- reach: across lines

### K1-15
- claim: In Currier B the second word of a line starts with sh more often than words further along the line.
- examples: f103v.2 "daiin shey", f103v.6 "dain shey", f103v.7 "daiin shey", f103v.8 "sain shey"; f79r.1 "torain shedy", f79r.13 "pshorol shckhy"; f108v.37 "sain sheor", f108v.40 "daiin sheeal".
- test: share of sh-initial words at position 2 against positions 3 and later, in B text. Control: within-line shuffle.
- decides: confirmed if position 2 is at least 1.6 times the later positions. Killed if under 1.2 times.
- confidence: 70
- reach: within a line

### K1-16
- claim: In Currier B, some lines not marked as paragraph starts still open with a p- word, and these lines carry extra p or f words like true first lines do.
- examples: f26v.3 "pchdar opar dar cheeol ofchdy"; f75r.17 "pchedar shepchy lshedary"; f33r.5 "pair or aiin"; f75r.6 "pcheykeeor".
- test: on unmarked lines that begin with p, count other words holding p or f. Compare with unmarked lines that begin with other signs.
- decides: confirmed if the rate is at least 2 times higher. Killed if equal.
- confidence: 50
- reach: across lines

### K1-17
- claim: Words that begin with f are nearly always the first word of a paragraph, and that paragraph is the first on its page more often than chance.
- examples: page-first: f1r.1 "fachys", f7r.1 "fchodaiin", f17r.1 "fshody", f112r.1 "folchey", f113v.1 "folorarom"; later on a page: f13v.6 "foldaiin", f21r.8 "fcho".
- test: (a) share of f-initial words that are paragraph-first. (b) share of f-first paragraphs that are page-first, against the same share for all paragraphs.
- decides: (a) confirmed if over 60%. (b) confirmed if at least 1.5 times the all-paragraph rate. Killed if (a) is under 30%.
- confidence: 60
- reach: across a page

### K1-18
- claim: Paragraphs that open with "pol" belong to Currier B (balneological and stars) and are close to absent in Currier A.
- examples: f79r.7 "polchedy", f79r.21 "pol", f79r.26 "polaiin", f79r.31 "polshey", f79r.35 "polchedy", f79r.39 "polkeey"; f113v.10, 21, 45, 47 "polaiin".
- test: share of paragraph-first words starting "pol", by Currier kind.
- decides: confirmed if B is over 15% and A under 3%. Killed if the rates are within 5 points.
- confidence: 88
- reach: across pages

### K1-19
- claim: Neighbouring paragraphs tend to open with words that share their first two or three signs.
- examples: f107r.30 "pair" and f107r.34 "pairar"; f107v.20 "palar" and f107v.23 "palchar"; f113v.1, 4, 7 "folorarom", "fchoctheody", "fcheshd"; f113v.45, 47 "polaiin", "polaiin".
- test: share of neighbouring paragraph pairs whose first words share the first two signs. Control: mix the order of paragraphs within the section.
- decides: confirmed if at least 1.3 times the shuffled mean and outside 95% of shuffles. Killed otherwise.
- confidence: 55
- reach: across a page

### K1-20
- claim: Paragraph size is a section habit: stars pages are built from many paragraphs of 2 to 4 lines, balneological pages from a few very long ones.
- examples: f103r has about 20 paragraphs, most 2 to 3 lines (f103r.27-29, f103r.33-34); f75r.1-26 is one paragraph of 26 lines; f78r.3-27 is one of 25 lines.
- test: mean and spread of lines per paragraph, by section.
- decides: confirmed if the stars median is 4 or fewer and the balneological median is 8 or more. Killed if the medians differ by under 2.
- confidence: 88
- reach: across a page

## B. Repeats and echoes

### K1-21
- claim: The same word is written twice, three times or four times in a row far more than chance.
- examples: f75r.13 "qokedy qokedy qokedy qokedy"; f40r.9 "okaiin okaiin okaiin"; f86v3.3 "ytaiin ytaiin ytaiin"; f1r.15 "chol chol".
- test: count places where a word equals the next word. Controls: within-line shuffle and within-page shuffle.
- decides: confirmed if the real count is at least 1.5 times the within-page shuffle and above the within-line shuffle. Killed if inside both ranges.
- confidence: 80
- reach: neighbouring words

### K1-22
- claim: Neighbouring words are often the same word with one sign changed.
- examples: f75r.38 "qokeedy qokeedy qokedy qokedy qokeedy"; f43v.6 "qokedal shedy okedal shedy"; f58v.1 "ypar ypal opal opaldaiin"; f88r.19 "qoekol qoekol qockhol okol cheol".
- test: share of neighbouring word pairs at edit distance 1 (one sign added, dropped or swapped). Controls: within-line shuffle and within-page shuffle.
- decides: confirmed if at least 1.3 times the within-line shuffle. Killed if within 5% of it.
- confidence: 85
- reach: neighbouring words

### K1-23
- claim: A line shares more words with the line just above it than with other lines on the same page.
- examples: f108v.38 and f108v.40 (both built on "qokeedy qokeedy ... qokeedy"); f3r.2 "ycheor chor dam qotcham cham" and f3r.4 "schey chor chal chag cham cho"; f77v.11, 12, 13 (each has "qokal chedy"); f75r.37, 38, 39.
- test: for each line, word overlap with the line above against mean overlap with every other line on the page. Control: line shuffle within the page.
- decides: confirmed if overlap with the neighbour is at least 1.2 times the page mean and outside 99% of shuffles. Killed if inside the range.
- confidence: 75
- reach: across lines

### K1-24
- claim: A form that is rare on a page shows up in a tight run of lines, then stops.
- examples: f84v.12-18, "dol" in seven lines running ("dol olkeedy dol teedam", "dokedy dol", "dol ol", "dolkedy", "dol y", "dol sheedy", "dol shckhy"); f25r.3-5, the "chain" family ("chain daiin chain", "chan chaiin qotchain", "dchain cthain daiin daiin cthain"); f86v3.3-7, "ytaiin ... ytam".
- test: for each word type seen 3 to 10 times on a page, the mean line gap between one use and the next. Control: line shuffle within the page.
- decides: confirmed if the real mean gap is under 80% of the shuffled mean and outside 99% of shuffles. Killed if inside the range.
- confidence: 78
- reach: across lines

### K1-25
- claim: Each page leans hard on one ending or one opening that is much less common on other pages of its own section.
- examples: f58v on "-al / -aly" (f58v.5 "qotaiin sholy qotaiin yqokaly okal qokaly okaly"); f86v5 on "yt-" (f86v5.20 "ytaly otaiin ykaiin otal ytar aiin ytaiiil"); f14v on "dy" (f14v.6 "dy dy dy chckhy dchyd"); f17v on "-eol / -ol" (f17v.16 "okcheol chol okeol cthol otcheolom").
- test: for every page, take its most over-used two-sign ending or opening against the section rate. Control: page shuffle within the section.
- decides: confirmed if the real pages' top over-use is higher than in 99% of shuffles. Killed if inside the range.
- confidence: 90
- reach: across a page

### K1-26
- claim: Whole pages choose between "-ain" and "-aiin" forms of the same words, and stay with the choice.
- examples: f75r uses the short form (f75r.14 "sain al keishy qokain dy olshedy qokain chckhy qokain", f75r.24 "qokain ... sain", f75r.26 "dain ol sheol dain"); f77r uses the long form (f77r.16 "qotaiin chedy qokaiin", f77r.18 "daiin ... qotaiin", f77r.34 "qokaiin shedy chedy qolchedy qokaiin qokaiin").
- test: per page, the ratio of -ain to -aiin among words starting qok, qot, d and s. Compare the spread of that ratio across pages with what a page shuffle within the section gives.
- decides: confirmed if the spread across real pages is at least twice the shuffled spread. Killed if about equal.
- confidence: 85
- reach: across pages

### K1-27
- claim: In Currier B herbal pages there is a like choice between "-edy" and bare "-dy" (chedy or chdy, shedy or shdy).
- examples: bare form on f33v.6 "okar chdy chdy oldy okar chdy", f34v.1 "chdy chefchy shdy qopchdy", f95r1.2 "ol chdy chdy qokaiin shdy qokaiin chdy kol chdy"; full form on f26r.4 "qokedy cheos ytedy qokedy ytedy chekedy".
- test: per page ratio of chdy plus shdy to chedy plus shedy; spread across pages against page shuffle.
- decides: confirmed if the spread is at least twice the shuffled spread. Killed if about equal.
- confidence: 78
- reach: across pages

### K1-28
- claim: One ring of writing repeats a string of about 17 single signs four times, with one sign swapped part way through.
- examples: f57v.3 "o l d r v x k m f v t r y I  o l d r v x k m f v t r y c  o l d r v x k m p v t r y c  o l d r v x k m p v t r y c" (f in the first two repeats, p in the last two).
- test: check the line; then search every line for any other run of 8 or more single-sign tokens that repeats.
- decides: confirmed as a one-off if no other line has such a repeat. It would matter more if another were found.
- confidence: 98
- reach: within a line

## C. Short words and spacing

### K1-29
- claim: A free-standing "aiin" or "ain" almost always follows a very short word ending in r, s or l (or, ar, s, r, al, os, es).
- examples: f33r.5 "pair or aiin otaiin ol kor aiin"; f39r.12 "chckhy s aiin olor chls aiin oky ches aiin dal"; f104r.2 "o ar aiin yteeody cheedaiin cheodar s aiin chey tair os aiin".
- test: the word just before each free-standing aiin, aiiin or ain. Control: within-line shuffle.
- decides: confirmed if over 60% of the words before it end in r, s or l and are 3 signs or shorter. Killed if under 30%.
- confidence: 93
- reach: neighbouring words

### K1-30
- claim: The two-sign words ar, or, al and ol follow each other in chains.
- examples: f40r.5 "ar ar or dag"; f34r.14 "or ar y kar ol al oky"; f58r.5 "otar otar char ar al char ar ary"; f111v.36 "ar ar ain olr ar olor".
- test: chance that the next word is in the set {ar, or, al, ol} given the current word is. Control: within-line shuffle.
- decides: confirmed if at least 1.5 times the shuffled rate. Killed if under 1.1 times.
- confidence: 78
- reach: neighbouring words

### K1-31
- claim: The same string is written both split and joined at a few fixed joints: after o, l, r or "eo", before ch, sh, k or l.
- examples: f75v.40 "qol sheedy" and f77v.7 "qolsheedy"; f78v.22 "ol shedy" and f78v.21 "olshedy"; f115v.27 "cheo lkain" and f77v.42 "cheolkaiin"; f111r.42 "l chedy" and f111r.41 "lchedy".
- test: for each neighbouring pair A B, ask whether the joined string AB is itself a word in the file. Control: within-page shuffle.
- decides: confirmed if the real rate is at least 2 times the shuffled rate. Killed if under 1.2 times.
- confidence: 85
- reach: neighbouring words

### K1-32
- claim: In the stars section, a word ending in o is followed by a word starting with l or r far more than chance.
- examples: f104r.30 "okeeo l keeo dain lkeodaiin qokeeo lkeeeey"; f106r.30 "ycheeo lkaiin cho ror sheo l kain"; f113r.14 "ycheo lkchey l chol"; f115v.20 "cheo lor".
- test: chance the next word starts with l or r given the word ends in o, against the base rate of l- and r- starts. Control: within-line shuffle.
- decides: confirmed if at least 3 times the base rate. Killed if under 1.5 times.
- confidence: 90
- reach: neighbouring words

### K1-33
- claim: Words starting "qo" are seldom the last word of a line.
- examples: lines that are full of qo- words but end on another kind: f75r.38 "...qokedy qokeedy ldy", f77r.17 "...qokeedy lol", f78r.7 "...qokedy qokedy s am". A rare exception: f75v.15 ends "qo".
- test: share of qo- words among line-last words against their share among all words, B text. Control: within-line shuffle.
- decides: confirmed if the line-last share is under 60% of the overall share. Killed if over 90%.
- confidence: 65
- reach: within a line

### K1-34
- claim: Around "qok-" words the order is lopsided: sh- words come just before them more than after, ch- words come just after them more than before.
- examples: f77v.12 "lchedy shedal qokedy okal chedy qokal shedy chedy"; f75r.16 "dshedy qokar ... qokain chedy"; f82v.26 "saiin shey qokol chol"; f75v.47 "qokain olshey qokain dar ol shedy qokedy".
- test: count "sh* qok*" against "qok* sh*", and "ch* qok*" against "qok* ch*". Control: within-line shuffle (which makes both orders equal).
- decides: confirmed if sh-before is at least 1.3 times sh-after and ch-after is at least 1.3 times ch-before. Killed if either ratio is under 1.1.
- confidence: 40
- reach: neighbouring words

## D. Labels, rings and diagram pages

### K1-35
- claim: Labels start with "o" (mostly ot- and ok-) far more than words in paragraph text do.
- examples: f68r1.8-36, 26 of 29 labels start with o ("okodaly", "odchecthy", "otcheody" ...); f70v2.2-19; f88r.1-6 ("otorchety", "osal", "orald", "oldar", "otoky", "otaly").
- test: share of label first words starting with o against share of text words.
- decides: confirmed if labels are over 55% and text under 30%. Killed if within 10 points.
- confidence: 95
- reach: across pages

### K1-36
- claim: Labels almost never start with "qo", though qo- words are very common in the text beside them.
- examples: among several hundred labels I saw only a handful: f66r.9 "qotesy", f66r.13 "qokal", f75v.25 "qokal", f75v.56 "qotedy", f67r2.52 "qotoear".
- test: share of labels starting qo against share of text words starting qo on the same pages.
- decides: confirmed if the label share is under a quarter of the text share. Killed if over half.
- confidence: 92
- reach: across pages

### K1-37
- claim: The same few label words come back on pages of quite different sections.
- examples: "otaldy" at f67r1.8, f70v2.17, f88r.12, f101v.2; "otaly" at f70v2.15, f70v1.6, f73r.1, f84r.47, f88r.6; "otchdy" at f67v2.1, f68r1.23, f77r.49, fRos.50, fRos.108.
- test: number of label word types found on 3 or more pages. Control: draw the same number of labels at random from text words of matched length and first sign.
- decides: confirmed if the real number is at least twice the control. Killed if equal.
- confidence: 70
- reach: across pages

### K1-38
- claim: On zodiac pages, labels listed next to each other differ by a single sign, like a chain.
- examples: f70v2.22-25 "otar am", "otar al", "otalar", "otalam"; f70v2.10-11 "otald", "otaldar"; f71r.13 and f71r.16 "otolchdy", "otolchd"; f73r.10-11 "okeey", "okeedy".
- test: mean edit distance between labels that are next to each other. Control: mix label order within the zodiac section.
- decides: confirmed if the real mean is under 90% of the shuffled mean and outside 95% of shuffles. Killed otherwise.
- confidence: 60
- reach: across lines

### K1-39
- claim: Lines written round a ring begin with an o-word, and ring text has close to no qo- words and close to no "-edy" words before the late pages.
- examples: f70r1.2 "oteody ...", f70r1.3 "okeodar ..."; f71r.1 "olkeeody okody okeeedy oky ..."; f71r.12 "oteody oteos ockhhy"; f73r.33 "osaiin".
- test: (a) share of circle lines whose first word starts with o. (b) share of qo- words in circle lines on zodiac and astronomical pages against Currier B text.
- decides: (a) confirmed if over 55%. (b) confirmed if under a quarter of the B text rate. Killed if (a) is under 35%.
- confidence: 85
- reach: across pages

### K1-40
- claim: Two-word entries written along a spoke pair a long o- or y- word with a short second word that starts with d, s, a or ch.
- examples: f67r1.11-18 "ykees ary", "oteey dar", "yto daiir", "okeol sal", "okeey sar"; f68v2.7-18 "otey dalar", "otosey sary", "yteody chetey", "dchedal daiin"; f70r1.8-12 "y saikchy dam", "dchal daim", "yteody sam", "okchy daldy".
- test: first-sign spread of word 1 against word 2 in two-word radius lines. Control: swap the second words between entries, and swap word order.
- decides: confirmed if word 1 starts with o or y in over 70% and word 2 in under 25%. Killed if the two are within 20 points.
- confidence: 72
- reach: neighbouring words

### K1-41
- claim: The tall-sign rule for paragraph starts (K1-01) is much weaker in the small text blocks that sit on diagram pages.
- examples: f67r2 paragraph starts "opodchol" (13), "odaeiin" (16), "ydchos" (19), "oparchy" (23), "yteoor" (26), "ytody" (29), "dosar" (32); f85r2 "sain" (2), "otchs" (12), "okees" (18); f67v2 "okeey" (5), "okeal" (9).
- test: K1-01's rate, split into plain text pages and diagram pages (astronomical, cosmological).
- decides: confirmed if diagram pages are at least 25 points lower. Killed if within 10 points.
- confidence: 80
- reach: across pages

### K1-42
- claim: Some pages carry single signs standing alone beside the text lines, drawn from a small set that overlaps the signs in the f57v ring and the f66r column.
- examples: f75v.2, 4, 6, 8, 9, 11 "s", "l", "l", "o", "r", "s"; f76r.4, 7, 10, 14, 18, 22, 27, 31, 37 "s", "d", "q", "s", "o", "l", "k", "r", "s"; f66r.16-49 a column of single signs (y, o, s, sh, d, f, x, t, l, r, p, c, air).
- test: list every single-sign label; compare the set of signs with f57v.3 and f57v.5; check whether they fall at even line gaps (f76r: every 3 to 5 text lines).
- decides: confirmed if at least 80% of the signs are shared across the three places and the f76r gaps stay between 3 and 5. Killed if the sets barely overlap.
- confidence: 70
- reach: across pages

### K1-43
- claim: Lines of one word stacked at the foot of balneological pages use words shaped like line-first words (starting y, d, s, o), not like mid-line words.
- examples: f75r.49-53 "sols dara", "ychty", "saino", "saldy", "dainy"; f84v.42-51 "okar", "ydairol", "ychckhy", "dshedy", "okchdy", "solchey", "dair oldy", "darchy", "yc'thy", "ochedy".
- test: first-sign spread of one-word lines against line-first words and against mid-line words on the same pages.
- decides: confirmed if they match line-first words (y, d, s share over 60%) and differ from mid-line words. Killed if they match mid-line words.
- confidence: 72
- reach: across lines

### K1-44
- claim: The 15 word labels on f66r do not look like other labels: they start with r, s, d and q, not with o.
- examples: f66r.1-15 "rary", "rals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral".
- test: first-sign spread of this list against all other labels (see K1-35).
- decides: confirmed if under 10% start with o here against over 55% elsewhere. It is a one-page oddity, so it can only be shown, not widely tested.
- confidence: 85
- reach: across a page

## E. Sections, the two Currier kinds, and change through the book

### K1-45
- claim: Words ending "-edy" (chedy, shedy, qokedy, qokeedy, otedy) fill Currier B and are close to absent from Currier A.
- examples: B: f26r.4 "qokedy cheos ytedy qokedy ytedy chekedy", f78r.7 "qokal otedy qokedy qokedy dal qokedy qokedy"; A: f1v, f2v and f15v have none, and use "chol", "chor", "daiin" (f2v.6 "dor chol chor chol keol chy chty daiin").
- test: share of words ending edy per page, by Currier label.
- decides: confirmed if the B median is over 10% and the A median under 1%. Killed if they overlap.
- confidence: 98
- reach: across pages

### K1-46
- claim: The sign cth is common in herbal A and scarce in balneological B, where ckh takes over; and in B the ckh sits inside a ch or sh shell (chckhy, shckhy, checkhy), while in A it more often starts the word (ckhy, ckhey, ckhol).
- examples: A: f15r.3-9 "cthy", "cthy", "cthy dy", "cthy", "ctholy", "cthl"; f52v.9-14 "ckheol", "ckhey", "ckhol", "ckhy", "ckheeey", "ckheey". B: f75r.8 "dsheckhy qokain chckhy", f75r.14 "chckhy", f76v.19 "checkhey olchedy checkhy checkhy".
- test: (a) ratio of cth words to ckh words by Currier kind. (b) share of ckh words where ckh is the first sign, by Currier kind.
- decides: (a) confirmed if the A ratio is at least 3 times the B balneological ratio. (b) confirmed if A is at least 20 points higher. Killed if both gaps are small.
- confidence: 82
- reach: across pages

### K1-47
- claim: Words that start with l (lchedy, lshedy, lkaiin, lkeey) grow through Currier B: rare in herbal B, common in balneological, most common in the stars section, where "lk-" takes off.
- examples: herbal B f26r and f33r have almost none; f76v.35 "lshedy tolchedy lchedy"; f107r.36 "lkaiin lkar", f108r.49 "lchedy ... lkedy lkedy", f111r.11 "dshey lkeedy lkeedy".
- test: share of words starting with l, and with lk, per page in file order through B.
- decides: confirmed if the stars median for lk- is at least 5 times the herbal B median. Killed if under 2 times.
- confidence: 85
- reach: across pages

### K1-48
- claim: Inside Currier B each section has its own stock words: balneological pages favour "qol", "ol", "shedy" and "qokain"; stars pages favour "qokeey", "okeey", "otain" and "aiin" after a short word; herbal B favours "chdy", "okar" and "dar".
- examples: f75v.40 "dlshedy qokain dal qol qol ol sheedy"; f108v.46 "qokalor cheol keol chedy qokeey qokeey ral"; f40r.5 "lokar qokar okar okol ol chedy".
- test: per-section rate of qol, qokeey, okar and chdy. Control: page shuffle across all B pages.
- decides: confirmed if each named word is at least 3 times as common in its own section as in the other two. Killed if under 1.5 times for most.
- confidence: 85
- reach: across pages

### K1-49
- claim: Currier A is not one thing: from f87r on (late herbal and pharmaceutical pages) it is full of "eo" words (cheol, sheol, qokeol, okeol, cheody, ckheo), which are thin in the early herbal pages.
- examples: early: f2v.3 "otchy chor lshy chol chody chodain chcthy daiin"; late: f87r.14 "daiin shol cthey okeol cheor okeeo daiim", f88v.16 "ysheod sheo sheody qokeody qoky chees cheody qokeody dal", f101r.5 "daiin ctheol cheol okor or aiin cheol cho keeodchey okol okeol".
- test: share of words holding "eo" per A page, in file order.
- decides: confirmed if pages from f87r on have a median at least 3 times that of f1v to f38v. Killed if under 1.5 times.
- confidence: 85
- reach: across pages

### K1-50
- claim: In the pharmaceutical pages, "daiin" comes back every few words along a line, like a divider between short groups.
- examples: f89r2.23 "daiin cheok o keol daiin dal dair qokeey okeol daiin ykeody okeeey as cheey okeol"; f101r.8 "kor daiin shok chol chol qoky daiin ol s al ydar daiin or ory okeey daiin shey daiin okol cheor"; f101v.25 "daiin dair yteol chor qockhol daiin ckheey chey kchey".
- test: gaps (in words) between one daiin and the next inside a line. Control: within-line shuffle. A divider would give fewer gaps of 1 and fewer very long gaps.
- decides: confirmed if the spread of gaps is under 80% of the shuffled spread. Killed if equal. Note that "daiin daiin" pairs do occur (f89r2.8), which counts against it.
- confidence: 30
- reach: within a line

---

## Closing answers

### 1. Real text or scrambled control?

My estimate is **about 90% that this is the real text**.

The three things that most drive it:

1. Place in the line and paragraph is fully in order. Tall-sign words open paragraphs, p and f words fill first lines, y-, d- and s- words open other lines, m-words close them, and the last line of a paragraph is short (K1-01, 02, 03, 07, 12). A shuffle of words would wreck this.

2. Neighbours make sense together. Runs like "qokedy qokedy qokedy qokedy", pairs like "or aiin" and "s aiin", split forms like "cheo lkain", and the f57v ring that repeats the same 17 signs four times in the right order (K1-21, 28, 29, 31, 32). A within-line shuffle would break these.

3. Lines echo the lines next to them: three lines in a row ending "lol", seven lines in a row with "dol", the "chain" run on f25r (K1-10, 23, 24). A line shuffle would break these.

What keeps me from 100%: I am not sure how the control was built. A control that moved whole paragraphs or whole pages about, and kept every line as it is, would pass all three checks. The section-level and book-level claims (K1-45 to K1-49) would then be the ones to look at.

### 2. Five strongest claims

K1-04, K1-26, K1-24, K1-02, K1-31.

- K1-04: common words get an extra front sign at line start.
- K1-26: whole pages choose "-ain" or "-aiin".
- K1-24: rare forms come in tight runs of lines.
- K1-02: p and f words fill paragraph first lines.
- K1-31: the same string is written split and joined at fixed joints.

(K1-01, K1-07 and K1-45 are surer still, but they are already well known, so they add less.)

### 3. If real, what way of making it do these patterns suggest?

The patterns point to text that was made line by line and page by page, with the written line as a working unit. Words change shape by where they sit: an extra sign at the front of a line, special endings at the end, tall signs at the top of a paragraph. That means the writer knew where each line would break while forming the words, or shaped the words to the place. The many near-repeats beside and above each other suggest that new words were often made by looking at words just written and changing one sign. The loose spacing at a few fixed joints suggests the writer was working with smaller pieces (front bits, middle bits, end bits) and was not always sure where one word stopped. Each page settles into its own favourite forms, and whole sections share stock words, which fits a writer (or several) with habits that drift over sittings. Labels and ring text use a narrower stock than paragraphs, so the writer treated them as a different kind of writing. None of this tells us whether there is content underneath; it only says the surface was shaped strongly by position, by what was nearby, and by page-by-page habit.
