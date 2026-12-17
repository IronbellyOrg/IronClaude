# Codegraph grounding: TASK-WF-issueSummaryRev1-20261211-034019

This package replaces TASK-WF-issueSummary-20261211-031039 (regenerate route of workflow Wave 4R). The readiness check runs once per run, so the run state below is carried over from the first package and is not checked again.

## Run state

- index_state: stale (token `graph:stale`): `codegraph_status` reported 664 files added since the last index and 212278 unresolved references from an interrupted index run.
- checked_at: 2026-12-11T03:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1088
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1088
- access: mcp (status tool answered); no lookup tool was used because the index is not fresh.
- Floor in use: Grep, Glob and Read for every lookup. Shell sources and Markdown are not symbol-indexed in any case.

## Resolved symbols

Same files and symbols as the first package (see the archived package artifacts/codegraph-grounding.md), plus the three that the review found missing, all Read in this run:

- `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` (lines 4236-4313; the key for `epj=$(gh pr view ...` at 4308-4312), `test_classification_table_has_no_stale_entries` (4320-4325), `_CLOSEOUT_SETTLE` (2892).
- `tests/skills/test_closeout_protocol.py`: `NOT_MERGED_REFUSAL` (4547-4576), `UNREADABLE_PULL_REQUEST` (4630-4636), `NOT_MERGED_PRECEDENCE` (4662-4683), the second `== 18` pin (3835), the pinned phrase "never changes the `ISSUE` line" (4490-4491).
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md` lines 67, 72, 91 and `docs/designs/sc-closeout.md` lines 182, 219, 237-238, 500 (item-count wording).

## Dependents

- Added to the first package's list: `tests/skills/test_worker_contract.py` reads `settle.sh` lines by exact text (the classification table), so deleting `cmd_entry` makes one key stale (Task 14).
- `docs/user-guide/flags.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` exist in this checkout but hold no closeout or `--entry-key` text; `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md` is absent. Task 17 re-checks on the real base.
- Issue 1053 (open) edits the same design-doc section 5.4 and the "before any other read or write of the step" sentence; the tasks leave them alone.

## Pre-check

Floor lookups (Grep, Read, `test -e`):

- Files named by the 17 tasks: all exist, including `tests/skills/test_worker_contract.py` (checked with Read at the cited lines).
- Symbols named: `WRITE_VERB_CLASSIFICATION`, `NOT_MERGED_REFUSAL`, `UNREADABLE_PULL_REQUEST`, `NOT_MERGED_PRECEDENCE`, `FAKE_SUPERCLAUDE`, `GOOD_LINES`, `_settle_why_tokens`, `cmd_check`, `cmd_entry`, `cmd_task` found.
- Dependents of the touched symbols that no task names: none found after the review round.
