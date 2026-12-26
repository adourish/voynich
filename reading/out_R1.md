# Reader R1: pattern claims for copy_R.txt

## Short answer

I think this file is the scrambled control. My probability that it is the real text is about 3 in 100.

I read all of it (about 4,380 lines) with the Read tool only. I ran no code on it and opened no other file.

One honest note. I already know a little about this manuscript from general knowledge, and that knowledge helped the verdict. I say where it did. The pattern claims below are from the file alone.

What I see in this copy: the patterns that belong to a whole page, a section or a word's own shape are very strong. The patterns that depend on where a word sits (start of a paragraph, start or end of a line, next to which other word) look flat. So most claims below are about pages and sections. Claims 37 to 44 are "this looks flat here" claims. They are the ones that should come out differently on the other copy.

How to read each claim: "shuffle" means a control where words are moved around at random inside the stated unit, with line lengths kept.

---

## A. The two Currier kinds and the sections

### R1-01
- claim: Pages marked Currier B are full of words ending in -edy (chedy, shedy, qokedy, qokeedy, otedy); pages marked Currier A have almost none.
- examples: f75r line 5 "qoky otedy qokedy lch qokedy shey dar chekeedy shedy dy"; f26r line 1 "qokedy chedyfchy dchdy ok qokedy qokedy oloy dchey otal"; f15v (A) has no -edy word on the whole page.
- test: share of words ending in -edy on each page; compare A pages with B pages; control = shuffle the A/B tags across pages.
- decides: confirmed if B pages average above 15% and A pages below 2%; killed if the two overlap widely.
- confidence: 97
- reach: across pages

### R1-02
- claim: Currier A pages are built from a small set (chol, chor, daiin, cthy, sho, shol) with words ending in -ol and -or; these are thin on B pages.
- examples: f15v line 5 "otchol kan chor dar chor chol"; f2v line 2 "cheaiin kcho chees daiiin shy chor chol o chor"; f56v line 8 "chol aiin dal qoteey ol".
- test: share of chol + chor + shol + shor per page, A against B; same tag shuffle.
- decides: confirmed if A is at least 5 times B; killed if under 2 times.
- confidence: 95
- reach: across pages

### R1-03
- claim: The bench signs (cth, ckh, cph, cfh) start words on A pages (cthy, cthor, cthol) but sit inside words on B pages (chckhy, shckhy, chcthy, checkhy).
- examples: f15r line 1 "cthy cthy chodaiin daiin shocthy sol ytol"; f76r line 3 "chedy shed qol chckhy sheey shedy shedy okeedy"; f96v line 5 "ytear ctheor socthh dain sosar".
- test: for every word with a bench sign, note if the sign is first; compare A with B; control = tag shuffle.
- decides: confirmed if "bench sign first" is above 40% in A and below 15% in B; killed if the gap is under 10 points.
- confidence: 90
- reach: across pages

### R1-04
- claim: Currier A is not one thing: early herbal A pages (f1 to f30) use "ch + o" words, late herbal A and the pharmaceutical pages (f87 to f101) use "ch + eo" words (cheol, cheody, sheol, ckheody).
- examples: f15v line 4 "cthoiin daiin chol okaiin chy" (early); f96r line 7 "chockhy sheol oteodsho shocthody sheol oteeor dory" (late); f101r line 9 "sheey dar dairin cheol oiiin shey cheol yteol or sheam okeol sheol".
- test: share of words containing "eo" per A page against page order; rank correlation; control = shuffle page order within A.
- decides: confirmed if the correlation is above 0.5; killed if below 0.2.
- confidence: 88
- reach: across pages

### R1-05
- claim: Pharmaceutical pages have their own favourite endings, -eol and -eody (cheol, qokeol, okeol, cheody, qokeody).
- examples: f88v line 17 "qoeey qockhol qokeo qokeody qokeody qotody qoekeol qokeom"; f89r2 line 27 "cheor cheeody lkeopol cheoldy keey daiin cheol keey cheor qol okeeol"; f100v line 18 "qokeol chol s chol sh qokomo ol chotor okeol soral araroy".
- test: share of words ending -eol or -eody per section; control = shuffle section tags over A pages.
- decides: confirmed if pharmaceutical is at least double herbal A; killed if within 1.3 times.
- confidence: 90
- reach: across pages

