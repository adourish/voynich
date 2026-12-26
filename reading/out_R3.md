# Reader R3: words and their relatives (file copy_R.txt)

I read the whole file once, top to bottom, by eye. I ran no code on it and opened no other file. Nothing below says what any word means. Every claim is about shape, place and repetition only.

How to read the claims:

- "Family" means words that differ by one sign (for example qokedy / qokeedy / qotedy / okedy).
- "Page shuffle" means: keep each page's words, mix their order inside the page. "Book shuffle" means: mix words across all pages.
- Confidence is my honest guess (0 to 100) that the claim survives its own test.
- Claims R3-36 to R3-42 are "nothing there" claims: I looked for a pattern of order and did not see it in this file. They matter most for the real-or-scrambled question.

---

## A. Families that belong to a part of the book

### R3-01
- claim: Words ending in "edy" (chedy, shedy, qokedy, otedy, lchedy) are everywhere on Currier B pages and almost absent on Currier A pages.
- examples: f26r line 1 "qokedy chedyfchy dchdy ok qokedy qokedy"; f75r line 5 "qoky otedy qokedy lch qokedy shey dar chekeedy shedy dy"; no "edy" word at all on f1v, f2r, f2v, f3r (rare slips: f27v line 1 "okeedy", f56r line 7 "esedy").
- test: share of tokens ending "edy" per page; compare A pages with B pages; compare with a book shuffle.
- decides: confirmed if under 1% on A and over 15% on B; killed if the two shares are within a factor of 3.
- confidence: 97
- reach: across pages

### R3-02
- claim: Short words starting with "cth" (cthy, cthol, cthor, cthey) are common free-standing words on Currier A pages and nearly vanish on B pages.
- examples: f1r line 3 "kshy ytain cthy cthy ykaiin"; f4r line 12 "cthy cthol cthom"; f15r line 1 "cthy cthy chodaiin daiin shocthy"; B page f75r has none in 53 lines.
- test: tokens starting "cth" per 1,000 words, A against B.
- decides: confirmed if the A rate is at least 5 times the B rate; killed if under 2 times.
- confidence: 90
- reach: across pages

### R3-03
- claim: Inside Currier A there are two stocks: early herbal pages use "chol / chor / shol" (no e), while the later herbal and the pharmaceutical pages use the "eo" twins "cheol / cheor / sheol / okeol / qokeol".
- examples: f2v line 1 "chy shol keol dair loeees chor chor sho"; f101r line 3 "okeol pcheol olcheeol okol ol chear daiin cheol am okol okeol"; f88r line 19 "saiin cheom ckhey cheol doleeey dol cheol qoekol"; f89r2 line 14 "daiin okeol okeey cheor".
- test: per page, count (cheol+cheor+sheol) against (chol+chor+shol); compare f1r–f56v with f87r–f101v.
- decides: confirmed if the "eo" share is under 20% early and over 50% late; killed if the two shares differ by less than 15 points.
- confidence: 85
- reach: across pages

### R3-04
- claim: The "qok" family (qokedy, qokeedy, qokey, qokeey, qokain, qokaiin, qokal, qokar) is the backbone of the balneological and stars pages and is thin in early herbal A.
- examples: f75r line 11 "qokain chedykar qoty daly qokain qokain"; f108v line 26 "qokeey qokeedy qokeedy cthdy qokeey kaiin"; f77v line 39 "qokedy qokeedy chs oldy ycheey qol qokedy dar qokedy"; f1v has no "qok" word.
- test: share of tokens starting "qok" per page, by section.
- decides: confirmed if balneological and stars pages average over 15% and herbal A under 5%; killed if the gap is under 2 times.
- confidence: 92
- reach: across pages

### R3-05
- claim: The one-sign twins "qokedy" and "qokeedy" (single e against double e) are not mixed evenly; each page leans to one of them.
- examples: f41r lines 6–8 "qokedy qokeg otal ... qokedy ... qokedy ... qokedy ... qokeed" (single e); f77r line 44 "qokeedy ol pol qokaiin qoteedy pchedy sheedy qokeedy" (double e); f108r line 45 "okedy okedy" and line 13 "okedy chkaiin qokedy" (single e); f108v line 34 "qokeedy lshy okeey lchedy qokeey qokeedy" (double e).
- test: for each B page, the ratio qokedy : qokeedy (and otedy : oteedy, okedy : okeedy); test whether the page-to-page spread is wider than a coin-flip model with the book's overall ratio.
- decides: confirmed if spread is at least 3 times the coin-flip spread; killed if within 1.5 times.
- confidence: 85
- reach: across pages

