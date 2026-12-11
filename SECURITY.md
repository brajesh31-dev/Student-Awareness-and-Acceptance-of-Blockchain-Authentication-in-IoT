# Security policy

## Scope

This is an aggregate research analysis project and static website, not a production blockchain authentication system. Security issues include unintended disclosure of survey records, unsafe handling of archives, dependency vulnerabilities, script injection and exposure of credentials.

## Reporting

Use GitHub's private vulnerability reporting feature if enabled. If unavailable, contact the maintainer through the GitHub profile and request a private reporting channel; do not disclose sensitive details in a public issue. Include affected commit, component, reproduction steps using synthetic data, expected versus observed behavior, and impact. Do not attach the original CSV, JASP project, participant information or secrets.

## Handling

Reports should be triaged for reproducibility, severity, privacy implications and affected versions. Fixes should include regression tests and documented verification. No guaranteed response time or support SLA is provided. Do not assume that a green CodeQL run proves the absence of vulnerabilities.

## Safe operation

Use the source checksum manifest, keep private data outside the checkout, run the analysis on authorized files, and inspect the generated public artifact before deployment. Treat repository inputs and third-party dependencies as untrusted. The GitHub Pages build must not include raw records, generated private analysis outputs or credentials.

Supported development target: current main branch. Release support will be documented after a version is published.
