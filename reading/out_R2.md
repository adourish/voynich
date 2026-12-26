# Reader R2: structure above the line, file copy_R.txt

I read the whole file (4,381 lines) with the Read tool only. No code, no other files, no web.

Short answer: I think this copy is the scrambled control. The page layouts look real, but the words inside each page look as if they were dealt out at random. Nearly every pattern I can see is one that would survive shuffling the words inside a page.

How to read the claims: some say "this pattern is here" and some say "this pattern is missing here". The "missing" ones are just as testable. If the other copy shows them and this one does not, that is the difference between the two copies.

"Shuffle" in the tests means: keep each page's lines and line lengths, and move the words around at random. I name which words are moved in each test.

---

## A. Things that differ from page to page and section to section

### R2-01
- claim: Each page has its own few favourite words, used again and again on that page and far less on most other pages.
- examples: f75r line 11 "qokain chedykar qoty daly qokain qokain" and line 26 "qokain chey aly dara lor qokain"; f58v line 11 "qokal qokal okeor qokar"; f108r line 1 "otedy okedy okedy qokeedy okedal"; f89r2 line 8 "daiin daiin daiin chody sheol".
- test: For each page, take its top five words and measure what share of the page they fill. Compare with pages rebuilt by drawing words at random from the whole section.
- decides: Confirmed if the real top-five share is at least 1.3 times the section-shuffled share on most pages. Killed if the ratio is near 1.
- confidence: 92
- reach: across a page

### R2-02
- claim: Pages marked Currier B are full of words ending in "-edy" (chedy, shedy, qokeedy), and pages marked Currier A have almost none and use chol, chor, daiin instead.
- examples: f26r line 1 "qokedy chedyfchy dchdy ok qokedy qokedy" (B); f25v line 3 "daiin daiin daiin qochol orcho daiin" (A); f41r line 7 "shedey qokedy ytcheeky yteedy" (B); f2v line 1 "chy shol keol dair loeees chor chor sho" (A).
- test: Share of words ending "-edy" per page, A pages against B pages.
- decides: Confirmed if B pages average over 15% and A pages under 2%. Killed if the two overlap heavily.
- confidence: 97
- reach: across pages

### R2-03
- claim: Inside the Currier A herbal pages there are two flavours: early pages (f1 to f25) lean on chol, chor, daiin, and later ones (f87 to f96) lean on words with "eo" and the tall signs cth and ckh (cheody, sheol, ctheody, ckheody).
- examples: f15v line 5 "otchol kan chor dar chor chol"; f96r line 7 "chockhy sheol oteodsho shocthody sheol oteeor"; f87r line 7 "sheekchey saiin keos kchody ckheey chekol ckheckhy ckheokey"; f93v line 3 "cthody dsheog chs ctheos sheol cheodaiin".
- test: Share of words containing "eo" per page, early A herbal against late A herbal.
- decides: Confirmed if the late group has at least double the early group's rate. Killed if the difference is under 20%.
- confidence: 85
- reach: across pages

### R2-04
- claim: The pharmaceutical pages have their own favourite word family ending "-eol" (cheol, qokeol, okeol, sheol).
- examples: f101r line 4 "ctheol sheor chkey qok ydar cheol cheol olcheol"; f88r line 19 "saiin cheom ckhey cheol doleeey dol cheol qoekol"; f89r2 line 14 "daiin okeol okeey cheor"; f100v line 18 "qokeol chol s chol sh qokomo ol chotor okeol".
- test: Share of "-eol" words per page, pharmaceutical against all other Currier A pages.
- decides: Confirmed if pharmaceutical pages have at least 1.5 times the rate. Killed if the same.
- confidence: 85
- reach: across pages

### R2-05
- claim: Inside the stars section the favourite words drift from leaf to leaf, and the two sides of one leaf are more alike than pages far apart.
- examples: f103r line 12 "shcthy chedy chedy shey qokeey qokeey"; f107r line 19 "chaiin kaiiin chody chedy lkaiin tain"; f108r line 33 "qokeey okedy al okedy qokedy otedy"; f111v line 9 "qotainaly qotain rolkeey lkain okain"; f115r line 24 "qotor qotchd qokchedy ycheedy".
- test: Word-frequency similarity between front and back of one leaf, against pairs of stars pages three or more leaves apart.
- decides: Confirmed if same-leaf pairs are more similar in at least 75% of comparisons. Killed at about 50%.
- confidence: 85
- reach: across pages

