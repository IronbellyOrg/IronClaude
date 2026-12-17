# Codegraph grounding (sc:workflow, issue 771 settlement plan)

## Run state

- index_state: fresh (`codegraph_status` 2026-12-04: 0 added, 0 modified, 0 removed since the index; 5124 files)
- checked_at: 2026-12-04T17:06:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
- access: mcp; `codegraph --version` 1.6.2 equals the guide pin 1.6.2; `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset; no init or index running
- tokens: none for the Python test file; the contract and design documents are Markdown and are not indexed (floor: Read and Grep)

## Resolved symbols

- `_post_merge_block` (function) in `tests/skills/test_worker_contract.py` line 5225, found by `codegraph_callers`; `_PM_ORDER` line 5239, `_PM_PHRASES` line 5248, `_PM_MUTATIONS` line 5413, `_PM_WALKTHROUGH` line 5475 found by Grep and Read of the file.
- `src/superclaude/core/WORKER-CONTRACT.md`: line 446 "Post-merge finish" intro, line 451 "Cleanup" sub-bullet, line 457 "Never:" bullet (Read this run). Markdown, not indexed.
- `src/superclaude/commands/closeout.md` line 76 and `src/superclaude/skills/sc-closeout-protocol/SKILL.md` line 120 hold "Release, stop, abandon or message a worker or its Dispatch." (Grep this run). These are owned by issue 1209 and are not changed by this plan.

## Dependents

- Callers of `_post_merge_block` (`codegraph_callers`, 6 of 6 shown): `test_post_merge_mutations_fail` (5469), `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task` (5358), `test_both_commands_stay_on_the_never_as_worker_list` (5403), `test_post_merge_finish_states_every_rule` (5337), `test_walkthrough_cases_are_covered_by_phrases` (5526), `test_post_merge_phrase_deletion_is_detected` (5346). These are dependents (definition lines), so tasks name them as tests that must keep passing, not as call sites.
- Other readers of the contract named by the design: `tests/commands/test_worktrees_command.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_issue_handoff_agreement.py` (and 12 more files in the design's section 9 regression set).

## Pre-check

Run 2026-12-04, read-only (Read, Grep, `ls`; no new readiness check):
- Files named by the tasks all exist: the contract, `tests/skills/test_worker_contract.py`, `docs/designs/issue-closeout-coordinator-route.md`, `tests/commands/test_worktrees_command.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_issue_handoff_agreement.py`, `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`.
- Symbols resolve: `_PM_ORDER` 5239, `_PM_PHRASES` 5248, `_PM_MUTATIONS` 5413, `_PM_WALKTHROUGH` 5475, six callers of `_post_merge_block`.
- Contract anchors: lines 446, 451, 457 as read; the standing orders are O1 to O8 at lines 309 to 316, so O9 is the next free number (fixed in Task 3 after this check showed the first draft pointed at lines 312 and 313).
- Dependents no task names: any test that lists the standing orders O1 to O8 by number was not found by Grep; Task 3 runs the contract-reading test files to catch one.
- Not checked: whether the 12 other contract-reading test files of the design's section 9 regression set pass; the plan names three, the executor runs the rest.
