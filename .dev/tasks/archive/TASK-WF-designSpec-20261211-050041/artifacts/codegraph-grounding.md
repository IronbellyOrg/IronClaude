# Codegraph grounding: TASK-WF-designSpec-20261211-050041

This package replaces `TASK-WF-designSpec-20261211-035025` (regenerate route after the first review; the old package is archived under `.dev/tasks/archive/`). The workflow run is the same, so the single readiness check below is the one recorded in the archived package's `artifacts/codegraph-grounding.md`; it is not run again.

## Run state

- index_state: fresh
- checked_at: 2026-12-11T03:52:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1210
- projectPath passed on every call: the worktree_root above
- access: mcp (lookup tools listed)
- tokens: none
- Lookups in this regeneration used the floor (Grep, Read), because the new facts are single-token searches: no graph call was made after the readiness check.

## Resolved symbols

Unchanged from the archived record for every symbol and line of the first plan (`ledger.py` `iso_utc` :50, `ORCA_TIMEOUT_SECONDS` :176, `orca_binary_path` :193, `orca_runner` :208, `utc_now` :306, `LOCK_TIMEOUT_SECONDS` :391, `LockTimeout` :394, `locked` :437, `write_atomic` :469; `probes.py` `check_orca_argv` :304, `bind_run` :474, `parse_time` :490; `report.py` `ASK_SOURCE_PREFIXES` :84; `commands.py` `run` :521, block :581-612; `relay.py` `check` :326, handler :341; the registrations `main.py` :587 and :595). New in this regeneration, read before citing:

- `src/superclaude/cli/sweep/probes.py:143-145` `_TIME_RE` (defined) and `:499` (its only use, inside `parse_time`); no other file under `src/` or `tests/` names it (Grep, this step).
- `src/superclaude/cli/sweep/commands.py:601-612`: a failed latest-file publish is printed to stderr and the command still prints the payload and exits 0 (read by the evidence validator of the review).
- `src/superclaude/cli/sweep/report.py:915-918`: `complete` is false for any unknown row or unscanned ask source (same read).
- `src/superclaude/cli/asks/relay.py:337-338`: `record_scan` is called on a complete scan (same read).
- `src/superclaude/cli/sweep/ledger.py:469-483`: `write_atomic` makes its folder and temporary file with default modes (same read).
- `umask` appears in one file under `src/superclaude/cli/`, `issue_watch/record.py`; no engine code uses it yet (Grep, this step).

## Dependents

Unchanged from the archived record, plus: `_TIME_RE` has one user (`parse_time`), so Task 4 moves it with no re-export. `write_atomic` stays shared with `asks/store.py`, which is why Task 11 adds `private_umask()` and does not edit it.

## Pre-check

Advisory; this step edits nothing.

- Files named by tasks exist, except the files the tasks create (`src/superclaude/cli/engine/*`, `sweep/contract.py`, `sweep/module.py`, `asks/module.py`, `tests/engine/*`, the new test files, `docs/developer-guide/sweep-engine.md`).
- The repairs of the first review are in: Task 4 (`_TIME_RE`), Task 8 (size stop and status rule), Task 9 (payload return, stderr writer, `reason` mapping), Task 11 (`private_umask`, state field validation), Task 12 (clause-returning `is_due`, per-cycle bound), Task 13 (retry flag from the controller, status mapping tests), Task 14 (`--module` guard, one-JSON-object test, 20-minute test, size record), Task 15 (size record), and the two new Constraints bullets.
- Unverified: that `make lint` accepts the new package, that `tests/engine/` needs no `__init__.py`, and whether a test counts as a first caller for the landing-unit rule (the grouping in the Constraints is the safe superset).
