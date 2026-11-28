# Codegraph grounding

## Run state
index_state: fresh; access: mcp; checked_at: 2026-11-28T21:31:04Z; worktree_root/projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-901. MCP reports 4401 files, 0 pending changes. No init/index process was running. Markdown is outside the graph; its direct Read is the authority.

## Resolved symbols
Read the worker contract's WC-6, liveness state table, ladder, input veto and restart budget. Graph outlined tests/skills/test_worker_contract.py; direct Reads confirmed _contract, _check_rule, RULE_PHRASES, test_contract_states_rule and test_rule_check_fails_when_rule_removed. Reuse their data-driven positive/removal checks rather than adding a runtime classifier. Existing proxy source and #392 evidence are inspection-only context.

## Dependents
_check_rule callers shown/total 2/2: test_contract_states_rule and test_rule_check_fails_when_rule_removed, both call-site-verified by Read/Grep. Impact depth 1 returns only those two tests plus the helper. Production consumes the Markdown instruction, not the test helper; installed path remains ~/.claude/WORKER-CONTRACT.md through the unchanged installer. Grep found no other active S0-S11/S11/L2 table in distributable Markdown, and Glob found no plugin worker-contract copy. Observer, sweep, proxy, issue-pipeline and installer need no code/config/export changes. Future #793 owns its playbook reference.

## Pre-check
Two tasks, two canonical delivery files, all paths and named test symbols exist. Task 1 owns the contract, Task 2 owns its tests; no unmapped changed-symbol dependent. Source acceptance coverage: error-plus-idle evidence, failover veto, timing, wording, one cap, exhaustion, protected sessions, same-brief continuation and read-only observer boundary all appear in Task 1 and are pinned in Task 2. Live recovery remains unverified and is not an acceptance claim.