### R1-06
- claim: One early A page, f17v, already uses the late "-eol / -eor" vocabulary and so looks out of place among its neighbours.
- examples: f17v line 6 "chkor chey oekor okeol chor oldaiin"; f17v line 12 "okcheol cthor cthol cheeor oytor s"; f17v line 22 "d chol oteol keeor okol okeol ykeey".
- test: cluster pages by word-ending counts; see where f17v lands; control = how often a random early A page lands in the late group.
- decides: confirmed if f17v groups with f87 to f101 and under 5% of other early pages do; killed if f17v groups with its neighbours.
- confidence: 65
- reach: across pages

### R1-07
- claim: The page f58 (tagged stars, Currier A) does not look like other A pages; it is built on "al" and "ar" (okal, otal, dal, chal, qokal, -aly) and reads closer to B.
- examples: f58r line 22 "olchey sheeetchy daly dal dalal chody dal ytaipom qoky chaly"; f58r line 40 "sholar olol torchey ar dalchy dalols osal otalchal ar"; f58v line 36 "qokain qokal qokar ckhey cheal qokalor dar ckhar".
- test: train a simple A-or-B score on word endings from all other pages; score f58r and f58v.
- decides: confirmed if both score on the B side or in the middle third; killed if clearly A.
- confidence: 70
- reach: across pages

### R1-08
- claim: Words starting with qo- are very common in the bath pages (balneological) and rare in ring text, spoke text and labels.
- examples: f77r line 33 "qokaiin qotaiin qeey cheey qotey sheedy lol qotedy qotal"; f70v2 line 1 (a ring of about 45 words) has one qo- word, "qoteeal"; f68r1 labels 8 to 36 have none.
- test: qo- share by section and by kind of line; control = shuffle the kind tags within a page.
- decides: confirmed if paragraph text is at least 4 times ring + label text; killed if under 2 times.
- confidence: 95
- reach: across pages

### R1-09
- claim: Zodiac ring text is dominated by ote- words (oteey, oteody, oteos, oteodal).
- examples: f70v2 line 1 "oteos oteeo otees teey oteody oteody dateey choeteedy qoteeal shchey oteey oteedy oteeos oteeoal"; f71r line 1 "oekeeey chy oteeschey oteey ykees oto okeeees okeoky shey oteodal"; f73r line 22 "shetee daiin oteey oteey s ykeydam".
- test: share of words starting ote- in zodiac rings against all other text.
- decides: confirmed if zodiac is above 15% and the rest under 4%; killed if the gap is under 2 times.
- confidence: 92
- reach: across pages

### R1-10
- claim: The star-chart and cosmological pages (f67 to f70) use e-rich words without the -dy ending (okeey, oteey, cheo, ykeeody, dair, sar), so they sit between A and B.
- examples: f68v1 line 1 "eky cheekchey chkorchy aiin opain ykeey keey shes okeyteey"; f67r1 line 5 "sheees saiin oteochedy s cheol al oteesy"; f68v2 line 5 "shey shcthey qoeeey chody daldy okeey dam scheos teeody".
- test: for each page, -edy share and "chol/chor" share; plot; these pages should be low on both.
- decides: confirmed if most f67 to f70 pages are below 5% on both; killed if they match B.
- confidence: 78
- reach: across pages

---

## B. Things that change through the book

### R1-11
- claim: Words starting with l- (lchedy, lkaiin, lkeedy, lkar, lshedy) are nearly absent early, appear in the bath pages and peak in the last (stars) section.
- examples: f115v line 25 "lchedy qokchy chol lkaiin chddy okchedy lchedy lkain otchd qokar"; f107v line 1 "qokol qokaiii raiin lkam ky lkaiin rag lkeedy chcthy lcheol kolkar"; f15r (early) has none.
- test: l-initial share per page against page order.
- decides: confirmed if under 0.5% before f26 and above 6% in f103 to f116; killed if flat.
- confidence: 93
- reach: across pages

