# Codegraph grounding (Wave 1 to Wave 4 of /sc:workflow)

## Run state

- index_state: stale (a codegraph init/index process id was printed by pgrep at 2026-12-22T19:19:35Z; an earlier `codegraph_status` read at 2026-12-22T18:29:08Z reported 5779 files, 0 changes, and "261960 references from an interrupted index run")
- checked_at: 2026-12-22T19:19:35Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1628
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1628
- access: mcp (callers and impact tools used earlier as leads by `/sc:impact`); for this plan the permanent floor (Grep, Glob, Read) is the evidence; token `graph:stale`
- impact report used as input: .dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/impact/impact.md

## Resolved symbols (Grep for the definition, then Read of the range)

| symbol | file:line |
|---|---|
| `_Stop` | src/superclaude/cli/asks/decision_commands.py:408 |
| `_owner_record` | src/superclaude/cli/asks/decision_commands.py:422-478 |
| `_closing_event` | src/superclaude/cli/asks/decision_commands.py:507 |
| `_answer` | src/superclaude/cli/asks/decision_commands.py:575 (gate at 680-683) |
| `answer_command` | src/superclaude/cli/asks/decision_commands.py:744 |
| `selection_answer` | src/superclaude/cli/asks/decision_ingest.py:465 |
| `MACHINE_PREFIXES` | src/superclaude/cli/asks/decision_match.py:29 |
| `refuse_machine_record` | src/superclaude/cli/asks/decision_match.py:105 |
| `bind_codes` | src/superclaude/cli/asks/decision_match.py:135 |
| `_is_human_reply`, `_text_of`, sweep `MACHINE_PREFIXES` | src/superclaude/cli/sweep/asks.py:83, 75, 39 |
| `format_body` | src/superclaude/cli/asks/relay.py:424 (relay id line at 435) |
| `AnswerWorld` fixture | tests/asks/test_decision_matching.py:960-1063 |
| pinned refusal tests | tests/asks/test_decision_matching.py:1112, 1264-1279; tests/asks/test_decision_authority.py:1685; closing-site static tests at 274 and 345-363 |

## Dependents

- `_answer`: `answer_command` (decision_commands.py:744); transitive: src/superclaude/cli/asks/commands.py (by import).
- `_Stop`: raised in `_answer`, `_owner_record` (and its inner `refuse`), `_stop_for`, `_read_answer_file`, `_decided`, `_damage`, all in decision_commands.py: an optional `extra` field must leave every other stop byte-identical (Task 3).
- `answer_command`: src/superclaude/cli/asks/commands.py (import); no code parses its JSON.
- `refuse_machine_record` and `MACHINE_PREFIXES` (decision_match.py): `_answer`, `_settle` and `settle_records` in decision_ingest.py:586 and 560, 8 direct tests in tests/asks/test_decision_matching.py, and by import test_asks.py, test_decision_authority.py, test_decision_cursor.py, test_decision_rollup.py, test_module_relay.py, test_decision_consumers.py, module.py, relay.py (Task 1 and Task 4 name them).
- `_owner_record`: `_answer` only; not edited.

## Pre-check (advisory; Wave 4, read-only)

- Every file named by a task exists and is tracked (git ls-files: merged-requirements.md, decision-ledger.md, WORKER-CONTRACT.md, watch.md, test_spec_examples.py, test_worker_contract.py, test_coordinator_protocol.py).
- Every symbol named by a task resolves (table above); `RULE_PHRASES` at tests/skills/test_worker_contract.py:25 and `MAX_REF_LINES = 25` at tests/skills/test_coordinator_protocol.py:26 were confirmed by the evidence validator.
- Dependents of touched symbols that no task named at first draft: the tick path consumers of the prefix tuple and the cursor, rollup and consumer tests; Task 4 now names them and runs the whole `tests/asks` directory. No other gap found.
- The docs targets (`merged-requirements.md:484`, `decision-ledger.md:108`) exist at those lines.
- Not checked: the two live ledger files are outside this worktree (Coordinator checkout); the plan's dry run (Task 3) reads them read-only.
