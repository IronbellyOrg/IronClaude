# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-27T19:18:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1774
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774
access: mcp (status tool); lookups below were done with Grep and Read

## Resolved symbols

- LockGate.evaluate: src/superclaude/pr_submit/contract_setup/lockgate.py:43-71 (calls _emission_shape_observed and _paths_resolve as module globals)
- diagnose: src/superclaude/pr_submit/contract_setup/diagnosis.py:63 (calls _resolve_optional_path at 134, _stale_blockers at 182)
- validate_candidate: src/superclaude/pr_submit/contract_setup/validation.py:68 (calls _negative_control_checks at 97)
- recovery.resume: src/superclaude/pr_submit/recovery.py:45; RunLog.rebuild_state: src/superclaude/pr_submit/run_log.py:168 (state comes from state_after)
- Wave 0 misroute sentence: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346

## Dependents

- HELPER_TEST_MAP is imported by tests/pr_submit/conftest.py.
- A search of tests/ for the five fixture names found no loader, only comments in test_detection_contract.py and test_loop_guard.py.
