# Testing and verification

## Automated coverage

The current suite includes five survey tests and four advanced analysis tests. Survey cases cover complete synthetic records, age normalization, out-of-range items, inconsistent stored scores, missing values and undefined constant-variable statistics. Advanced cases cover a known OLS slope, rank deficiency, deterministic bootstrap analysis and minimum sample requirements.

```sh
python -m pip install -r requirements.txt
python -m pip check
PYTHONPATH=analysis python -m unittest discover -s tests -v
python -m compileall -q analysis scripts tests
node --check site/app.js
python scripts/build_site.py
```

CI also validates aggregate schema and the exact deployment artifact contents. The last verified pre-documentation revision d35d9ab passed these checks in run 48848002479.

## Additional manual gates

In an authorized private environment, organize the exact source archive, run both CLI analyses and compare aggregate outputs with the committed tables using documented precision. Record environment, seed, valid draw count and differences. Keep respondent-level data out of logs.

For the dashboard, check HTTP loading, three metric buttons, five construct rows, ten HTMT rows, four VIF rows, three mediation rows, mobile overflow, keyboard navigation and runtime errors. Live browser verification is pending until deployment is configured. CodeQL and dependency alerts must be reviewed separately; passing CI is not proof of zero defects.
