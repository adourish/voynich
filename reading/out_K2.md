# Reader K2: structure above the line (file copy_K.txt)

I read the whole file, line 1 to line 4381, by eye. No code was run on it and no other file was opened.

All claims are about form, place and repetition only. Nothing here says what any word means.

Words used below:

- "Opener" = the first word of a paragraph (the line marked ¶).
- "Gallows" = the tall signs p, t, k, f (and the joined forms cph, cfh, cth, ckh).
- "A pages" and "B pages" = the Currier A / B tag in each page heading.
- "Shuffle within page" = keep each page's words, deal them out again at random into the same line lengths.
- "Shuffle lines within page" = keep each line whole, change the order of lines.

Confidence is my honest chance (0 to 100) that the claim survives its own test.

---

## Part 1. How a paragraph is built

### K2-01
- claim: The opener of a paragraph starts with a gallows sign (p, t, k or f) far more often than any other line's first word does.
- examples: f1v.1 "kchsy" and f1v.5 "potoy"; f3r.1 "tsheos", f3r.11 "pcheol", f3r.15 "tsheoarom", f3r.18 "pcheoldom"; f107r.1 "pchdlar", .4 "teeody", .8 "torshor", .13 "polchls"; f20r.1 "kdchody", .5 "pchocthy", .9 "fchodees".
- test: Share of ¶ lines whose first word starts with p/t/k/f, against the same share for non-¶ lines. Control: shuffle within page.
- decides: Confirmed if ¶ lines are above 70% and other lines below 15%. Killed if the gap is under 15 points.
- confidence: 96
- reach: across lines

### K2-02
- claim: The signs p and f are packed into the whole first line of a paragraph, not just its first word.
- examples: f9v.1 "fochor oporody opy shor daiin qopchypcho qofol shol cfhol daiin"; f34v.1 "ke'chdy chdy chefchy shdy qopchdy shdydy chdalchdy ypchdy chcthdy spaiin"; f86v6.30 "polkeey tshed qopchey paroiin chefchy qopar qopchedy qopydaiin qopary"; f111r.36 "polal shedal pchedy qofchedy pykeor cheefy qopchey opchedal lfchedy pchal".
- test: Count words holding p or f per 100 words in first lines (leaving out the opener itself) and in all other lines. Control: shuffle lines within page.
- decides: Confirmed if the first-line rate is at least 4 times the other-line rate. Killed if under 1.5 times.
- confidence: 93
- reach: across lines

### K2-03
- claim: The last line of a paragraph is clearly shorter than the lines before it.
- examples: f1r.6 "ydaraishy" and f1r.28 "dchaiin"; f13v.5 "qoky daiin"; f113r.3 "shchs oal chs aiin oteeosy" (after two lines of 12 words); f107r.20 "tcheol kcheedy".
- test: Mean word count of paragraph-last lines against middle lines, paragraphs of 3 lines or more. Control: shuffle lines within page.
- decides: Confirmed if last lines average under 65% of middle lines. Killed if over 90%.
- confidence: 92
- reach: across lines

### K2-04
- claim: Lines after the first in a paragraph start with a narrow set of signs (y, d, s, q, o), and "y" in particular is much more common at line start than inside a line.
- examples: f3r.2-10 starts "ycheor / ochor / schey / qokol / ychtaiin / otchol / ysheor / sho / ydar"; f115v.2-5 "ykeeochody / dsheol / ykcheodain / dair"; f76v.26-29 "dshol / daiin / saiin / sar".
- test: First-sign counts for line-first words against words in the middle of lines. Control: shuffle words within each line.
- decides: Confirmed if y-initial words are at least 3 times more common at line start than mid-line. Killed if under 1.3 times.
- confidence: 90
- reach: across lines

### K2-05
- claim: Words ending in "m" (and the rarer "g") sit at the end of a line far more often than anywhere else.
- examples: f3r.1 "daimg", .2 "cham", .6 "otaldam"; f34v.2-4 ending "oldam / dasam / otam"; f23v.2-3 ending "otchg / qotcholg"; f112r.4-8 ending "oram / oy / oteeyoram / oteedyram / dairam".
- test: Share of all m-final words that are the last word of their line. Control: shuffle words within each line (expected share is about one over the line length, roughly 12%).
- decides: Confirmed if over 45%. Killed if under 20%.
- confidence: 93
- reach: within a line

