---
status: partial
caller: sc-troubleshoot-protocol
index_state: fresh
checked_at: 2026-12-10T20:30:05Z
advisory: false
degraded: [graph:ambiguous]
contract_path: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/return-contract.yaml
---

# Impact: ask-net precheck fix symbols

## Summary

Six existing functions named in the troubleshoot report's Proposed Fix were looked up at depth 2. The production reach is small and inside the sweep and asks packages: `relay_command` (the `superclaude asks relay` CLI entry) calls `check` and `send`; `_scan` calls `observe`; `to_json` calls `_ask_coverage`; `_transcript` calls `_tail_from_bytes`; the sweep `run` command calls `classify_all`. Tests are the bulk of the dependents (tests/sweep/ and tests/asks/). `observe`, `check` and `send` share their names with other functions in the repo, so the definitions were pinned by file. The new symbols the fix adds (`RELAY_SEND`, `is_relay_job`) do not exist yet and were not looked up.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| `_tail_from_bytes` | src/superclaude/cli/sweep/probes.py:909 | 1/1 | 0/0 | 2 (depth 2) | false |
| `classify_all` | src/superclaude/cli/sweep/classify.py:1029 | 6/6 | 25/25 | 53 (depth 2) | false |
| `_ask_coverage` | src/superclaude/cli/sweep/report.py:899 | 1/1 | 0/0 | 38 (depth 2) | false |
| `observe` | src/superclaude/cli/asks/store.py:85 | 9/9 | 9/9 | 2 (depth 2) | false |
| `check` | src/superclaude/cli/asks/relay.py:200 | 1/1 | 4/4 | 0 (depth 2) | false |
| `send` | src/superclaude/cli/asks/relay.py:219 | 1/1 | 7/7 | 1 (depth 2) | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict.

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh |
| checked_at | 2026-12-10T20:30:05Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/Coordinator |
| project_path | /home/coder/workspaces/worktrees/IronClaude/Coordinator |
| worktree_relation | own |

## Input

Symbol mode: `_tail_from_bytes`, `classify_all`, `_ask_coverage`, `observe`, `check`, `send`. Depth 2, limit 20, tests false.

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| `_tail_from_bytes` | src/superclaude/cli/sweep/probes.py:909 | function | name |
| `classify_all` | src/superclaude/cli/sweep/classify.py:1029 | function | name |
| `_ask_coverage` | src/superclaude/cli/sweep/report.py:899 | function | name |
| `observe` | src/superclaude/cli/asks/store.py:85 | function | name |
| `check` | src/superclaude/cli/asks/relay.py:200 | function | name |
| `send` | src/superclaude/cli/asks/relay.py:219 | function | name |

### Ambiguous

The search (limit 10) returned other definitions with the same name. The caller named the target files in its report, so the definitions above were pinned with the `file` argument instead of the "first 3 by file, then line" rule; this is a deliberate deviation, recorded here.

| name | other definitions seen (search limit 10, list incomplete) |
|---|---|
| `observe` | src/superclaude/cli/eval/commands.py:1377, src/superclaude/cli/eval/runner.py:153, src/superclaude/cli/eval/runner.py:661 |
| `check` | src/superclaude/cli/issue_pipeline/approval_line.py:43, src/superclaude/cli/recommend/eval_grader.py:17, src/superclaude/skills/ccsession-tag/retention.py:121, plus .dev/ scripts |
| `send` | src/superclaude/cli/swarm/transports/openai_compat.py:353, src/superclaude/cli/swarm/transports/stub.py:119, src/superclaude/cli/swarm/transports/__init__.py:66, plus test helpers |

