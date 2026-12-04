# Historical estimation acceptance

Ordinary `pytest` uses the existing `testpaths = ["tests"]` setting and the strict working-record guard. This sibling suite is separate: it checks authentic historical records, privacy and provenance, not synthetic examples. Nothing here disables or changes the ordinary guard, and ordinary tests must not invoke this suite with real evidence.

Explicit local invocation from the checkout, with an externally supplied estimation evidence directory:

```sh
UV_PROJECT_ENVIRONMENT=/home/coder/workspaces/IronClaude/.venv \
PYTHONPATH="$PWD/src:$PWD" \
uv run --no-sync --offline pytest acceptance/estimate --evidence-dir /path/to/external/estimation
```

The directory must contain the original estimation layout: `policy.json`, `policy-hash.txt`, `subsystems.json`, `evidence/estimator-status.md`, `evidence/registry-per-claim.md`, `evidence/issue-838-summary.md` (the authentic issue 838 summary used only for the private-name absence check), and `dataset/` with the historical `4af79006e845` raw manifest and raw pages and the `4ee616f7a807` dataset, manifest, rejects, table and table report. Survey, manifest and acquisition-summary documents are required for privacy checks, as are raw public issue 289 pages and a snapshot matching the supplied registry for classification checks. Source definitions and the shipped public table are still checked against this checkout, not substituted copies.

No directory is inferred from the host checkout. A missing argument, missing evidence, a directory containing this checkout, a directory inside this checkout, or linked inputs produces `INCOMPLETE` with a nonzero exit. There are no absent-evidence skips or expected failures. Invalid evidence fails its original assertions; passing the ordinary synthetic checks does not certify any authentic historical claim.

Supply only an authorized evidence bundle. These checks read its data and can include assertion details in local pytest output; do not publish the bundle or its test output. They rebuild outputs only in pytest temporary directories, never rewrite the supplied raw manifest, and do not acquire data or call network APIs. No real evidence was run during this separation change.
