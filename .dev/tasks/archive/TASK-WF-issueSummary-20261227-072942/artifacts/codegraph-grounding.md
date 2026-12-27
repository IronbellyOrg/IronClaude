# Codegraph grounding

## Run state
index_state: stale; checked_at: 2026-12-27T07:14Z; worktree_root/projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1854; access: mcp; token: graph:stale (status reports unresolved references and unknown changes). Grep and Read used.

## Resolved symbols
redact(), sanitize(): src/superclaude/cli/evidence/secrets.py:211-242. CLI registration: src/superclaude/cli/main.py:640-644. Skill waves: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md (allowed-tools line 4, Wave 1 lines 138-208, Wave 3 lines 268-440). src/superclaude/cli/secret_scan.py is new.

## Dependents
SKILL.md is read by tests/commands/test_auggie_review_engine.py, test_auggie_review_revagent.py, test_auggie_review_remediation_chain.py, test_impact_command.py, tests/skills/test_codegraph_adoption.py, test_worker_contract.py. main.py gains one registration line. redact() is reused unchanged.

## Pre-check
5 tasks. Named existing files confirmed; new files: secret_scan.py, the new test file, the developer-guide document.