## Production dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| `_ask_coverage` | `to_json` | src/superclaude/cli/sweep/report.py | 922 | 1030 | call-site-verified | 1 | callers |
| `_tail_from_bytes` | `_transcript` | src/superclaude/cli/sweep/probes.py | 951 | 994 | call-site-verified | 1 | callers |
| `_tail_from_bytes` | `_read_transcripts` | src/superclaude/cli/sweep/probes.py | 2245 | — | def-line | 2 | impact |
| `_tail_from_bytes` | `read_transcript_tail` | src/superclaude/cli/sweep/probes.py | 997 | — | def-line | 2 | impact |
| `check` | `relay_command` | src/superclaude/cli/asks/commands.py | 44 | 55 | call-site-verified | 1 | callers |
| `classify_all` | `main` | .dev/issues/757/worker-brainstorm/risk-tests/scripts/tick_probe.py | 73 | — | def-line | 1 | callers |
| `classify_all` | `one` | .dev/issues/757/worker-brainstorm/risk-tests/scripts/s3_root_test.py | 18 | — | def-line | 1 | callers |
| `classify_all` | `s1` | .dev/issues/757/worker-brainstorm/risk-tests/scripts/s1_s2_sweep_limit.py | 25 | — | def-line | 1 | callers |
| `classify_all` | `res` | .dev/issues/757/worker-brainstorm/risk-tests/scripts/s4_evidence.py | 24 | — | def-line | 1 | callers |
| `classify_all` | (import) | src/superclaude/cli/sweep/commands.py | 1 | — | def-line | 1 | callers |
| `observe` | `_scan` | src/superclaude/cli/asks/relay.py | 182 | 190 | call-site-verified | 1 | callers |
| `observe` | (import) real_case.py, task2.py ... task8.py (8 files) | .dev/tasks/done/TASK-WF-planTheRealBound-20261107-080351/artifacts/observe/ | 1 | — | def-line | 1 | callers |
| `observe` | `check` | src/superclaude/cli/asks/relay.py | 200 | — | def-line | 2 | impact |
| `observe` | `send` | src/superclaude/cli/asks/relay.py | 219 | — | def-line | 2 | impact |
| `send` | `relay_command` | src/superclaude/cli/asks/commands.py | 44 | 57 | call-site-verified | 1 | callers |

The `.dev/` rows are scratch scripts; they count as `prod` only because the path markers of the language table do not mark them as tests. The `.dev/tasks/done/.../observe/` hits import a different module named `observe`, not `store.observe` (a name match, not a real dependent). `classify_all`'s caller `run` (src/superclaude/cli/sweep/commands.py:521, call at line 587) was dropped by CS1: `codegraph query run --limit 20` returned no entry for that file.

`_ask_coverage` hop-2 production rows: `run` (src/superclaude/cli/sweep/commands.py:521) and the `commands.py` import, plus 4 `.dev/issues/757` scripts. `classify_all` hop-2 production rows: src/superclaude/cli/contract.py (file) and `.dev/issues/757/.../s5_candidate_text.py`.

## Test dependents

| symbol | test file | callers (hop 1 unless noted) |
|---|---|---|
| `classify_all` | tests/sweep/test_probes_allowlist.py | 12 tests (lines 1257, 1275, 1293, 1308, 1326, 1345, 1429, 1482, 1516, 1824, 2695, 2986) + import |
| `classify_all` | tests/sweep/test_report.py | 7 (lines 1265, 1300, 1395, 1673, 2050, 2083, `_kept_report_result` 2202) + import; hop 2: 2225 |
| `classify_all` | tests/sweep/test_classify.py | `run` 244 + import; hop 2: 37 tests and helpers |
| `classify_all` | tests/sweep/test_terminal_ask.py | `_run` 33 + import; hop 2: 70, 81, 93, 102 |
| `classify_all` | hop 2 only | tests/run_ledger/test_cli.py, tests/sweep/test_cli_contract.py, tests/sweep/test_ledger_input.py, tests/sweep/test_project_scope.py, tests/sweep/test_readonly.py |
| `_ask_coverage` | hop 2 only | tests/sweep/test_report.py (27 rows), tests/sweep/test_terminal_ask.py (4), tests/asks/test_asks.py:538 |
| `observe` | tests/asks/test_asks.py | 161, 173, 190, 199, 222, 493, 610, 629 |
| `observe` | tests/paid/test_terminal_asks_real.py | 649 |
| `check` | tests/asks/test_asks.py | 241, 253, 272, 629 |
| `send` | tests/asks/test_asks.py | 92, 284, 321, 334, 347, 629 |
| `send` | tests/paid/test_terminal_asks_real.py | `one_pass` 715; hop 2: 649 |

## Limits

| list | shown/total |
|---|---|
| `classify_all` callers | 31/31 after one re-query with limit 31 |
| other callers | all shown at limit 20 |
| call sites | verified 5, unresolved 0, dropped 1 (budget 5/symbol, 20/run) |

## Degraded and fallbacks

| token | meaning | fallback |
|---|---|---|
| `graph:ambiguous` | more than one definition has the name | the definition was pinned with the `file` argument to the file the report names |
