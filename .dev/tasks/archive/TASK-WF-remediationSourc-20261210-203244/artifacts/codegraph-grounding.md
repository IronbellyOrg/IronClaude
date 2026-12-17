# Codegraph grounding: TASK-WF-remediationSourc-20261210-203244

## Run state

| field | value |
|---|---|
| index_state | fresh (0 added, 0 modified, 0 removed since index) |
| checked_at | 2026-12-10T20:33Z |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/Coordinator |
| projectPath | /home/coder/workspaces/worktrees/IronClaude/Coordinator |
| access | mcp (codegraph 1.6.2 = pin 1.6.2) |
| graph tokens | graph:ambiguous (`observe`, `check`, `send` have same-name definitions elsewhere; pinned by file) |

## Resolved symbols

| symbol | file:line | how resolved |
|---|---|---|
| `has_human_reply` | src/superclaude/cli/sweep/asks.py:329 | codegraph_search, Read |
| `_tail_from_bytes` | src/superclaude/cli/sweep/probes.py:909 (coverage expression at :947) | codegraph_search, Read |
| `classify_all` | src/superclaude/cli/sweep/classify.py:1029 (Orca rows :1057, unjoined rows :1068-1091, `stale` :1075) | codegraph_search, Read |
| `_ask_coverage` | src/superclaude/cli/sweep/report.py:899 | codegraph_search, Read |
| report "Ask coverage unknown" line | src/superclaude/cli/sweep/report.py:406-414 | Read |
| `TranscriptTail` | src/superclaude/cli/sweep/models.py:228 (comment :242-243, field :244) | Read |
| `SessionRow` | src/superclaude/cli/sweep/models.py:256 (field :281) | Read |
| `observe` | src/superclaude/cli/asks/store.py:85 (closing loop :135-145; docstring :92-98; module docstring :13-14) | codegraph_callers with file pin, Read |
| `needs_relay` / `pending_relays` | src/superclaude/cli/asks/store.py:75, :150 | Read |
| `coverage_unknown` | src/superclaude/cli/asks/relay.py:63 (defensive pattern :70-73) | Read |
| `_scan` | src/superclaude/cli/asks/relay.py:182 (observe call :190-196) | Read |
| `check` | src/superclaude/cli/asks/relay.py:200 | Read |
| `PROMPT` | src/superclaude/cli/asks/net.py:22-25 | Read |
| ask id format | `ask1:<session_id>:...` at src/superclaude/cli/sweep/asks.py:317 | Read |

New symbols (do not exist yet): `RELAY_SEND`, `is_relay_job`.

## Dependents

From /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md (depth 2):

- `_tail_from_bytes`: called by `_transcript` (probes.py:994, verified); hop 2 `read_transcript_tail`, `_read_transcripts`. Tests: tests/sweep/test_asks.py (`_tail` helper :70, cut-tail test :436).
- `classify_all`: production caller `run` in src/superclaude/cli/sweep/commands.py (call at :587); 25 test callers across tests/sweep/test_probes_allowlist.py, test_report.py, test_classify.py, test_terminal_ask.py.
- `_ask_coverage`: called by `to_json` (report.py:1030, verified). JSON shape pinned by tests/sweep/test_cli_contract.py:1051-1055; relay reads it at relay.py:70-73.
- `observe`: called by `_scan` (relay.py:190, verified); positional test callers in tests/asks/test_asks.py (161-229, 493, 610, 629) and tests/paid/test_terminal_asks_real.py:649.
- `check` / `send`: called by `relay_command` (src/superclaude/cli/asks/commands.py:55, :57, verified); tests in tests/asks/test_asks.py.
- Resolution values: only src/superclaude/cli/asks/store.py reads or writes `resolution` for the ask ledger (Grep over src/ and tests/); `needs_relay` treats every non-`pending` value as done, so `coverage_excluded` needs no other consumer change. tests/paid/test_terminal_asks_real.py asserts `reply_observed` for real answers (:351, :671) and stays valid.
- `TRANSCRIPT_TAIL` pinned at tests/sweep/test_probes_allowlist.py:1983 (not changed by this plan).

## Pre-check

Run 2026-12-10T20:40Z, same readiness record (no new check).

- Files named by tasks exist: src/superclaude/cli/sweep/{models,asks,probes,classify,report}.py, src/superclaude/cli/asks/{net,store,relay,commands}.py, src/superclaude/core/WORKER-CONTRACT.md, tests/sweep/{test_asks,test_classify,test_report,test_cli_contract,test_probes_allowlist}.py, tests/asks/test_asks.py.
- Symbols resolve: all rows of "Resolved symbols"; `probes.py:28` already imports `has_human_reply` from `.asks`, so Task 3 extends that import.
- Cited test anchors confirmed by Read: tests/sweep/test_cli_contract.py:1051-1055 (`ask_coverage` shape), tests/sweep/test_report.py:759 (`Ask coverage unknown` assertion), tests/sweep/test_asks.py:70 and :436, tests/sweep/test_classify.py:141 and :1672, tests/sweep/test_probes_allowlist.py:1983.
- Dependents named by no task: `to_json` (report.py:922) calls `_ask_coverage` and needs no change. None missing.
- Count: 8 tasks checked, 0 unresolved files, 0 unresolved symbols, 0 missing dependents.
