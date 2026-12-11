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

Enable Pages in repository Settings > Pages and choose GitHub Actions as the source. Use the synthetic-only Pages workflow. Its artifact must consist only of index.html, styles.css, app.js, aggregate.json, LICENSE and .nojekyll. Never upload the entire checkout.

Expected URL (not confirmed live until a deployment passes):
https://brajesh31-dev.github.io/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/

## Verification and rollback

Check the deployment workflow, HTTP response, chart controls, data tables, mobile layout and JavaScript errors. If a bad revision is deployed, revert the specific change through a normal commit and redeploy; preserve source history. If private information is ever exposed, follow SECURITY.md immediately instead of relying on a simple rollback.

At the start of this documentation update Pages was disabled. The production URL remains unverified until GitHub reports a successful deploy and browser checks pass.