### R3-06
- claim: The endings "-ain" and "-aiin" (one i against two) are a page-level choice: some pages are "ain pages" and some are "aiin pages".
- examples: f111v line 9 "qotainaly qotain rolkeey lkain okain qopchedy shal qokeey kain qotedy oteain okain" (ain); f75r line 26 "qokain chey aly dara lor qokain" (ain); f107r line 19 "oteey qotaiin chey ytaiin lor lkeey chaiin kaiiin chody chedy lkaiin tain" (aiin); f86v5 line 6 "daiin yteody otaiin kar oeey ykar ytaiin" (aiin).
- test: per page, ain / (ain + aiin) over all tokens with either ending; chi-square against the pooled ratio for the section.
- decides: confirmed if page ratios range from under 25% to over 75% inside one section; killed if all pages sit within 15 points of the section average.
- confidence: 92
- reach: across pages

### R3-07
- claim: The ending choice moves as a whole frame: on a page where "qok-" takes "-ain", so do "ot-", "ok-", "lk-" and bare "k-" (qokain, otain, okain, lkain, kain together), and the same for "-aiin".
- examples: f111v line 6 "opcheedy qokain tain otain aiin aiin otain chal lain"; f111v line 16 "qokain lchdal lchal okain ... lkain okain"; f107v line 1 "qokol qokaiii raiin lkam ky lkaiin"; f107r line 24 "qokal qockhal okaiin qokar lkaiin".
- test: across B pages, correlate the ain-share among "qok" words with the ain-share among "ot/ok/lk" words.
- decides: confirmed if the correlation is above 0.6; killed if below 0.2.
- confidence: 80
- reach: across pages

### R3-08
- claim: The k/t twins (qokedy/qotedy, okar/otar, okaiin/otaiin, ykeey/yteey) are page-biased: some pages favour the "t" twin, most favour "k".
- examples: f77r line 19 "ol chy cheedy qoteedy ltaiin qoteedy lchedy qoteedy chey" (t); f86v5 line 30 "losair shor otar lkey ykar ytaiin ykar qokeey qokar" and line 19 "otal ar otar ypchesy chey om otaiin" (t); f108r line 1 "otedy okedy okedy qokeedy okedal" (k); f40r line 4 "otor qokar qokar lokar" (k).
- test: per page, t-share among words whose first gallows sign is k or t; spread against a coin-flip model.
- decides: confirmed if spread is at least 2.5 times coin-flip; killed if within 1.5 times.
- confidence: 82
- reach: across pages

### R3-09
- claim: Words with "ol" stuck on the front of an ordinary word (olkedy, olchedy, olshedy, olkeey, olkain) cluster on the balneological pages, the same pages where free "ol" and "qol" are thick.
- examples: f75v line 38 "olshed opchedy chey olkedy olkey qokal qokain"; f81r line 4 "qol sheedy chedy olkedy olkshdy qokey oly"; f78v line 9 "qokedy ofchedy qol qokedy aiiin olshedy okeedy aiin qol chedy"; f84v line 14 "dol okedy okain okey olkedy or okedy ol okedam ols".
- test: per page, rate of "ol"+known-word tokens against rate of free "ol"; correlate across pages.
- decides: confirmed if correlation above 0.6 and balneological rate at least 3 times the herbal B rate; killed otherwise.
- confidence: 82
- reach: across pages

### R3-10
- claim: Words starting with a bare "l" before a consonant (lchedy, lshedy, lkeedy, lkaiin, lkain, lkar) are a B-only family, and they split by section: "lch-/lsh-" on balneological pages, "lk-" on stars pages.
- examples: f76v line 8 "chedy lkedy dshol qockhedy lshedy lshey shedy"; f77r line 36 "qotedy lchedy ain qokaiin"; f107v line 1 "lkam ky lkaiin rag lkeedy chcthy lcheol kolkar"; f111r line 40 "lkedy qokeeol dsheeo chey lkar".
- test: tokens starting l+consonant per 1,000 words by section; within B, share of "lk" among them.
- decides: confirmed if A is under 2 per 1,000 and B over 30, and the "lk" share is at least 20 points higher in stars than in balneological; killed if A and B are within 3 times.
- confidence: 90
- reach: across pages