### R1-12
- claim: Words starting with r- (raiin, rain, rar, rol, ror, rchedy, rshedy, ram) are a late feature too, starting around f75.
- examples: f77v line 33 "qokedy qol ol dar lshedy rolchedy qoty raiin rar checkhy"; f115v line 3 "racthy ycheeol dalchdy lchedy lkchedy oteeo cheeody chey rokeedy"; f103v line 6 "okeor rar oleeedy qokaiin".
- test: r-initial share per page (words of two or more signs) against page order.
- decides: confirmed if at least 5 times higher from f75 on; killed if under 2 times.
- confidence: 90
- reach: across pages

### R1-13
- claim: The short word "qol" (and sol, lol, rol) belongs to the bath pages f75 to f84 and almost nowhere else.
- examples: f78v line 10 "qokedy qol cheef sheedy qol olchedy lchedy ety"; f77v line 30 "olchey dalchey qol chedy qol cheey qoked lkaiin fchedy"; f77r line 35 "sl cheety chealy qokeey cheedy lol qokeedy olchey".
- test: count of qol per 100 words by page.
- decides: confirmed if over 80% of all qol are on f75 to f84; killed if under 50%.
- confidence: 88
- reach: across pages

### R1-14
- claim: The lone word "ol" and the ol- start (olkedy, olshedy, olchedy, olkain) peak on f78v to f81v.
- examples: f78v line 15 "chedy ol lchey shey shedy ol otain ol qokal"; f79r line 18 "ol ol cheey aror ol cholchey tshey ory cheory ol"; f81r line 14 "ol oky or chedy ol chey".
- test: share of "ol" + ol-words per page; compare with a control where words are shuffled across all B pages.
- decides: confirmed if those pages are above 15% and other B pages average under 6%; killed if no clear peak.
- confidence: 88
- reach: across pages

### R1-15
- claim: "daiin" is the commonest word on A pages, drops on the bath pages (where dain and sain stand in) and comes back in the stars section.
- examples: f37v lines 19 to 21 "daiin dchor tody daiiin / cheoky saiin daiin daiin ytoiin / tom daiin ytchor daiin"; f75r (53 lines) has no "daiin" but has "dain", "sain", "dainy"; f104r line 33 "daiin cheody olkeedy chedam daiir".
- test: daiin per 100 words by page; also ratio dain : daiin.
- decides: confirmed if herbal A is above 6, bath pages below 2, stars above 2; killed if flat.
- confidence: 85
- reach: across pages

---

## C. A page has its own favourite tail, used with every front

### R1-16
- claim: Whole pages choose between the endings -ain and -aiin: some pages write qokain, okain, otain, dain, sain; others write qokaiin, okaiin, otaiin, daiin, saiin.
- examples: f75r line 11 "qokedy olsheedy shedy otar qokain chedykar qoty daly qokain qokain"; f77r line 11 "qoteey saiin dalo qopchedy qolkain qokaiin dy chedy qokaiin"; f111v line 9 "qotainaly qotain rolkeey lkain okain qopchedy shal qokeey kain qotedy oteain okain".
- test: for each page, -ain count over (-ain + -aiin); compare the spread across pages with a control where words are shuffled across pages of the same section.
- decides: confirmed if the real spread is at least 3 times the control spread; killed if it is the same.
- confidence: 90
- reach: across pages

### R1-17
- claim: When a page favours one tail, that tail shows up after every front (ok-, ot-, qok-, qot-, lk-, ch-, sh-); the page picks the tail, not the whole word.
- examples: f111v lines 8 to 16: okain, otain, qokain, qotain, lkain, kain, alkain, sheokain, chekain, cheokain; f86v5 line 30 "losair shor otar lkey ykar ytaiin ykar qokeey qokar" (tails -ar and -aiin on y-, ot-, qok-); f108r line 11 "qokey otedy qokedy chedl qokeedy shedy" (-edy on all fronts).
- test: split words into front and tail; a table of counts by page, front and tail; measure how much "page with tail" explains against "page with front".
- decides: confirmed if page-with-tail explains at least twice as much; killed if equal.
- confidence: 82
- reach: across a page

