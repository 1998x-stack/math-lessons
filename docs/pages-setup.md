# GitHub Pages deployment

Target: https://1998x-stack.github.io/math-lessons/

2026-12-06 preflight: repository API reported has_pages=false. GitHub connector does not expose Pages admin endpoint; remote desktop devices offline. Site workflow is prepared, not a claim of deployment.

1. Open https://github.com/1998x-stack/math-lessons/settings/pages
2. Under Build and deployment, select **GitHub Actions** as Source.
3. In https://github.com/1998x-stack/math-lessons/actions/workflows/pages.yml select Run workflow, main.
4. Inspect build and deploy results, verify actual HTTP URLs for root, topics.html, exercises.html and all model pages.

PR runs validation only. Main pushes run validation and deploy to github-pages; the deploy step will fail until Pages is enabled. The standard GITHUB_TOKEN is used only for deploy, no credential or admin token is committed. See https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages and https://github.com/actions/configure-pages/blob/main/action.yml.

Build steps: canonical index check, exercise structural gate, model/case JSON schemas, model generated-page check, Chromium smoke (two viewports), whitelist site staging. Smoke does not replace per-slide or human mathematical and visual review. Model preview status remains draft.
