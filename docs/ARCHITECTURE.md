# Research software architecture

## Scope

This repository is a statistical research extension, not a blockchain implementation. Its inputs are a locally held survey CSV and disclosure-reviewed aggregate tables. It has no server, account system, authentication protocol, database service or collection endpoint.

## Data flow

```text
Authorized local Student.zip
  -> source manifest verification and private extraction
  -> local CSV validation and score checks
  -> descriptive analysis / advanced diagnostics and OLS
  -> private aggregate JSON output
  -> researcher review before publication

Reviewed public aggregate CSVs
  -> explicit static build allowlist
  -> dist/aggregate.json and HTML/CSS/JS
  -> GitHub Pages (after configuration and verification)
```

## Components

| Module | Responsibility | Input/output |
| --- | --- | --- |
| scripts/organize_source.py | Byte integrity and local organization | ZIP to private directory |
| analysis/survey.py | Schema validation, means, alpha, Pearson | Local CSV to local JSON |
| analysis/advanced.py | Item-total, HTMT, VIF, OLS, bootstrap | Local CSV to local JSON |
| scripts/build_site.py | Static build | Five reviewed CSVs to dist |
| site/app.js | Render and select metrics | Aggregate JSON to charts and tables |
| tests/ | Synthetic regression checks | No original data |

## Design constraints

Keep the source immutable. Validation fails on incomplete rows or invalid scores rather than imputing values. Statistical extensions must be explicitly distinguished from original JASP outputs. The website does not run statistical models or send private inputs over a network. Deployment must upload only dist; do not deploy the repository root.

The source checksum proves integrity only. Local JSON may still require disclosure review, particularly for different or small samples.