### R1-18
- claim: ch- and sh- versions of the same word travel together: a page rich in chedy is rich in shedy, a page rich in cheol is rich in sheol, chor goes with shor.
- examples: f84r line 13 "oly chedy shedy keedy qokain"; f88r line 9 "sheoldg orchor shekor chol cheojam sheor dar chor chol cheol"; f4r line 2 "shor chaiin shain shol chor daiin shol chy sheey".
- test: for each tail X, correlation across pages of the counts of ch+X and sh+X, after removing page length; control = shuffle words across pages in the same section.
- decides: confirmed if the median correlation is above 0.5 and the control is near 0; killed if under 0.2.
- confidence: 85
- reach: across pages

### R1-19
- claim: Inside the stars section, neighbouring pages split into "ch pages" (qokchedy, qotchedy, lkchedy, otchdy) and "ee pages" (qokeedy, okeedy, lkeedy, oteedy).
- examples: f115r line 23 "qotchedy cheo ro olchy okaiin ar chey qokar y qokar ar qofchedy"; f115v line 26 "chdaiin otchedy lky lky qopchyr otaiin sheey qotchy lpchdy al qotchey"; f108v line 26 "lkedy okeey qokeedy qokain shey shckhaiin qokedy lkedy qokeey qokeedy qokeedy".
- test: per stars page, count of words with k or t followed by ch, over those with k or t followed by e; see if pages fall into two groups and if the groups follow sheets of the book.
- decides: confirmed if the ratio differs by at least 4 times between f113/f115 and f108/f111; killed if under 1.5 times.
- confidence: 80
- reach: across pages

### R1-20
- claim: Also inside the stars section, some pages are "aiin / ar / al pages" with few -edy words (f106v, f107r, f107v, f113v) and others are "-edy pages" (f108r, f108v, f111r).
- examples: f107r line 19 "oteey qotaiin chey ytaiin lor lkeey chaiin kaiiin chody chedy lkaiin tain"; f113v line 23 "oteedy aloiiin llor otain ykaiin lo otecheedy saraiin okar oteol otar okaiin otaiin"; f108r line 1 "otedy okedy okedy qokeedy okedal shol opchdy lkeam chedy okeedain chckhy".
- test: -edy share against -aiin share per stars page; look for two groups.
- decides: confirmed if the two measures are strongly opposite (correlation below -0.5); killed if unrelated.
- confidence: 78
- reach: across pages

### R1-21
- claim: Single pages have a private favourite shape far above the level of their section.
- examples: f56r "chok-" in lines 1, 2, 4, 7, 9, 10, 11, 12 (line 4 "chokor chok keey chor kchey cthol chos chotol"); f25r "-ain" (line 3 "chotchy daiin dchain otor cthain sheear otaiir fcholdy chain"); f86v5 y-words (line 27 "fchcfhy ytar aiin ytchy otodaiin shy pshody or qokeeey otaiin ykar"); f93r "shod-/chod-" (line 31 "shody chol chody keol").
- test: for each word type, the largest share that one page holds; compare with shuffling words across pages of the same section and Currier kind.
- decides: confirmed if at least 3 times as many "one-page" types as the control; killed if about equal.
- confidence: 90
- reach: across a page

### R1-22
- claim: Words ending in -m bunch on a few herbal pages (f3r, f24r, f54r) and are rare on the pages around them.
- examples: f3r line 17 "qokody otaldam chom qotcham soeom"; f24r line 5 "cheol dal chees ckham ychor s dam"; f54r line 12 "or dom s dam dam kodl chocphy opcheol qopchol okol".
- test: -m words per page against an even spread (same total, random pages).
- decides: confirmed if these three pages each hold over 4 times their expected count; killed if under 2 times.
- confidence: 85
- reach: across a page

