# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T06:33:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- access: mcp (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- Lookups below were made with Grep and Read (the floor), which is normal evidence; every line number was read on 2026-12-25 in this checkout.

## Resolved symbols

- `_tail_from_bytes`: `src/superclaude/cli/sweep/probes.py:1282`; single call site `src/superclaude/cli/sweep/probes.py:1483`.
- `_helper_logs`: `src/superclaude/cli/sweep/probes.py:1408`; single call site `src/superclaude/cli/sweep/probes.py:1485`.
- `TRANSCRIPT_TAIL` (4 MiB): `src/superclaude/cli/sweep/probes.py:137`. `Budget`: `src/superclaude/cli/sweep/probes.py:204`.
- `TranscriptTail`: `src/superclaude/cli/sweep/models.py:285`. `SessionRow`: `src/superclaude/cli/sweep/models.py:333`. `SourceCoverage`: `src/superclaude/cli/sweep/models.py:433`. `CLASSES`: `src/superclaude/cli/sweep/models.py:135`.
- Row constructions `row = SessionRow(`: `src/superclaude/cli/sweep/classify.py:1246` and `:1285`.
- `NOTE_ORIGIN_NOT_PROVED`: `src/superclaude/cli/sweep/classify.py:74`, added to a row with `person_started` True at `:1084-1085`.
- `dimensions` with `progress` in the published row: `src/superclaude/cli/sweep/report.py:941-946` (also `:981-986`, `:1015-1020` for rows with no session row).
- `WATCH_CONSUMED_FIELDS`: `src/superclaude/cli/sweep/contract.py:50`; `QUIET_FINGERPRINT_FIELDS` derives from it at `:74`.
- Change watcher: `FINGERPRINT_FIELDS` `src/superclaude/cli/coord_watch/observation.py:106`, `Row.fields()` `:157`, `_progress_of` `:212`, `_stored` `:514`; `HYSTERESIS_S` `src/superclaude/cli/coord_watch/changes.py:54`.
- Already on disk from the replaced plan: `tests/skills/api_retry_hang_harness.py`, `tests/skills/test_api_retry_hang_harness.py`, `tests/skills/fixtures/api_retry_hang/` (24 files).

## Dependents

- `TranscriptTail` and `SessionRow` gain fields with defaults only, so existing constructions keep working; the tests named in Tasks 2 and 3 pin that.
- `WATCH_CONSUMED_FIELDS` is pinned against `report.to_json` by `tests/sweep/test_watch_contract.py`.
- `FINGERPRINT_FIELDS` and `Row.fields()` are read by `src/superclaude/cli/coord_watch/changes.py` (not edited) and pinned by `tests/coord_watch/test_observation.py` and `tests/coord_watch/test_changes.py`.

## Pre-check

- Checked 2026-12-25 with Grep and a file-existence test: all 26 files the plan names exist; the symbols of `## Resolved symbols` are at the lines given.
- Dependents of the published row's `dimensions` that no task names: `src/superclaude/cli/observe/sweepfile.py`, `tests/observe/test_sweepfile.py`, `tests/observe/test_export.py`, `tests/coord_watch/test_module.py`, `tests/engine/fake_modules.py`. They read or build `dimensions`; whether an exact-key pin among them breaks on the new key `retry` is for Task 3 to check when it runs.
- Result: 0 missing files, 0 unresolved symbols, 5 dependents not named by a task.