### K2-06
- claim: Line-end words in "-am" come in runs down the page: if one line ends in "-am", the next line is more likely to as well.
- examples: f34v.2-4 "oldam / dasam / otam"; f86v5.9-11 "alkam / ytam / olkam"; f115v.1-3 "om / qokam / okchedam"; f43r.3-5 "ykam / otam / y tam".
- test: Count pairs of adjacent lines that both end in an m-final word. Control: shuffle lines within the paragraph.
- decides: Confirmed if real adjacent pairs beat the shuffle by 30% or more. Killed if within 10%.
- confidence: 45
- reach: across lines

### K2-07
- claim: Openers are longer and rarer than ordinary words: most occur only once in the whole book.
- examples: f1r.1 "fachys"; f23r.1 "pydchdom"; f52r.1 "tdokchcfhy"; f84r.20 "psholpchcfhdy"; f75r.1 "kchedykary".
- test: Mean length in signs, and share that occur once only, for openers against all other words.
- decides: Confirmed if openers are at least 1.2 signs longer and their once-only share is double that of other words. Killed if both gaps are under a quarter of that.
- confidence: 85
- reach: across a page

### K2-08
- claim: Many openers are an ordinary word with a gallows sign put in front.
- examples: f76r.50 and f79v.10 "pchedy" beside the very common "chedy"; f113v.10 "polaiin" beside "olaiin" (f77r.39); f78r.3 "tshedor" and f94v.1 "tshedy" beside "shedy"; f66r.50 "pdaiin" beside "daiin"; f107v.29 "tolkeeedy" beside "olkeeedy" (f106r.4).
- test: Take off the first sign of every opener and see what share of the leftovers are words found elsewhere. Do the same to mid-line words that start with a gallows.
- decides: Confirmed if the opener share is over 55% and at least 15 points above the mid-line share. Killed if the two shares are within 5 points.
- confidence: 70
- reach: across lines

### K2-09
- claim: A three-part pattern holds for whole paragraphs: gallows opener, middle lines starting with y/d/s/o/q, and a short last line.
- examples: f107r.18-20 "poalosy ... / oaiin ... / tcheol kcheedy"; f106r.24-26 "podshedy ... / soraiin ... / ycheeo lkeey"; f103r.21-23 "pcheam ... / dalshy ... / daiin sheckhy lchedy chckhy shol"; f1v.1-4 "kchsy ... / yteey ... / da ... / dol chokeo dair dam sochey chokody".
- test: Share of paragraphs of 3 lines or more that meet all three rules at once. Control: shuffle lines within page, keeping the ¶ marks where they are.
- decides: Confirmed if real is over 40% and the shuffle is under 8%. Killed if real is under twice the shuffle.
- confidence: 85
- reach: across lines

### K2-10
- claim: In the long paragraphs of the bath section (balneological), a line starting with "p" turns up every few lines inside the paragraph, as if the long paragraph were several short ones run together.
- examples: f75r.6 "pcheykeeor", .7 "pchedy", .13 "pchedy", .17 "pchedar", .23 "pchey" (all inside one paragraph); f81r.8 "pchedy", .24 "par", .26 "pchedy"; f82r.18 "polched", .27 "pchedy".
- test: Share of non-¶ lines starting with p in the bath section against the stars section and herbal A pages.
- decides: Confirmed if the bath share is at least 3 times the herbal A share. Killed if under 1.5 times.
- confidence: 55
- reach: across lines

### K2-11
- claim: On herbal B pages, gallows-initial words start many lines after the first, which almost never happens on herbal A pages.
- examples: f26v.3 "pchdar", .6 "toeedy", .7 "pchedy", .8 "tchedy"; f33r.4 "taiin", .5 "pair"; f34v.2 "tol", .4 "tchdaiin"; f39r.4 "tchedy", .9 "tchedy", .12 "tolchdaiin". Compare f15r, f15v, f17v (A): no such line in 50 lines.
- test: Share of non-¶ lines that start with p/t/k/f, herbal A against herbal B.
- decides: Confirmed if A is under 10% and B over 20%. Killed if the two are within 5 points.
- confidence: 70
- reach: across pages

### K2-12
- claim: Paragraphs that sit inside circular diagrams do not follow the gallows-opener rule; they open with "o" or "y" words.
- examples: f67r2.13 "opodchol", .16 "odaeiin", .19 "ydchos", .23 "oparchy", .26 "yteoor"; f67v2.5 "okeey", .9 "okeal"; f85r2.12 "otchs", .18 "okees"; fRos.137 "otam", .142 "okar".
- test: Share of gallows openers in the astronomical and cosmological sections against the herbal sections.
- decides: Confirmed if diagram pages are under 45% and herbal pages over 80%. Killed if within 15 points.
- confidence: 70
- reach: across pages

