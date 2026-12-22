# Codegraph grounding

## Run state

- index_state: stale (codegraph_status reported 6396 unresolved references from an interrupted index run); token graph:stale
- checked_at: 2026-12-20T23:46:09Z (the readiness check of the troubleshoot run that wrote the source; the same worktree, no change to the index since)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1080
- access: mcp; lookups used only as leads, every site confirmed with Read or Grep

## Resolved symbols

- merge_related_issues.py: _rebuilt_row (97-105), merge (112-173), main (176-197), constants QUOTED (55), HEADER (48), NONE_ROW (52)
- tests: test_the_kinds_that_reach_the_issue_keep_their_two_quotes (tests/skills/test_issue_build_shortlist.py:277), read_related (tests/skills/test_issue_create_kinds.py:150), settle (:180), decide (:200), the pipeline test (:692)

## Dependents

- _rebuilt_row: called by merge at merge_related_issues.py:140 (call site read)
- merge: called by main at merge_related_issues.py:190 (call site read); called by tests through importlib (not in the graph, found with Grep)
- the joined file: read by the agents issue-worker-t1, issue-worker-t2 and issue-worker-t3 (agent files lines 22-24 and 24)

## Pre-check

All 14 files the plan names exist (checked with test -e); the symbols above resolve; the dependents are the ones the tasks list. Dependents not named by a task: none found. graph notes: graph:stale, graph:empty (no test callers in the graph).
