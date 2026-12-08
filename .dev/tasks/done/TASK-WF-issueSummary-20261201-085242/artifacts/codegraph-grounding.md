# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index); 187345 pending references from an interrupted index run, so caller edges may be incomplete
- checked_at: 2026-12-01T08:29Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-446
- token: graph:pending-refs. No codegraph lookup was needed: the change is Markdown wording plus a data-table test entry, so Grep and Read did the work.

## Resolved symbols

- src/superclaude/core/WORKER-CONTRACT.md WC-9 (heading line 42; the old index.lock sentence on line 46; the "last bullet of this rule" pointer on line 43)
- tests/skills/test_worker_contract.py: RULE_PHRASES["WC-9"] (line 124), _check_rule (line 891), test_contract_states_rule (line 1047), test_rule_check_fails_when_rule_removed (line 1276), _patched_copy (line 1207)
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: only index.lock mention on line 713

## Dependents

- Every RULE_PHRASES entry runs through the two parametrized tests above.
- WORKER-CONTRACT.md has no copy under plugins/ or .claude/.
- sc-git-protocol refs mention index.lock as their own refusal; out of scope.

## Pre-check

- Task files exist: 5 of 5. Symbols resolve: 5 of 5. Unnamed dependents: 0. Re-review of the repaired plan: B1 and B2 resolved.
