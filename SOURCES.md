# Where the data came from

All downloaded on 24 December 2026. No downloaded program was run.

## The manuscript text

| File | From | Terms |
|---|---|---|
| `ZL3b-n.txt` | https://www.voynich.nu/data/ZL3b-n.txt | Creative Commons CC0 (free for any use), stated at https://www.voynich.nu/roadmap.html. The site asks for a mention. |
| `IT2a-n.txt` | https://www.voynich.nu/data/IT2a-n.txt | same |

Format guide: https://www.voynich.nu/software/ivtt/IVTFF_format.pdf

## Comparison texts

| Name | What it is | From | Terms |
|---|---|---|---|
| `latin_1484_travel` | Felix Fabri's pilgrim journal, volume 1, 1480s | https://www.gutenberg.org/ebooks/58528 | Public domain in the USA |
| `italian_1350s_chronicle` | Matteo Villani's chronicle, volume 1, mid 1300s | https://www.gutenberg.org/ebooks/69898 | same |
| `german_1464_building` | Endres Tucher's building-works book, Nuremberg, 1464 on | https://www.gutenberg.org/ebooks/48689 | same |
| `hebrew_1204_philosophy` | Guide for the Perplexed, Ibn Tibbon's Hebrew, 1204; parts 1 and 2 | https://www.sefaria.org/Guide_for_the_Perplexed (version "Moreh Nevuchim, translated by Ibn Tibon") | marked Public Domain by Sefaria |
| `finnish_1849_verse` | Kalevala. The "unlike" text: another language family | https://www.gutenberg.org/ebooks/7000 | Public domain in the USA |
| `latin_1753_catalogue` | Linnaeus, plant catalogue, sections 1 to 3. A list, not prose | https://www.gutenberg.org/ebooks/20771 | same |

Project Gutenberg's own terms are kept inside the raw files. Do not share the raw files without them.

`src/make_compare_texts.py` cleans them: lower case, accents dropped, letters only, editor's notes in square brackets
and Roman numerals removed. Some editor's words may be left. The first 38,000 words are the comparison text; the next
part of the same book is kept as `.train.txt`.

## Ideas used, not code

