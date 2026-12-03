# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 4976 files, 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-03T15:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1154
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1154
- access: mcp (status only used)
- tokens: graph:unresolved (status reports 235050 references pending from an interrupted index run, so caller edges can be missing)
- The change touches Markdown policy text and one Python test file; every target is a prose rule, not a code symbol. Grep, Glob and Read did all lookups (the floor). Nothing here changes a status or fails the gate.

## Resolved symbols

- src/superclaude/core/WORKER-CONTRACT.md: WC-9 (section 2), WC-17 (section 3), definitions "Governed work agent" and "Never-as-worker list" (section 1), "Git and GitHub ownership" (section 4), "Issue pipeline duties" (section 4), section 5 brief template.
- src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md, pull-request.md, chain.md, merge-gate.md (scaffolding refs of 8 lines each).
- src/superclaude/core/HOW-WE-WORK.md "Orca coordination" bullets; mirror plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md (byte-identical now).
- tests/skills/test_worker_contract.py: RULE_PHRASES entries full-submit-exception-*, never-as-worker; test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline; helper _ownership().
- tests/skills/test_coordinator_protocol.py: check_refs (25-line cap, "Scaffolding", issue number, no git or gh write verb, no "publish"), check_text_rules.

## Dependents

- Pinned by tests/skills/test_worker_contract.py and so must stay word for word or be updated in the same task: the never-as-worker sentence, the three full-submit exception phrases, the Full Submit paragraph of "Git and GitHub ownership" (including "types the run line, and never the coordinator."), "executor-invented approval".
- Pinned by tests/issue_pipeline/test_brief.py and section 5 of the contract: the brief line "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run." Not changed by this plan.
- HOW-WE-WORK.md dependents: tests/core/test_how_we_work_worktree_policy.py, tests/core/test_how_we_work_routing_table.py, tests/commands/test_routing_plugin_parity.py, tests/cli/test_how_we_work_install.py, tests/recommend/test_routing_refresh.py.
- Ref limits: tests/skills/test_coordinator_protocol.py WRITE_VERB_RE forbids the words "git push", "git commit", "git add", "gh pr" inside a ref; REF_FORBIDDEN forbids "publish".

## Pre-check

Checked with Glob, Grep and Read. All 7 tasks name files that exist (the six test files and src/superclaude/core/CLAUDE.md), the two anchors of Task 1 (`### Git and GitHub ownership`, `### Reading a result before anything depends on it`) exist, and `RULE_PHRASES`, `full-submit-exception-wc9` and `_ownership` resolve in tests/skills/test_worker_contract.py. No dependent of the touched text is missing from a task. `Owner standing orders` does not exist yet (expected, Task 1 creates it). Count: 7 tasks, 0 unresolved.
