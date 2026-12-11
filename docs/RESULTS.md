# Fictional demonstration outputs

The public demonstration computes statistics from **64 independently generated fictional records**. No empirical result, original survey response, fitted empirical model, questionnaire or study asset is included. The fixture is not derived from or calibrated to the original study.

From the repository root, install the numerical dependencies and build:

```sh
python -m pip install -r requirements.txt
python scripts/build_site.py
python -m http.server 8000 --directory dist
```

Open <http://localhost:8000>. The build writes a fictional-only `dist/aggregate.json` containing construct averages and spread, Cronbach's alpha, Pearson correlations, HTMT, VIF and exploratory composite-score OLS results. No individual fixture rows ship in the artifact. The displayed coefficients illustrate the software; they are not findings about real people or evidence of causation.

The private analysis commands are separate. Only use them against data that you are authorized to access, and keep resulting files outside public version control.