- Self-copying nonsense: Timm and Schinner 2019, https://doi.org/10.1080/01611194.2019.1596999
  (their program, MIT licence, not downloaded: https://github.com/TorstenTimm/SelfCitationTextgenerator)
- Table and grille: Rugg 2004; Rugg and Taylor 2016, https://doi.org/10.1080/01611194.2016.1206753
- Many-signs-per-letter cipher: the general idea; for a real worked one see the Naibbe cipher
  (free licence, credit needed, not downloaded: https://github.com/greshko/naibbe-cipher)

## Timm and Schinner's program (follow-up 3, 24 December 2026)

| What | Detail |
|---|---|
| Address | https://github.com/TorstenTimm/SelfCitationTextgenerator (the authors' own repository) |
| Version | commit `a6ede2202dd7ad6285ce2c007bf22c2a0e7709b7`, last change 29 November 2019; no release numbers |
| Licence | MIT, copyright 2019 Torsten Timm; a copy is kept beside the files |
| Kept here | `data/timm_schinner/`: `generated_text.txt` (a text their program made, with its settings in the first lines), `conf.properties` and `PROPERTIES.md` (their settings and what they mean), `LICENSE` |
| Not downloaded | the Java source, the prebuilt `text-generator.jar`, the graphs |
| Run? | **No.** It needs Java, which was not installed. Nothing was installed and no prebuilt file was run. Only the sample text was read and measured. |

| File | Bytes | SHA-256 |
|---|---|---|
| `data/timm_schinner/generated_text.txt` | 62,795 | `1e954a17b157e83f04ea21353ba877f70084b828b812fab3944347ac2888dc11` |
| `data/timm_schinner/conf.properties` | 5,512 | `308af498cd5da6957e7f9d06e01efff0273856d7f59d5e15205edae86f9061ee` |
| `data/timm_schinner/PROPERTIES.md` | 5,844 | `488d873c2ad6c77d4adfedd2ee1268b93c51b930ca9be5c8abcae1ccad91e1e6` |
| `data/timm_schinner/LICENSE` | 1,069 | `3621db279bfbb241057694d91c22895b4c5210e3c161ecef89c8402d091eb029` |

## Checksums (SHA-256)

Check with `python src/checksums.py --check`.

| File | Bytes | SHA-256 |
|---|---|---|
| `data/transliteration/IT2a-n.txt` | 342,104 | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
| `data/transliteration/ZL3b-n.txt` | 411,671 | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| `data/raw/pg20771.txt` | 228,908 | `ba87a43cecad364510f96d97e8def0a4cd4f175270f9a6ec0146a1bc7497cdb6` |
| `data/raw/pg48689.txt` | 926,682 | `f52a29ab37867eb7d1fe4488f7aff1acdff03d4aed0c1f531786ed67e5e7a8f3` |
| `data/raw/pg58528.txt` | 1,092,717 | `66f520970fea22ac043a2aadb8e2945a659bad90ed4cf509bc487652bdb63131` |
| `data/raw/pg69898.txt` | 497,831 | `a5e31c4a5013263f405d023d4fd8a3fcdf0c733d379d2ef3b9fc38605f6c629d` |
| `data/raw/pg7000.txt` | 658,382 | `23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631` |
| `data/raw/sefaria_guide_ibn_tibbon.json` | 793,490 | `5871023ccd3ab3ef85b238141c959b9851ae75486be6b71aa62e22ef52b9d014` |
| `data/compare/finnish_1849_verse.train.txt` | 229,855 | `cdc517827ee4f0ee9e6f9ac0a036cd7b48de360996e09c9b848ff47c50cb05a0` |
| `data/compare/finnish_1849_verse.txt` | 290,009 | `eb1857977b637968d65a577d0e16d8f9c68ae3b3755de7b09e1df7beb0642117` |
| `data/compare/german_1464_building.train.txt` | 419,199 | `aae5c7692f52e85c853d183bf3dc9294d2118741903da2d43fb1d692525cdfbe` |
| `data/compare/german_1464_building.txt` | 219,893 | `ca1b0487d2b92452ce71da5f4a895481fbbc0d5943584d7b310bbeb003300934` |
| `data/compare/hebrew_1204_philosophy.train.txt` | 393,270 | `fcb5226b39f9ccdc20a880425730d6f4d54e1eb3ec38824e63d1a742ac0b1e45` |
| `data/compare/hebrew_1204_philosophy.txt` | 351,946 | `714e6a0194e32b89f8937e6f8762473b925f0e718a75b9113f934d11176dd862` |
| `data/compare/italian_1350s_chronicle.train.txt` | 194,601 | `e242b1b83df4ac7557cf2294f488092c77f0fe88e9de6403e354980f1723c47f` |
| `data/compare/italian_1350s_chronicle.txt` | 215,765 | `000cabe9f1d51cab0c1a90b2be8b562467378afa926a81567abe62a7aa2007dd` |
| `data/compare/latin_1484_travel.train.txt` | 725,960 | `1d291c9736db6cfc601d55abc856b33284d7b324fd127b829ed19b8bcadbc640` |
| `data/compare/latin_1484_travel.txt` | 254,995 | `09c42139d06905f29be881906776840d9785edfc851ed1d03aa03628ad3fa306` |
| `data/compare/latin_1753_catalogue.txt` | 131,362 | `c41284e82865ce29abcfa8b1192bf01252f6f45b60245c844d640a6ba3355b1f` |

## The glyph map (follow-up 7, 24 December 2026)

| What | Detail |
|---|---|
| Source | Ryan Allen, Voynich glyph map, https://ryanallen.com/voynich/ (download page: https://ryanallen.com/voynich/glyph-map.html) |
| Snapshot | made 22 November 2026 |
| Licence | Creative Commons BY 4.0. Credit as its README asks: "Ryan Allen, Voynich glyph map, ryanallen.com/voynich" |
| SHA-256 of the download | `d0b9bf0b7b12f2a62848a83b0c0127555a6d0f0e4b20728249f2d51c1908b02e` |
| Its own sources | Transliteration: Zandbergen-Landini ZL 3b (CC0), voynich.nu. Word boxes: the Voynichese project (Apache 2.0), fitted to Yale's images. Images: Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University (no image is in the map). Tracers named in its README: nablator, christopear, Shlomo1, EMZS, powder9 |
| Where it is | Outside this repository, in a sibling folder `voynich-gaps/open` (set `VOYNICH_GAPS` to point elsewhere). It is not included here. The held-back leaves were cut out of it before follow-up 7 began; this project never saw the full download |
| Kept here | Only `results/gaps_table.csv`: one measured width for each gap between words (page, word ids, width), with the credit in its first line. No ink, box or letter data is copied in |
| Trust | Most of it is machine-placed. On our open leaves a person checked 385 of 23,029 words. `GAPS.md` says how far the rest can be trusted |

The cut-down copy we worked from (after the held-back leaves were removed):

| File | Bytes | SHA-256 |
|---|---|---|
| `open/words.tsv` | 2,503,177 | `665b893688e6feaa43169b1e58fe6a199008941a98429a7295910d9b5935a9b1` |
| `open/letters.tsv` | 8,385,419 | `0aa2dd2e96531e7d682f18d096697221422e6694b98e80ee5ac8bed85a8071f8` |
| `open/README.txt` | 3,245 | `edba5294908dda8985403a2680e1c75381bd85bbb3cb9dca56cd7491bdf6f4bc` |

## The recipe text (follow-up 8, 24 December 2026)

| What | Detail |
|---|---|
| Text | The Forme of Cury, a roll of English cookery compiled about 1390, with an older roll of 1381 printed after it; the printed edition of 1780 |
| From | Project Gutenberg ebook 8102, https://www.gutenberg.org/ebooks/8102 |
| Terms | Public domain in the USA. Project Gutenberg's own terms are kept inside the raw file. Do not share the raw file without them |
| Raw file | `data/raw/pg8102.txt`, 310,681 bytes, SHA-256 `87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb`. Copied unchanged into `data/raw/` from the download |
| Cut by | `src/recipes_make.py`. No cleaned copy is kept; the cutter reads the raw file each time |

How it is cut:

- Kept: the recipes of both rolls. Roll 1, the Forme of Cury itself, from the heading "FOR TO MAKE GRONDEN BENES" to
  the "XPLICIT" that ends the roll: 195 recipes, 11,310 words. Roll 2, "Ancient Cookery", 1381, from that heading to
  "EXPLICIT DE COQUINA": 91 recipes, 5,300 words.
- Left out: Gutenberg's header and licence, the editor's preface, the roll's preamble and contents table, the
  memorandum, the index and glossary, the addenda and the rolls of provisions.
- Inside the rolls: every editor's note (a paragraph that starts with a note number), every note mark in the text,
  the Latin "incipit" and "explicit" lines, and each recipe's title and number. Titles are kept apart, not thrown away.
- In the recipe text "&" becomes "and", capitals become small letters, the letter thorn is kept, and all else that is
  not a letter is a gap. The edition prints yogh as "z"; that is left as it is.
- Steps: a recipe is cut where the edition has a stop, comma, colon or semicolon. A piece longer than 12 words is cut
  again before each "and" that has three or more words in front of it.
- Known flaws, left alone: the edition's points are partly the editor's; four recipes in roll 2 have no title; "&c."
  leaves a stray "c"; a few editor's words inside the text may be left.

## The page photographs (round 10, 26 December 2026)

| What | Detail |
|---|---|
| Source | Beinecke MS 408, Beinecke Rare Book and Manuscript Library, Yale University, https://collections.library.yale.edu/catalog/2002046 |
| How | Full-size pictures from Yale's public image service, listed by its IIIF manifest (IIIF: a common way libraries serve pictures). Program: `src/get_images.py` |
| What was taken | 161 pictures, 423 MB. The 52 pictures of pages on held-back leaves were skipped and never downloaded |
| Where they are | `data/images` on the working machine, left out of git. No photograph or cut-out is in this repository |
| Used for | `STROKES.md` and the other image tests in `ROUND10.md` |

## Scribe hands (26 December 2026)

| What | Detail |
|---|---|
| Source | Lisa Fagin Davis, "How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript", *Manuscript Studies* 5(1), 2020 |
| How we have it | The hand of each page is carried in the Zandbergen-Landini transliteration file; nothing else was taken |
| Used for | `HANDS.md` |
