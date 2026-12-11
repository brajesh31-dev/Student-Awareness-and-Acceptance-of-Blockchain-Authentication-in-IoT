# Contributing

Thank you for helping improve this student technology acceptance research repository. Contributions should make the analysis more reproducible, the dashboard more accessible, and the interpretation more accurate.

## Development setup

Use Python 3.11, create a virtual environment, install requirements.txt, and run:

```sh
python -m pip install -r requirements.txt
python -m pip check
PYTHONPATH=analysis python -m unittest discover -s tests -v
python -m compileall -q analysis scripts tests
node --check site/app.js
python scripts/build_site.py
```

Use the operating-system-specific environment syntax described in docs/REPRODUCIBILITY.md. Run the build from a clean checkout or remove the generated dist directory first.

## Contribution process

Open an issue describing the problem, expected result and proposed change. Keep changes focused; include tests for changed behavior, update affected documentation, and explain how results were verified. A pull request should identify the statistical estimator, data assumptions and any change to numerical outputs. For fixes to aggregate values, provide the calculation and source provenance without attaching participant-level data.

Use synthetic fixtures for tests. Never submit private CSVs, JASP databases, survey exports, identifying metadata, source archive copies, credentials or screenshots containing individual responses. Do not alter original survey records to improve significance. Do not present cross-sectional associations as causation. Retain applicable source attribution and licensing notices.

## Review criteria

- All tests pass and the website build contains only allowlisted public assets.
- Numeric changes are traceable to the documented method.
- New dependencies have a clear purpose and compatible licenses.
- Interface changes work with keyboard navigation, narrow screens and reduced motion.
- Documentation distinguishes tested behavior from future work.

By submitting a contribution you confirm that you have the necessary rights to provide it under the applicable repository license. See LICENSE_SCOPE.md and CODE_OF_CONDUCT.md.
