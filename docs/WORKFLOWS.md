# Repository automation

The CI workflow runs on pushes to main, pull requests and manual invocation. It installs bounded numerical dependencies, runs pip check, compiles Python, executes synthetic unit tests, validates deterministic fictional aggregate generation and verifies the static build's exact file allowlist.

CodeQL should analyze Python and JavaScript. Dependabot should propose pip and GitHub Actions updates for review. A Pages workflow should build and deploy only dist, and test the live page separately. See the workflow files and actual Actions run conclusions for implementation and evidence.

## Maintenance rules

Review each dependency diff and check compatibility on its current commit before merging. Do not merge unsupported Python or NumPy updates merely because a version is newer. Keep read-only permissions by default, limiting Pages deployment permissions to its deployment job. Do not expose secrets or private source archives to workflows.

## Release verification

Use the exact final main revision for required checks, verify Pages and native security alerts, resolve outstanding PRs and safely clean obsolete branches. The absence of alerts cannot be inferred from a successful CodeQL job.
