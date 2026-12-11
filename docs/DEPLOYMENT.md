# GitHub Pages deployment

The application is a static research showcase. It does not require a server or an API key. Deploy through GitHub Pages only.

## Local preview

Use Python 3.11 from the repository root:

```sh
python -m pip install -r requirements.txt
python scripts/build_site.py
python -m http.server 8000 --directory dist
```

Open http://localhost:8000. The build requires a new dist directory. Remove generated dist before rebuilding, not the source files.

## Production deployment

Enable Pages in repository Settings > Pages and choose GitHub Actions as the source. Open Actions > Publish fictional survey demo > Run workflow on main after the three required push checks pass on the current commit. The build artifact contains index.html, styles.css, app.js, aggregate.json, LICENSE and .nojekyll; the workflow adds build-info.json for revision verification. Never upload the entire checkout.

Live production URL:
https://brajesh31-dev.github.io/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/

## Verification and rollback

Check the deployment workflow, HTTP response, chart controls, data tables, mobile layout and JavaScript errors. If a bad revision is deployed, revert the specific change through a normal commit and redeploy; preserve source history. If private information is ever exposed, follow SECURITY.md immediately instead of relying on a simple rollback.

## Verified production release

- Release: [v1.0.0](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/releases/tag/v1.0.0).
- Deployed revision: `cb813571b22b9422c2c386141ea49a942bbdc142`.
- Scope: fictional-only static demonstration; no empirical inputs or private source files.
- [CI](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/runs/48853257852), [CodeQL](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/runs/48853257864) and [Security](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/runs/48853257939) passed on that exact revision.
- [Pages workflow](https://github.com/brajesh31-dev/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/actions/runs/48853677917) passed its exact-commit gate, artifact allowlist, local Chromium, deployment and live Chromium verification at 1440×900 and 390×844.
- GitHub About points to the live Pages site.

The published tag and existing deployment remain fixed when documentation alone is updated on main. The live build-info.json records the released revision and fictional-only scope. Do not redeploy merely to synchronize repository documentation.
