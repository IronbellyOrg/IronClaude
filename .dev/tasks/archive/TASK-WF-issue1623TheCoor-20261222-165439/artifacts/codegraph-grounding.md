# Codegraph grounding for TASK-WF-issue1623TheCoor-20261222-165439

## Run state

- index_state: fresh (status: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-22T16:55:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
- access: mcp (codegraph_status, codegraph_node, codegraph_callers, codegraph_search listed)
- degraded: graph:unresolved (the index reports 121960 references from an interrupted index run, so some caller and impact edges may be missing; every caller row below was confirmed with Grep or Read before a task cites it)

## Resolved symbols

- `src/superclaude/cli/sweep/asks.py`: `MACHINE_PREFIXES` (line 39), alias `_INJECTED_PREFIXES` (line 50), `_is_human_reply` (line 83), `_annotate` (line 655, attaches `fields`)
- `src/superclaude/cli/asks/decision_match.py`: `MACHINE_PREFIXES` (line 29, built from the sweep tuple)
- `src/superclaude/cli/asks/decision_ingest.py`: `_asked` (line 222), `_Writer.emit` (line 294), `record_scan` (line 318), `IngestSummary` (line 144)
- `src/superclaude/cli/asks/decision_record.py`: `_FIELDS` (line 228; `classified` line 279, `decided` line 283), `PIPELINES` (line 60), `_ID_PARTS` (line 83)
- `src/superclaude/cli/asks/decision_commands.py`: `_read_world` (line 159), `_build` (line 253), `_decided` (line 835), `decided_command` (line 933)
- `src/superclaude/cli/asks/store.py`: `observe` (line 145), `needs_relay` (line 110)
- `src/superclaude/cli/asks/relay.py`: `own_project_asks` (line 216), `format_body` (line 424)
- `src/superclaude/cli/asks/commands.py`: `asks_group.add_command` rows (lines 299 to 303)
- `src/superclaude/cli/sweep/ask_format.py`: `CATEGORIES` (line 31), `parse` (line 270)
- `src/superclaude/cli/sweep/report.py`: payload `asks[]` keys `fields` and `multi_select` (lines 1164, 1171)
- `src/superclaude/cli/review/decide/contract.py`: `FORBIDDEN_FIELDS` (line 27), `validate_request` (line 71), `_build` result keys (line 308)
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: wave 5 row (line 64), allowed Orca commands table (line 76)

## Dependents

- `record_scan` (decision_ingest): called by `src/superclaude/cli/asks/module.py` (line 279) and many tests under `tests/asks/`; a different `record_scan` in `src/superclaude/cli/sweep/ledger.py` is unrelated.
- `store.observe`: called by `src/superclaude/cli/asks/relay.py` (line 503) and 36 tests, mostly in `tests/asks/test_asks.py`.
- `relay.format_body`: called by `relay.send` (line 617) and tests in `tests/asks/test_asks.py` and `tests/engine/test_allowlist_asks.py` (the send policy accepts a real body).
- `MACHINE_PREFIXES`: pinned by `tests/sweep/test_asks.py` (line 2493, alias identity) and read by `tests/asks/test_decision_matching.py` and `tests/asks/test_decision_authority.py`.
- `asks_group` command names: pinned by `tests/asks/test_asks.py` (two tests near line 1563).
- Coordinator skill layout: pinned by `tests/skills/test_coordinator_protocol.py` (`BUILT_WAVES`, exact 14 file paths, allowed Orca command table).
- `WORKER-CONTRACT.md`: pinned in many places by `tests/skills/test_worker_contract.py` (S14 rows and sentences).

## Pre-check

Checked 2026-12-22 (read-only, Grep, Read and `test -e`; no new readiness check). Result: 33 of 33 existing files named by the tasks resolve; the 13 files the tasks create do not exist yet, as intended; every line number a task cites (decision_commands.py:159, SKILL.md:64, WORKER-CONTRACT.md:145, commands.py:301, test_asks.py:1564 and 1587, test_coordinator_protocol.py:28, decision-ledger.md:41, 53 and 131, decision_record.py:279, 283 and 89) was read and matches.

Dependents that no task named at first and that were added to Task 2 and Task 7 afterwards: `src/superclaude/cli/asks/decision_fold.py` and `src/superclaude/cli/observe/decision_adapter.py` (both import `decision_record`), `tests/asks/test_decision_append.py` and `tests/asks/test_decision_limits.py`.

Found while reading, not a dependent: the ledger stores a marker ask's question as one flattened line, so a relay body cannot be parsed into options; this is why the plan carries the parsed fields in the `classified` annotation (Task 2). The scan payload already carries `asks[].fields` and `asks[].multi_select` (`src/superclaude/cli/sweep/report.py` lines 1164 and 1171).