### R1-23
- claim: The lone sign "s" written as a word bunches on particular pages, mostly late herbal A.
- examples: f93r line 28 "sol s s ckcho", line 24 "shol s kodshol schos", line 20 "qokor qokol s"; f90r2 line 1 "chos s ol s toealchs ykeeody"; f90v1 line 8 "sheor s cheey s or qocheoto sheol cheo pcheor".
- test: count of the word "s" per page against an even spread.
- decides: confirmed if a handful of pages hold over a third of all cases; killed if evenly spread.
- confidence: 85
- reach: across a page

### R1-24
- claim: Which single signs stand alone depends on the Currier kind: lone d, y, s on A pages; lone l and r on B pages.
- examples: f38v line 2 "dain okchop s daldy keey dain choiin s o d" and line 3 "o s char oteol d aiiin"; f111r line 1 "oxar chekeedy okedain al dal l raiin"; f113v line 29 "qokeey qotam roral r l qofcheol qokchedy r qokeeedy".
- test: counts of one-sign words by sign and Currier kind; control = tag shuffle.
- decides: confirmed if lone l and r are at least 5 times commoner in B and lone d is commoner in A; killed if no split.
- confidence: 82
- reach: across pages

---

## D. Labels, rings and spokes

### R1-25
- claim: Labels beside pictures start with "o" (ot-, ok-, op-, of-) far more often than words in paragraphs do.
- examples: f68r1 labels 8 to 14 "otor, ytchody, okodaly, otchdy, okoldy, ocphy, dolchedy"; f82r labels 34 to 38 "okal, okairady, okor, darol, okaldy"; fRos labels 12 to 19 "otchdy, opchdam, okchdy, oda, ofary, opar, otodedy, otol".
- test: share of o-initial words among label words against text words on the same pages; control = shuffle the label/text tag within each page.
- decides: confirmed if labels are above 55% and text below 30%; killed if the gap is under 10 points.
- confidence: 97
- reach: across pages

### R1-26
- claim: Labels almost never start with qo-, though qo- is the commonest start in the text beside them.
- examples: f75v labels 2 to 11 "daldy, ytedy, opal, otedy, lol, saral" next to text such as line 3 "otedy olchedy qokeed qol qokedy sol otey qokain qoky okedy qo"; f84r labels 1 to 12 have no qo-; rare exceptions f75v line 27 "qotedy" and line 32 "qokal".
- test: qo- share in labels against text on pages that have both.
- decides: confirmed if labels are under a quarter of the text rate; killed if over half.
- confidence: 93
- reach: across pages

### R1-27
- claim: Zodiac and bath labels come in ot- / ok- twins with the same tail (otedy and okedy, otaly and okaly, oteody and okeody, oteos and okeos).
- examples: f84r labels 5 and 6 "okedy", "otedy"; f73r labels 2 and 3 "otedy", "okeody", and 16 and 17 "okeos", "otaly"; f73v labels 13 and 17 "okeody", "oteody".
- test: for each label of the form ot+X, check if ok+X is also a label in the same section; control = re-pair fronts and tails at random.
- decides: confirmed if twins are at least twice the control; killed if equal.
- confidence: 75
- reach: across a page

### R1-28
- claim: Spoke (radius) lines are very short and regular, often exactly one or two words, and start with o- or y- like labels.
- examples: f68v2 lines 7 to 18: twelve spokes of two words each ("yteody adairchdy", "otey choteey", "dalar chetal"); f67r1 lines 8 to 19 ("sal", "seeaiir", "sar", "ykees ykeeody"); f70r1 lines 14 to 19, one word each ("yteody", "chodal", "opar", "sam").
- test: words per spoke line; share starting o- or y-; compare with paragraph lines.
- decides: confirmed if the median is 2 or less and o-/y- starts are over 55%; killed otherwise.
- confidence: 85
- reach: across lines

### R1-29
- claim: On f76r a column of single signs runs down the page between the text lines, one every three to six lines.
- examples: f76r label lines 4 "s", 7 "r", 10 "q", 14 "k", 18 "o", 22 "d", 27 "s", 31 "l", 37 "s"; compare f66r labels 3 to 5 "s, f, x" and the single signs in the f57v rings.
- test: list all pages where single-sign labels form a run; check if the signs match those used on f66r and f57v.
- decides: confirmed if the three pages share most of their sign set; killed if they share fewer than half.
- confidence: 80
- reach: across pages