### K2-13
- claim: Two paragraphs next to each other on a herbal A page tend to open with different gallows signs.
- examples: f1v "kchsy" then "potoy"; f3r "tsheos / pcheol / tsheoarom / pcheoldom"; f7r "fchodaiin" then "ksholo"; f9v "fochor" then "pchor". Against it: f2v "kooiin / kchor", f16v "pchroiin / pchocthy".
- test: Share of neighbouring paragraph pairs with different first signs. Control: deal the openers out again at random among herbal A paragraphs.
- decides: Confirmed if the real share is 8 points or more above the control. Killed if within 3 points.
- confidence: 30
- reach: across a page

---

## Part 2. How a page is built

### K2-14
- claim: On herbal pages, lines get shorter from the top of the page to the bottom.
- examples: f4r goes from 9 words (line 1 "kodalchy chpady sheol ol sheey qotey doiin chor ytoy") to 2 (line 13 "daiin cthey"); f22v from 8 words to 2 ("saiinchy daldalol"); f93r from 8 words to 3 (line 32 "dol chokal schos"); f9v from 10 words to 3 ("chkaiin ckhy chor").
- test: Rank correlation between line number and word count for each page; average by section.
- decides: Confirmed if herbal pages average below -0.3 and stars pages sit near 0. Killed if the herbal average is above -0.1.
- confidence: 70
- reach: across a page

### K2-15
- claim: Each page has its own "flavour": one ending or word that is far more common there than in the rest of its section.
- examples: f3r "-om/-am" ("cham", "chom", "dam", "cthom", "otaldam"); f25r "-ain" ("chain", "dchain", "cthain", "qotchain"); f58r "-al/-aly" ("otaly", "chaly", "okalal", "dalchal"); f37v "daiin" (in 17 of 23 lines); f107v "kal / lkaiin" ("alkaiin", "dlkal", "olkal").
- test: For each page, find the most over-used three-sign ending against the section rate. Control: pool all words of the section and deal them back to pages at random.
- decides: Confirmed if real pages show a top over-use at least 1.5 times as strong as the control. Killed if under 1.1 times.
- confidence: 88
- reach: across a page

### K2-16
- claim: Paragraphs on the same page share more words with each other than with paragraphs on other pages of the same section.
- examples: f79r (every paragraph has "qokain", "ol", "shey"); f113r (every paragraph has "lkch-" words: "lkchey", "lkchedy", "lkcheol"); f115r ("qotchedy", "cheo", "chedar" in most paragraphs); f86v5 ("ytaiin", "ykaiin", "otam" in all four).
- test: Word-set overlap between pairs of paragraphs: same page, next page, and far pages in the section.
- decides: Confirmed if same-page overlap is at least 20% higher than far-page overlap. Killed if within 5%.
- confidence: 88
- reach: across a page

### K2-17
- claim: Pages that are next to each other in the book share a flavour, and the flavour drifts step by step through a section.
- examples: f107r and f107v both full of "lkaiin", "kal", "kair"; f115r and f115v both full of "qotchedy", "lkchedy", "cheo l-"; f86v6, f86v5, f86v3 all full of "ytaiin / ykaiin / otam"; f75r to f77v all full of "qokain / shedy / qol".
- test: Word-frequency likeness between pages as a function of how many pages apart they are, inside one section. Control: shuffle the page order.
- decides: Confirmed if likeness falls steadily with distance over the first 4 pages. Killed if flat.
- confidence: 80
- reach: across pages

### K2-18
- claim: Lines close together in a paragraph share more words than lines far apart on the same page.
- examples: f75r.36-42 (seven lines built almost only from "qokeedy / qokedy / shedy"); f58v.4-5 "... qokal qokaiin qokaly okar olkaly okal" then "... qotaiin yqokaly okal qokaly okaly"; f86v5.19-24 (six lines of "ykaiin / ytaiin / otaiin / or aiin").
- test: Word-set overlap of neighbouring lines against lines 8 or more apart on the same page. Control: shuffle lines within page.
- decides: Confirmed if neighbours beat far lines by 15% or more. Killed if within 4%.
- confidence: 72
- reach: across lines

