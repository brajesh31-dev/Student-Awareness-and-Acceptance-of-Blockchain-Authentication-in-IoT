# Advanced statistical analysis

## Reproduce locally

Install requirements.txt and run:

```sh
python analysis/advanced.py "/path/to/Survey Data.csv" --output runs/advanced.json
```

The output path must not exist. Create its parent directory first. The pipeline requires at least 30 observations. The original CSV remains untouched and private. Review aggregate outputs before redistribution.

## Measurement diagnostics

Cronbach's alpha estimates internal consistency. Corrected item-total correlations correlate each item with the sum of its other four construct items. For HTMT, divide the mean absolute cross-construct item correlation by the geometric mean of the two within-construct mean absolute inter-item correlations. All ten HTMT estimates exceed 0.90 (range 0.973404–1.036376), suggesting substantial construct overlap. These heuristic diagnostics do not establish a measurement model, and ratios above one are possible.

The original JASP AVE and KMO are reported evidence, not independently reproduced CFA. This extension does not claim latent-factor confirmation or convergent validity.

## Multicollinearity

For each predictor in the acceptance regression, VIF = 1/(1-R-squared) from a regression on the other three predictors. SA 68.416922; PEU 69.006617; PSB 11.679362; PU 52.461694. All exceed 10. Individual regression coefficients and their signs require caution even with large overall R-squared.

## Composite-score mediation

The exploratory OLS model regresses PU on SA, PEU and PSB (R-squared 0.980938); ACC on SA, PEU, PSB and PU (R-squared 0.963967); and ACC on the three predictors without PU (R-squared 0.958967). The PU coefficient in the acceptance model is 0.506145. Indirect estimates multiply the relevant a path by this coefficient. Unstandardized coefficients and ordinary t-based intervals are computed for regression terms; assumptions of independent observations and conventional standard errors are not independently established.

The bootstrap samples complete rows with replacement, seed 42, 2,000 attempted draws. 1,979 were valid; 21 rank-deficient or effectively perfect fits were excluded. Percentile 95% intervals are conditional on valid draws. This exclusion and the highly collinear design limit interpretation. Indirect point estimates are 0.154414 (SA), 0.206273 (PEU) and 0.140142 (PSB). The direct PEU coefficient is negative (-0.334540), whereas the indirect estimate is positive. These are conditional statistical associations, not evidence that perceived ease of use causes lower acceptance.

## Evidence boundary

These are independently calculated composite-score models, not a replacement for the original JASP analysis or proof of causal mediation. No participant-level records are published. The local calculations were run on the supplied CSV through an equivalent numeric CSV loader; integrated repository tests and CI verify the packaged implementation separately. Do not use bootstrap intervals as independent validation of the original latent measurement structure.
