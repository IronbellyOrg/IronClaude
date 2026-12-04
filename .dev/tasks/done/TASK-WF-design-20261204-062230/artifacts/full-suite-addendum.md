# Full-suite run after Task 17 (orchestrator, 2026-12-04)

Run: `uv run pytest -q` over the whole repository (33 minutes), with one environment-dependent test deselected, plus `make lint`, `make sync-dev` and `make verify-sync`.

- `make lint`: architecture policy 0 errors (5 warnings that were there before), ruff "All checks passed".
- `make verify-sync`: "All components in sync".
- Result of the full run: 2 failed, 33579 passed, 70 skipped, 2 xfailed.

## The two failures

1. `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module` (and `test_ruff_flags_synthetic_anthropic_import_under_cli_eval`, which stopped the first run): both start `.venv/bin/python -m ruff` and get `No module named ruff`. The venv of this checkout has no `ruff` module (ruff is run as `uv run ruff`). No file of this change is involved.
2. `tests/skills/test_issue_estimate_claim_wiring.py::test_step_3_after_the_label_is_the_pinned_text_in_order`: a real regression of Task 11. That test pins the exact sentences of Wave 5 step 3 of `refs/claim.md`, and Task 11 added one sentence to that step (the `--prepare` default level), as the task requires. The plan did not name this test. Fix: the new sentence was added, in its place, to the pinned tuple `STEP3_SENTENCES` in `tests/skills/test_issue_estimate_claim_wiring.py` (one comment line and the sentence). After the fix the file passes (17 passed). This file is not in the `files=` field of any ledger line, so the state digest does not cover it; this note is its record.

## Not run

The live trial of design section 9.1 (it needs the owner's separate go) and any real GitHub call.
