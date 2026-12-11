# Student Awareness and Acceptance of Blockchain Authentication in IoT

**Quantitative survey analysis · Technology Acceptance Model · Reliability · Correlation · Mediation**

Maintained by [Brajesh Kumar](https://github.com/brajesh31-dev) · [Portfolio](https://brajesh31.com)

[MIT license](LICENSE) · [Documentation](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Citation](CITATION.cff)

## Contents

- [Research overview](#research-overview)
- [Study design](#study-design)
- [Constructs](#constructs)
- [Verified results](#verified-results)
- [Statistical limitations](#statistical-limitations)
- [Reproducibility](#reproducibility)
- [Repository organization](#repository-organization)
- [Privacy and licensing](#privacy-and-licensing)
- [Original research materials](#original-research-materials)
- [Local research dashboard](#local-research-dashboard)

## Research overview

This repository documents and extends an existing quantitative study of student awareness and acceptance of blockchain-based authentication frameworks in Internet of Things applications. It focuses on human perceptions of technology rather than implementing a blockchain authentication protocol. The source archive contains a manuscript, questionnaire, CSV survey, JASP project and statistical report. This public foundation preserves verified aggregate evidence and separates new analysis from the original reported results.

## Study design

The supplied CSV contains 100 responses and 37 columns: seven background variables, 25 five-point Likert-scale questionnaire items and five calculated construct scores. There are no missing CSV cells. All 25 item columns contain values within 1–5. Each stored construct score matches the arithmetic mean of its five associated items. The archive does not establish permission to redistribute participant-level responses.

## Constructs

| Symbol | Construct | Items |
| --- | --- | --- |
| SA | Student awareness | SA1–SA5 |
| PEU | Perceived ease of use | PEU1–PEU5 |
| PSB | Perceived security benefits | PSB1–PSB5 |
| PU | Perceived usefulness | PU1–PU5 |
| ACC | Acceptance | ACC1–ACC5 |

## Verified results

Recalculated from the supplied CSV:

| Construct | Mean | Cronbach's alpha |
| --- | ---: | ---: |
| SA | 3.000 | 0.964031 |
| PEU | 3.008 | 0.962841 |
| PSB | 3.102 | 0.943715 |
| PU | 3.034 | 0.947148 |
| ACC | 3.080 | 0.936099 |

The sample Pearson correlation between SA and PEU is approximately 0.9916. This unusually high association requires careful discriminant-validity and multicollinearity review. The five construct means and reliability coefficients are provided as [aggregate data](data/aggregate/construct_summary.csv).

## Statistical limitations

The study is cross-sectional. Associations and indirect effects do not by themselves establish causal mechanisms. High Cronbach's alpha does not prove unidimensionality or discriminant validity. Strongly correlated predictors can make individual regression coefficients unstable. The sample is not established as representative of all students or IoT users. Preserve the original reported hypotheses and estimates, and label any independently calculated extension.

## Reproducibility

Read [source audit](docs/SOURCE_AUDIT.md) and [data dictionary](docs/DATA_DICTIONARY.md). Original source files remain local; do not publish identifiable responses or JASP objects containing individual records without authorization. A validated local CSV analysis pipeline and nine synthetic tests are available. Run the commands in [reproducibility guide](docs/REPRODUCIBILITY.md). Advanced item diagnostics, HTMT, VIF, OLS regression and exploratory bootstrap mediation are implemented. See [advanced analysis](docs/ADVANCED_ANALYSIS.md). An interactive aggregate-results dashboard is implemented. Build it with the instructions below; public deployment is pending.

## Repository organization

- data/aggregate/: verified group-level numerical results.
- docs/: source inventory, data dictionary and research governance.
- analysis/: local validation, descriptive statistics, HTMT, VIF and composite-score regression and mediation.
- tests/: nine synthetic validation and statistics regression tests.
- .github/: automated analysis checks.
- site/: responsive aggregate-results dashboard.
- scripts/: static site build utilities.
- research/: research material access instructions.

## Privacy and licensing

See [source and data governance](docs/SOURCE_AND_DATA_GOVERNANCE.md). The original archive has no explicit licence declaration. New eligible software and documentation are licensed under [MIT](LICENSE), subject to [license scope](LICENSE_SCOPE.md); inclusion of material in this repository does not establish rights over an existing manuscript, survey instrument or participant-level dataset. No original source documents or participant-level records are published in this repository.

## Original research materials

See [research materials](research/README.md) for local data access. Use the authorized original CSV with the analysis scripts; private materials are not part of the website or public release.

## Local research dashboard

From a fresh checkout, run:

```sh
python scripts/build_site.py
python -m http.server 8000 --directory dist
```

Open http://localhost:8000. The static build contains only the three website files, a JSON document generated from five explicitly allowlisted aggregate CSVs and a .nojekyll marker. It never reads respondent-level records. Remove the generated dist directory before rebuilding. GitHub Pages deployment and live-browser verification remain pending.
