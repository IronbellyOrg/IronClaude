# Codegraph grounding

## Run state

- index_state: stale (status reported 4737 files indexed, 0 pending changes, but "103864 references from an interrupted index run": caller and impact edges are incomplete)
- checked_at: 2026-12-02T09:03Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1006
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1006
- access: mcp (`codegraph_status` only)
- token: graph:stale (lookups not used; Grep and Read did the work)

## Resolved symbols

All in `src/superclaude/cli/review/telemetry.py` (read in full): `SCHEMA_VERSION`, `REVIEWER_GROUPS`, `REVIEWER_TOP`, `OUTCOME_KEYS`, `OUTCOME_COLUMNS`, `validate_record`, `append_record`, `_flatten_reviewer`, `_reviewer_columns`, `_sql_value`, `load`, `_VIEW`. In `src/superclaude/cli/review/telemetry_cmd.py` (read in full): `append_cmd`, `load_cmd`.

## Dependents

- `telemetry_cmd.append_cmd` calls `tel.append_record`; `telemetry_cmd.load_cmd` calls `tel.load` and prints four counts as JSON.
- `tests/review/test_review_telemetry.py` (imports `telemetry as tel`): fixtures `reviewer_record`, `outcome_record`; tests at lines 111, 135, 156, 201, 223, 324, 363, 403.
- `tests/review/test_review_cli.py:437` `test_telemetry_commands` runs `append` and `load` through the CLI; it checks exit codes only, so an extra key in the load output is safe. It is outside the allowed files and must stay unchanged and green.
- `src/superclaude/cli/review/__init__.py:23` lists `telemetry_cmd`; `docs/reference/review-panel-callers.md` describes telemetry (read-only).
- No other Python module imports `superclaude.cli.review.telemetry` (Grep over src, tests, docs).

## Pre-check

Read-only Grep/Read check: all 7 tasks name existing files (the three allowed files, `tests/review/test_review_cli.py`, the five G-A test paths and the RP-1 baseline document exist); symbols named by the tasks resolve (`REVIEWER_GROUPS`, `REVIEWER_TOP`, `OUTCOME_KEYS`, `validate_record`, `_flatten_reviewer`, `_reviewer_columns`, `load`, `_VIEW`, `append_cmd`, `load_cmd`, `reviewer_record`, `test_loader_is_idempotent_and_reports_bad_lines`). `test_verdict_mapping.py` has 38 `def test_` lines. Dependents not named by a task: none found beyond `tests/review/test_review_cli.py` (named in Task 4) and the read-only reference `docs/reference/review-panel-callers.md`.