### K2-19
- claim: The same word ends several lines close together on a page, like a refrain down the right edge.
- examples: f77r.15-17 all end "lol"; f75r.5, .6, .7, .12, .15 all end "qoky"; f37v.2, .4, .7, .8, .9, .11 all end "daiin"; f79v.8 and .24 end "lol", f79v.16 and .34 end "oly".
- test: Count pairs of lines within 3 lines of each other that end in the same word. Control 1: shuffle lines within page. Control 2: shuffle words within each line.
- decides: Confirmed if real beats control 1 by 25% and control 2 by 100%. Killed if it beats neither by 10%.
- confidence: 55
- reach: across lines

### K2-20
- claim: The same word starts lines that sit next to each other more often than lines far apart on the page.
- examples: f76r.46-47 "dain / dain" and .48-49 "saiin / saiin"; f75r.14-15 "sain / sain"; f108v.21-22 "daiin / daiin" and .35-36 "daiin / daiin"; f111r.4-5 "saiin / saiin".
- test: Count adjacent line pairs with the same first word. Control: shuffle lines within page.
- decides: Confirmed if real beats the shuffle by 25%. Killed if within 8%.
- confidence: 40
- reach: across lines

### K2-21
- claim: Two bath-section pages end with a column of one-word lines, like a list.
- examples: f75r.47-53 "sal okeedy / daly ychey / sols dara / ychty / saino / saldy / dainy"; f84v.42-51 "okar / ydairol / ychckhy / dshedy / okchdy / solchey / dair oldy / darchy / yc'thy / ochedy"; smaller cases at f68r1.5-7 "yky / dary / chkchykoly" and f1r.6 "ydaraishy".
- test: Find every run of 5 or more "text" lines with 2 words or fewer; note where on the page it falls and what the first signs are.
- decides: Confirmed if such runs exist only at the foot of a page and their words start with s/d/y/o (the line-start signs) in over 80% of cases. Killed if runs are found mid-page as often.
- confidence: 80
- reach: across a page

### K2-22
- claim: Where openers lack a gallows sign, they bunch on certain pages instead of being spread evenly.
- examples: f103r has five "qok-" openers (.27 "qokechy", .33 "qokeey", .35 "qokecar", .40 "qokeey", .45 "qokeedy"); f107r and f107v have none in 30 paragraphs; f76v.34 and .37 "sakaiin", "qoeedy" sit together at the foot of the page.
- test: Count non-gallows openers on each stars and bath page. Control: deal opener types at random across the paragraphs of the section.
- decides: Confirmed if the page-to-page spread is at least 1.5 times the control spread. Killed if under 1.15 times.
- confidence: 40
- reach: across a page

---

## Part 3. How sections differ in layout

### K2-23
- claim: Stars pages are made of many short paragraphs (about 3 lines each); bath pages are made of a few long ones.
- examples: f103r has 18 paragraphs in 54 lines; f107v has 15 in 49 lines; against f75r.1-26 (one paragraph of 26 lines) and f78r.3-27 (one of 25 lines).
- test: Mean lines per paragraph for each section.
- decides: Confirmed if stars is under 5 and bath over 8. Killed if they are within 2 lines.
- confidence: 92
- reach: across pages

### K2-24
- claim: Herbal pages hold only 1 to 4 paragraphs and almost no labels; the layout is "one block of text for one page".
- examples: f5v (one paragraph, 6 lines); f15r (one paragraph, 15 lines); f17v (one paragraph, 23 lines); f3r (four paragraphs).
- test: Paragraphs per page and labels per page, herbal against every other section.
- decides: Confirmed if herbal median is 2 paragraphs and 0 labels. Killed if herbal pages hold labels as often as bath pages.
- confidence: 92
- reach: across pages

### K2-25
- claim: Pharmaceutical pages swap back and forth between a row of labels and a block of text, several times on a page.
- examples: f88r: labels 1-6, text 7-11, labels 12-17, text 18-22, labels 23-25, text 26-31; f88v: labels 1-5, text 6-10, labels 11-14, text 15-26, labels 27-30; f89r1: labels 1-5, text 6-10, labels 11-14, text 15-23, labels 24-27.
- test: Count the switches between a label run and a text run on each page, by section.
- decides: Confirmed if most pharmaceutical pages have 3 or more switches and herbal pages have about none. Killed if pharmaceutical pages average under 2.
- confidence: 90
- reach: across a page

