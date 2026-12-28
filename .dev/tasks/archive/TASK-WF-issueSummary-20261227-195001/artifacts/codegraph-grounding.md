# Grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-27T19:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776

## Resolved symbols

- reflexion.py: ReflexionPattern.__init__, record_error, _search_local_files, _create_mistake_doc
- confidence.py: _has_existing_patterns, _has_clear_path (definitions only)
- self_check.py: HALLUCINATION_RED_FLAGS (definition only)

## Dependents

- ReflexionPattern: src/superclaude/pytest_plugin.py (reflexion_pattern fixture, pytest_runtest_makereport); tests/unit/test_reflexion.py; tests/integration/test_pytest_plugin.py:225 asserts the fixture memory folder exists
- the three unused names: no reference outside their definitions (repository text search outside .dev)

## Pre-check

All files named by the tasks exist except none are new. Lookup behaviour is described in docs/user-guide/memory-system.md, docs/memory/README.md, docs/memory/pm_context.md, docs/mcp/mcp-integration-policy.md and docs/reference/pm-agent-autonomous-reflection.md.
