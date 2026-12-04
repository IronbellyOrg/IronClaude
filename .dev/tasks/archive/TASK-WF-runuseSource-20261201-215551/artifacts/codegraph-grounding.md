# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed; 4705 files)
- checked_at: 2026-12-01T21:56:08Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
- access: mcp

## Resolved symbols

The source names files, not code symbols. Resolved by Read, Grep and `codegraph_search`:

- src/superclaude/core/WORKER-CONTRACT.md: heading `### Run rule` (line 87); second-Run sentence at line 94.
- tests/skills/test_worker_contract.py: `RULE_PHRASES["run-rule"]` (line 603), `CONTRACT_PATH`, `_check_rule`, `test_contract_states_rule`.
- docs/developer-guide/: README.md, documentation-index.md, release-procedure.md, review-severity-rule.md exist; orca-run-use-test.md and orca-run-use-test-result.md do not exist yet (new files).
- Orca CLI help read on 2026-12-01 (read-only): `orca orchestration run-create|run-use|run-current|run-list|check`, `orca serve`, `orca status`.

## Dependents

- tests/skills/test_worker_contract.py reads WORKER-CONTRACT.md; the plan does not edit either.
- tests/docs/test_release_procedure.py and tests/docs/test_branch_protection_rulesets.py read files under docs/developer-guide/; Task 6 must keep them passing (not yet confirmed whether they pin README.md or documentation-index.md).
- New files have no dependents.

## Pre-check

Checked 2026-12-01 by Read and Grep (codegraph rows were leads only). Files named by the tasks exist (WORKER-CONTRACT.md `### Run rule` line 87; test_worker_contract.py; the docs/developer-guide index files). Dependent found that no task named: tests/org_rulesets/test_page.py reads documentation-index.md (INDEX, line 154); Task 6 now names it. The two new docs and the new test file are new and have no dependents yet.