### K2-26
- claim: Zodiac pages repeat one unit two or three times: a ring of text, then a run of one-word labels, with each ring shorter than the one before.
- examples: f70v2 rings at lines 1, 21, 32 (about 40, 30, 20 words); f71r rings at 1, 12, 18; f73r rings at 5, 22, 33 (the last only 7 words: "osaiin chedain oteey chedaly okechs chepcheesaly oteodal"); f73v rings at 5, 22, 33.
- test: Word counts of ring lines in page order on zodiac pages.
- decides: Confirmed if ring length falls at each step on over 80% of zodiac pages. Killed if under 50%.
- confidence: 85
- reach: across a page

### K2-27
- claim: Diagram pages hold lists whose number of items clusters on 12 and on 8.
- examples: 12 items: f67r1.8-19 (spoke lines), f68v2.7-18 (spoke lines), f67r2.1-12 (labels), f67v1.1-12 (labels), and f67r2 has 12 small paragraphs (starting at lines 13, 16, 19, 23, 26, 29, 32, 35, 38, 41, 44, 48). 8 items: f68v1.3-10, f68r3.2-9, f67v2.11-18, f68v3.6-13.
- test: Count each unbroken run of spoke ("radius") lines and label lines on astronomical and cosmological pages.
- decides: Confirmed if over half the runs are exactly 8 or 12. Killed if under a quarter.
- confidence: 75
- reach: across a page

### K2-28
- claim: Small paragraphs of 2 or 3 very short lines, each followed by a label, repeat like rows of a table on some diagram pages.
- examples: f67r2.13-15 "opodchol s ain aldy / soeey doiin oldy" then label "dolchsody"; f67r2.32-34 "dosar odas air alaiin / dokan oear odal" then label "ofar oeoldan"; f67v2.3-10 (four paragraphs of exactly two lines); fRos.137-145.
- test: On diagram pages, spread of paragraph size (lines and words) against the spread on ordinary text pages.
- decides: Confirmed if at least 80% of these small paragraphs have 2 or 3 lines of 2 to 5 words. Killed if sizes vary as much as on text pages.
- confidence: 80
- reach: across a page

### K2-29
- claim: Text written in a ring starts with an "o" word and not with a gallows word.
- examples: f71r.1 "olkeeody", .12 "oteody", .18 "oteeol"; f73v.5 "otoar", .22 "oteotos", .33 "otedchor"; f85r2.1 "odeedy", .24 "okees"; fRos.2 "oto", .35 "okos", .47 "osar", .62 "otor".
- test: Share of ring ("circle") lines whose first word starts with "o", against the share for ¶ lines and for all words.
- decides: Confirmed if ring lines are over 60% and ¶ lines under 15%. Killed if ring lines are under 40%.
- confidence: 85
- reach: across pages

### K2-30
- claim: Labels start with "o" (mostly "ot-" and "ok-") far more than running text does, and almost never start with "qo".
- examples: f70v2.2-20 "otalalg, ykary, otar?, oty, oky ody, oty ar, okala, otody, otald, otaldar, okody ..."; f68r1.8-36 (25 of 29 start with "o"); f88r.1-6 "otorchety, osal, orald, oldar, otoky, otaly"; f82r.34-45 "okor, darol, okal, okaldy ...".
- test: Share of label words starting "o" and starting "qo", against the same for text words on the same pages.
- decides: Confirmed if labels are over 55% "o-" and under 4% "qo-" while text is under 30% "o-" and over 10% "qo-". Killed if the "o-" gap is under 10 points.
- confidence: 93
- reach: across pages

### K2-31
- claim: Labels on one page form a family: they share their first two signs more often than labels taken from different pages.
- examples: f82v.39-48 "olkeedy, okalchy, okain, okaoky, okedor, okol, okoldy, olkol, otedol, oteedy"; f75v.19-25 "okshy, saral, dokal, darol, daldy, dal shd, dalkar"; f70v2.22-27 "otar am, otar al, otalar, otalam, dolaram, okaram"; f73r.6-16 "otaly, okeody, oteedyl, ykeedy, okeey, okeedy ...".
- test: Share of label pairs with the same first two signs: same page against different pages of the same section.
- decides: Confirmed if same-page is at least 1.3 times different-page. Killed if under 1.1 times.
- confidence: 62
- reach: across a page

