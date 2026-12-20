# Codegraph grounding for TASK-WF-remediationSourc-20261218-194539

## Run state

- index_state: fresh
- checked_at: read after the package folder was created at 2026-12-18T19:45:39Z (status read: 0 added, 0 modified, 0 removed; latest file indexed 2026-12-18T19:41:50Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452
- access: mcp
- tokens: none for this run; the impact lookup of the troubleshoot run carries graph:ambiguous (to_json has several definitions) and graph:unresolved (hop 2 rows keep their definition line)

## Resolved symbols

Read and confirmed in the checkout (HEAD 611bec5ba):

- src/superclaude/cli/sweep/asks.py: `_strip_marker` line 254, `_norm_block` line 270, `_marker_asks` line 99 (id at line 128, later-reply skip at line 108), `_dedupe_announcements` line 528, `_annotate` line 609, `detect_asks` line 679 (`is_copy` at line 704, markers list at lines 723 to 725).
- src/superclaude/cli/sweep/report.py: ask limits `ASK_DELIVERY_LIMIT_S` and `ASK_DEGRADED_LIMIT_S` at lines 92 and 93, `_open_asks` line 338, `_asks` line 383, `to_json` line 972 (asks list comprehension at lines 1051 to 1085).
- src/superclaude/cli/sweep/contract.py: `CONSUMED_FIELDS` line 24, entries for asks at lines 25 to 34, `excluded_rows` at line 37.
- src/superclaude/cli/asks/relay.py: `excluded_rows` line 126, `own_project_asks` line 171, `_scan` line 402, `check` line 426, `send` line 447.
- src/superclaude/cli/asks/store.py: `_excluded` line 120, `observe` line 136, `pending_relays` line 246.
- src/superclaude/cli/asks/decision_ingest.py: imports of `_is_human_reply` and `detect_asks` at lines 76 to 84, `_all_asks` line 749, `ForwardReader._one` line 1016 (new-ask branch at lines 1058 to 1063).
- Tests: tests/sweep/test_asks.py `test_a_repair_links_to_the_latest_of_many_identical_failing_asks` line 1609; tests/sweep/test_report.py whole ask dict at lines 616 to 638 and `ask_coverage` dict expectations at lines 802, 816, 831, 855; tests/sweep/test_relay_contract.py `TYPES` line 149 and `MUTATION_CLASS` line 254; tests/sweep/test_cli_contract.py ask schema lines 1033 to 1054; tests/asks/test_decision_cursor.py helpers `world`, `tape_path`, `put`, `tick`, `asked_events` and the `tm` builders of tests/asks/test_decision_matching.py.

## Dependents

From the impact lookup (/home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/troubleshoot/impact/impact.md):

- `detect_asks`: production callers `_tail_from_bytes` (sweep/probes.py line 923, call at line 951, verified) and `_all_asks` (asks/decision_ingest.py line 749, call at line 766, verified); six test callers.
- `own_project_asks`: `_scan` (call at line 416, verified) and `record_scan` (asks/decision_ingest.py line 316, call at line 333, verified); two test callers.
- `pending_relays`: `check` (call at line 437, verified) and `send` (call at line 489, verified); nine test callers; the new optional argument must not break the callers that pass two or three positional arguments.
- `to_json`: production callers in sweep/module.py (`output_step` line 93 and `output` line 285) and sweep/commands.py; 38 test callers, among them tests/sweep/test_report.py, tests/sweep/test_terminal_ask.py and tests/sweep/test_classify.py.

## Pre-check

Advisory, read-only; nothing in the plan was changed by it. Five tasks checked:

- Files named by the tasks all exist: src/superclaude/cli/sweep/asks.py, report.py, contract.py, src/superclaude/cli/asks/relay.py, store.py, decision_ingest.py, tests/sweep/test_asks.py, test_report.py, test_relay_contract.py, test_cli_contract.py, tests/asks/test_asks.py, test_decision_cursor.py.
- Symbols resolve: `detect_asks`, `_norm_block`, `_strip_marker`, `_annotate`, `_REPAIR_LOOKBACK`, `_open_asks`, `_asks`, `to_json`, `CONSUMED_FIELDS`, `excluded_rows`, `own_project_asks`, `_scan`, `check`, `send`, `_excluded`, `pending_relays`, `observe`, `_all_asks`, `ForwardReader._one`, `record_scan`. `_first_copies`, `_ask_expired`, `expired_rows` and `ASK_EXPIRY_S` are new and named as such.
- Dependents of the touched symbols that no task names, all read-only consumers that need no edit: `AsksRelayModule.output` (src/superclaude/cli/asks/module.py line 199) reads the fixed summary keys and ignores `expired`; `relay_command` (src/superclaude/cli/asks/commands.py line 103) prints the whole summary, so `expired` appears in its JSON; the lifecycle conftest of tests/lifecycle reads a subset of the summary; `test_probes_allowlist.py` calls `_ask_coverage`, which this plan does not change.
- One risk to carry into the review: Task 4 depends on the `expired` key written by Task 2 and pinned by Task 3, so a reviewer of Task 4 alone must read those two tasks.
