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

Expected URL (not confirmed live until a deployment passes):
https://brajesh31-dev.github.io/Student-Awareness-and-Acceptance-of-Blockchain-Authentication-in-IoT/

## Verification and rollback

Check the deployment workflow, HTTP response, chart controls, data tables, mobile layout and JavaScript errors. If a bad revision is deployed, revert the specific change through a normal commit and redeploy; preserve source history. If private information is ever exposed, follow SECURITY.md immediately instead of relying on a simple rollback.

Pages is enabled in the repository; the production URL remains unverified until the manually dispatched deployment and live browser checks pass.