### R2-06
- claim: The balneological pages are the home of "qol", "ol" and "qokain", with "ol" on almost every line on some pages.
- examples: f78v line 1 "dal ary ol ol qokain qokeedy sheety or okol"; f78v line 15 "chedy ol lchey shey shedy ol otain ol qokal"; f75v line 13 "olkol qokedy qokar olshty tol qoky ol olain"; f81r line 14 "ol oky or chedy ol chey".
- test: Rate of "ol", "qol", "qokain" per 100 words by section.
- decides: Confirmed if the balneological rate is at least double every other section. Killed otherwise.
- confidence: 88
- reach: across pages

### R2-07
- claim: Words that begin with "l" (lchedy, lshedy, lkaiin, lkeedy) are almost missing before f75 and common in the balneological and stars pages.
- examples: f76v line 8 "chedy lkedy dshol qockhedy lshedy lshey"; f107v line 1 "raiin lkam ky lkaiin rag lkeedy chcthy lcheol"; f115v line 25 "lchedy qokchy chol lkaiin chddy okchedy lchedy lkain"; compare f1r to f25v where I saw almost none.
- test: Share of l-initial words per page, plotted in page order.
- decides: Confirmed if pages from f75 on average over 5% and earlier pages under 1%. Killed if flat.
- confidence: 90
- reach: across pages

### R2-08
- claim: In the late stars pages, lone "aiin", "ain", "ar", "al" are common words, while the Currier A pages use "daiin", "dar", "dal" for the same slot shapes.
- examples: f107v line 16 "ockheody aiin oloeeey aiin aiinal ain lol alody"; f113v line 25 "lkches yteeeor a ar ar qokaiin"; f25v line 4 "daiin chor otchey daiin chokeey qo shy daiin"; f89r1 line 10 "al dal daldal dam dar".
- test: Ratio of "aiin" to "daiin" per page.
- decides: Confirmed if the ratio is above 1 on most stars pages and below 0.3 on most Currier A pages. Killed if no split.
- confidence: 85
- reach: across pages

### R2-09
- claim: Lone one-sign words "l" and "r" belong to the Currier B balneological and stars pages; Currier A pages use lone "s", "y" and "d" instead.
- examples: f111r line 4 "qokear dal l qokechedy lkeey"; f113v line 29 "roral r l qofcheol qokchedy r qokeeedy"; f93r line 28 "sol s s ckcho"; f11r line 2 "chody y s s cfhy".
- test: Count lone "l" and "r" against lone "s", "y", "d" per page.
- decides: Confirmed if lone "l" is at least five times more frequent per word in B than in A. Killed if similar.
- confidence: 82
- reach: across pages

### R2-10
- claim: The switch between Currier A and Currier B happens at leaf edges, in blocks, never between the front and back of one leaf.
- examples: f26r and f26v both B, sitting between f25v (A) and f27r (A); f33r to f34v B; f39r to f43v B; f55r and f55v B, then f56r A.
- test: Count leaves whose front and back carry different labels.
- decides: Confirmed if zero or one leaf is mixed. Killed if several are.
- confidence: 95
- reach: across pages

### R2-11
- claim: Words that look glued together (two normal words with no gap) turn up mostly in the balneological pages.
- examples: f75r line 10 "okeedyqol"; f75r line 28 "chedyqokam"; f82v line 8 "qoteytyqoky"; f84r line 32 "teyqokedy".
- test: Count words that split cleanly into two frequent words, per 1,000 words by section.
- decides: Confirmed if the balneological rate is at least double the rest. Killed if even.
- confidence: 55
- reach: across pages

### R2-12
- claim: The "text only" pages f86v6 and f86v5 share a vocabulary of their own (ytaiin, ykar, otal, otar, qotar, aiin) that sits closer to the stars pages than to the balneological pages next to them in the file.
- examples: f86v5 line 30 "losair shor otar lkey ykar ytaiin ykar qokeey qokar"; f86v6 line 14 "ytaiin taiin ykeedy qotchdaiin olkaiin aiiin qokar"; f86v5 line 19 "otal ar otar ypchesy chey om otaiin alkam shey".
- test: Word-frequency similarity of these two pages to the stars section and to the balneological section.
- decides: Confirmed if they are closer to stars. Killed if closer to balneological.
- confidence: 70
- reach: across pages

