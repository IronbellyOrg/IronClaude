# Description given to /sc:issue --create

Harden the checks in `tests/skills/test_run_use_procedure.py` so they catch two mistakes they miss today. Follow-up to issue 755 (the Orca Run rule and its `run-use` test procedure, `docs/developer-guide/orca-run-use-test.md`); both gaps were found in the review of the plan that produced the test (findings M-M3 and M-M4).

1. The rule that every mutating `orca` command line in the procedure carries `env -i` only covers `run-create`, `run-use`, `worker-start`, `send`, `reply` and `serve`. It does not cover `check` (including `check --ack`, which drains the bound Run's queue), `terminal create` or `repo add`. A maintainer who deletes `env -i` from one of those lines would send the command to the live Orca runtime, and the test would still pass.
2. The result-file check only requires the disposable runtime id to differ from the file's own `Live runtime id:` value. A PASS record with a mistyped live id and a disposable id equal to the real live id (`d5218d1b-e81d-43a0-ac24-d8d966aedc74`, the constant `LIVE_RUNTIME_ID` already in the test file) would pass.

Wanted change (test file only, about 8 lines; the procedure document does not change):
- Add `check`, `terminal create` and `repo add` to the whole-word verb pattern `_MUTATING`; the shipped procedure already has `env -i` on every such line.
- In `_check_result`, reject a PASS or FAIL record whose disposable runtime id equals `LIVE_RUNTIME_ID`.
- One negative test for each new rule, in the existing `PROCEDURE_MUTATIONS` and `RESULT_MUTATIONS` tables.

Acceptance: `uv run pytest tests/skills/test_run_use_procedure.py` passes, and each new negative case fails for its own stated reason. A third review finding (M-M1: the `env -i` rule also scans prose lines) is left as it is on purpose: the shipped procedure passes it and nothing breaks.