### R1-30
- claim: On f57v the rings mix single signs (including the rare v, x, m) with ordinary words, and in this copy the single signs follow no repeating order.
- examples: f57v line 3 "v v dkedar ofol x m r k y v v v l v r o r l s g yty"; f57v line 2 "c d s yf d p dal karody t das chedaiin"; f57v line 5 "o ar aiin defo v ch' d a y sal m oty".
- test: take the single signs in ring order; look for any sequence of 6 or more that comes back; control = shuffle within the page.
- decides: a repeating run of 10 or more signs would show real order (and would mark a copy as unscrambled); none means no order. In this copy I expect none.
- confidence: 85 (that none is found here)
- reach: across lines

---

## E. Odd signs and odd shapes

### R1-31
- claim: The sign "b" only ever comes at the very end of a word, after two or three e's, and nearly always on herbal A pages.
- examples: f4v line 2 "oleeeb"; f5r line 3 "oteeeb"; f7v line 1 "okshodeeeb" and line 7 "choteeeb"; f14r line 13 "oeeeb"; f20r line 8 "cheeeb".
- test: list every word with b; check position and the two signs before it.
- decides: confirmed if over 90% are final and follow "ee"; killed if b appears freely.
- confidence: 93
- reach: neighbouring words (inside a word), but spread across pages

### R1-32
- claim: The sign "x" bunches on a few pages (f57v, f66r, the big fold-out fRos, f55r) and is missing from long runs elsewhere.
- examples: f66r line 52 "chxar shckhar tosheo" and line 67 "axor ytarody"; fRos labels "dxar okaramal" (8), "xoltedy" (89), "soshxor opchdy" (107); f55r line 3 "chek xar dl or" and line 13 "or xaloeees shar".
- test: pages holding x against an even spread.
- decides: confirmed if four pages hold over half of all x; killed if spread evenly.
- confidence: 85
- reach: across pages

### R1-33
- claim: Words ending in -g, and a lone "g", bunch on f23r and f23v.
- examples: f23r line 4 "ol chor dal okchy g daiidal okar" and line 7 "alg y qokshy qokaiin dchar ykyka g okol"; f23v line 5 "dor g chy otshy okchey", line 6 "g otchg sho qokol al", line 12 "dain ylg okchaldy qokaiin".
- test: g-final words and lone g per page against an even spread.
- decides: confirmed if this one leaf holds at least 5 times its share; killed if under 2 times.
- confidence: 85
- reach: across a page

### R1-34
- claim: Doubled-sound words (arar, alal, olol, oror, rar, lol, dalal, kalkal, daldal) are a B and zodiac habit and are rare on A pages.
- examples: f70v2 label 27 "arar" and f71r label 17 "arar"; f107r line 1 "kalkal" and f107v line 6 "kalkal"; f103v line 13 "lcheey pol okechdy shedy rar ol chey".
- test: count words made of one short piece written twice (or nearly) per section; control = tag shuffle.
- decides: confirmed if B + zodiac hold at least 4 times the A rate; killed if under 2 times.
- confidence: 72
- reach: across pages

### R1-35
- claim: In the stars section two ordinary words are often written as one long word (a common word glued to a common word).
- examples: f107r line 27 "olkeeolkeeo"; f111v line 2 "shedaitain", line 37 "chedkain"; f107v line 37 "polcheolkain"; f103r line 2 "oteeylshedy".
- test: count words of 9 or more signs that split cleanly into two words each seen 5 or more times; per section.
- decides: confirmed if stars has at least twice the rate of herbal B; killed if equal.
- confidence: 65
- reach: neighbouring words

### R1-36
- claim: "checkhy / sheckhy" (with an e before the bench sign) is a bath and stars form; herbal B writes "chckhy / shckhy".
- examples: f76v line 29 "okaiin chlaiiin qokol dedy qol chckhy checkhy teedy" (both forms); f77r line 18 "qokaly chetey qolal sheckhey"; f33v line 5 "oldy chedy okchy dy orain dy dy otody dal chdy chckhy".
- test: ratio of e-before-bench forms to plain forms, by section.
- decides: confirmed if herbal B is under 10% and bath + stars over 25%; killed if equal.
- confidence: 70
- reach: across pages

