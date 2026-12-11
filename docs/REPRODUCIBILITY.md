# Reproducible local survey analysis

## Requirements and workflow

Use Python 3.11. The descriptive module uses the standard library; the advanced module requires NumPy and SciPy. Obtain an authorized local copy of Survey Data.csv from the original archive. Keep it outside the public repository or in data/private/. Do not upload the original ZIP, CSV, manuscript, questionnaire or JASP project without applicable permission.

```sh
python -m pip install -r requirements.txt
mkdir -p runs
python analysis/survey.py "/path/to/Survey Data.csv" --output runs/aggregate.json
python analysis/advanced.py "/path/to/Survey Data.csv" --output runs/advanced.json
PYTHONPATH=analysis python -m unittest discover -s tests -v
```

On PowerShell, set $env:PYTHONPATH = "analysis" before running unittest. Use a new output filename each run. Existing files are never overwritten. The analysis produces only group-level construct summaries and correlations, without individual rows or demographic combinations. Review outputs before redistribution; this is not a formal anonymization mechanism for arbitrary small datasets.

## Validation

The parser requires all 37 unique named columns, complete records, finite integer Likert responses from 1 to 5, and stored composite scores matching item means within absolute tolerance 1e-8. It normalizes only the documented age labels in memory. Other background values are trimmed but not recoded or validated against an exhaustive questionnaire category list. It does not delete or impute responses, change the original CSV, or silently substitute alternative scores.

## Statistics

For each construct, compute sample size, arithmetic mean, sample standard deviation (n-1), median and Cronbach's alpha from the five items. Pearson correlations are calculated from composite scores. Undefined coefficients for constant variables are serialized as null. These statistics measure internal consistency and linear association, not causal effects or discriminant validity.

## Verification

The local implementation was executed against the 100-row supplied CSV, with all 37 columns and five composite scores validated. Five synthetic unit tests passed: valid inputs and age normalization, invalid items, inconsistent scores, missing items and constant constructs. The public descriptive statistics match the local output rounded to six decimals. No participant records were uploaded.

The advanced pipeline implements VIF, HTMT, OLS and exploratory bootstrap mediation; see [advanced analysis](ADVANCED_ANALYSIS.md). Alternative model specifications and independent CFA remain future work. Preserve JASP results separately rather than treating a different estimator as an exact reproduction.