---

## B. Layout: how pages and paragraphs are built

### R2-13
- claim: Sections have different page plans: herbal pages hold 1 to 4 paragraphs in 6 to 25 lines, stars pages hold 10 to 20 short paragraphs, balneological pages hold a few very long paragraphs.
- examples: f5v is one paragraph of 6 lines; f103r has 18 paragraphs in 54 lines; f75r lines 1 to 26 are one paragraph; f106v has 17 paragraphs in 47 lines.
- test: Paragraphs per page and lines per paragraph, by section.
- decides: Confirmed if stars pages average under 4 lines per paragraph and balneological over 8. Killed if the same.
- confidence: 95
- reach: across pages

### R2-14
- claim: In the stars section the last line of a paragraph is usually much shorter than the lines above it.
- examples: f106r line 3 "poral oin y sheopchy oteeo daiinopal" (6 words after two lines of 11 and 12); f107r line 20 "qokaiin oteey"; f113v line 6 "qokaiin otol qokody lkeedy"; f103r line 34 "chedy chedy opcheol".
- test: Word count of each paragraph's last line divided by the mean of its other lines; compare with lines picked at random.
- decides: Confirmed if the median ratio is under 0.7. Killed if near 1.
- confidence: 93
- reach: across lines

### R2-15
- claim: The words in those short last lines are ordinary words of the page, not a special closing set.
- examples: f107r line 20 "qokaiin oteey"; f106v line 47 "raiin oarar"; f104r line 42 "ar saiin cheol"; f112r line 22 "cheey ar okeedy".
- test: Compare the word mix of paragraph-last lines with all other lines of the same page (for example share of the page's ten top words).
- decides: This "nothing special" claim is confirmed if the difference is under 10% of the rate. It is killed if last lines have a clearly different mix.
- confidence: 65
- reach: across lines

### R2-16
- claim: Many herbal pages have lines that get short and ragged, in runs, as if the writing had to fit beside a drawing.
- examples: f93r lines 9 to 32 are almost all 3 or 4 words ("chodaiin sheo ody", "dal cheol s"); f4r lines 5 to 13 ("s ytoy kor", "daiin dy"); f35v lines 1 to 21; f22v lines 6 to 16.
- test: Spread of line lengths inside a paragraph, herbal against stars.
- decides: Confirmed if herbal pages have at least 1.5 times the spread, or far more runs of lines under 5 words. Killed if equal.
- confidence: 90
- reach: across a page

### R2-17
- claim: Pages are built of blocks of lines with the same width: a block of short lines, then a block of long lines, with a sharp change between them.
- examples: f84v lines 1 to 12 short, 13 to 19 long (line 14 has 13 words), 21 to 41 short; f78r lines 3 to 27 short, 28 to 37 long; f75r lines 1 to 26 medium, 27 to 34 long.
- test: Find change points in line length down each page; compare with the same line lengths in random order.
- decides: Confirmed if neighbouring lines differ in length far less than random pairs (for example mean gap under 60% of random). Killed if the same.
- confidence: 90
- reach: across a page

### R2-18
- claim: Some paragraphs and pages end in a tail of one-word lines, like a short list.
- examples: f75r lines 47 to 53 "sheol ltedy / chcthedy keedy / qoky or / sheol / okey / qokedy / yshedy"; f84v lines 42 to 51 "dam / qokeedy / yfchedy / dchey / shey / sain / otal okeedy / shtol / chedy / s"; f68r1 lines 4 to 7 "otor shey / daram / okeey / chokal".
- test: Count runs of three or more one-word text lines and note where on the page they fall.
- decides: Confirmed if nearly all such runs are at the end of a paragraph or page. Killed if scattered.
- confidence: 90
- reach: across a page

### R2-19
- claim: The words in those one-word tails are everyday words of the page, not label-like words.
- examples: f75r lines 50 to 53 "sheol", "okey", "qokedy", "yshedy"; f84v lines 43, 46, 50 "qokeedy", "shey", "chedy".
- test: Share of tail words that are among the page's 20 commonest words, against label words on balneological pages.
- decides: Confirmed if the tails match the text and not the labels. Killed if the tails look like labels (mostly ot-, ok- words not found in the text).
- confidence: 60
- reach: across a page

### R2-20
- claim: The pharmaceutical pages follow one template: a row of 4 to 6 labels, then a paragraph of 4 to 8 lines, repeated two or three times down the page.
- examples: f88r labels 1 to 6, text 7 to 11, labels 12 to 17, text 18 to 22, labels 23 to 25, text 26 to 31; f89r1 the same three rounds; f88v; f100r two rounds.
- test: Write each page as a string of L (label) and T (text) blocks and count pages that fit L T L T (L T).
- decides: Confirmed if at least 7 of the pharmaceutical pages fit. Killed if under half do.
- confidence: 96
- reach: across a page

### R2-21
- claim: The zodiac pages follow one template: a long ring line, a batch of labels, a shorter ring line, a batch of labels, then a very short ring line.
- examples: f71r ring of about 40 words, 10 labels, ring of about 24, 5 labels, ring of 10; f70v2 ring of 44, 19 labels, ring of 28, 10 labels, ring of 19; f73r; f73v.
- test: Ring word counts in order on each zodiac page.
- decides: Confirmed if ring length falls at every step on at least 4 of 5 pages. Killed if not.
- confidence: 95
- reach: across a page

### R2-22
- claim: Page f67r2 is a list: a label, then a tiny paragraph of 2 to 4 very short lines, about twelve times over.
- examples: lines 13 to 14 "sy oraly aiin odaiiin / qokoaiin chekody oiin" then label "otar"; lines 16 to 18 then 19 to 21 then label "ykchos"; lines 35 to 36 then label "chkchdar".
- test: Count the mini-paragraphs and their line counts.
- decides: Confirmed if there are 11 to 13 of them with 1 to 4 lines each. Killed otherwise.
- confidence: 92
- reach: across a page

### R2-23
- claim: On f76r, single-sign labels sit beside the text at a steady gap of three to five lines, like a list of keys down the margin.
- examples: labels at lines 4 "s", 7 "r", 10 "q", 14 "k", 18 "o", 22 "d", 27 "s", 31 "l", 37 "s".
- test: Gaps between the label line numbers.
- decides: Confirmed if all gaps are 3 to 6. Killed if irregular.
- confidence: 95
- reach: across a page

### R2-24
- claim: Marks for unreadable signs ("?", "???") bunch on a few pages and are not spread evenly.
- examples: f101v lines 19 to 27 ("da???oiin", "et???ol", "???eocthy"); f103r lines 2, 6, 32, 33; fRos lines 20, 82, 83.
- test: Count "?" per page.
- decides: Confirmed if three pages hold over a third of all such marks. Killed if evenly spread.
- confidence: 90
- reach: across pages

---

## C. Labels, rings and other list-like writing

### R2-25
- claim: Label words start with "o" far more often than words in paragraph text do.
- examples: f68r1 lines 8 to 13 "otor", "ytchody", "okodaly", "otchdy", "okoldy", "ocphy"; f101v lines 1 to 5 "soraly", "otaldy", "olaran", "odor", "arom"; fRos lines 12 to 19 "otchdy", "opchdam", "okchdy", "oda", "ofary", "opar", "otodedy", "otol".
- test: Share of o-initial words among labels against text words on the same pages.
- decides: Confirmed if labels are over 50% o-initial and text under 30%. Killed if within 10 points.
- confidence: 95
- reach: across pages

### R2-26
- claim: Words starting "qo" are very common in text but almost never used as labels.
- examples: only a handful seen: f66r line 23 "qokal", f75v line 27 "qotedy", f89r1 line 1 "qkol"; against text such as f77r line 19 "qoteedy ltaiin qoteedy lchedy qoteedy".
- test: Share of qo-initial words among labels and among text.
- decides: Confirmed if the label share is under a quarter of the text share. Killed if similar.
- confidence: 92
- reach: across pages

### R2-27
- claim: Zodiac labels are nearly all single words that start "ot" or "ok", and their endings follow the page: "-al, -ar, -aly" on f70v and f71, "-edy, -eody, -ey" on f73.
- examples: f70v2 "otalam", "otaldy", "okaram", "otalalg"; f71r "otalaly", "otolchdy", "otaldar"; f73r "oteedyl", "okeedy", "ykeedy"; f73v "oteody", "okeody", "ykeody".
- test: Share of labels ending "-al/-ar/-aly/-am" against "-dy/-ey" per zodiac page.
- decides: Confirmed if f70v and f71 are mostly the first kind and f73 mostly the second. Killed if mixed alike.
- confidence: 85
- reach: across pages

### R2-28
- claim: Ring text on zodiac and astronomical pages is packed with "ote-" and "oke-" words, more than any paragraph text.
- examples: f70v2 line 1 "oteody oteody dateey choeteedy qoteeal shchey oteey oteedy oteeos oteeoal"; f71r line 12 "okeeedy otokeoar okeo aiin oteody otol lkchol oteody"; f68r3 line 1 "oteodaiin chodal otchodal oteeody".
- test: Share of words starting "ote" or "oke" in ring lines against paragraph lines.
- decides: Confirmed if rings have at least double the share. Killed if similar.
- confidence: 90
- reach: across pages

### R2-29
- claim: On the big fold-out (fRos) and on f85r2 the ring lines are made almost wholly of words starting with "o", and the labels there use "op-" and "of-" more than labels elsewhere.
- examples: f85r2 line 1 "otchedy ar aram aloees otchedy otodar otedor okees ochar"; fRos line 35 "or osain okar odal okair okod okees otor"; fRos labels "opchdam", "ofary", "opar", "ofchdar", "opodchdal", "ofdoram".
- test: Share of o-initial words in these rings; share of labels starting "op" or "of" on fRos against all other labels.
- decides: Confirmed if rings are over 60% o-initial and "op/of" labels are at least double elsewhere. Killed otherwise.
- confidence: 85
- reach: across a page

### R2-30
- claim: Pharmaceutical labels are a looser set than zodiac labels: more of them start with something other than "o", and more end in "-or, -ol, -am".
- examples: f100r "sofam", "chofary", "sosam", "soity", "sochorcfhy"; f89v1 "opol", "otorshos", "okoraldy"; f88r "oram", "osal", "sorory".
- test: Share of labels not starting with "o", pharmaceutical against zodiac.
- decides: Confirmed if the pharmaceutical share is at least 15 points higher. Killed if equal.
- confidence: 60
- reach: across pages

### R2-31
- claim: Labels are longer on average than text words on the same page and are almost never one of the very short common words.
- examples: f68r2 "okeeeody", "dcheoldy", "todaraiily", "olcheesey"; f82r "okairady", "oroldair"; against text words such as "ol", "dy", "ar".
- test: Mean sign count of single-word labels against text words, by page.
- decides: Confirmed if labels are at least one sign longer on average. Killed if equal.
- confidence: 80
- reach: across pages

### R2-32
- claim: On f57v the single letters in the rings are scattered among whole words in all four rings, with no ring made only of letters and no run of letters that repeats in the same order.
- examples: line 2 "c d s yf d p dal karody t das chedaiin shes o y r r x y s v o daram r l m rkedam"; line 3 "v v dkedar ofol x m r k y v v v l v r o r l s g yty"; line 4 "y sher x x pchchy qokar c ar otal d t".
- test: Find the longest run of single letters that appears twice in the same order on the page; compare with a shuffle of the ring items.
- decides: If a run of 8 or more letters repeats, this file has kept the order and my claim is killed. If the longest repeat is 3 or less, the claim stands.
- confidence: 85
- reach: across a page

### R2-33
- claim: On f66r the column of 49 labels mixes single signs and short words with no steady pairing of one sign to one word.
- examples: lines 3 to 5 "s", "f", "x" (three signs in a row); lines 13 to 14 "rary", "rals" (two words in a row); lines 28 to 31 "f", "f", "p", "d".
- test: Count how often a single sign is followed by a word and the other way round, against a shuffle of the 49 labels.
- decides: Confirmed (no pairing) if the count is within the shuffle's usual range. Killed if signs and words alternate far more than chance.
- confidence: 60
- reach: across a page

---

## D. Things I looked for at the edges of paragraphs and lines, and did not find

### R2-34
- claim: The first word of a paragraph is an ordinary word; paragraph openers are not marked by a special first sign.
- examples: f1r line 1 "dain", line 7 "shodary", line 11 "y", line 22 "cfhol"; f103r paragraphs open "keedy", "cheedalaiin", "okeey", "chckhey", "lsheey", "okaiin"; f79r paragraphs open "sheol", "shckhy", "qol", "ldain", "ol".
- test: Share of paragraph-first words that begin with p, t, k or f, divided by the same share among all text words.
- decides: A ratio under 1.5 confirms "no marking". A ratio over 2.5 kills it (and would point to real order).
- confidence: 85
- reach: across lines

### R2-35
- claim: Words holding the signs p or f (pchedy, opchedy, fchedy, pol-) are spread through every line of a paragraph, not gathered in the first line.
- examples: f76r line 25 "shckhy sheedy polalchdy chy" (deep inside a paragraph); f85r1 line 27 "olshedy pdar ches ydair dchefoey" (second line); f104v line 18 "qoeey shedy oteedy qokchy qotched chdeey pchdoiin" (last line); f75r line 20 "chedy pdalshor shedy".
- test: Rate of p- or f-bearing words in paragraph-first lines divided by their rate in other lines.
- decides: A ratio under 1.5 confirms "spread evenly". Over 2.5 kills it.
- confidence: 82
- reach: across lines

### R2-36
- claim: Words ending in "m" (am, dam, otam, qokam) are not drawn to the end of the line.
- examples: f75r line 1 opens with "am"; f54r line 12 "or dom s dam dam kodl" (start and middle); f33v line 8 "otal dam dar dy aiin dar ar oram ar ty kam tokar" (all mid-line); f3r line 2 does end "damo", but line 16 has "shom cham" together.
- test: Share of m-final words that are last in their line, divided by the chance share (one over the mean line length).
- decides: A ratio under 1.5 confirms "not drawn". Over 2.5 kills it.
- confidence: 80
- reach: within a line

### R2-37
- claim: The first word of a line has the same kind of shape as any other word; there is no extra starting sign that belongs to line starts.
- examples: f103v line starts "qokal", "qokal", "or", "ol", "okeor", "qokeey", "otain"; f33r line starts "yfoldy", "y", "kor", "or", "oldar", "otaiin", "okaiin"; f78v line starts "dal", "shedy", "qokeedy", "otedy", "dor".
- test: Spread of first signs among line-first words against all words (a simple distance between the two tallies), compared with a within-page shuffle.
- decides: Confirmed if the distance is inside the shuffle's usual range. Killed if clearly outside.
- confidence: 70
- reach: within a line

### R2-38
- claim: Paragraphs on the same page cannot be told apart by their words; each is a sample of the same page mix.
- examples: f1r's four paragraphs all mix "daiin", "chol", "shol", "cthy" the same way; f79r's eight paragraphs all mix "ol", "qokain", "shey", "sheol"; f108r's paragraphs all mix "okedy", "qokedy", "chedy".
- test: Word overlap between two halves of one paragraph, against two halves taken from different paragraphs on the same page.
- decides: Confirmed (no paragraph identity) if the two overlaps differ by under 5%. Killed if same-paragraph overlap is clearly higher.
- confidence: 65
- reach: across a page

### R2-39
- claim: A page has no beginning, middle and end in its wording: the top third and bottom third use the same words at the same rates.
- examples: f75r "qokain" and "qokedy" in line 3, line 26 and line 46; f111r "qokeey" and "lkeedy" in line 2, line 28 and line 52; f58r "otal", "ar", "dal" in line 1, line 22 and line 40.
- test: Train a simple tally to tell top-third lines from bottom-third lines of the same page; check accuracy against 50%.
- decides: Confirmed if accuracy is under 55%. Killed if over 60%.
- confidence: 65
- reach: across a page

---

## E. Repetition, refrains and neighbours

### R2-40
- claim: The same word twice or three times in a row does happen, but only about as often as the word's frequency on that page would give by luck.
- examples: f84r line 28 "dar shedy shedy shedy qol"; f25v line 3 "daiin daiin daiin"; f75r line 19 "qokeedy qokeedy ol"; f82v line 38 "qokal qokal oll chedy".
- test: Count side-by-side repeats; compare with a shuffle of words inside each page.
- decides: Confirmed if the real count is between 0.7 and 1.4 times the shuffle. Killed if it is double or more.
- confidence: 62
- reach: neighbouring words

### R2-41
- claim: Side-by-side words that differ by one sign (near twins) are likewise no more common than luck on that page.
- examples: f104r line 5 "cheey lkaiin lkain ol"; f108r line 38 "otal lkedy lkedy"; f77v line 39 "qokedy qokeedy chs"; f2v line 1 "chor chor sho".
- test: Count neighbours within one edit of each other; compare with a within-page shuffle.
- decides: Confirmed if the ratio is 0.7 to 1.4. Killed if 1.8 or more.
- confidence: 55
- reach: neighbouring words

### R2-42
- claim: There is no refrain: no run of three or more different words comes back anywhere in the book.
- examples: the closest things I saw are loose echoes of common pairs, such as f77v "qokal dal" (lines 17, 40, 41) and f89r2 "daiin daiin" (lines 8, 25); nothing longer.
- test: Count three-word runs (with at least two different words) that occur twice or more; compare with a within-page shuffle.
- decides: Confirmed if the count is inside the shuffle's range. Killed if it is double or more.
- confidence: 72
- reach: across pages

### R2-43
- claim: A line is no more like the line right above it than like any other line on the page.
- examples: f78v lines 9 and 10 both have "qol" and "qokedy", but so do lines 11, 16 and 18; f107v lines 12 to 14; f1r lines 14 and 15.
- test: Word overlap of each line with the line above, against overlap with a random line of the same page.
- decides: Confirmed if the two are within 5%. Killed if the line above is clearly closer.
- confidence: 60
- reach: across lines

### R2-44
- claim: No word keeps a fixed place in the paragraph (such as always second in the first line, or always last in the last line).
- examples: "daiin" sits first (f37v line 3 area), middle (f25v line 4) and last (f1r line 28); "qokeedy" first (f76v line 22 area), middle and last (f76v line 24).
- test: For the 30 commonest words, compare their spread over positions in the line with a within-page shuffle.
- decides: Confirmed if no more than two of the 30 stand out. Killed if ten or more do.
- confidence: 65
- reach: within a line

---

## Final answers

### 1. Real or scrambled?

Probability that this file is the real text: about 5%. I think it is the scrambled control, with the words of each page shuffled inside that page and the page layout (lines, line lengths, paragraphs, labels) left alone.

The three things that most drive this:

1. The edges carry nothing. Paragraph-first words, line-first words and line-last words look like any other words (R2-34 to R2-37). Words with p and f, and words ending in m, are spread evenly through lines and paragraphs. In a text written line by line I would expect at least some pull toward the edges.
2. The letter rings on f57v are jumbled. Single letters and whole words are mixed in every ring and no run of letters repeats in order (R2-32). A deliberate letter list would normally sit together and keep an order.
3. Everything I can see lives at page level or above. Page vocabulary, section differences and layout are strong (R2-01, R2-02, R2-13, R2-20, R2-25). Below the page I found no order at all: no paragraph identity, no top-to-bottom drift, no echo from one line to the next, repeats only at the rate luck gives (R2-38 to R2-44). That is the footprint of a within-page shuffle.

One honest caveat: I also half-remember, from general reading and not from this file, a commonly quoted opening for page f1r, and line 1 here does not match it (the word I remember sits at line 11). I am not sure of that memory, so I did not lean on it, but it points the same way.

### 2. Five strongest claims

- R2-02: Currier B pages are full of "-edy" words and Currier A pages have almost none.
- R2-25: label words start with "o" far more often than text words.
- R2-01: each page has its own favourite words, repeated heavily.
- R2-14: in the stars section the last line of a paragraph is much shorter than the rest.
- R2-20: pharmaceutical pages repeat one template, a row of labels then a paragraph.

### 3. If this were the real text, what way of making it would these patterns suggest?

If this were the real text, the patterns would point to a maker who laid out each page first (drawings, label spots, rings, text blocks) and then filled the spaces from a small pool of word shapes that belonged to that page or that sitting, with no regard for where in the line or paragraph a word fell. The pool drifts slowly from leaf to leaf and jumps between the two big styles (A and B), which fits batches of work done at different times or by different hands. Labels come from a separate habit (start with "o", no "qo"), so labels and running text would be two different jobs. But the complete lack of any order below the page (no openers, no line-end habits, no echo between neighbouring lines) is hard to square with any person writing left to right, line after line. That is why I read this copy as the shuffled one; the layout and the page pools are the only parts I would trust as belonging to the manuscript.
