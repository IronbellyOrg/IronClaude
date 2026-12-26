# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-25T03:43Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1758
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1758
- access: mcp
- tokens: graph:unresolved (status reports 11747 references pending from an interrupted index run, so caller edges may be missing; callers and dependents below were found with Grep and confirmed with Read)

## Resolved symbols

| Symbol or file | Where | How confirmed |
|---|---|---|
| `_bash_answers` | `src/superclaude/cli/sweep/asks.py:507-632` | Read |
| tool-use branch (asks, resumes and checks are recorded) | `src/superclaude/cli/sweep/asks.py:587-609` | Read |
| waiting list saved on the background result | `src/superclaude/cli/sweep/asks.py:624-630` (`started[tid] = set(waiting)` at line 627) | Read |
| late result judged with the saved list | `src/superclaude/cli/sweep/asks.py:614-623` (`judge(..., started[source])` at line 620) | Read |
| `judge`, late-reply rule | `src/superclaude/cli/sweep/asks.py:549-577` | Read |
| `_BACKGROUND` | `src/superclaude/cli/sweep/asks.py:382` | Grep |
| test helpers `_sent`, `_job`, `_notice_of`, `_reads`, `_finished`, `_says`, `_bash`, `_open` | `tests/sweep/test_asks.py:169,471-495,2788-2816` | Read |
| constants `CHECK`, `BACKGROUND`, `MOVED`, `RECEIPT`, `REPLY`, `ORCA_ASK` | `tests/sweep/test_asks.py:179,452-464` | Read |
| existing late-reply test (newer ask sent after the background result) | `tests/sweep/test_asks.py:2911-2916` | Read |
| doubtful late results keep the ask open | `tests/sweep/test_asks.py:2864-2901` | Read |
| `_settled_by` | `src/superclaude/cli/asks/decision_ingest.py:942-945` | Read |
| consumer test helpers `tm.uses`, `tm.returns`, `tape_path`, `put`, `tick` | `tests/asks/test_decision_matching.py:664,691`; `tests/asks/test_decision_cursor.py:1236-1260` | Read |

## Dependents

Grep for `_bash_answers` over `src/` (2 call sites, 2 of 2 shown):

| Dependent | Call site | Confirmed |
|---|---|---|
| `_dispatch_all` | `src/superclaude/cli/sweep/asks.py:643` | Read: calls `_bash_answers(records)` |
| `_settled_by` | `src/superclaude/cli/asks/decision_ingest.py:945` | Read: calls `_bash_answers(records).get(ask.tool_use_id)` |

`started` is a local of `_bash_answers`; no other module reads it.

## Pre-check

Done with Grep and Read (no new readiness check).

- Files named by tasks: 3 of 3 exist (`src/superclaude/cli/sweep/asks.py`, `tests/sweep/test_asks.py`, `tests/asks/test_decision_cursor.py`).
- Symbols named by tasks: all resolve (`_bash_answers`, `_BACKGROUND`, `started`, `waiting`, `judge`, the test helpers and constants, and the five existing tests the plan names).
- Dependents of `_bash_answers`: 2 of 2 named in Task 2 (`_dispatch_all`, `_settled_by`). No dependent is left unnamed.

