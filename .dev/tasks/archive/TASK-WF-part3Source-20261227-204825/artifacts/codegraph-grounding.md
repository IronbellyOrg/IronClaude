# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-27T20:48:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1774
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1774
access: mcp (status tool); lookups below were done with Grep and Read

## Resolved symbols

- _expected_result: src/superclaude/pr_submit/contract_setup/candidate.py, called at candidate.py:106
- _entry_has_findings, _thread_findings, _selection: src/superclaude/pr_submit/classifier.py:223, 355, 460
- _stale_blockers, _validation_result: src/superclaude/pr_submit/contract_setup/diagnosis.py:334, 321
- validate_candidate checks: src/superclaude/pr_submit/contract_setup/validation.py:150-225
- write_report, _ensure_report_destination, _atomic_write_text: src/superclaude/pr_submit/contract_setup/writer.py:32, 108, 176

## Dependents

- write_report: src/superclaude/cli/reflect/commands.py:136, tests/pr_submit/test_contract_setup_writer.py:111, 229, 248
- expected_classifier_result: validation.py:76, lockgate.py:132, commands.py:134
- severity_path_recorded: tests/pr_submit/test_contract_setup_validation.py:150

## Pre-check

3 tasks: named files exist, symbols resolve, listed dependents are real; 0 unnamed dependents found.
