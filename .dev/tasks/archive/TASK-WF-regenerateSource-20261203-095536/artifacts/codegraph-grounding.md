# Codegraph grounding: TASK-WF-regenerateSource-20261203-095536

## Run state

- index_state: stale (token graph:stale): the `codegraph init` of this worktree was still running when the readiness check ran for the first plan of this run; the check is not repeated (one per run), so the floor (Grep, Read) stays in use
- checked_at: 2026-12-03T09:26:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881
- access: none

## Resolved symbols

Same set as the first plan of this run (archived at `.dev/tasks/archive/TASK-WF-issueSummary-20261203-092429/artifacts/codegraph-grounding.md`), plus the lines the plan review read: `Runner.run` and `Runner._execute` (stdout decoded with `replace`), `Runner._env_for` (only `GIT_EXTERNAL_DIFF` removed), `archive_worktree` early returns, `remove_worktree` step 1 guard, `assess` save-state gate, `folder_name`, `_publish_pending_commits`, `ARCHIVE_SUBJECT_PREFIX`, `decide` (`after_unknown`), `_rule1` detached keep, `_rule6` nested checkout keep, `scan_processes` proc_root handling.

## Dependents

As in the archived grounding file; the review of the first plan added `tests/worktree_cleanup/test_safety.py` (`forbidden()` convention for the `rm` program), `tests/worktree_cleanup/test_pipeline.py` and `tests/worktree_cleanup/test_runner.py` as dependents of the allowlist change.

## Pre-check

Floor, read-only. Files named by the plan exist: `scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md`, `docs/user-guide/commands.md`, `tests/commands/test_worktrees_command.py`, `tests/worktree_cleanup/{conftest,test_facts,test_rules,test_archive,test_removal,test_runner,test_verbs,test_pipeline,test_safety}.py`. New symbols the plan creates (not yet present): `parse_reason`, `save_unshared_work`, `digest_of`, `OUTSIDE_HELPER_COMMANDS`, `ProcScan.unreadable`, `RuleInputs.reason`, `RuleInputs.reason_pr`. Unverified: how git behaves with `git apply --check --reverse` on a patch of a working tree, `git bundle` with `--not --remotes`, and `git worktree remove` on a dirty worktree; each is covered by a test on a real temporary repository in the plan.
