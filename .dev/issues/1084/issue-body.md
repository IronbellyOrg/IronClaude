<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Harden the static checks for the Orca `run-use` manual procedure so they detect missing isolation on more commands and reject a known live runtime id in a disposable result.

## Problem Statement

The committed test baseline misses `check`, `terminal create` and `repo add` when checking for `env -i`. It also accepts a PASS or FAIL result whose disposable runtime id equals the known live id when the record's live id differs. These gaps can let unsafe procedure or result changes pass review.

## User Story

As a maintainer, I want the procedure's isolation checks to catch these mistakes, so that an unsafe command or misleading result does not pass unnoticed.

## Proposed Solution

In `tests/skills/test_run_use_procedure.py` only, add `check`, `terminal create` and `repo add` to the whole-word `_MUTATING` pattern, and make `_check_result` reject PASS and FAIL records whose disposable runtime id equals `LIVE_RUNTIME_ID`. Add a negative case for each rule to the existing mutation tables. The procedure already uses `env -i` for these commands.

## Acceptance Criteria

- [ ] The mutating-command check covers the three added command forms, including `check --ack`, while keeping whole-word matching.
- [ ] A PASS or FAIL result with disposable id equal to `LIVE_RUNTIME_ID` is rejected even if its recorded live id differs.
- [ ] The two negative cases in `PROCEDURE_MUTATIONS` and `RESULT_MUTATIONS` each fail the relevant checker for their stated reason.
- [ ] `uv run pytest tests/skills/test_run_use_procedure.py` passes.
- [ ] Only the test file changes; the procedure document does not change.

## Out of Scope

Leave the existing behavior that scans prose lines for `env -i` unchanged (review finding M-M1); the shipped procedure passes it.

## Components Affected (from `/sc:analyze`)

- `tests/skills/test_run_use_procedure.py`: `_MUTATING`, `_check_procedure`, `_check_result`, and the existing negative-case tables.
- `docs/developer-guide/orca-run-use-test.md`: procedure read by the test; reference only, no edit.
- `docs/developer-guide/orca-run-use-test-result.md`: result read by the test; reference only, no edit.

Codegraph: index_state=fresh, checked_at=2026-12-02T16:05:39Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; the pass used Read and the committed git baseline.

## Related Issues/PRs

- [#755](https://github.com/IronbellyOrg/IronClaude/issues/755): parent issue for the Orca Run rule and procedure.

## Priority

Medium: planned feature to strengthen existing test coverage.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: edit the test file, run `uv run pytest tests/skills/test_run_use_procedure.py`, then `/sc:pr-submit --monitor 3` after the regression gate.

Steps, in order:

- Step 1: Update `_MUTATING` and `_check_result` in `tests/skills/test_run_use_procedure.py`; keep the procedure document unchanged.
- Step 2: Add the negative cases to the existing procedure and result mutation tables in that same file; run the focused test and regression gate before submitting.

## Test plan

- Tests to add or change: add one procedure mutation removing `env -i` from an added command form and one result mutation using `LIVE_RUNTIME_ID` as the disposable id while its recorded live id differs. Each must raise the expected assertion for its own rule; cover both PASS and FAIL verdict behavior.
- Regression gate: run the full suite with `make test`, lint with `make lint`, and sync checks with `make verify-sync`. Assumption: these repository Makefile targets are the applicable full regression gate for this change.
- How a reviewer verifies: run `uv run pytest tests/skills/test_run_use_procedure.py` and the regression gate; all must pass. Inspect the negative cases to confirm they change the intended input and match the intended error.

<!-- sc:issue:create template=issue-feature-simple -->
