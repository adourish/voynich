# Results

Work in progress. The plain answer goes here when steps 1 to 5 are done.

## Step 2. Can the measures tell our made-up texts apart? No.

Written before the manuscript was loaded.

Each made-up text was labelled by its 5 nearest neighbours among the others, with its own book
(or its own nonsense seed) taken out. Rows are what a text really is. Columns are the label it got.

| Really is | language | cipher | nonsense | shuffle | Right |
|---|---|---|---|---|---|
| language (6 texts) | 0 | 6 | 0 | 0 | 0% |
| cipher (45) | 0 | 45 | 0 | 0 | 100% |
| nonsense (6) | 0 | 4 | 0 | 2 | 0% |
| shuffle (15) | 0 | 0 | 0 | 15 | 100% |

The pass mark was 80% right in each of language, cipher and nonsense. Two of three fail.

## Step 3. The manuscript's numbers (open pages, paragraph text)

Main copy, unsure spaces kept. Full tables: `results/step3_manuscript.csv`.

| Measure | Currier A | Currier B | Both | Published |
|---|---|---|---|---|
| M1 letters | 2.17 | 2.00 | 2.11 | 2.11 |
| M2 word order | -1.4% | 0.0% | 0.7% | 0.79% |
| M3 join | 0.133 | 0.253 | 0.199 | about 0.20 |
| M4 line end | -0.30 | -0.07 | -0.07 | about 0 |
| M5 space rule | 0.70 | 0.77 | 0.74 | 0.73 |
| M6 split words | 0.141 | 0.169 | 0.172 | 0.186 |
| M7 endings | 0.011 | 0.014 | 0.014 | 0.027 |
| M8 one-offs | 71% | 68% | 69% | about 70% |
| M9 word pairs | 0.089 | 0.082 | 0.078 | 0.071 |
| M10 near copies | 0.074 | 0.066 | 0.089 | - |

Eight of nine published figures are matched within 15%. M7 is not (48% lower); the write-up below explains.

## Step 4. How much could be hidden?

Cipher lines hidden in self-copied nonsense were found 0, 4, 10, 20, 20 and 20 times out of 20
at 0, 5, 10, 25, 50 and 100% of the lines. The limit is 25%.
