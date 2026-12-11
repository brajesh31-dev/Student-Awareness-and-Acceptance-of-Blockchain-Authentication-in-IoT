# Advanced statistical analysis

## Reproduce locally

Install requirements.txt and run:

```sh
python analysis/advanced.py "/path/to/Survey Data.csv" --output runs/advanced.json
```

The output path must not exist. Create its parent directory first. The pipeline requires at least 30 observations. The original CSV remains untouched and private. Review aggregate outputs before redistribution.

## Measurement diagnostics

Cronbach's alpha estimates internal consistency. Corrected item-total correlations correlate each item with the sum of its other four construct items. For HTMT, divide the mean absolute cross-construct item correlation by the geometric mean of the two within-construct mean absolute inter-item correlations. These heuristic diagnostics do not establish a measurement model, and ratios above one are possible.

The original JASP AVE and KMO are reported evidence, not independently reproduced CFA. This extension does not claim latent-factor confirmation or convergent validity.

## Multicollinearity

For each predictor in the acceptance regression, VIF = 1/(1-R-squared) from a regression on the other three predictors. High VIF warrants caution about individual coefficients and their signs.

## Composite-score mediation

The exploratory OLS model regresses PU on SA, PEU and PSB; ACC on SA, PEU, PSB and PU; and ACC again on the three predictors without PU. Indirect estimates multiply the relevant a path by this coefficient. Unstandardized coefficients and ordinary t-based intervals are computed for regression terms; assumptions of independent observations and conventional standard errors are not independently established.

The bootstrap samples complete rows with replacement. Degenerate fits are rejected, and the analysis checks minimum coverage of valid draws before reporting percentile 95% intervals. These are conditional statistical associations, not causal effects.

## Evidence boundary

These are independently calculated composite-score models, not a replacement for the original JASP analysis or proof of causal mediation. No participant-level records are published. The public dashboard demonstrates the calculations on independently generated fictional records. Empirical results are excluded. Do not use bootstrap intervals as independent validation of the original latent measurement structure.
