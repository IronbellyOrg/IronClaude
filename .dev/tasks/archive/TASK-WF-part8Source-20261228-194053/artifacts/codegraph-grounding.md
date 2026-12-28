# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-28T19:34:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1774
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774

## Resolved symbols

Read from the files (Grep and Read, then cited by line):

- `DetectionContract.load`, `_read`, `for_arming`: `src/superclaude/pr_submit/detection.py:205-258`
- `_local_override_path`, `_LOCAL_OVERRIDE_REL`: `src/superclaude/pr_submit/detection.py:40-64`
- `diagnose`, `declined_by_user`, `_override_path_for`: `src/superclaude/pr_submit/contract_setup/diagnosis.py:63-264`
- `contract_status`: `src/superclaude/cli/reflect/commands.py:82-145`

## Dependents

- `_local_override_path`: `diagnosis.py` imports and calls it.
- `diagnose`: `contract_status` at `commands.py:114` and `:138`.
- `for_arming` in tests: `test_detection_contract.py`, `test_contract_setup_pr_submit_integration.py`,
  `test_cosmos_poll.py`, `test_severity_router.py`; in prose: `SKILL.md:356`, `commands/pr-submit.md:108`,
  `refs/detection-contract.md`.

## Git behaviour observed (git 2.47.3, throwaway repositories)

Listed in `../source.md`, Required behaviour item 2.

## Pre-check

3 tasks: named files exist, symbols resolve at the cited lines, the test file the first review found is now listed.
