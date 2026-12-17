# Codebase context for #706 (read from the worktree on 2026-12-03)

Source tier: primary for code reads (codegraph + Read). The Orca CLI could not be queried: the session's launch guard blocks any `orca` call, so every statement about Orca verbs comes from repo files and is marked as such.

## Sweep JSON v1 (`src/superclaude/cli/sweep/report.py:809-927`, `models.py:20`)

- `JSON_SCHEMA_VERSION = 1`. Top-level keys: `schema_version`, `observed_at`, `collected`, `scope`, `window`, `orca_available`, `sources`, `rows`, `worktrees`, `waiting` (a, b), `asks`, `summary`, `safety_net`, `report_path`.
- Per row: `row_id`, `class` (8 classes), `waiting_kind`, `rule`, `evidence`, `notes`, `policy`, `person_started`, `safe_to_close`.
- Per worktree: `path`, `status_read`, `uncommitted`, `unpushed`, `dev_tasks_unsaved`, `frozen`, `packages`, `shared_package_ids`, `removable`, `removable_reason`.
- `asks` (issue 980) were added as an additive key with the schema left at 1: precedent that new keys do not force a v2.
- The nine #409 dimensions (`lifecycle`, `phase`, `health`, `approval`, `freshness`, `result`, `admission`, `evidence_packet`, `tests_review`) exist on `SessionRow` (`models.py:237-248`) but the comment there says they are report-only, never JSON keys.
- Not in the JSON at all: issue or pull request links, the worktree path per row (a row has only `row_id`, so a row-to-worktree join is not given), a per-session summary, named steps.

## Observer (`src/superclaude/cli/observe/`)

- `adapter.py:29-50`: the only argv shapes ever run are `orchestration worker-list --json --limit 100`, the discovery probe `skills list --json`, and `orchestration check --all --types question --run <id>`. A forbidden set (send, ask, reply, dispatch, run-use, run-create, ...) "only ever grows". There is no allow-listed verb that opens or focuses a terminal or worktree.
- The observer reads Orca only. It does not read transcripts, contract files or git status; the sweep does. Reading the sweep JSON would therefore add file and git sources the observer never had.
- `view.py` already has a READ ONLY badge, a Decision Desk, a questions panel, and `UNAVAILABLE_FACTS = ("report status", "acceptance", "tests", "approval")` shown as unavailable.
- `collector.py`: 15 s interval, 15 s cycle budget, at most 5 calls per cycle.

## Open-a-session evidence

- #409 records "native deep links" as unverified (`.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:71`, and `release-gates.md:17`: "Each needs its own feed; none established").
- No file in the repo or in the `orca-cli` skill names a focus, activate or deep-link verb. UNVERIFIED whether Orca has one.

## Scale tests

- Per the issue, `tests/observe/test_fixtures.py` `make_rows` builds 50/80/100 rows over 5/8/10 Runs; the mapping to the size-by-case grid is not done. Not decision-gated.
