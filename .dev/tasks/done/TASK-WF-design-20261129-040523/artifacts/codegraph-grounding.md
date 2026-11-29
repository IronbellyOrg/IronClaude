# Codegraph grounding (plan TASK-WF-design-20261129-040523)

## Run state

- index_state: fresh (`codegraph_status`: 4359 files, changes since index 0 added, 0 modified, 0 removed)
- checked_at: 2026-11-29T04:05:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698
- access: mcp (lookup tools listed)
- tokens: none. `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset.
- note: `codegraph_files` was not called; Glob did the existence checks. One Bash existence check was refused by the launch-level guard (path names matched its text rules), so Glob was used instead.

## Resolved symbols

- `release` (function, `src/superclaude/cli/issue_pipeline/release.py:38`), `_real_dir` (`release.py:34`), `ReleaseError` (`release.py:22`): read in this and the design run.
- `record_show` (`src/superclaude/cli/issue_pipeline/approval_record.py:374`), `_Guard`/`_locked` (`:101-123`), `ApprovalError` (`:49`): read.
- `_is_allowed_actor` (`stage_predicates.py:130`), `_label_channel` (`:145`), `_comment_channel` (`:192`), `evaluate` (`:247`), `STAGE` (`:45`): read.
- `release_worker_command` (`cli.py:201-215`), `_load_stage_inputs` (`cli.py:266-276`), `_stage_status` (`cli.py:314`), decorators `_DIR` `_ISSUE` `_STAGE` `_PLAN_HASH` (`cli.py:49-54`): read.
- `validate_approvers` (`src/superclaude/cli/issue_watch/cycle.py:323`) and the `approval_excluded_ids` Config field (`cycle.py:111`): read.
- `_real_dir` also exists twice in `remediate.py` (src and plugins copies, `:126`); unrelated to this plan.

## Dependents

- `release()`: callers `release_worker_command` (`cli.py:209-212`), `tests/hooks/test_launch_level_guard_worker.py:248` (the test calls it at `:254`), six tests in `tests/issue_pipeline/test_release.py` (`:25`, `:33`, `:40`, `:46`, `:53`, `:61`). Graph shown 8 of 8; each confirmed by Read in the design run.
- `_is_allowed_actor`: callers `_label_channel` (`:145`) and `_comment_channel` (`:192`). Graph shown 2 of 2.
- `_label_channel` and `_comment_channel`: one caller each, `evaluate` (`stage_predicates.py:247`). Graph shown 1 of 1 each.
- `_load_stage_inputs`: one caller, `stage_status_command` (`cli.py:450`). The test helper `invoke` in `tests/issue_pipeline/test_stage_status.py:298-302` replaces it with a lambda, so a parity test must call the real function and cannot go through `invoke`.
- `evaluate`: `cli._stage_status`, `stage_status_command` and the tests in `tests/issue_pipeline/test_stage_predicates.py` (graph impact: 36 symbols).
- No test calls `_is_allowed_actor`, `_label_channel` or `_comment_channel` directly (Grep over `tests/`).

## Pre-check

- Files named by the plan that exist: `release.py`, `cli.py`, `stage_predicates.py`, `approval_record.py`, `tests/issue_pipeline/test_release.py`, `test_stage_predicates.py`, `test_stage_status.py`, `tests/hooks/test_launch_level_guard_worker.py`, `docs/designs/issue-pipeline-fu1.md`, `issue-pipeline-guard-g2.md`, `issue-pipeline-guard-g2-no-to.md`, `sc-issue-launch-level-hook.md`, `issue-watcher.md`, `docs/user-guide/cli-groups.md`.
- Files the plan creates: `tests/issue_pipeline/test_release_docs.py`, `.dev/issues/698/decision-record.md`.
- Not read in this run: `docs/designs/sc-issue-launch-level-hook.md:174` (a task rereads it first).
- Dependents no task would otherwise name: none found. The `stage-status` closed vocabulary (`VOCAB` in `test_stage_status.py`) is unchanged because no new reason word is added.