### R3-11
- claim: The longer form "lkch-" (lkchedy, lkchey, lkchdy) is packed into the last few stars pages (f113r to f115v).
- examples: f113r line 14 "lkchey ykcheor ... dair lkchedy shor"; f115v line 3 "dalchdy lchedy lkchedy oteeo"; f115v line 27 "lkchedy sheolkeedy chain saiin"; f115v line 29 "lkchdy raiin ld cho".
- test: count "lkch" tokens per page across all stars pages.
- decides: confirmed if over 70% of them fall on f113r–f115v; killed if under 40%.
- confidence: 75
- reach: across pages

### R3-12
- claim: Words starting with "r" (raiin, rain, rar, rol, ral, rchedy, rshedy, ror, rodam) come in page clusters instead of being spread thinly.
- examples: f77v line 28 "rain lkchey ychedy rohr lfol chees" and line 33 "raiin rar checkhy"; f82r line 18 "rshedy d chedy qokaiin raiin keeedy"; f115v line 2 "ral chl chdar qokchedy rodam lkar lor"; f115r line 44 "ro chol sheol shey daiin raiin chedar y r dar".
- test: r-initial tokens per page; compare the spread with a book shuffle inside section B.
- decides: confirmed if page-count variance is at least 2 times the shuffle variance; killed if under 1.3 times.
- confidence: 72
- reach: across pages

### R3-13
- claim: The ch/sh twins (chedy/shedy, chey/shey, cheol/sheol) tilt by page: some pages are "sh pages", others "ch pages".
- examples: f103r line 19 "ssheey dal s sheeky qokchdy qochey shokeey shey shedy qokeey pchedy shey" (sh); f75r line 13 "keedy otar sokeedy ydain shedy otey chckhy shey" (sh); f104v line 13 "chol cheey par cheedy cheocphey chey or ol chotchs chdor" (ch); f115r line 8 "chedy sheed cheody dy cheey qoaiin chol cheody" (ch).
- test: per page, sh-share among tokens starting ch or sh; spread against coin-flip.
- decides: confirmed if spread at least 2 times coin-flip; killed if within 1.4 times.
- confidence: 75
- reach: across pages

### R3-14
- claim: The forms with "ch" slipped in after the gallows (qokchedy, qotchedy, okchedy, otchedy) cluster on a few stars pages, against the plain forms (qokedy, qotedy) elsewhere.
- examples: f115r line 30 "qoteeedy chokchaiin qotchedy qotchy otain"; f115r line 24 "qotor qotchd qokchedy ycheedy"; f104v line 37 "chedain chedy dl qotchedy okechey"; plain forms on f108r line 11 "qokey otedy qokedy chedl qokeedy".
- test: per stars page, (qokch+qotch tokens) / (all qok+qot tokens).
- decides: confirmed if some pages exceed 30% while others are under 5%; killed if all pages within 10 points.
- confidence: 78
- reach: across pages

### R3-15
- claim: The stars section holds two stocks that push each other out: pages full of "aiin / ar / al / otaiin / lkaiin" and pages full of "-eedy / -eey" words.
- examples: f86v5 line 33 "qoteey ytain chdy odaiin yshey ar ar aiin pchykar otam"; f113v line 48 "qokeedy dar okaiin cheeo okaiin qokar o otaiin ar aiin cheeo ar"; f108v line 17 "olkeedy chedaiin shedy qoteedy qokeedy okeey okeey shedy qokey"; f111r line 29 "oteedy lchedy qokeedy qokeey".
- test: per page, share of tokens ending "aiin" or equal to ar/al/or, against share ending "edy/eey"; correlate across stars and text-only B pages.
- decides: confirmed if correlation is below −0.5; killed if above −0.2.
- confidence: 75
- reach: across pages

