<div align="center">

# Student Awareness and Acceptance of Blockchain Authentication in IoT

<img src="assets/banner.svg" alt="Blockchain authentication in IoT — student acceptance research banner" width="100%">

**An empirical technology acceptance study, reproducible statistical analysis toolkit and interactive research showcase.**

[![Research checks](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Analysis-013243?logo=numpy)](https://numpy.org/)
[![SciPy](https://img.shields.io/badge/SciPy-Statistics-8CAAE6?logo=scipy)](https://scipy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-0d9488.svg)](LICENSE_SCOPE.md)

[![Survey responses](https://img.shields.io/badge/Survey%20responses-100-0d9488)](#study-design-and-dataset)
[![Questionnaire items](https://img.shields.io/badge/Likert%20items-25-0d9488)](#measurement-constructs)
[![Constructs](https://img.shields.io/badge/Constructs-5-0d9488)](#measurement-constructs)
[![Research dashboard](https://img.shields.io/badge/Dashboard-Static%20web-273e55)](#interactive-research-dashboard)

[Research overview](#research-overview) · [Results](#research-results) · [Quick start](#quick-start) · [Documentation](docs/README.md) · [Maintainer](#maintainer)

</div>

---

## Table of contents

| Research | Engineering | Repository |
| --- | --- | --- |
| [Overview](#research-overview) | [Architecture](#architecture) | [Documentation](#documentation) |
| [Objectives](#research-objectives) | [Technology stack](#technology-stack) | [Testing](#testing-and-quality) |
| [Dataset](#study-design-and-dataset) | [Features](#implemented-features) | [Deployment](#deployment) |
| [Constructs](#measurement-constructs) | [Quick start](#quick-start) | [Privacy and security](#privacy-and-security) |
| [Methodology](#statistical-methodology) | [CLI reference](#command-line-reference) | [Contribution](#contribution-and-support) |
| [Results](#research-results) | [Dashboard](#interactive-research-dashboard) | [Citation](#citation) |
| [Interpretation](#interpretation-and-limitations) | [Repository structure](#repository-structure) | [License](#license) |

## Research overview

Blockchain-based authentication is a proposed approach to managing trust, identity and verification in connected environments. Technical capability alone does not establish whether prospective users understand, trust or accept a technology. This research examines student perceptions of blockchain authentication in Internet of Things applications using five constructs adapted to a technology acceptance framework.

The repository provides reproducible local statistical utilities, aggregate research evidence, validity diagnostics, exploratory composite-score regression and mediation, and an interactive web showcase. It extends an existing survey study without changing its original records, questionnaire, manuscript or reported hypotheses.

> **Scope:** This is research software for analyzing attitudes and acceptance. It is not a production blockchain, authentication protocol, smart contract, network security product or survey collection platform.

## Research objectives

| Objective | Analytical approach | Evidence |
| --- | --- | --- |
| Describe awareness and perceptions | Composite means, medians and standard deviations | [Descriptive table](data/aggregate/descriptive_statistics.csv) |
| Evaluate item consistency | Cronbach's alpha and corrected item-total correlations | [Reliability summary](data/aggregate/construct_summary.csv) |
| Examine linear associations | Pearson correlation matrix | [Correlation table](data/aggregate/pearson_correlation.csv) |
| Investigate construct overlap | Heterotrait-monotrait ratio (HTMT) | [HTMT table](data/aggregate/validity_diagnostics.csv) |
| Identify predictor instability | Variance inflation factors (VIF) | [VIF table](data/aggregate/vif.csv) |
| Explore statistical indirect pathways | Composite-score OLS and percentile bootstrap | [Mediation results](data/aggregate/mediation_ols.csv) |

## Study design and dataset

| Property | Value |
| --- | --- |
| Research design | Cross-sectional quantitative survey |
| Observations | 100 |
| CSV columns | 37 |
| Background fields | 7 |
| Questionnaire items | 25 |
| Construct score fields | 5 |
| Response scale | 1–5, from strongly disagree to strongly agree |
| Missing cells in the supplied CSV | 0 |
| Scoring | Arithmetic mean of five items per construct |
| Original statistical environment | JASP 0.18.3 |
| Public data | Group-level aggregate tables |

The background fields describe age, gender, level of study, academic programme, year of study, previous blockchain knowledge and understanding of IoT. The analysis verifies the expected schema and score consistency before calculating statistics. A documented in-memory normalization handles inconsistent age separators. Other categories are not silently merged or inferred.

See the [data dictionary](docs/DATA_DICTIONARY.md) for exact column names and the [reproducibility guide](docs/REPRODUCIBILITY.md) for authorized local-data usage.

## Measurement constructs

| Code | Construct | Item range | Interpretation |
| :---: | --- | --- | --- |
| SA | Student awareness | SA1–SA5 | Familiarity with blockchain authentication |
| PEU | Perceived ease of use | PEU1–PEU5 | Perceived usability |
| PSB | Perceived security benefits | PSB1–PSB5 | Perceived security-related advantages |
| PU | Perceived usefulness | PU1–PU5 | Perceived practical value |
| ACC | Acceptance | ACC1–ACC5 | Acceptance of the technology |

### Conceptual model

```mermaid
flowchart LR
    SA["Student awareness"] --> PU["Perceived usefulness"]
    PEU["Perceived ease of use"] --> PU
    PSB["Perceived security benefits"] --> PU
    PU --> ACC["Acceptance"]
    SA -. Direct association .-> ACC
    PEU -. Direct association .-> ACC
    PSB -. Direct association .-> ACC
```

This diagram represents the analyzed statistical specification. The arrows encode modeled relationships, not empirically established causal direction.

## Implemented features

| Component | Capabilities |
| --- | --- |
| Survey validation | Exact 37-field header checks, missing/extra field rejection, finite integer Likert values, composite-score verification |
| Descriptive analysis | Sample size, mean, median, sample SD, Cronbach's alpha and Pearson correlation |
| Measurement diagnostics | Corrected item-total correlation and pairwise HTMT |
| Regression analysis | Ordinary least squares, coefficients, standard errors, t-based p-values, confidence intervals, R-squared and VIF |
| Exploratory mediation | Direct and indirect pathways, row bootstrap, fixed seed and explicit invalid-resample handling |
| Local CLI | Non-overwriting aggregate JSON exports |
| Dashboard | Interactive metric switching, correlation table, HTMT and VIF charts, mediation table |
| Static build | Explicit allowlist of reviewed aggregate CSVs |
| Quality assurance | Nine synthetic regression tests, numerical dependency installation, compilation, JavaScript syntax and artifact checks |
| Governance | MIT for eligible software, contribution policy, research integrity, accessibility and security documentation |

## Architecture

```mermaid
flowchart TD
    A["Authorized local survey CSV"] --> B["Schema and item validation"]
    B --> C["Descriptive statistics"]
    B --> D["Validity and regression diagnostics"]
    D --> E["Exploratory bootstrap mediation"]
    C --> F["Local aggregate JSON"]
    E --> F
    F --> G["Researcher review"]
    G --> H["Reviewed aggregate CSVs"]
    H --> I["Static site builder"]
    I --> J["HTML, CSS, JavaScript, aggregate JSON"]
    J --> K["Browser / planned GitHub Pages"]
```

The analytical path and presentation path are separate. The web dashboard does not accept survey submissions, perform authentication, train a model or read respondent-level data. It renders previously reviewed aggregate values. The build consumes only five named CSV tables and three static source files.

[Full architecture documentation](docs/ARCHITECTURE.md)

## Technology stack

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Language | Python 3.11 | Local analysis, validation and build tooling |
| Numerical computing | NumPy | Matrix operations and regression calculations |
| Statistical computing | SciPy | Student t-distribution inference |
| Original study environment | JASP | Original reported statistical analysis |
| Presentation | HTML5, CSS, JavaScript | Responsive interactive research interface |
| Data interchange | CSV, JSON | Aggregate tables and local analysis exports |
| Test framework | unittest | Deterministic synthetic regression tests |
| Automation | GitHub Actions | CI and artifact verification |
| Hosting target | GitHub Pages | Static website, pending configuration |

## Statistical methodology

1. **Validate:** Verify unique headers, complete records, valid item ranges and finite composite scores. Reject invalid rows rather than silently imputing values.
2. **Score:** Calculate each construct as the average of its five items and compare it with the supplied score.
3. **Describe:** Compute the distribution of each composite using mean, sample SD and median.
4. **Assess consistency:** Calculate Cronbach's alpha from the five item variances and total-score variance, alongside corrected item-total correlations.
5. **Diagnose overlap:** Compute Pearson correlations and HTMT using absolute item correlations.
6. **Estimate regression:** Regress perceived usefulness on SA, PEU and PSB; regress acceptance on those predictors with and without PU.
7. **Assess collinearity:** Compute VIF by regressing each acceptance predictor on the remaining predictors.
8. **Explore mediation:** Multiply the relevant a path by the mediator-to-outcome coefficient. Use a fixed-seed complete-row bootstrap for percentile intervals.
9. **Review and present:** Review aggregate evidence, disclose limitations and publish the selected group-level results in the static showcase.

The new implementation is composite-score OLS, not an independent replication of the original JASP latent-factor analysis.

## Research results

![Research diagnostics: internal consistency and variance inflation factors](assets/research-diagnostics.svg)

The figure contrasts high internal consistency with substantial multicollinearity; neither should be interpreted in isolation.

### Descriptive statistics and internal consistency

| Construct | N | Mean | SD | Median | Cronbach's α |
| --- | ---: | ---: | ---: | ---: | ---: |
| SA | 100 | 3.000 | 1.332 | 2.900 | 0.964 |
| PEU | 100 | 3.008 | 1.313 | 2.900 | 0.963 |
| PSB | 100 | 3.102 | 1.303 | 3.100 | 0.944 |
| PU | 100 | 3.034 | 1.295 | 3.100 | 0.947 |
| ACC | 100 | 3.080 | 1.280 | 3.400 | 0.936 |

All five alpha estimates exceed 0.93. This describes high internal consistency in the observed sample; it does not establish distinct or unidimensional constructs.

### Pearson correlation matrix

| | SA | PEU | PSB | PU | ACC |
| --- | ---: | ---: | ---: | ---: | ---: |
| SA | 1.0000 | 0.9916 | 0.9314 | 0.9833 | 0.9430 |
| PEU | 0.9916 | 1.0000 | 0.9276 | 0.9831 | 0.9358 |
| PSB | 0.9314 | 0.9276 | 1.0000 | 0.9544 | 0.9742 |
| PU | 0.9833 | 0.9831 | 0.9544 | 1.0000 | 0.9640 |
| ACC | 0.9430 | 0.9358 | 0.9742 | 0.9640 | 1.0000 |

### Discriminant validity and multicollinearity

All ten HTMT ratios exceed the commonly used 0.90 heuristic. The maximum SA–PEU correlation among the predictor pairs is approximately 0.9916, and all four acceptance predictors exceed VIF 10.

| Predictor | VIF | Diagnostic |
| --- | ---: | --- |
| SA | 68.42 | Substantial collinearity |
| PEU | 69.01 | Substantial collinearity |
| PSB | 11.68 | Substantial collinearity |
| PU | 52.46 | Substantial collinearity |

These results indicate that the measurement structure and individual conditional coefficients require further scrutiny rather than being treated as evidence of superior predictive validity.

### Exploratory mediation

| Predictor | Direct estimate | Indirect estimate | Total estimate | Indirect 95% percentile interval |
| --- | ---: | ---: | ---: | --- |
| SA | 0.225 | 0.154 | 0.379 | [0.036, 0.363] |
| PEU | −0.335 | 0.206 | −0.128 | [0.047, 0.404] |
| PSB | 0.575 | 0.140 | 0.716 | [0.044, 0.262] |

The documented exploratory bootstrap uses seed 42 and 2,000 attempted resamples, with 1,979 valid iterations. Intervals are conditional on valid fits. The opposite signs of the PEU direct and indirect estimates should be interpreted in the context of the very high predictor correlations.

[Detailed numerical results](docs/RESULTS.md) · [Advanced analysis methodology](docs/ADVANCED_ANALYSIS.md)

## Interpretation and limitations

| Consideration | Implication |
| --- | --- |
| Cross-sectional design | Associations do not establish temporal order or causation. |
| Sample size and recruitment | Generalization beyond the studied sample is not established. |
| High internal consistency | May coexist with redundant items or construct overlap. |
| HTMT and VIF warnings | Distinct constructs and stable conditional effects are not established. |
| Ordinal questionnaire items | Composite-score OLS makes a numerical approximation. |
| Original CFA | The original JASP analysis is not independently reproduced. |
| Data access | Independent empirical replication requires authorized local access. |

For a detailed assessment, see [research limitations](docs/LIMITATIONS.md). No operational blockchain-security claim is derived from the survey.

## Interactive research dashboard

The dashboard uses a dark navy and teal research design with responsive layout, summary cards and data-backed visualizations.

| Section | Interaction |
| --- | --- |
| Research overview | Survey dimensions and interpretation warning |
| Construct overview | Switch between mean score, reliability and SD |
| Correlation | Inspect the five-construct Pearson matrix |
| Validity diagnostics | Review HTMT ratios and threshold guidance |
| Multicollinearity | Compare four VIF values |
| Mediation | Read the conceptual pathway and coefficient table |
| Methods | Understand the statistical scope and research boundaries |

The interface includes a skip link, semantic navigation, visible keyboard focus, pressed states, status announcements and numeric tables. A full accessibility audit and live deployment verification remain outstanding.

## Quick start

### 1. Clone and prepare the environment

```bash
git clone https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT.git
cd Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell (run instead of the command above)
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

### 2. Preview the research website without private data

```bash
python scripts/build_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open **http://127.0.0.1:8000/**. The build works from the public checkout without access to individual survey responses. The generated dist directory must not already exist when building.

### 3. Run local statistical analysis

If you have authorized access to the source CSV, create an output directory and use a new filename for each analysis.

```bash
mkdir -p runs
python analysis/survey.py "/path/to/Survey Data.csv" --output runs/aggregate.json
python analysis/advanced.py "/path/to/Survey Data.csv" --output runs/advanced.json --draws 2000
```

On PowerShell, use `New-Item -ItemType Directory -Force runs` instead of mkdir -p. Keep private inputs and generated outputs outside public Git commits.

## Command-line reference

| Command | Purpose | Output |
| --- | --- | --- |
| `python analysis/survey.py INPUT --output OUTPUT` | Validate and summarize a survey | Local descriptive JSON |
| `python analysis/advanced.py INPUT --output OUTPUT --draws 2000` | Advanced diagnostics and bootstrap | Local advanced JSON |
| `python scripts/build_site.py` | Build the public website | dist/ |
| `python -m http.server 8000 --directory dist` | Preview built site | Local HTTP server |
| `python -m compileall -q analysis scripts tests` | Compile Python source | Syntax check |
| `node --check site/app.js` | Validate frontend syntax | Syntax check |

Both analysis commands reject an existing output filename. Advanced analysis requires at least 30 observations and nonconstant constructs.

## Repository structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── analysis/
│   ├── survey.py
│   └── advanced.py
├── assets/
│   ├── banner.svg
│   └── research-diagnostics.svg
├── data/
│   └── aggregate/
│       ├── construct_summary.csv
│       ├── descriptive_statistics.csv
│       ├── pearson_correlation.csv
│       ├── validity_diagnostics.csv
│       ├── vif.csv
│       └── mediation_ols.csv
├── docs/
├── research/
│   └── README.md
├── scripts/
│   └── build_site.py
├── site/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── tests/
│   ├── test_survey.py
│   └── test_advanced.py
├── requirements.txt
├── README.md
├── LICENSE
├── LICENSE_SCOPE.md
├── CITATION.cff
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── ACCESSIBILITY.md
├── SUPPORT.md
├── ROADMAP.md
└── CHANGELOG.md
```

## Documentation

| Research documentation | Engineering documentation |
| --- | --- |
| [Source audit](docs/SOURCE_AUDIT.md) | [Architecture](docs/ARCHITECTURE.md) |
| [Data dictionary](docs/DATA_DICTIONARY.md) | [Reproducibility](docs/REPRODUCIBILITY.md) |
| [Results](docs/RESULTS.md) | [Testing](docs/TESTING.md) |
| [Advanced analysis](docs/ADVANCED_ANALYSIS.md) | [Deployment](docs/DEPLOYMENT.md) |
| [Limitations](docs/LIMITATIONS.md) | [Workflows](docs/WORKFLOWS.md) |
| [Data governance](docs/SOURCE_AND_DATA_GOVERNANCE.md) | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| [Research materials](research/README.md) | [Release checklist](docs/RELEASE_CHECKLIST.md) |

[Browse the complete documentation index](docs/README.md)

## Testing and quality

```bash
python -m pip check
PYTHONPATH=analysis python -m unittest discover -s tests -v
python -m compileall -q analysis scripts tests
node --check site/app.js
python scripts/build_site.py
```

For PowerShell, set `$env:PYTHONPATH = "analysis"` before the unittest command. The nine synthetic tests cover valid and invalid survey inputs, score verification, age normalization, constant constructs, a known OLS slope, rank deficiency, deterministic bootstrap calculations and minimum sample size. CI also checks aggregate dimensions and the static artifact inventory.

| Verification area | Evidence |
| --- | --- |
| Continuous integration | [GitHub Actions](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions) |
| Numerical input validation | [Survey tests](tests/test_survey.py) |
| Advanced model behavior | [Advanced tests](tests/test_advanced.py) |
| Build boundary | [Build script](scripts/build_site.py) |
| Accessibility | [Accessibility checklist](ACCESSIBILITY.md) |

Synthetic tests validate software behavior, not empirical validity or causal inference.

## Deployment

The repository is designed for GitHub Pages only. The build outputs a static dist artifact containing index.html, styles.css, app.js, aggregate.json and .nojekyll. The repository root is not a deployment artifact. Pages activation, live Chromium verification and release publication are still pending at the time of this README update.

See [deployment guide](docs/DEPLOYMENT.md) for configuration and verification instructions.

## Privacy and security

The public repository includes aggregate findings rather than respondent-level survey records. The original manuscript, instrument, CSV, JASP project and PDF report retain their applicable rights and privacy conditions. The static website does not collect personal information or accept survey uploads. Do not publish private CSV files, JASP databases or credentials in issues, pull requests or generated site artifacts.

[Security policy](SECURITY.md) · [Data governance](docs/SOURCE_AND_DATA_GOVERNANCE.md) · [Accessibility](ACCESSIBILITY.md)

## Contribution and support

Contributions to the analysis, visualization, testing and documentation are welcome. Use synthetic test data, preserve applicable attribution and explain any numerical or methodological changes. Do not modify original survey responses to obtain a preferred statistical result.

| Resource | Link |
| --- | --- |
| Contribution guidelines | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Community conduct | [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) |
| Bug reports and feature requests | [GitHub Issues](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/issues) |
| Support | [SUPPORT.md](SUPPORT.md) |
| Development roadmap | [ROADMAP.md](ROADMAP.md) |
| Change history | [CHANGELOG.md](CHANGELOG.md) |

## Citation

Use [CITATION.cff](CITATION.cff) to cite the independently developed software repository. Cite the underlying empirical study using its original publication or manuscript and applicable authorship. This repository citation is not a replacement for attribution to the original study.

## Maintainer

<div align="center">

**Brajesh Kumar**

Research software · Data analysis · Developer tooling

[![GitHub](https://img.shields.io/badge/GitHub-brajesh31--dev-181717?logo=github)](https://github.com/brajesh31-dev)
[![Portfolio](https://img.shields.io/badge/Portfolio-brajesh31.com-0d9488)](https://brajesh31.com)
[![Medium](https://img.shields.io/badge/Medium-brajesh31-181717?logo=medium)](https://medium.com/@brajesh31)

</div>

## License

Eligible original repository software and associated documentation are released under the [MIT License](LICENSE), Copyright © 2026 Brajesh Kumar. Original research materials, underlying participant responses and third-party software are governed by their applicable terms. See [LICENSE_SCOPE.md](LICENSE_SCOPE.md).

---

<div align="center">

**Built for transparent research, reproducible analysis and responsible interpretation.**

[Back to top](#student-awareness-and-acceptance-of-blockchain-authentication-in-iot)

</div>
