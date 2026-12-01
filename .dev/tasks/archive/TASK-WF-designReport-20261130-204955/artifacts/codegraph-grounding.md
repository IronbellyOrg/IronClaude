# Codegraph grounding: TASK-WF-designReport-20261130-204955

This package replaces TASK-WF-designReport-20261130-195848 (regenerate route of Wave 4R, same run). The readiness check below is the one of that run; it was not repeated (one check per run).

## Run state

- index_state: fresh
- checked_at: 2026-11-30T20:00:22Z (status answer: 0 added, 0 modified, 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-949
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-949
- access: mcp (lookup tools listed)
- tokens: none. Not indexed by codegraph (markdown, shell): `refs/claim.md`, `SKILL.md`, `launch-prompt.md`, `worker-brief.txt`, `WORKER-CONTRACT.md`, `launch-level-guard.sh`; those were read with Read and Grep (floor).

## Resolved symbols

Each row was located by codegraph in the first plan's run and the range was then read with Read before a task names it. The definition lines were re-checked with Grep on 2026-11-30 for this plan.

| Symbol | File:line (definition) | Read range |
|---|---|---|
| `cmd_launch` | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1739 | 1739-1883 |
| `cmd_pending`, `publish_pending` | same file :1558, :1531 | 1531-1566 |
| `enforcement_preflight`, `install_l2`, `l2_status` | same file :998, :1429, :1091 | called at 1779-1805 |
| `copy_issue_dir`, `finish` | same file :450, :538 | 450-494, 538-576 |
| `publish_no_replace`, `atomic_write_text` | same file :1166, :183 | 1166-1201, 183-201 |
| `stale_prompt`, `record_launch`, `launch_result` | same file :1709, :1662, :1689 | 1662-1706 |
| `build_parser`, `main` | same file :1906, :1947 | 1906-1950 |
| `build`, `BriefRefused`, `STAGES` | src/superclaude/cli/issue_pipeline/brief.py:52, :23, :19 | 1-80 |
| `adopt_create`, `adopt_mark`, `_Guard`, `init_dir`, `_fsync_dir`, `ApprovalError` | src/superclaude/cli/issue_pipeline/approval_record.py:235, :268, :108, :81, :73, :49 | 49-130, 235-298 |
| `issue_pipeline_group`, `_run_record`, `adopt_create_command`, `adopt_mark_command` | src/superclaude/cli/issue_pipeline/cli.py:59, :37, :114, :125 | 20-135 |
| `build_claim_prompt`, `launch_argv`, `LaunchOutcome` | src/superclaude/cli/issue_watch/launch.py:121, :145, :310 | 118-170, 308-337 |
| guard TAMPER case | src/superclaude/hooks/scripts/launch-level-guard.sh:459 | 440-467 |

`HandoffError` is new (Task 1) and does not exist yet; Task 5 makes it a subclass of `ApprovalError`, which `_run_record` (cli.py:41-46) already catches.

## Dependents

Caller rows give the caller's definition, so they are dependents, not confirmed call sites.

- `publish_pending`: `cmd_launch`, `cmd_pending` (2 rows, graph:complete).
- `enforcement_preflight`: `cmd_launch` only (1 row).
- `stale_prompt`: `cmd_launch` only (1 row).
- `copy_issue_dir`: `finish` only (1 row).
- `cmd_launch`: `build_parser`, `main` (impact depth 2, 3 symbols).
- `brief.build`: 16 tests in `tests/issue_pipeline/test_brief.py` and `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` in `tests/hooks/test_launch_level_guard_worker.py:338` (impact depth 1, 18 symbols). `test_the_brief_has_no_level_slot` (test_brief.py:228) pins `inspect.signature(brief.build)`; Task 8 changes the signature and rewrites that test in the same task.
- `adopt_create`: `adopt_create_command` (cli.py:114) and 13 tests (test_approval_concurrency.py, test_approval_record.py, test_approval_crash.py, test_stage_status.py, test_release.py, tests/hooks/test_launch_level_guard_worker.py:253). The adoption row contract does not change.
- `issue_pipeline_group` registration: `src/superclaude/cli/main.py:581`; `tests/cli/test_issue_pipeline_registered.py:10`.
- `build_claim_prompt`: pinned by `tests/issue_watch/test_launch.py` (lines 41-133, 1005, 1018) and `tests/issue_watch/test_security_invariants.py:493`; the watcher needs no change.

## Pre-check

Advisory, read-only; it edits no plan text. Run after the plan passed the Wave 3 gate and before the reflect call.

Result: 19 tasks checked; 33 named existing files all exist (path check of every backticked file with a directory part); the 6 named new files are all free (`handoff.py`, `test_handoff.py`, `test_handoff_cli.py`, `test_handoff_crash.py`, `test_handoff_concurrency.py`, `test_issue_handoff_agreement.py`); every named symbol that exists today resolves (orca_worktree.py: `cmd_launch`, `enforcement_preflight`, `install_l2`, `l2_status`, `copy_issue_dir`, `finish`, `publish_no_replace`, `build_parser`, `main`; approval_record.py: `ApprovalError`, `init_dir`, `_Guard`, `_fsync_dir`, `adopt_create`, `adopt_mark`). The name `handoff/abc.json` in Task 11 is a test fixture, not a repository file.

Dependents of the touched symbols that a task does not name: none that is real.

Notes for the executor (no plan edit made):
- Tasks 9 and 17 reuse hook-test helpers (`_assert_bound`, `_prompt`, `_run`, `_store`, `SID`, `_bash`) that `tests/hooks/test_launch_level_guard_worker.py` imports from `tests/hooks/test_launch_level_guard.py` (import block at lines 16-27); they are not defined in the worker test file itself.
- The graph listed `tests/org_rulesets/*` and some `.dev/` files as users of `orca_worktree.py`; a text search of `tests/org_rulesets` finds no mention of `orca_worktree`, so those rows are `graph:unresolved` name collisions and are not dependents.
- `docs/designs/*` records and the living docs named in Task 14 describe the old launch; Task 14 names each file and line from the same search the first plan's pre-check used.
- Graph tokens for this run: `graph:unresolved` (the org_rulesets rows). The shell and markdown files are not indexed, so they were checked with Read and Grep.
