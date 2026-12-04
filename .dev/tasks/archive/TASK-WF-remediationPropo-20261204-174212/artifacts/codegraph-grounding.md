# Codegraph grounding (TASK-WF-remediationPropo-20261204-172720)

## Run state

- index_state: fresh (codegraph_status: 0 changes since index 2026-12-03T15:22:31Z)
- checked_at: 2026-12-04T17:27Z (Wave 1 step 0)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1147
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1147
- access: mcp
- graph tokens: none

## Resolved symbols

- remediate.py (src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py, 46 symbols): route (62-83), _cmd_route (96-105), _key_idx (224), mark (557-607), place (627-685), main (737).
- fsm.py (src/superclaude/pr_submit/fsm.py, 58 symbols): pr_target_ok (542), origin_ok (558), pr_head_ok (620).
- approval_record.py (src/superclaude/cli/issue_pipeline/approval_record.py): record_create, record_show, record_mark, _approval_path, _read_row, _write_row, init_dir.
- cli.py (src/superclaude/cli/issue_pipeline/cli.py): issue_pipeline_group, record_create_command, release_worker_command.
- Hook scripts: launch-level-guard.sh (version 3, TAMPER case at line 462), launch-level-pre-push.sh (version line 2).
- Rows are leads; each line number was read in the grounding pass of the source proposal and is re-read by the task that edits it.

## Dependents

- route: called only by _cmd_route; _cmd_route called only through main. mark and place are each called only through main (CLI lambdas).
- fsm.py: used by 31 files, mostly tests/pr_submit/*.
- issue_pipeline/cli.py: used by main.py and tests/issue_pipeline/*.
- Tests that pin the touched text: tests/skills/test_workflow_remediation.py, test_launch_prompt_handoff.py, test_issue_orca_worktree.py, test_worker_contract.py, tests/pr_submit/*, tests/hooks/test_launch_level_guard.py, tests/hooks/test_launch_level_pre_push*.py, tests/cli/test_install_hooks.py.

## Pre-check

(Filled in by the Wave 4 pre-check.)
