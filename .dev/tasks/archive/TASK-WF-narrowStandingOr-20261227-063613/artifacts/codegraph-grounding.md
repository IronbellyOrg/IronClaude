# Codegraph grounding

## Run state

index_state: error
access: mcp
checked_at: 2026-12-27T06:36:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1170
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1170
tokens: graph:parse_failed (the status call could not measure changes since the index)

The changed files are Markdown and test pins; Grep and Read on origin/integration served every lookup.

## Resolved symbols

src/superclaude/core/WORKER-CONTRACT.md lines 68 and 338; src/superclaude/skills/sc-coordinator-protocol/SKILL.md line 62; src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md lines 5 and 8; docs/designs/issue-watcher-chain-map.md line 141.

## Dependents

tests/skills/test_worker_contract.py STANDING_ORDERS (line 5527, O1 limit at line 5535); tests/skills/test_coordinator_protocol.py lines 531 and 557; tests/skills/test_implement_unattended.py line 811 (pins the unchanged opening words).

## Pre-check

2 tasks checked against origin/integration: every file named exists and every quoted text to replace appears exactly once; the dependents are the three test pins named above; no task misses a place that states the order in src, docs, tests or plugins.
