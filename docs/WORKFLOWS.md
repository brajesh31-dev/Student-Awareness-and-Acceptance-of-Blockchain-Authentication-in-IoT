# Repository automation

All workflows use the repository's current code and fictional fixtures only. No original survey files or empirical results are required.

| Workflow | Trigger | Verification |
| --- | --- | --- |
| [Survey analysis checks](../.github/workflows/ci.yml) | Push to main, pull request, manual | Dependency installation, pip check, nine synthetic tests, Python and JavaScript syntax, deterministic fictional artifact and exact file inventory |
| [CodeQL](../.github/workflows/codeql.yml) | Push, pull request, weekly, manual | Python, JavaScript/TypeScript and Actions analysis; SARIF must contain no findings |
| [Security](../.github/workflows/security.yml) | Push, pull request, weekly, manual | pip-audit of installed dependencies and redacted Gitleaks scan of reachable Git history |
| [Publish fictional survey demo](../.github/workflows/pages.yml) | Manual dispatch on main | Exact-commit CI, CodeQL and Security gate, local Chromium test, Pages deployment, live Chromium test |

## Deployment gate

Run the Pages workflow only after all three push-triggered checks succeed on the same main commit. The build independently enforces this condition using the Actions API. It generates fictional aggregates from a fixed seed and checks an explicit artifact allowlist. The workflow writes build-info.json with the Git SHA and fictional-only scope. Both local and live browser tests verify the expected revision, five tables, keyboard metric switching, desktop/mobile layout, JavaScript errors and unexpected external requests.

## Maintenance rules

Scheduled security scanning is implemented; automated Dependabot PR creation is not currently configured. Review dependency changes explicitly, preserve compatibility with Python 3.11, and keep only main for normal development. The deployment job alone receives Pages and OpenID write permissions. Never include original survey records or original study materials in Actions inputs or logs.

A successful scan does not establish absence of all vulnerabilities; review native alerts separately where available. Do not claim release completion until the live checks and release publication are verified.
