## Run state
- index_state: fresh
- checked_at: 2026-12-27T16:34Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776
- access: mcp
- note: status reports unresolved references from an interrupted index run, so caller lists may be short; callers below were checked with Grep.

## Resolved symbols
- pytest_configure, pytest_runtest_setup, pytest_collection_modifyitems: src/superclaude/pytest_plugin.py
- SelfCheckProtocol._check_tests_passing: src/superclaude/pm_agent/self_check.py
- ConfidenceChecker.assess: src/superclaude/pm_agent/confidence.py
- version file: src/superclaude/__version__.py

## Dependents
- _check_tests_passing: called by SelfCheckProtocol.validate; tests/unit/test_self_check.py; tests/integration/test_pytest_plugin.py (graph:unresolved, confirmed by Grep and Read)
- plugin hooks: called by pytest through the pytest11 entry point; tests/unit/test_confidence.py marker test
- __version__.py: no reference found outside .dev and .claude-audit

## Pre-check
- Tasks checked: 5. Named files and symbols exist; no touched symbol has a dependent that no task names.