### K2-32
- claim: A small set of label words is used again and again on different pages, so a label is not a one-off name for one picture.
- examples: "otedy" at f77r.3, f82v.2, f84r.8, f75v.54; "otaly" at f70v2.15, f70v1.6, f73r.1, f73r.6, f84r.47, f88r.6; "otchdy" at f67v2.1, f68r1.23, f77r.49, fRos.50, fRos.108; "okal" at f67r2.22, f73v.27, f82r.36.
- test: Share of label words whose form is also a label on at least one other page; and share that are also common text words.
- decides: Confirmed if over 25% recur on another page. Killed if under 10%.
- confidence: 80
- reach: across pages

### K2-33
- claim: Spoke lines on diagrams are two-word entries whose second word is a short "ar / al / ary" type word.
- examples: f68v2.7-9 "otey dalar / otosey sary / yshesas ar shy"; f67r1.11-18 "ykees ary", "oteey dar", "okeol sal", "okeey sar"; f68v1.3-5 "dair apeeety dy / sair aroyser / oteeor arany"; f70r1.6-11 "otchy dar yky / opar ykchy / ... / yteody sam / okchy daldy".
- test: Among two-word spoke lines, share whose second word starts with "a", "da" or "sa", against that share for second words of ordinary lines.
- decides: Confirmed if at least 2 times the ordinary rate. Killed if under 1.3 times.
- confidence: 50
- reach: neighbouring words

### K2-34
- claim: Runs of single signs appear as lists in three special places and nowhere in ordinary paragraphs, and one of them repeats the same 17-sign string four times.
- examples: f57v.3 "o l d r v x k m f v t r y I" then the same string three more times (with "p" for "f" in the last two); f66r.16-49 (a column of 34 single signs: "y, o, s, sh, y, d, o, f ..."); f76r lines 4, 7, 10, 14, 18, 22, 27, 31, 37 (single signs "s d q s o l k r s" between text lines); f75v.2-11 ("s l l o r s").
- test: Count the longest exactly repeated run of single-sign tokens in the file. Control: shuffle within page.
- decides: Confirmed if a repeat of 12 or more signs exists in the real order and none of 4 or more survives in the shuffle. Killed if the shuffle also shows it.
- confidence: 95
- reach: within a line

### K2-35
- claim: On f76r the single-sign labels are set at near-even steps down the page (every 3 to 5 text lines).
- examples: f76r label lines 4 "s", 7 "d", 10 "q", 14 "s", 18 "o", 22 "l", 27 "k", 31 "r", 37 "s": gaps of 3, 3, 4, 4, 4, 5, 4, 6.
- test: Spread of the gaps against 9 labels dropped at random among the first 38 lines.
- decides: Confirmed if the real gap spread is in the lowest 5% of random drops. Killed if it is in the middle half.
- confidence: 55
- reach: across a page

### K2-36
- claim: Lines are longer on B text pages than on herbal A pages, and the "text only" B pages have the longest lines in the book.
- examples: f76r.1 (11 words) and f86v6.1 (10 words) and f111r.7 (13 words); against f15v (5 or 6 words a line) and f35v (3 to 5 words a line).
- test: Mean words per text line by section and by A/B.
- decides: Confirmed if herbal A is under 7.5 and text-only B plus stars B over 9.5. Killed if within 1 word.
- confidence: 70
- reach: across pages

---

## Part 4. Section and A/B vocabulary that shapes the layout

### K2-37
- claim: Words ending "-edy" are almost absent from A pages and are everywhere on B pages.
- examples: f1v to f25v: none seen; f26r.4 "qokedy cheos ytedy qokedy ytedy chekedy"; f75r.38 "qokeedy qokeedy qokedy qokedy qokeedy ldy"; f87r to f93v (A again): none.
- test: Share of words ending "edy" per page; compare A and B.
- decides: Confirmed if A pages are under 1% and B pages over 12%. Killed if A is over 4%.
- confidence: 97
- reach: across pages

### K2-38
- claim: Words that start with "l" (such as "lchedy", "lkaiin", "lkeey", "lshedy") belong to the bath and stars sections and grow more common toward the end of the stars section.
- examples: f76r.20 "dshedy qo chedy lchedy qokey qolchey ... lchar"; f107r.35 "daiin shl lkeeol lchedy qokor lkaiin"; f113r.13 "polchor cheody qotedy lkeches l keeol lkcheol lkchedy kotchy lpchedy"; f115v.39 "... lkaiin lkchey lkain lror". Almost none in f1r to f58v.
- test: Share of l-initial words per page, in book order.
- decides: Confirmed if herbal A is under 0.5%, bath over 3%, and the stars pages show a rising trend. Killed if herbal A is over 2%.
- confidence: 90
- reach: across pages