### R3-16
- claim: The "y + gallows" family (ytaiin, ytar, ytam, ykar, ykaiin, yteey) is concentrated on the fold-out text pages f86v5 and f86v3.
- examples: f86v5 line 11 "ytarar sair ykal or oar ykaiin qokar"; f86v5 line 27 "fchcfhy ytar aiin ytchy otodaiin"; f86v3 line 19 "yteech'eey ary kaiin ytaiin cheos"; f86v3 line 21 "qoteey tchdy sor ar ytaiin opchdy ar ytaiin dy".
- test: tokens starting "yt" or "yk" per 100 words per page.
- decides: confirmed if these two pages are both in the top three of the book and at least 2 times the B average; killed otherwise.
- confidence: 78
- reach: across pages

### R3-17
- claim: Single pages can own a stem: f56r is built around "chok-" far more than any other page.
- examples: f56r line 1 "choky chokchy daiin"; line 2 "chokchey otchey chotchey"; line 4 "chokor chok keey"; line 11 "s choksy chol chokeey chey sho".
- test: tokens starting "chok" per page.
- decides: confirmed if f56r has at least 3 times the count of the next page of similar length; killed if it is not the top page.
- confidence: 75
- reach: across a page

### R3-18
- claim: The two "stars, Currier A" pages (f58r, f58v) are built on an "al" family (otal, okal, dal, chal, okalal, otalal, dalal, qokaly), and "qokair" is nearly a f58v-only word.
- examples: f58r line 22 "daly dal dalal chody dal"; f58r line 27 "al okal y cholols okalal sholteol shokal"; f58v line 2 "qokair daiin dalar or tas chokey qokair ytal ar alor"; f58v line 12 "sydy qokalar qokair dal ar".
- test: share of tokens containing "al" per page; count of "qokair" per page.
- decides: confirmed if f58r/f58v "al" share is over 35% and at least 2 times the book average, and f58v holds over half of all "qokair"; killed if either fails by a wide margin.
- confidence: 85
- reach: across a page

## B. Rare signs and where they turn up

### R3-19
- claim: Words ending in "m" (dam, cham, chom, sam, otam, okeom) pile up on particular pages instead of being spread evenly.
- examples: f3r line 17 "qokody otaldam chom qotcham soeom"; f3r line 6 "ychtaiin tsheoarom chom oporar"; f24v line 3 "om olom oraiin ydals chol"; f54r line 12 "or dom s dam dam kodl chocphy".
- test: m-final tokens per page; variance against a book shuffle within Currier language.
- decides: confirmed if variance is at least 2.5 times shuffle; killed if under 1.3 times.
- confidence: 85
- reach: across pages

