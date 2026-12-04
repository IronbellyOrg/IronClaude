# Historical re-score acceptance

Ordinary `uv run pytest` uses synthetic score inputs in `tests/complexity_facts/test_rescore_scripts.py`. It does not certify the historical figures.

Run the original published-figure assertions explicitly, only with an independently authenticated, authorized external evidence bundle:

```sh
uv run pytest acceptance/complexity_facts --evidence-dir "$RESCORE_EVIDENCE_DIR"
```

The external directory must contain the authentic `scores-blind.json`, `scores-holdout.json` and `scores-holdout-b.json` from the historical re-score run, directly at its root. Do not reconstruct these from the expected literals, published table or saved output: that would not be independent evidence. No files may be symbolic links; the bundle must be outside this checkout and cannot contain it. Missing, incomplete or unsafe bundles fail with `INCOMPLETE`, never skip or pass.

This is a separate invocation from `acceptance/estimate`, which expects a different evidence bundle. The test fixture copies only the checkout's comparison source scripts and the three supplied JSON inputs into temporary storage. Those scripts run against the shipped framework table and original saved stdout expectations. No executable code is loaded from the supplied bundle. The published batch-1 equality, all per-item values, summary figures, clean exit and full-output comparisons remain unchanged.

Authenticity is the owner's responsibility, not established by filenames or collection. Test output can contain supplied evidence values and must remain private. No authentic acceptance run was performed as part of this remediation.
