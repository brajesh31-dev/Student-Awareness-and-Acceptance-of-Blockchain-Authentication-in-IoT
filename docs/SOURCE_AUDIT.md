# Source audit

## Archive inventory

Student.zip contains a single directory and five files.

| File | Bytes | Role |
| --- | ---: | --- |
| Evaluating Student Awareness And Acceptance Of Block-Chain Authentication framework In IoT Applications.docx | 220459 | Manuscript |
| Questionnaire.docx | 16326 | Survey instrument |
| Survey Data.csv | 13612 | Participant-level dataset |
| My Paper Results.jasp | 260523 | JASP project with analysis resources |
| My Paper Results.pdf | 168426 | Statistical report |

No source code, dependency manifest, tests, web application or licence file is supplied. The manuscript and questionnaire are Word documents; their metadata does not establish copyright ownership. The JASP archive contains analyses and state resources and should be treated as potentially containing respondent-level data. The PDF contains original statistical results.

## Independently verified checks

CSV dimensions: 100 rows by 37 columns. Missing cells: 0. All 25 Likert items have integer values in the range 1–5. All five calculated construct scores match the average of the corresponding five item values. Pearson correlation and alpha were independently recomputed from the CSV. The VIF calculation uses four predictors (SA, PEU, PSB, PU) in a linear model for acceptance.

| Predictor | VIF |
| --- | ---: |
| SA | 68.4169 |
| PEU | 69.0066 |
| PSB | 11.6794 |
| PU | 52.4617 |

These large values are a warning about unstable conditional effects, not proof of data fabrication. The manuscript's original results and instrument should remain unchanged. Subsequent work should document alternate specifications and distinguish observed associations from causal claims.

## Encoding issues

The CSV has both 18?21 and 18-21 as age labels, and contains 22?25 and 26?30. The original PDF reports 18–21 as one combined group. A reversible normalization map can unify these labels without changing underlying responses. Compare questionnaire options to dataset categories before making other transformations.

## Publication boundary

The source archive stays unchanged locally. The public repository initially contains independently written documentation and verified aggregate statistics only. Do not infer permissions from the ZIP folder name or document metadata.