### K2-39
- claim: A pages come in two styles: an early herbal style built on "cho / chor / chol / cth" and a later style (late herbal and pharmaceutical) built on "eo" forms such as "cheol", "sheol", "qokeol", "okeol".
- examples: early: f15v.5 "otchor chor chor ytchor cthy s", f1v.8 "okolshol kol kechy chol ky chol cthol chody chol daiin"; late: f88r.10 "qokeol cheol saiin cheos cheol doleeey or cheom cheojam", f101r.5 "daiin ctheol cheol okor or aiin cheol cho keeodchey okol okeol".
- test: Share of words holding "eo" on each A page; look for two clear groups by section.
- decides: Confirmed if early herbal A pages are under 6% and pharmaceutical A pages over 18%. Killed if the two groups overlap heavily.
- confidence: 78
- reach: across pages

### K2-40
- claim: The diagram sections (zodiac, astronomical, cosmological) run on "ote- / oke-" words, while the bath section runs on "qok- / qol / shedy / ol".
- examples: f71r.1 "olkeeody okody okeeedy oky chy okeodar okeoky oteody oto otol oteeyar"; f70v1.1 "... oteodaiin ykeody oteody sheo daiin oteedy"; against f75v.40 "dlshedy qokain dal qol qol ol sheedy cheey dol ol sheey qokain olol".
- test: Share of "ot/ok"-initial words and of "qo"-initial words per page, by section.
- decides: Confirmed if "qo-" is under 5% on zodiac pages and over 20% on bath pages. Killed if within 6 points.
- confidence: 90
- reach: across pages

---

## Part 5. Small-scale patterns that feed the larger ones

### K2-41
- claim: In B pages a handful of "s" words ("sain", "saiin", "sol", "sar", "sor", "sal") appear mostly as the first word of a line.
- examples: f76r.46-49 lines start "dain / dain / saiin / saiin"; f82r.5-6 "sol / sar"; f111v.21-22 "sair / saiin"; f112r.34-36 "pair ... / sain ... / sain ...".
- test: For "sain" and "saiin", share of all uses that are line-first. Control: shuffle words within each line.
- decides: Confirmed if over 50% (control about 10%). Killed if under 25%.
- confidence: 85
- reach: within a line

### K2-42
- claim: Words formed as "d" or "y" plus a ch/sh word ("dchedy", "dshedy", "dsheol", "ycheey", "ysheey", "ychedy") are line starters; they are rare inside lines.
- examples: f78r.8 "dshedy", .10 "dshedy", .15 "dchckhedy"; f115r.2 "dcheeos", .4 "dchedain", .5 "ycheedy"; f113r.5 "ycheeckhy", .9 "dchos"; f104v.9, .11, .13 "ycheo / ycheedy / ycheol".
- test: Share of words starting "dch", "dsh", "ych", "ysh" that are line-first.
- decides: Confirmed if over 60%. Killed if under 30%.
- confidence: 85
- reach: within a line

### K2-43
- claim: In B pages the second word of a line is very often a "sh-" or "ch-" word, giving a repeated line opening such as "daiin shey" or "sain shey".
- examples: f103v.2 "daiin shey", .6 "dain shey", .7 "daiin shey", .8 "sain shey"; f108v.21-22 "daiin shol / daiin shey"; f76v.11-13 "cheor sheedy / solsheol sheey / saiin sheedy".
- test: Share of sh-initial words in position 2 against positions 3 and later, B text lines.
- decides: Confirmed if position 2 is at least 1.5 times later positions. Killed if under 1.15 times.
- confidence: 62
- reach: neighbouring words

### K2-44
- claim: In the bath section the last word of a line is often a very short word ("ol", "oly", "lol", "ldy", "dy", "ry", "am", "qol").
- examples: f79r.13-19 end "ol / qol / lchey / qokam / ol / dam / oly"; f77r.9-10 and .15-17 end "loly / sal / lol / lol / lol"; f81r.1-6 end "oly / oky / shedy / al / ain / ol".
- test: Mean length in signs of the line-last word against other words, bath pages. Control: shuffle words within each line.
- decides: Confirmed if last words are at least 0.8 signs shorter on average. Killed if under 0.3.
- confidence: 68
- reach: within a line

