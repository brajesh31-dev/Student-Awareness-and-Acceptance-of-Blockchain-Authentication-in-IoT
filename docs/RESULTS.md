# Research results and evidence

The supplied study contains 100 complete survey responses, 25 five-point items, and five composite constructs. Values below are recorded in the public aggregate files.

| Construct | Mean | SD | Cronbach alpha |
| --- | ---: | ---: | ---: |
| SA | 3.000 | 1.332121 | 0.964031 |
| PEU | 3.008 | 1.313156 | 0.962841 |
| PSB | 3.102 | 1.302521 | 0.943715 |
| PU | 3.034 | 1.294606 | 0.947148 |
| ACC | 3.080 | 1.279520 | 0.936099 |

## Diagnostic results

SA–PEU Pearson correlation is about 0.9916. All ten HTMT values exceed 0.90; VIF values range from 11.679362 to 69.006617. These observations suggest construct overlap and unstable conditional regression estimates. Do not equate alpha with construct validity.

| Predictor | Direct OLS | Indirect OLS | Bootstrap lower | Bootstrap upper |
| --- | ---: | ---: | ---: | ---: |
| SA | 0.225017 | 0.154414 | 0.035831 | 0.363119 |
| PEU | -0.334540 | 0.206273 | 0.047304 | 0.404115 |
| PSB | 0.575404 | 0.140142 | 0.043558 | 0.262488 |

These are exploratory composite-score estimates and percentile intervals, not causal effects or independently replicated latent SEM. See [advanced analysis](ADVANCED_ANALYSIS.md) for bootstrap exclusions and assumptions.

## Evidence inventory

- [Construct summary](../data/aggregate/construct_summary.csv)
- [Descriptive statistics](../data/aggregate/descriptive_statistics.csv)
- [Pearson matrix](../data/aggregate/pearson_correlation.csv)
- [HTMT diagnostics](../data/aggregate/validity_diagnostics.csv)
- [VIF](../data/aggregate/vif.csv)
- [Mediation](../data/aggregate/mediation_ols.csv)

Original JASP AVE, KMO and CFA results are not independently reproduced. The numerical tables should be checked against the exact local source before a release; synthetic tests verify software behavior but do not establish empirical validity.