---

## F. Place and order: flat in this copy (the tests that should split the two copies)

### R1-37
- claim: In this copy the first word of a paragraph is no more likely to start with p, t, k or f than any other word.
- examples: f76v paragraph starts (lines 1, 10, 16, 25, 34, 37): "daiin", "ochedy", "okeedy", "shcthedy", "otedy", "qokaiin"; f103r paragraph starts (lines 1, 5, 8, 13, 16, 18): "keedy", "cheedalaiin", "okeey", "chckhey", "lsheey", "okaiin".
- test: share of paragraph-first words starting with p, t, k or f against all words; control = shuffle words inside the page.
- decides: flat (within 1.5 times of all words) backs this claim and marks a scrambled copy; a rate of 3 times or more kills it and marks order.
- confidence: 85 (that it is flat here)
- reach: across lines

### R1-38
- claim: In this copy words with p or f (pchedy, opchedy, qopchedy, ofchedy) are spread through all lines of a paragraph, not gathered on its first line.
- examples: f79v line 15 (third line of a paragraph) "ofchedy checthy lsheckhedy pchey sheky otey olkam qol"; f111v line 13 "alchedar opchdal cheodain lcheey alkain al qopchey chedy keedy qopchedy otain chey"; f76v line 40 "sar opchedy qoyky kedy ror saiin".
- test: share of p/f words on paragraph-first lines against other lines; same control.
- decides: flat (ratio under 1.3) backs it; a ratio of 2 or more kills it.
- confidence: 85 (flat here)
- reach: across lines

### R1-39
- claim: In this copy the ends of lines carry no special words: words ending -m and -g ("dam", "am") turn up mid-line as often as at the end, and line-first words look like any others.
- examples: f33v line 8 "otal dam dar dy aiin dar ar oram ar ty kam tokar cthy okedy"; f34r line 11 "otey tam cheky chdaly qotedy ar dam chodar dar"; f112r line 34 "otaiin qokey chokeey chey am al qokedy dchedy".
- test: share of -m words in last place against chance (1 over line length); share of each first sign in first place against elsewhere; control = shuffle inside each line.
- decides: flat (within 1.3 times) backs it; -m at line end 3 times or more over chance kills it.
- confidence: 80 (flat here)
- reach: within a line

### R1-40
- claim: In this copy the same word twice in a row happens about as often as the page's own word mix would give by chance.
- examples: f84r line 28 "dar shedy shedy shedy qol"; f75r line 19 "qokeedy qokeedy ol qokshedy"; f89r2 line 8 "daiin daiin daiin chody sheol"; f25v line 3 "daiin daiin daiin qochol".
- test: count same-word neighbours; control = shuffle words inside each page 1,000 times.
- decides: within the control range backs it; 1.5 times or more above the control kills it.
- confidence: 75 (at chance here)
- reach: neighbouring words

### R1-41
- claim: In this copy neighbours that differ by one sign (qokedy then qokeedy, okain then qokain) are also at the chance level for the page.
- examples: f75v line 10 "qokedy ycheedy qokeedy qokain"; f108r line 1 "otedy okedy okedy qokeedy okedal"; f58v line 36 "qokain qokal qokar".
- test: count neighbour pairs one edit apart; control = shuffle inside the page.
- decides: within the control range backs it; 1.3 times or more above kills it.
- confidence: 65 (at chance here)
- reach: neighbouring words

### R1-42
- claim: In this copy a line does not echo the line above: a word is as likely to come back five lines away as one line away, so repeats are a whole-page effect.
- examples: f37v "daiin" on lines 1, 2, 3, 4, 5, 9, 10, 12, 18, 19, 20, 21, 22; f56v "chol" on lines 1, 2, 4, 5, 7, 8, 9, 12, 15; f78v "qol" on lines 5, 9, 10, 11, 16, 19, 25, 27, 30.
- test: chance that a word type in line n is also in line n+k, for k = 1 to 8, inside a page; control = shuffle the order of lines.
- decides: a flat curve backs it; a clear drop from k = 1 to k = 5 (20% or more) kills it and shows local echo.
- confidence: 80 (flat here)
- reach: across lines