### K2-45
- claim: The same word is written two, three or more times in a row much more often than chance.
- examples: f75r.13 "qokedy qokedy qokedy qokedy"; f104v.27 "sheol sheol sheol"; f86v3.3 "ytaiin ytaiin ytaiin"; f40r.9 "okaiin okaiin okaiin"; f1r.15 "chol chol".
- test: Count exact repeats of neighbouring words. Control: shuffle within page (which keeps the page's word counts).
- decides: Confirmed if real is at least 1.4 times the shuffle. Killed if under 1.1 times.
- confidence: 75
- reach: neighbouring words

### K2-46
- claim: Neighbouring words are look-alikes that differ by one or two signs more often than chance.
- examples: f33r.2 "qokar cheky okaldy qokaldy otor oldar qotar otar otardam"; f108r.33 "okedy okeol chdy okar okedy okedy"; f58v.1 "ypar ypal opal opaldaiin"; f88r.19 "qoekol qoekol qockhol okol cheol".
- test: Mean edit distance between neighbouring words. Control: shuffle within page.
- decides: Confirmed if real is at least 5% lower than the shuffle. Killed if within 1.5%.
- confidence: 80
- reach: neighbouring words

### K2-47
- claim: Broken word pieces stay next to their partner in a fixed order ("or aiin", "ar aiin", "s aiin", "ar al", "cho r"), which only makes sense if word order within the line is original.
- examples: f33r.5 "pair or aiin otaiin ol kor aiin"; f39r.11-12 "dshdy ar aiin ... dar aiin / ... s aiin olor chls aiin oky ches aiin"; f86v5.20-23 "ychor ar aiin / oar ar aiin / ... / ykaiin or aiin"; f112r.32 "sor ar al ar s alkeeor".
- test: Count "or aiin", "ar aiin", "s aiin" as neighbouring pairs against the count of the reverse order and against shuffle within line.
- decides: Confirmed if the forward pairs are at least 5 times the shuffle count. Killed if under 2 times.
- confidence: 92
- reach: neighbouring words

---

## Answers

### (1) Real or scrambled?

**Probability this file is the real text: 94%.**

The three things that drive this most:

1. Order inside a line is plainly kept. The ring on f57v repeats one 17-sign string four times in the same order, and split pieces such as "or aiin", "s aiin", "ar al" sit side by side hundreds of times (K2-34, K2-47). A shuffle of words would break both.

2. Position rules hold in almost every paragraph. Gallows openers, p/f packed into first lines, "-m" words at line ends, "y / d / s" words at line starts and a short last line all hold together (K2-01 to K2-05, K2-09). A shuffle within pages would spread these evenly.

3. Local likeness. Exact doubles and triples, look-alike neighbours, and neighbouring lines built from the same few words (K2-18, K2-45, K2-46) are stronger than a page's word list alone would give.

The 6% doubt: I'm not sure how the control was made. A control that kept every word in its own line slot and only swapped whole lines or whole paragraphs between like places would keep most of points 1 and 2. I saw nothing that looked like that, but one reader cannot rule it out by eye.

### (2) Five strongest claims

- K2-01 (gallows opener on paragraph first lines)
- K2-02 (p and f packed into the whole first line)
- K2-05 ("-m" words at line end)
- K2-34 (the repeated single-sign string and the single-sign lists)
- K2-23 (stars pages are many short paragraphs, bath pages a few long ones)

Close behind: K2-15 (each page has its own flavour) and K2-30 (labels start with "o", almost never "qo").

### (3) What way of making the text do these patterns suggest?

If this is the real text, the patterns point to a writer who worked line by line and paragraph by paragraph inside a fixed frame for each kind of page. The frame comes first: a block or two beside a plant, a string of short entries on a stars page, rings and spokes on a diagram, label rows swapped with text blocks on a pharmaceutical page. Inside the frame, a paragraph is started with a marked first word (an ordinary-looking word with a tall sign in front) and a first line dressed with extra p and f signs; later lines begin with a small set of starter forms and often close with an "-m" word or a very short word; the last line simply stops when the paragraph is done. The words that fill the lines look as if they are taken from what was just written: the same word again, or the same word with one sign changed, so that a line looks like the line above, a paragraph like its neighbour, and a page like the page before it, with the favoured forms drifting slowly through a section. Labels are filled from a small stock of "ot- / ok-" forms that are used on many pages. All of this is about where a word sits on the page (start of paragraph, start of line, end of line, in a ring, beside a picture) and about copying with small changes from nearby text. The layout rules seem to shape the wording at least as much as the wording shapes the layout.
