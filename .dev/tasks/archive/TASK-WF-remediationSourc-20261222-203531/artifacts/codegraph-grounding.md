# Codegraph grounding (Wave 1 to Wave 4 of /sc:workflow, regenerated plan)

## Run state

- index_state: fresh (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed", 5795 files, latest file indexed 2026-12-22T20:33:53Z; no init or index process was running at 2026-12-22T19:44:40Z, checked again by the status call)
- checked_at: 2026-12-22T20:36:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
- access: mcp (search, callers); tokens: none. This is the readiness check of the regeneration run (Waves 0 to 3 once more); the first plan's check is in the archived package's artifacts and was `stale`.
- impact report used as input: .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/impact/impact.md

## Resolved symbols

| symbol | file:line |
|---|---|
| `_Stop` | src/superclaude/cli/asks/decision_commands.py:408 |
| `_owner_record` | src/superclaude/cli/asks/decision_commands.py:422-478 |
| `_closing_event` | src/superclaude/cli/asks/decision_commands.py:507 |
| `_answer` | src/superclaude/cli/asks/decision_commands.py:575 (shared owner check 605-608; gate 680-683) |
| `_read_world` | src/superclaude/cli/asks/decision_commands.py:159 (codegraph_search; callers `_answer`, `_build` at 253, `_decided` at 835) |
| `answer_command` | src/superclaude/cli/asks/decision_commands.py:719-744 |
| `_labels` | src/superclaude/cli/asks/decision_ingest.py:409 (codegraph_search; takes the `options` list) |
| `selection_answer` | src/superclaude/cli/asks/decision_ingest.py:465 |
| `_settle` | src/superclaude/cli/asks/decision_ingest.py:586 |
| `MACHINE_PREFIXES` | src/superclaude/cli/asks/decision_match.py:29 |
| `refuse_machine_record` | src/superclaude/cli/asks/decision_match.py:105 |
| `bind_codes` | src/superclaude/cli/asks/decision_match.py:135 |
| `_is_human_reply`, `_text_of`, sweep `MACHINE_PREFIXES` | src/superclaude/cli/sweep/asks.py:83, 75, 39 |
| `format_body` | src/superclaude/cli/asks/relay.py:424 (relay id line at 435) |
| `AnswerWorld` fixture | tests/asks/test_decision_matching.py:958-1063 |
| pinned refusal tests | tests/asks/test_decision_matching.py:1112, 1265-1267, 1270-1280; tests/asks/test_decision_authority.py:1685; closing-site static tests at 274 and 345-363 |

## Dependents

- `_answer`: `answer_command` (decision_commands.py:719-744); transitive: src/superclaude/cli/asks/commands.py (by import).
- `_Stop`: raised in `_answer`, `_owner_record` (and its inner `refuse`), `_stop_for`, `_read_answer_file`, `_decided`, `_damage`, all in decision_commands.py: the optional `extra` field must leave every other stop byte-identical (Task 3).
- `_read_world`: `_answer`, `_build`, `_decided` (callers confirmed by codegraph_callers; call sites not re-read, so these are dependents, not call sites): the replay in Task 3 reads every registered worktree source through it.
- `refuse_machine_record` and `MACHINE_PREFIXES` (decision_match.py): `_answer`, `_settle` and `settle_records` in decision_ingest.py:586 and 560, 8 direct tests in tests/asks/test_decision_matching.py, and by import test_asks.py, test_decision_authority.py, test_decision_cursor.py, test_decision_rollup.py, test_module_relay.py, test_decision_consumers.py, module.py, relay.py (Task 1 and Task 4 name them); outside tests/asks: tests/sweep/test_asks.py:2489-2497 and tests/engine/test_import_boundaries.py:38 (Task 6 runs the whole suite).
- `_owner_record`: `_answer` only; not edited.

## Pre-check (advisory; Wave 4, read-only)

- Every file named by a task exists and is tracked (the first plan's check covered all of them; the one new file named, `./artifacts/t6-regression.log`, is a package artifact the executor writes).
- Every symbol named by a task resolves (table above). Not re-read since the first plan: the line citations of the first plan that the independent validator verified (65 location citations, 0 dropped, two wrong-line pointers corrected in this plan: `_read_world` and `_labels`).
- Dependents of touched symbols that no task named at the first draft: the tests outside tests/asks (sweep prefix tuple, import boundaries) are now named in Task 6; no other gap found.
- Not checked: the two live ledger and transcript files are outside this worktree (Coordinator checkout); Task 3 reads them only to make copies.