### R1-43
- claim: In this copy paragraphs on one page share one word mix; no paragraph has words of its own.
- examples: f103v, 14 short paragraphs, each with the same "qokeey, shey, shedy, oteedy, lchedy" mix (lines 1 to 46); f76v paragraphs at lines 1, 10, 16, 25, 34, 37, all "chedy, qokeedy, otedy, lchedy"; f58v paragraphs at 1, 23, 29, 34, all "qokal, okal, qokair".
- test: word overlap of line pairs in the same paragraph against line pairs in different paragraphs of the same page.
- decides: equal overlap backs it; same-paragraph overlap 15% or more higher kills it.
- confidence: 75 (equal here)
- reach: across a page

### R1-44
- claim: The layout is kept even though the words are not: stars pages are cut into many short paragraphs whose last line is short, and bath pages end in a stack of one-word lines.
- examples: f103r paragraph-last lines 15 "qoedy qokey chckhy qoteey l", 23 "ar oteedy shedy sar sheal", 34 "chedy chedy opcheol"; f84v lines 42 to 51, one word each ("dam", "qokeedy", "yfchedy", "dchey", "shey", "sain"); f75r lines 49 to 53 ("qoky or", "sheol", "okey", "qokedy", "yshedy").
- test: words in the last line of each paragraph against other lines; and whether the one-word lines hold unusual words or everyday ones.
- decides: last lines under 60% of the usual length confirms the layout part; in this copy the one-word lines should hold everyday words (a real copy may not).
- confidence: 90
- reach: across lines

---

## Final answers

### 1. Real or scrambled?

Scrambled. Probability that this file is the real text: about 3%.

The three things that drive this most:

1. The first words of paragraphs look like any other words. Words with p and f are spread through every line (R1-37, R1-38). From general knowledge I expect the real book to gather those at paragraph starts, and here it does not.
2. Nothing marks the ends or starts of lines (R1-39), and lines do not echo their neighbours (R1-42). Every repeat I could find is explained by the page's own word mix.
3. The f57v rings mix single signs and long words with no order (R1-30), and the first page does not open with the word I remember it opening with ("fachys" sits in line 11 of f1r here, mid-line). That last point is memory, not something I looked up.

The picture that fits: words were shuffled inside each page, with page, line lengths, paragraph marks and labels left in place. That is why page and section patterns are loud and place patterns are silent.

I am not sure how labels and ring text were treated. Labels look untouched (the o- start and the ot-/ok- twins are intact).

### 2. Five strongest claims

- R1-17: a page picks a tail and uses it after every front.
- R1-16: whole pages choose -ain or -aiin.
- R1-04: Currier A drifts from "ch + o" words to "ch + eo" words through the book.
- R1-25: labels start with o-, and (R1-26) avoid qo-.
- R1-11: l- words (with r- words, R1-12) arrive late and grow.

### 3. If this were the real text, what way of making it do these patterns suggest?

The patterns that survive here point to a maker who built words from a small stock of fronts (qok-, ok-, ot-, ch-, sh-, lk-, y-) and tails (-edy, -eey, -ain, -aiin, -al, -ar, -ol, -or, -eol), and who, on any given page, kept reaching for the same one or two tails while changing the front freely. The favoured tail changes from page to page and sometimes from sheet to sheet, and the whole stock drifts slowly through the book (new fronts such as l- and r- appear late; the A pages move from "ch + o" to "ch + eo"). Labels are made by a narrower rule than running text: nearly always an o- front and almost never qo-. That reads like a process with a short memory of what was just written on the same page (copying and lightly changing nearby words, or working from a small table that was swapped or re-set page by page), carried out in separate sittings or by different hands with different habits. This copy cannot say anything about order inside a line or paragraph, because that order seems to have been removed; the place tests in part F are the ones to run on the other copy.