### R3-20
- claim: The sign "g" (alone or at a word's end) turns up in page clumps.
- examples: f23r line 7 "alg y qokshy qokaiin dchar ykyka g okol"; f23v line 6 "g otchg sho qokol"; f3r line 12 "dago qosaiin", line 18 "ydar daimg", line 20 "am chag chor"; f93v line 4 "dchog qoshocphy" and line 5 "ckhy cthog".
- test: tokens containing "g" per page against a book shuffle.
- decides: confirmed if at least 40% of all "g" tokens sit on under 10% of pages; killed if the spread matches shuffle.
- confidence: 78
- reach: across pages

### R3-21
- claim: The sign "b" only ever comes at the very end of a word, straight after two or three "e" signs, and mostly in early herbal A.
- examples: f4v line 2 "s oleeeb"; f7v line 1 "okshodeeeb" and line 7 "choteeeb"; f14r line 13 "oeeeb ydaiin"; f22r line 2 "ctheeb dain".
- test: list every token with "b"; check the sign before it and the page's section.
- decides: confirmed if 100% are word-final after "ee" and over 70% are in herbal A; killed if any "b" is word-initial or follows another sign in more than 2 cases.
- confidence: 90
- reach: neighbouring words (inside a word)

### R3-22
- claim: The sign "x" comes in clumps: the diagram pages f57v and the big fold-out (fRos), the single-sign labels of f66r, and a thin sprinkle in the last stars pages.
- examples: f57v line 3 "v v dkedar ofol x m r k y"; f66r line 52 "chxar shckhar tosheo" and line 67 "axor ytarody"; fRos line 8 "dxar okaramal" and line 89 "xoltedy"; f111r line 1 "oxar chekeedy".
- test: "x" tokens per page.
- decides: confirmed if f57v + f66r + fRos hold over half of all "x" tokens; killed if under a quarter.
- confidence: 80
- reach: across pages

### R3-23
- claim: The sign "v" is close to unique to the ring text of f57v, where it stands alone as a one-sign word many times.
- examples: f57v line 2 "x y s v o daram r l m"; f57v line 3 "v v dkedar ... k y v v v l v r o r l s g"; f57v line 4 "dal l v shkeal"; the only other one I saw is f3r line 13 "ysheor vor s cheol".
- test: count "v" by page.
- decides: confirmed if over 85% of "v" tokens are on f57v; killed if under 60%.
- confidence: 88
- reach: across a page

### R3-24
- claim: The rare bench signs (cph, cfh) and the "ckh/cth + eo" words bunch on certain herbal A pages: f1r for cph/cfh, and f87r–f96v for "ckheo-/ctheo-/cpheo-".
- examples: f1r line 13 "cthols cphar cphodal cthes" and line 23 "shol cphesaiin yshey"; f87r line 7 "ckheey chekol ckheckhy ckheokey"; f96v line 10 "choraryctol olcheey ckhey cpheos"; f96r line 1 "chor ckheody otchodor qokchod ctheor dy ckheos".
- test: cph+cfh tokens per page; "ckhe/cthe/cphe" tokens per page; compare with book shuffle within A.
- decides: confirmed if f1r is in the top two pages for cph/cfh and f87r–f96v hold at least 3 times the A average rate of "bench + e" words; killed otherwise.
- confidence: 75
- reach: across pages

### R3-25
- claim: One-sign "words" change with the section: herbal A pages scatter "s", "y" and "d"; balneological and stars B pages scatter "l" and "r".
- examples: f93r line 28 "sol s s ckcho"; f11r line 2 "chody y s s cfhy otol"; f111r line 1 "al dal l raiin" and line 7 "oteol l qoirain dain lkar"; f113v line 29 "roral r l qofcheol qokchedy r qokeeedy".
- test: among one-sign tokens in running text, the share that are "l" or "r", by section.
- decides: confirmed if under 15% in herbal A and over 50% in stars B; killed if within 20 points.
- confidence: 82
- reach: across pages

### R3-26
- claim: f14v is a "d/dy page": the bare word "dy" and words built from d + y fill it.
- examples: f14v line 5 "dydy daiin daiin dy dyoty dytchy ytychy chky"; line 2 "choky dy odyd dy chytshy yty"; line 3 "dchyd dam dardy dol chokchy daiin dy ty ydain d"; line 7 "ds qotchy ksho dy dshy".
- test: share of tokens that are "dy" or start "dy"/end "dy" with length under 6, per herbal A page.
- decides: confirmed if f14v is the top herbal A page and at least 2.5 times the A average; killed if not in the top three.
- confidence: 70
- reach: across a page

### R3-27
- claim: "daiin" runs through the whole book in every section, but its share swings a lot by page; a few herbal A pages are saturated with it.
- examples: f25v line 3 "daiin daiin daiin qochol orcho daiin daiity cho daiin"; f37v line 20 "cheoky saiin daiin daiin ytoiin" and line 21 "tom daiin ytchor daiin"; f89r2 line 8 "daiin daiin daiin chody sheol"; still present on f115r line 44 "shey daiin raiin chedar".
- test: "daiin" share per page; presence on every page over 80 words; variance against book shuffle.
- decides: confirmed if present on over 90% of such pages and the page variance is at least 3 times shuffle; killed if either fails.
- confidence: 88
- reach: across pages

## C. Labels against running text

### R3-28
- claim: Label words start with "o" (ot-, ok-, op-, of-, or-) far more often than text words on the same pages.
- examples: f68r1 lines 8–36 "otor, ytchody, okodaly, otchdy, okoldy, ocphy ... okshor, otol, otshey" (about 24 of 29 start with o); f70v2 lines 2–20 "otar?, oteosal, otolal, otalam ... otaldy, okody"; fRos lines 9–19 "dairdy otedy, rody, d, otchdy, opchdam, okchdy, oda, ofary, opar, otodedy, otol"; f101v lines 1–15.
- test: share of o-initial words among labels against text, section by section.
- decides: confirmed if labels are over 55% o-initial and text under 30%; killed if the gap is under 15 points.
- confidence: 93
- reach: across pages

### R3-29
- claim: Labels almost never start with "qo", though "qo-" words are a fifth or so of B running text.
- examples: zodiac label lists f70v2, f70v1, f71r, f71v, f73r have no "qo" label; f68r1 lines 8–36 none; rare exceptions f75v line 27 "qotedy" and line 32 "qokal", f73v line 23 "qokeoly", f89r1 line 1 "qkol".
- test: share of qo-initial among label words against text words.
- decides: confirmed if labels under 4% and text over 12%; killed if labels over 8%.
- confidence: 90
- reach: across pages

### R3-30
- claim: Balneological labels mostly reuse ordinary text words, while the labels of the fold-out, zodiac and pharmaceutical pages are mostly long one-off words with their own stock.
- examples: f82v lines 39–48 "olkeedy, otedal, okaoky, okalchy, otedy, otechdy, okain, okol, oteedy, okedor" (mostly text words); f75v line 2 "daldy", line 4 "ytedy"; one-offs: fRos line 21 "opokchosody", line 51 "adashgasain"; f88r line 16 "ofyskydal"; f89r1 line 3 "ararchodaiin".
- test: for each section, the share of label word-types that also occur at least once as a text token anywhere in the book.
- decides: confirmed if balneological is over 60% and the fold-out and pharmaceutical under 40%; killed if all sections are within 15 points.
- confidence: 72
- reach: across pages

### R3-31
- claim: Label families differ by section: zodiac labels are built on "ot/ok + al" (otal, otaly, otalar, otalam, otaldy, okaldal), pharmaceutical labels on "ot/or + or/ar" (otor, otory, otoram, otorain, orar, oraram).
- examples: f70v2 lines 4–6 "otolal, otalam, otody otalar" and line 19 "otaldy"; f70v1 lines 5–7 "otalchy, otalaiin, alals"; f88v lines 13–14 "otoram, otar" and line 28 "otora"; f101v lines 7–11 "orar, olkor, dokor, otarar, oraram".
- test: among labels, share containing "al" against share containing "or", zodiac against pharmaceutical.
- decides: confirmed if "al" leads by 20 points in zodiac and "or" leads in pharmaceutical; killed if both sections show the same order.
- confidence: 72
- reach: across pages

### R3-32
- claim: Ring text on the zodiac and nearby diagram pages is saturated with the "ote-" family (oteey, oteody, oteos, oteedy, oteeos, oteodal).
- examples: f70v2 line 1 "oteos oteeo otees teey oteody oteody dateey choeteedy qoteeal shchey oteey oteedy oteeos oteeoal"; f70r1 line 2 "oteos oteeoky ... oteos ... oteey ... oteos oteody"; f73r line 22 "shetee daiin oteey oteey s ykeydam"; f71r line 12 "oteody otol lkchol oteody aiin oteeyar".
- test: share of tokens starting "ote" in zodiac circle lines against all other lines.
- decides: confirmed if over 15% in zodiac circles and under 4% elsewhere; killed if under 2 times.
- confidence: 90
- reach: across pages

### R3-33
- claim: Two pages (f66r, f76r) carry columns of one-sign labels, and those include signs that never stand alone in running text (x, f, t, p, c, q, k).
- examples: f66r lines 3–5 "s / f / x", lines 28–30 "f / f / p", lines 35–40 "f / x / o / t / o / x"; f76r line 10 "q" and line 14 "k"; in text, lone signs are almost always s, y, l, r, o, d.
- test: list one-sign labels and one-sign text tokens; compare the sets.
- decides: confirmed if at least 5 of the label signs have a lone-in-text count of 2 or fewer (outside f57v); killed if they are common alone in text.
- confidence: 85
- reach: across pages

### R3-34
- claim: Now and then two ordinary words are written as one; these glued forms are a B thing (balneological and stars) and each half is a common word of that page.
- examples: f75r line 28 "chedyqokam" and line 10 "okeedyqol"; f75v line 10 "oksheyqolkeey"; f84r line 32 "teyqokedy"; f112r line 12 "oteeedyqokeey".
- test: find tokens of 9+ signs that split exactly into two words each seen 20+ times; count by section.
- decides: confirmed if over 80% are in B and the halves are above-average frequent on their own page; killed if they are as common in A.
- confidence: 70
- reach: neighbouring words

### R3-35
- claim: "daiin", the most widespread text word, is nearly absent from labels.
- examples: hundreds in text (R3-27); in labels only joined or odd forms such as f67r2 line 3 "daiin oeoldan okar", f100r line 7 "daiindy", f82v line 3 "daiinoty".
- test: "daiin" as a share of label words against its share of text words.
- decides: confirmed if the label share is under a quarter of the text share; killed if over half.
- confidence: 85
- reach: across pages

## D. Order inside the page: I looked and found nothing

These seven say that in this file the order of words inside a page looks like a lottery. Each one is a real test, because in an ordered text they would fail.

### R3-36
- claim: The same word twice in a row ("daiin daiin", "qokain qokain") happens only about as often as the word's count on that page would give by luck.
- examples: f75r line 11 "qokain qokain" (but qokain is about 30 times on that page, so one or two chance pairs are expected); f84r line 28 "shedy shedy shedy qol"; f25v line 3 "daiin daiin daiin"; f108r line 45 "okedy okedy".
- test: count exact adjacent repeats in text lines; compare with 1,000 page shuffles.
- decides: my "nothing there" reading is confirmed if the real count is within 2 standard deviations of the shuffles; it is killed (and the file looks ordered) if the count is 3 or more above.
- confidence: 75
- reach: neighbouring words

### R3-37
- claim: Neighbours that differ by one sign ("qokey qokeedy", "okar qokar") are also no more common than luck gives.
- examples: f40r line 4 "otor qokar qokar lokar ol"; f75r line 28 "qokey qokeedy oldy chcthy qokeedy qoked sheedy qokey"; f108r line 1 "otedy okedy okedy qokeedy okedal"; all three are pages where that family is a tenth or more of the words.
- test: count adjacent pairs at edit distance 1; compare with page shuffles.
- decides: confirmed if within 2 standard deviations; killed if 3 or more above.
- confidence: 75
- reach: neighbouring words

### R3-38
- claim: A word's relatives are not nearer to it in line distance (the line above, the line below) than anywhere else on the page; the few tight knots I saw look like luck.
- examples: the tightest knot: f56v lines 7–9 "qoteeey chol qoteees / chol aiin dal qoteey ol / choteeey t chol qoteey kcho"; against that, on f75r "qokain" is spread from line 2 to line 46, and on f3r the m-final words run from line 1 to line 20 with no gathering.
- test: for each word family on a page, mean line distance between members; compare with page shuffles.
- decides: confirmed if the book-wide mean is within 2 standard deviations of shuffle; killed if clearly smaller.
- confidence: 65
- reach: across lines

### R3-39
- claim: Words ending in "m" do not prefer the end of the line; they sit anywhere, even first.
- examples: f75r line 1 "am sain qokedy qokey chey lor s" (first word); f54r line 12 "or dom s dam dam kodl" (middle); f108v line 3 "am lkedeed checkhed" (first); f34r line 11 "otey tam cheky chdaly qotedy ar dam chodar dar" (middle).
- test: share of m-final tokens that are last in their line, against the share expected from line lengths (about 1 in 8).
- decides: confirmed if the share is within 1.5 times the expected one; killed if 3 times or more.
- confidence: 85
- reach: within a line

### R3-40
- claim: Words with the rare tall signs "p" and "f" (and cph, cfh) are not gathered in the first line of a paragraph; they are spread through all lines.
- examples: f1r lines 4, 5, 8, 13, 15, 23–26 each carry one ("cphealy", "cfhaiin", "cphy", "cphar cphodal", "cphey", "cphesaiin", "cpho", "cfhoaiin", "cphodaiils"); f58r line 5 "opydaiin ... pchdy" and line 29 "qopaim ... opolkeor ... opcheear", neither a paragraph start; f103r paragraph starts line 1 "keedy", line 5 "cheedalaiin", line 8 "okeey" have no p or f in the first word.
- test: share of p/f tokens that fall in paragraph-first lines against the share of all tokens in those lines.
- decides: confirmed if the ratio is under 1.4; killed if 2.5 or more.
- confidence: 85
- reach: across lines

### R3-41
- claim: The first word of a paragraph has no shape of its own; it looks like a random draw from the page.
- examples: f1r line 1 "dain"; f75r line 1 "am"; f112v line 1 "chedy", line 7 "qokeey", line 15 "chedy"; f103r line 18 "okaiin", line 30 "ol".
- test: first-sign spread of paragraph-first words against all words (chi-square); also share that are the page's top-10 words.
- decides: confirmed if the first-sign spread matches (p above 0.05); killed if gallows-initial words are 2 times over-represented.
- confidence: 85
- reach: across lines

### R3-42
- claim: The first and last words of ordinary lines also have no special stock; one-sign words and short words turn up at any place in the line.
- examples: f75r lines 2–11 start "otar, dchedy, qol, qoky, oldy, lolchedy, cheey, otedy, shey, qokedy" (the page's everyday words); f113v line 34 starts with a lone "p"; f111r line 7 "... al lkey aiin oteol l qoirain dain ..." (lone "l" mid-line); f78r line 14 "o qokain qokain olol s qokeey" (lone "s" mid-line).
- test: first-sign spread of line-first words and last-sign spread of line-last words, each against all words on the same pages.
- decides: confirmed if both match within sampling error; killed if either differs with p under 0.001.
- confidence: 80
- reach: within a line

---

## Closing answers

### 1. Real or scrambled?

**Probability that this file is the real text: about 7%.** I think it is the scrambled control, most likely each page's text words mixed across the whole page, with line lengths and labels kept.

The three things that drive this most:

1. The rare tall signs (p, f, cph, cfh) and the paragraph-first words carry no position signal at all (R3-40, R3-41). On f1r the eleven cph/cfh words are sprinkled one per line down the whole page. A copied or composed text nearly always shows some habit at the start of a paragraph.
2. Line edges are blank too (R3-39, R3-42). The m-final words that pile up by page sit first, middle or last in the line with no leaning, and "am" opens f75r.
3. Every strong pattern I found is a page or section pattern (families, endings, labels), and none is a neighbour pattern (R3-36 to R3-38). Repeats in a row look like what page counts alone would give. That is exactly what a page-level shuffle leaves behind. One caution: this third point also draws on my memory of how the manuscript's first page starts, and the famous opening word sits in the middle of f1r line 11 here, not at the top. That is outside knowledge, not something read from the file, so I weight it least.

What would change my mind: if R3-36 or R3-37 came out 3 or more standard deviations above a page shuffle, the file would be ordered after all.

### 2. Five strongest claims

- R3-06: "-ain" against "-aiin" is a page-level choice.
- R3-01: "-edy" words belong to Currier B and are nearly absent from A.
- R3-28: labels start with "o" far more than text does.
- R3-10: l-initial words are B-only, "lch/lsh" in balneological pages and "lk" in stars pages.
- R3-08: the k/t twins lean by page.

### 3. What process the patterns suggest (if this were the real text)

The patterns point to a maker who built words from a small kit of parts (a front piece such as qo-, o-, y-, ol-, l-; a core gallows k or t, often with ch or sh; an ending such as -edy, -eey, -ain, -aiin, -al, -ar) and who, on any one sitting, fell into a narrow set of settings for that kit. The settings drift: single e or double e, one i or two, k or t, ch or sh, with or without a leading l or ol. They hold steady across a page or a run of pages, then shift. That looks like habit and copying-from-what-is-just-above more than like a fixed word list, because whole frames move together (R3-07): when the ending changes, it changes for every front piece at once. Rare signs (x, v, g, b, m-final) behaving as page clumps fits the same picture: a thing picked up for a while and then dropped. Labels look like a separate job done with a slightly different habit (start with o, avoid qo, favour "al" in one section and "or" in another). None of this says whether the kit carries a message. And since this copy shows no order inside the page, the questions about how one word follows another have to be asked of the other copy.
