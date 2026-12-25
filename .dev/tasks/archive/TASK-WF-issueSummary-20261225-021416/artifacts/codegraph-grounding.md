# Codegraph grounding for TASK-WF-issueSummary-20261225-021416

## Run state

- index_state: stale (the status call reported 0 changed files but 91747 references pending from an interrupted index run, so caller and impact edges are incomplete)
- checked_at: 2026-12-25T02:14:30Z
- worktree_root: the issue-1264 worktree (this checkout)
- access: mcp listed, not used for lookups
- token: graph:stale
- Every lookup below was done with Grep and Read on the checkout (the floor).

## Resolved symbols

| Name in the source | Where it is | Read |
|---|---|---|
| Engine job list and tick budget | `src/superclaude/cli/engine/registry.py:13-20` (`MODULES`, `TICK_BUDGET_S` 240, `TICK_OVERHEAD_S` 30), `validate` at `:34` | yes |
| Job interface | `src/superclaude/cli/engine/contract.py` (`Allowlist`, `ModuleSpec`, `ModuleContext`, `ModuleOutput`, `call_timeout`) | yes |
| Job time limits | `src/superclaude/cli/sweep/module.py:417-422` (100 s), `src/superclaude/cli/asks/module.py:436-441` (45 s), `src/superclaude/cli/coord_watch/module.py:145-150` (60 s) | yes |
| Session log reader | `src/superclaude/cli/sweep/probes.py:1282` (`_tail_from_bytes`), `:1385` (`_helper_mtime`), `:1408` (`_helper_logs`), `:1539` (`read_tab_map`) | yes |
| Log and row records | `src/superclaude/cli/sweep/models.py:285` (`TranscriptTail`), `:325` (`TabMapEntry`), `:333` (`SessionRow`), `:433` (`SourceCoverage`) | yes |
| Sweep rules | `src/superclaude/cli/sweep/classify.py:617` (`RULES`), `:418` (`_rule_silent`), row construction at `:1254` and `:1293` | yes |
| Sweep read policy | `src/superclaude/cli/sweep/probes.py:74` (`ALLOWED_ORCA`, no terminal read or send) | yes |
| Fields the watcher reads | `src/superclaude/cli/sweep/contract.py:50` (`WATCH_CONSUMED_FIELDS`, includes `rows[].notes`), `fingerprint` at `:138` | yes |
| Watcher change rules | `src/superclaude/cli/coord_watch/changes.py:80` (`WAKE_NOW_CLASSES`), `HYSTERESIS_S` 240; `src/superclaude/cli/coord_watch/observation.py:491` (`diff_fields`) | yes |
| Contract lines | `src/superclaude/core/WORKER-CONTRACT.md:160`, `:192`, `:202`, `:233`, `:237` | yes |
| Coordinator skill line | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:115` ("Interrupt a worker or answer any of its permission prompts.") | yes |
| Contract test pins | `tests/skills/test_worker_contract.py:547` (the sentence at contract line 233), `tests/skills/test_coordinator_protocol.py:354` ("Interrupt a worker") | yes |
| Earlier captures | `tests/skills/fixtures/api_error_halt/PROVENANCE.md` (ended turn and failover in flight; no hung retry) | yes |
| Retry record shape | one real `system` record with `subtype: api_error` in a local session log: keys `retryInMs`, `retryAttempt`, `maxRetries`, `source`, `timestamp`, `sessionId`, `version` 2.1.323 | yes (keys only) |
| Terminal commands | `orca terminal send` help (Escape passes only without `--enter`; `--wait-submit` never resends) and `orca terminal read` help (`--screen --json`) | yes |

## Dependents

- `_tail_from_bytes`: one call site, `src/superclaude/cli/sweep/probes.py:1483`.
- `_helper_logs`: one call site, `src/superclaude/cli/sweep/probes.py:1485`. `_helper_mtime`: one call site, `:1491`.
- `TranscriptTail` and `SessionRow` are frozen dataclasses built with keyword arguments; a new field with a default leaves every existing construction valid (`classify.py:1254`, `:1293`, and the tests under `tests/sweep/`).
- `rows[].notes` is read by the watcher (`WATCH_CONSUMED_FIELDS`) and pinned by `tests/sweep/test_watch_contract.py`; a new note value needs no new field.
- `MODULES` is pinned by `tests/engine/test_registry.py` and `tests/engine/test_registry_modules.py`; the call-site table by `tests/engine/test_callsite_inventory.py` and `tests/engine/test_callsite_static.py`.
- No mirrored copy of `WORKER-CONTRACT.md` or of the coordinator skill is tracked outside `src/superclaude/` (`git ls-files`).

## Pre-check

Checked with Glob, Grep and Read (no new readiness check), 2026-12-25.

- 8 tasks; every existing file a task names is present: `src/superclaude/cli/sweep/{models,probes,classify,report,contract}.py`, `src/superclaude/cli/engine/{registry,state}.py`, `src/superclaude/cli/coord_watch/{module,changes}.py`, `src/superclaude/cli/main.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/commands/sweep.md`, `docs/developer-guide/sweep-engine.md`, `docs/developer-guide/sweep-engine-runbook.md`, and the named test files under `tests/sweep/`, `tests/engine/`, `tests/coord_watch/` and `tests/skills/`.
- New paths, absent today as expected: `src/superclaude/cli/unstick/`, `tests/unstick/`, `tests/sweep/test_api_retry.py`, `tests/engine/test_allowlist_unstick.py`, `tests/skills/api_retry_hang_harness.py`, `tests/skills/fixtures/api_retry_hang/`.
- Symbols resolved: `locked` (`engine/state.py:33`), `write_atomic` (`:65`), `read_tab_map` (`sweep/probes.py:1539`), `_tail_from_bytes` (`:1282`), `_helper_logs` (`:1408`), `fingerprint` (`sweep/contract.py:138`).
- Dependents no task names: none found for the touched symbols beyond those under `## Dependents`.
- Not confirmed: whether the watcher announces a note change on a row that has no Orca worker record (Task 3 tests it and holds the fix), and the recorded `duration_s` of `coord_watch` on the host (Task 7 reads it before changing a limit).
