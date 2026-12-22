# Scope removal: the pr_gone wake (coordinator-ruled, 2026-12-22)

Order: the coordinator's message of 2026-12-22, which quotes the owner's ruling of 2026-12-22 (chat): "Keep 1347 open, only drop merged pr check". The merged pull request check moves to issue 1593 (the existing pr-submit monitor alerts the coordinator on merge). In this change that check is the `pr_gone` wake: the change watcher announcing that a pull request left the open list (closed or merged). Kept: the open pull request source, `pr_new`, the inbox source, `inbox_new` and every other task.

Behaviour after the removal: a `pr:` row that leaves a read that was complete for its source is add-only, like an inbox row: no candidate, no hold, no change; its record is dropped from the baseline and the snapshot. A source that is not scanned complete removes no row (unchanged).

Affected plan tasks: Task 5 (the `pr_gone` kind and the carry-over guard text for it), Task 11 (emitting `pr_gone`, its tests and the pull-request limit runbook note), Task 12 (the inbox add-only branch is now shared with the pull-request source), Task 15 (the pull-request limit row). The plan text of the archived package is left as written; this file and the ledger Ruling line record the change.

## Edits, one finding per edit

| File | Edit |
|---|---|
| `src/superclaude/cli/coord_watch/changes.py` | `pr_gone` removed from `KIND_ORDER`; `GONE_KINDS` dict removed; the add-only branch of `detect` now covers `SOURCE_PR` as well as `SOURCE_INBOX`; the gone path emits only `row_gone`; docstring line updated |
| `src/superclaude/cli/coord_watch/pending.py` | `pr_gone` removed from `OBLIGATION_KINDS`; `GONE_KINDS` is `("row_gone",)` |
| `tests/coord_watch/test_changes.py` | kind-order test no longer lists `pr_gone` and asserts it is absent; the resend test no longer has a `pr_gone` case; the pull-request-gone test now pins the silent drop; the partial-read control pins the silent drop; one test renamed |
| `tests/coord_watch/test_pending.py` | obligation test asserts `pr_gone` is absent and `GONE_KINDS == ("row_gone",)`; the combined-snapshot `pr_gone` test removed |
| `tests/sweep/test_pr_source.py` | the missing-row test now pins the silent drop; the failed or limit read test also checks the rows are kept |
| `docs/developer-guide/sweep-engine-runbook.md` | the Pull-request limit row says the read adds and removes no row, and that there is no `pr_gone` wake (issue 1593, owner ruling quoted) |
| `tests/engine/test_runbook.py` | the Pull-request limit row test pins issue 1593 and "no `pr_gone` wake" |

The contract text (`WORKER-CONTRACT.md`) and the engine guide never mentioned `pr_gone`, so they needed no edit.

## Runs (raw: `./artifacts/pr-gone-removal-run.txt`)

- Red under one temporary mutation of `changes.py` (the add-only branch limited to the inbox, restored: `RESTORED_IDENTICAL`): 3 failed, 125 passed in `tests/coord_watch/test_changes.py` and `tests/sweep/test_pr_source.py`.
- Green: affected files 510 passed; `uv run pytest tests/coord_watch tests/sweep tests/engine -q`: 2594 passed.
- `uv run ruff check .`: all checks passed; `ruff format --check` on the touched folders: 67 files already formatted; `make verify-sync`: in sync.
- The full 52-minute suite was not run again: no shared module changed beyond `coord_watch`, the sweep and engine tests and one runbook row.
