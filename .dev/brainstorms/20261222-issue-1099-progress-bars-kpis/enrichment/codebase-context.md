# Codebase context for issue 1099 (Wave 2A, quality_tier: primary)

Sources: `mcp__litellm__augment_code-augment_code_search` (branch integration, pushed code only), codegraph search/node/files, and Grep on the worktree. Read on 2026-12-22.

## What exists

- Observer (terminal dashboard): `src/superclaude/cli/observe/` has 16 files. `view.py` holds `build_view(result, session, clock, sweep_max_age, show_sweep) -> View` (line 1324) and `_row_view` which builds one `RowView` per Orca worker row (dispatch id, worker state, outcome, liveness, flags). It has no progress field and no per-worktree row. `render.py` lays out rows with a height budget (`policy.height`, a column heading, a footer). `snapshot.schema.json` is `schemaVersion` const 1 with `additionalProperties: false`. `sweepfile.py` reads the sweep JSON into the view.
- Sweep: `src/superclaude/cli/sweep/` writes `.dev/sweeps/<UTC>-sweep.md` plus JSON v1 on stdout. `models.py` `PackageRecord(id, location, has_final_line, archiving_marker, active, state)` (line 329) has no task counts. `probes.py:904` opens `<package>/progress.md` in `to-do` only to see whether the ledger has a final line (`_ledger`), then builds the record (line 912). This is the one place that already visits every worktree's package ledgers.
- Ledger grammar (`src/superclaude/skills/sc-implement-protocol/refs/ledger.md`; real examples under `.dev/tasks/to-do/*/progress.md`): header, `PLAN:` line, then per task `T<id>: start sha=...` and `T<id>: complete verdict=... ac=... evidence=... files=...` (or `blocked`). There is no total task count; the plan file holds the task list.
- Other file-based state that already exists: the Run ledger (`src/superclaude/cli/sweep/ledger.py`, atomic write under a lock), `.dev/coordinator/` report state, and the decision view in `src/superclaude/cli/asks/decision_view.py`.
- Database use in the package: only `sqlite3` in `src/superclaude/cli/review/telemetry.py:12,544`. No PostgreSQL driver or service is used anywhere under `src/superclaude`.

## What does not exist

- No progress contract, no schema for progress, no per-task progress write beyond the ledger lines, no machine-readable spec sub-stage source, no task totals in the sweep JSON.
- No PostgreSQL client, service or configuration in the package.

## Consequences for the design

- The cheapest reader of "completed over total" is the sweep probe that already opens `progress.md`, plus the plan file for the total; the ledger already records each task end, so a new end-of-task write may be unnecessary.
- A per-worktree progress contract can be a derived JSON document (schema with a version) that the sweep or a small producer writes and the observer reads, the same way the observer already reads the sweep file (`sweepfile.py`).
- A central PostgreSQL database would be the first server dependency of the package, which makes it an owner decision.
