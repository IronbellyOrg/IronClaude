# Codegraph grounding (workflow run for the three-channel addendum)

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-08T00:54:50Z (status answer: changes since index 0 added, 0 modified, 0 removed; 5249 files)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1223
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1223
- tokens: none. The files this plan changes are Markdown (not indexed) and Python tests; the floor (Grep, Read) decided every question below.

## Resolved symbols

No code symbol is changed. Files the source names, checked with Grep and Read on the checkout at HEAD 9f048cc63 (the merge commit):

- src/superclaude/core/WORKER-CONTRACT.md: line 59 (Ruling halt bullet), lines 60-65 (WC-3 definition block: definition, Scope, What never counts, Timing, Recording, executor-invented approval bullet), line 67 (WC-17), line 453 (Plan approval bullet), line 471 (Never bullet).
- src/superclaude/skills/sc-implement-protocol/refs/qa.md and plugins/superclaude/skills/sc-implement-protocol/refs/qa.md (byte-identical): line 217 (accepted-minor table cell), line 248 (Halt table row), line 254 (Ruling paragraph), line 256 (recording paragraph).
- src/superclaude/skills/sc-implement-protocol/SKILL.md and its plugin mirror: line 42 (E-NO-RULING row).
- src/superclaude/skills/sc-implement-protocol/refs/ledger.md and its plugin mirror: line 68 (Ruling line text), lines 196-205 (examples).
- src/superclaude/core/HOW-WE-WORK.md and plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md: line 114.
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: lines 720, 725, 2207.

## Dependents (tests and records that pin the sentences the plan changes)

- tests/skills/test_confirmation_channels.py: CHANNELS, SCOPE, NEVER_COUNTS, TIMING constants (lines 20-44), `missing_from_contract`, `test_the_checker_fails_when_a_required_piece_is_removed`, `test_qa_points_to_the_definition_and_names_both_channels`, `test_no_rule_text_lets_a_coordinator_relay_count` (RELAY regex line 47), the merge-added Ruling-paragraph test.
- tests/skills/test_worker_contract.py: `test_owner_records_are_given_in_chat_and_recorded_by_the_agent` (pins "one of these two channels", "records without one of these two channels"), `test_the_older_rules_carry_the_standing_order_reconciliations` (WC-17 source sentence), `test_issue_pipeline_duties_keep_production_confirmation_additions` (Plan approval and Never bullets).
- tests/skills/test_task_workspace_lifecycle.py: `test_session_confirmation_contract_and_documented_ruling` pins "a chat message in the current conversation, or a dashboard response" and "a clear confirmation through either channel is sufficient" in qa.md.
- tests/skills/test_implement_severity_static.py: allow-list of ledger.md lines (entries at lines 326-337 for the dashboard Ruling example); a new ledger example line needs its own entry.
- Out of scope, checked and left alone: WORKER-CONTRACT.md `[ASK-RELAY]` lines (about 137-174), which relay a worker's ask to the person; S14 terminal-ask rule and the standing orders O1-O9 (lines 314-328); HOW-WE-WORK.md line 382 "relay" (about screens).

## Pre-check

Run with Grep and Read (no new readiness check). Result: 14 of 14 named files exist; every sentence the plan quotes exists once at the stated place (the definition block lines 59-65, WC-17 line 67, Plan approval line 453, qa.md lines 217, 248, 254, 256, ledger.md line 68, HOW-WE-WORK.md line 114, severity-static allow-list entry, lifecycle pins at lines 344 and 347); "one of these two channels" occurs twice in WORKER-CONTRACT.md (lines 60 and 65), both covered by Task 1. Dependents that no task names: none that state the confirmation rule. Two other files contain the words "the two channels" and are about something else, so they are left alone: docs/designs/issue-pipeline-fu1.md line 62 (the label channel and the comment channel of plan approval) and src/superclaude/cli/issue_pipeline/cli.py line 674 (approval on neither channel). src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md matched an earlier broad count but holds no statement of the rule.
