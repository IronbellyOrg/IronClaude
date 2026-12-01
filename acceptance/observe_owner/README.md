# Historical observer owner acceptance

Ordinary command tests exercise behavior, not historical owner approval. The two original owner-record and QUESTION-LINK release-gate checks are retained together in `test_owner_approval_and_release_gates`; every assertion remains strict. Production guard constants are unchanged.

Supply an external directory containing authentic records at the relative paths cited in `superclaude.cli.observe.commands`, including `.dev/issues/409/owner-pass-record-20261112.md` and `.dev/issues/409/bmad/spec-orca-observer/release-gates.md`:

```sh
uv run --offline --no-sync pytest acceptance/observe_owner --observer-owner-evidence-root "$OBSERVER_OWNER_EVIDENCE_ROOT"
```

Both records are required before collection. Missing input, missing either record, checkout-local input, or symbolic links fail with INCOMPLETE and a nonzero exit, never a skip or an approval. Do not fabricate records to make acceptance pass. No required workflow or release command naming the former test nodes was found in `.github`, `docs`, or `src` during this migration. Historical evidence acceptance has not been run against authentic records as part of the CI repair.
