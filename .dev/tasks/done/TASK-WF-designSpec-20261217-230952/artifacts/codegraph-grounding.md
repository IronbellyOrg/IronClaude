# Codegraph grounding (workflow run for issue 1298)

## Run state

- index_state: fresh
- checked_at: 2026-12-17T22:19:38Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
- access: mcp (`codegraph_status`, `codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_callees`, `codegraph_impact`, `codegraph_files` are listed)
- status answer: 5977 files, changes since index 0 added, 0 modified, 0 removed
- tokens: none (no `graph:*` degradation)

## Resolved symbols

Every row was located with codegraph in this run and the range was then Read before the plan names it (the design run read the same ranges the same day).

| Symbol | File | Line |
|---|---|---|
| `detect_asks` | `src/superclaude/cli/sweep/asks.py` | 338 |
| `_marker_lines` | `src/superclaude/cli/sweep/asks.py` | 88 |
| `_marker_asks` | `src/superclaude/cli/sweep/asks.py` | 111 |
| `_selection_asks` | `src/superclaude/cli/sweep/asks.py` | 152 |
| `_QUESTION_ARG` | `src/superclaude/cli/sweep/asks.py` | 213 |
| `_bash_questions` | `src/superclaude/cli/sweep/asks.py` | 250 |
| `_dispatch_asks` | `src/superclaude/cli/sweep/asks.py` | 275 |
| `is_copy` (inside `detect_asks`) | `src/superclaude/cli/sweep/asks.py` | 352 |
| `AskEvidence` | `src/superclaude/cli/sweep/models.py` | 213 |
| `CONSUMED_FIELDS` | `src/superclaude/cli/sweep/contract.py` | 24 |
| `payload_hash` | `src/superclaude/cli/asks/store.py` | 63 |
| `observe` | `src/superclaude/cli/asks/store.py` | 104 |
| `own_project_asks` | `src/superclaude/cli/asks/relay.py` | 166 |
| `format_body` | `src/superclaude/cli/asks/relay.py` | 330 |
| `asks_group` | `src/superclaude/cli/asks/commands.py` | 72 |
| `build_helper` | `src/superclaude/cli/pragmatic_helper.py` | 38 |
| `_FRESHNESS_SCRIPTS` | `src/superclaude/cli/install_hooks.py` | 42 |
| `ASKS_MAY_IMPORT` | `tests/engine/test_import_boundaries.py` | 27 |

Not indexed by codegraph (Grep and Read were used): the Markdown files (`pragmatic.md`, `WORKER-CONTRACT.md`, the templates), `hooks.json` and the shell hooks.

## Dependents

Rows come from `codegraph_callers` and `codegraph_impact`; a caller row is a definition line, so a task names these as dependents and never as confirmed call sites unless the call site is also stated.

- `detect_asks`: imported by `src/superclaude/cli/sweep/probes.py:32` and called there at `:951` (call site confirmed by Grep); test callers `tests/paid/test_harness.py`.
- `payload_hash`: called by `store.observe`; test caller `tests/lifecycle/conftest.py:484` (`seeded_ask`).
- `store.observe`: called by `relay._scan` (`src/superclaude/cli/asks/relay.py:379`) and by about 27 test callers, most in `tests/asks/test_asks.py`, one in `tests/paid/test_terminal_asks_real.py`.
- `AskEvidence` (impact, 22 symbols): built in `sweep/asks.py` (`_marker_asks`, `_selection_asks`, `_dispatch_asks`); test helpers `tests/sweep/test_classify.py:285` (`marker_ask`) and `tests/sweep/test_report.py:568` (`an_ask`); readers of its fields: `sweep/report.py:1037-1063`.
- `format_body`: one caller, `relay.send` (`src/superclaude/cli/asks/relay.py:478`).
- Imports of `superclaude.cli.sweep.asks` by tests: `tests/skills/test_turn_end_marker.py:22` (`MARKER`), `tests/sweep/test_asks.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_transcript_backward.py`.
- Import boundaries that constrain new code: `tests/engine/test_import_boundaries.py:27-41` (what `cli/asks` may import), `tests/sweep/test_classify.py:2384-2436` (what `classify.py` and `report.py` may import), `tests/engine/test_callsite_static.py` (argv literals in `cli/asks/*.py`).
- Exact key-set pin of `asks[]`: `tests/sweep/test_cli_contract.py:1034-1048`.

## Pre-check

Run after the plan passed the gate (read-only; no new readiness check):

- Files the tasks edit exist: all 28 existing paths of the allowed list were found on 2026-12-17 (Bash `test -f` and Glob); the seven new paths (`src/superclaude/cli/sweep/ask_format.py`, `src/superclaude/hooks/scripts/ask-format-check.sh`, `tests/commands/test_plain_language_rule.py`, `tests/cli/test_ask_format.py`, `tests/hooks/test_ask_format_check.py`, `tests/hooks/test_ask_format_check_registration.py`, `tests/sweep/fixtures/ask-format-coverage.jsonl`) do not exist yet.
- Symbols the tasks name resolve: every row of `## Resolved symbols` was located and its range read.
- Listed dependents are real: Task 16 names `tests/sweep/test_classify.py:285` and `tests/sweep/test_report.py:568`; Task 19 names `probes.py:951`; Task 21 names `relay.send` and the `store.observe` test callers.
- Dependents of touched symbols that no task names explicitly: `tests/sweep/test_transcript_backward.py` and `tests/sweep/test_probes_allowlist.py` import `superclaude.cli.sweep.asks` (Tasks 16 to 19 run `tests/sweep/` as a whole, which covers them; Task 23 names the second one); `tests/paid/test_harness.py` calls `detect_asks` in a paid test that is skipped without its environment; `tests/lifecycle/conftest.py:484` (`seeded_ask`) calls `payload_hash`, which Task 21 does not change.
- Plan-level count: 30 tasks, 9 phases (deep allows 6 to 12), every task has acceptance criteria and every dependency points to a lower task number.
