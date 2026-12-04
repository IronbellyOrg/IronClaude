# Codegraph grounding: TASK-WF-issueSummary-20261203-221811

## Run state

- index_state: error (graph:parse_failed)
- checked_at: 2026-12-03T22:18Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-788
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-788
- access: none (`codegraph_status` failed twice: "database is locked", then "Connection closed"; the codegraph server then disconnected)
- floor used: Read and Glob, normal evidence. The ripgrep-backed Grep tool also failed (EACCES), so Read of whole ranges did the symbol lookups.

## Resolved symbols

All read directly from disk in this run.

- `src/superclaude/cli/issue_pipeline/approval_record.py`: `adopt_create` (line 235), `adopt_mark` (line 268), `adopt_show` (line 301), `ApprovalError`, `init_dir`, `ADOPTION_STATES` (line 44).
- `src/superclaude/cli/issue_pipeline/handoff.py`: `create` (line 413), `mark` (line 581), `create_start_intent` (line 534), `write_dispatch_pointer` (line 548), `read_all` (line 277), `HandoffError`, `DISPATCH_DIR` (line 531).
- `src/superclaude/core/WORKER-CONTRACT.md` lines 429-435: duties H4 to H10 of the Handoff duty.
- Existing tests: `tests/issue_pipeline/test_approval_record.py` (adoption paths test at line 148), `tests/issue_pipeline/test_handoff.py` (helpers `make_record`, `fields`, `made`, `reserve_sets`; pointer tests from line 728), `tests/issue_pipeline/test_handoff_crash.py` (self-contained `_fields`, `RESERVE`, `_made`).

## Dependents

Read-only test addition; no source symbol changes, so no dependents change.

- The new test file only imports `approval_record` and `handoff` (both already imported by `tests/issue_pipeline/test_handoff.py`, `test_handoff_crash.py`, `test_handoff_concurrency.py`).
- If the test finds a gap, the fix site is `adopt_create`/`adopt_mark` in `approval_record.py` (dependents: `cli.py` `adopt_create_command` line 120 and `adopt_mark_command` line 131, and the tests in `test_approval_record.py`, `test_approval_crash.py`, `test_approval_concurrency.py`, `test_stage_status.py`, `test_release.py`) or `mark` in `handoff.py` (dependents: `test_handoff*.py`). Not expected.

## Pre-check

Floor lookups (Read), no codegraph. Result: 2 tasks checked, 0 problems.

- Task 1 and Task 2 name `tests/issue_pipeline/test_start_fault.py` (new file, parent folder exists), `tests/issue_pipeline/test_approval_record.py` and `tests/issue_pipeline/test_handoff.py` (exist), and `src/superclaude/core/WORKER-CONTRACT.md` lines 433 (H8) and 434 (H9) (confirmed by Read).
- Symbols resolve: `ar.init_dir`, `ar.adopt_create`, `ar.adopt_mark`, `ar.adopt_show`, `ar.ApprovalError` with reasons `uncertain-launch`, `already-started`, `bad-move`; `ho.create`, `ho.mark`, `ho.create_start_intent`, `ho.write_dispatch_pointer`, `ho.read_all`, `ho.HandoffError`, `ho.INPUT_NAMES`.
- Expected refusal of the repeated `start-reserved` mark traced in `handoff.py` `_check_move`: a same-state write that carries execution keys is `execution-key-misplaced` (a `HandoffError`).
- Dependents of the touched symbols that no task names: none (no source symbol is changed).
