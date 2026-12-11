# Research software architecture

## Scope

This repository is a statistical research extension, not a blockchain implementation. Its inputs are a locally held authorized survey CSV for private analysis, or independent fictional fixtures for the public site. It has no server, account system, authentication protocol, database service or collection endpoint.

## Data flow

```text
Authorized local Student.zip
  -> authorized local CSV access
  -> local CSV validation and score checks
  -> descriptive analysis / advanced diagnostics and OLS
  -> private aggregate JSON output
  -> private researcher review; no connection to public demo

Seeded fictional items generated in memory
  -> explicit static build allowlist
  -> dist/aggregate.json and HTML/CSS/JS
  -> GitHub Pages (after configuration and verification)
```

## Components

| Module | Responsibility | Input/output |
| --- | --- | --- |
| analysis/survey.py | Schema validation, means, alpha, Pearson | Local CSV to local JSON |
| analysis/advanced.py | Item-total, HTMT, VIF, OLS, bootstrap | Local CSV to local JSON |
| scripts/build_site.py | Static build | Seeded fictional records generated in memory to dist |
| site/app.js | Render and select metrics | Aggregate JSON to charts and tables |
| tests/ | Synthetic regression checks | No original data |

## Design constraints

Keep the source immutable. Validation fails on incomplete rows or invalid scores rather than imputing values. Statistical extensions must be explicitly distinguished from original JASP outputs. The website does not run statistical models or send private inputs over a network. Deployment must upload only the allowlisted static artifact, plus workflow-generated build-info.json; do not deploy the repository root.

Local JSON may still require disclosure review, particularly for different or small samples.
