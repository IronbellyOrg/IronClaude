# Codegraph grounding: TASK-WF-issueSummary-20261203-092429

## Run state

- index_state: stale
- token: graph:stale
- reason: `pgrep -f 'codegraph\.js (init|index)'` still printed the init of this worktree (pid 3302544, `codegraph.js init --yes <worktree>`) after the 60 s wait, so `codegraph_status` was skipped as the readiness check requires
- checked_at: 2026-12-03T09:26:48Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881
- access: none (floor in use: Grep, Read, Bash read-only)
- SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset

## Resolved symbols

Read directly from `scripts/worktree_cleanup.py` on this branch (Read of the live ranges):

- `BUILD_OUTPUT_NAMES`, `BUILD_OUTPUT_PATHS` (module constants near the top), `LocalState`, `_is_generated_copy`, `classify_status`
- `scan_processes`, `ProcScan`, `processes_inside`
- `RuleInputs`, `Decision`, `_has_dev_files`, `saved_copy_cell`, `_rule1` to `_rule8`, `decide`
- `ArchiveResult`, `check_save_paths`, `_write_archive`, `archive_members`, `folder_name`, `_manifest`, `archive_worktree`
- `RemovalResult`, `remove_worktree`, `_apply_removal`, `assess`, `_one_worktree`, `_run_verb`, `parse_args`
- `Runner.check_allowed`, `_GIT_READ_SHAPES`, `_check_git`, `_check_git_evidence`
- Command file `src/superclaude/commands/worktrees.md`; coordinator route `docs/designs/issue-closeout-coordinator-route.md` (D4) and the Post-merge finish bullet of `src/superclaude/core/WORKER-CONTRACT.md`

## Dependents

Grep (floor) counts of the touched names, over `scripts`, `tests` and `src` Python files:

- `scripts/worktree_cleanup.py`: 36 hits
- `tests/worktree_cleanup/test_facts.py`: 22, `test_rules.py`: 12, `test_archive.py`: 7, `test_git_facts.py`: 5, `test_verbs.py`: 2, `test_removal.py`: 1
- `src/superclaude/cli/estimate/transcripts.py`, `tests/swarm/*`: the hits there are the unrelated word `manifest`/`folder_name`-style names, not this script
- Tests that pin text of the command file: `tests/commands/test_worktrees_command.py` (the `--apply` and coordinator sections)

## Pre-check

Floor (Grep and Read), read-only. Files named by the plan that exist: `scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md`, `docs/user-guide/commands.md`, `tests/commands/test_worktrees_command.py`, `tests/worktree_cleanup/{conftest,test_facts,test_rules,test_archive,test_removal,test_runner,test_verbs,test_pipeline,test_safety}.py`. Symbols named by the plan that resolve: `classify_status`, `BUILD_OUTPUT_PATHS`, `LocalState`, `scan_processes`, `ProcScan`, `processes_inside`, `RuleInputs`, `_rule2`, `_rule3`, `_rule5`, `_rule6`, `decide`, `table_row`, `archive_worktree`, `folder_name`, `_manifest`, `check_save_paths`, `_write_archive`, `archive_members`, `remove_worktree`, `_apply_removal`, `_one_worktree`, `assess`, `parse_args`, `Runner.check_allowed`, `_GIT_READ_SHAPES`. Existing test names the plan cites resolve in `test_facts.py`, `test_archive.py`. New symbols the plan creates (not yet present): `parse_reason`, `save_unshared_work`, `ProcScan.unreadable`, `RuleInputs.reason`.
Dependents not named by a task: `render_json` and `_summarize` (named in Task 4 and Task 8 bodies only as callers), `tests/worktree_cleanup/test_automation_definition.py` (reads the automation text, not the script behavior), `scripts/worktree_cleanup_orca_automation.md` (daily automation, out of scope). Unverified: how often the unreadable process entry blocks a removal (the source says UNVERIFIED), and which command-line fact identifies an unreadable process (Task 2 uses `cmdline` with a recorded shortcut).
