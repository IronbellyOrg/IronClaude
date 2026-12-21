---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-remediationSourc-20261220-232453
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Skip deeply nested damaged lines in the repair-event scan of the decision ledger

Source: ./source.md
Goal: A ledger line that is nested far past the recursion limit and contains the text "repaired" is skipped by `_repaired_ids` in `src/superclaude/cli/asks/decision_store.py` instead of raising `RecursionError`, so mirror copying carries on with the readable lines, and the selection and divergence behavior for readable lines is unchanged.

## Constraints

- Edit only `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`; do not edit `tests/asks/test_decision_rollup.py`, `src/superclaude/cli/asks/module.py` or anything under `.claude/`
- Change nothing else in `decision_store.py`: `_ask_ids`, `_scan`, the copy-selection rules, the locking and the file replacement stay as they are
- Out of scope, to be left alone: the single try block around the whole copy loop in `src/superclaude/cli/asks/module.py` (lines 343 to 361) and the `ValueError`-only handler in `_scan` at `decision_store.py` line 213
- The repository checks named in the Makefile (`make lint`, `make test`, `make verify-sync`) are run on the finished change and the change adds no failure to any of them; a failure that already exists before the change is recorded, not repaired (in this checkout `make verify-sync` already fails with `MISSING in .claude/` lines because the gitignored `.claude/` copies are absent); never run `make sync-dev` or write under `.claude/`

## Phase 1: Skip the unreadable line in the repair-event scan

## Task 1: Widen the exception handler in _repaired_ids

Covers: REQ-1465001, REQ-1465002

In `src/superclaude/cli/asks/decision_store.py`, function `_repaired_ids` (defined at line 738), change the handler at line 745 from `except ValueError:` to `except (ValueError, RecursionError):  # a damaged line may be anything`, the form the sibling reader `_ask_ids` already uses at line 764. Change no other line. The two production callers keep working unchanged: `_repaired_from` (line 775, call at line 788) and `_install` (line 840, call at line 857) use the result only as a set difference, and `_mirror_path` (line 793) and `copy_mirror` (line 889) reach it through them.

Acceptance criteria:
- `git diff` of `src/superclaude/cli/asks/decision_store.py` shows exactly one changed line, the `except` at line 745, and no other file in `src/` changes
- `_repaired_ids` called on a line of nested brackets deeper than the recursion limit that contains `"repaired"`, followed by a readable repair line, returns only the readable line's id instead of raising `RecursionError` (the same input raised `RecursionError` at `decision_store.py:744` before the change, as the repro at `.dev/troubleshoot/bug-repaired-ids-recursionerror-20261220220921/repro_test.py` recorded)
- `_ask_ids` at line 764 and the callers `_repaired_from` and `_install` are unchanged
- `uv run ruff check src/superclaude/cli/asks/decision_store.py` reports no new error

## Task 2: Add the direct regression test for _repaired_ids

Depends on: Task 1

Covers: REQ-1465001, REQ-1465002, REQ-1465003

In `tests/asks/test_decision_store.py`, add `_repaired_ids` to the import from `superclaude.cli.asks.decision_store` (the file imports `ReadResult, Source, append, read_source` at line 21 today) and add one test named in the file's long-sentence style, for example `test_a_deeply_nested_damaged_line_is_skipped_by_the_repair_event_scan`. The test builds the damaged line as `b"[" * depth + b'"repaired"' + b"]" * depth` with `depth = 100_000`, appends a newline and one readable line `{"event": "repaired", "event_id": "r1"}` plus a newline, and asserts that `_repaired_ids(data) == {"r1"}`. Add a second assertion in the same test that a damaged line holding only the deep nesting and no readable line gives an empty set, and one that a readable `repaired` line alone still gives `{"r1"}` (the behavior for readable lines is unchanged).

Acceptance criteria:
- the new test passes with Task 1 applied and raises `RecursionError` from `_repaired_ids` at `decision_store.py:744` when the handler of Task 1 is reverted to `except ValueError:`
- `uv run pytest tests/asks/test_decision_store.py -q` passes, existing tests included
- only `tests/asks/test_decision_store.py` changes in this task

## Phase 2: Show that the mirror copy skips the damaged line

## Task 3: Add the mirror-copy regression tests through copy_mirror

Depends on: Task 1

Covers: REQ-1465001, REQ-1465002, REQ-1465003

In `tests/asks/test_decision_store.py`, add `Checkout` and `copy_mirror` to the import from `superclaude.cli.asks.decision_store` (and `datetime`, `timezone` from `datetime` if absent) and add two tests that drive `copy_mirror(Source(...), Checkout(...), remaining, now=...)` directly, with every root under `tmp_path`. Do not import fixtures from `tests/asks/test_decision_rollup.py` and do not edit that file: build the files by hand, as that file's `World` helper does. A `Source("issue-989", tmp_path / "issue-989")` has its ledger at `source.path` (`<root>/.dev/decisions/issue-989.jsonl`), and a `Checkout(tmp_path / "Coordinator")` keeps its mirrors in `coordinator.folder`; create both parent folders with `mkdir(parents=True)`, pass `remaining=lambda: 100.0`, and pass a fixed `now`, for example `datetime(2026, 12, 18, 10, 15, tzinfo=timezone.utc)`.

The first test, named for the kept-mirror case, writes a source holding one valid first line, the deeply nested damaged line of Task 2 (the 100000-deep line) and a newline, and a mirror at `coordinator.folder / "issue-989.jsonl"` holding the same first line and then a different second line, so the mirror is not a byte prefix. It asserts that `copy_mirror` returns without raising, with `status == "diverged"` and `reason == "mirror_diverged"`, that the mirror bytes are unchanged and that no `issue-989.diverged-*` file exists (the existing rule: a diverged mirror is kept unless the source holds a `repaired` event the mirror lacks).

The second test, named for the repaired-continuation case, writes the same source plus one readable line `{"event": "repaired", "event_id": "repaired:issue-989.jsonl:later"}` after the damaged line, with the same non-prefix mirror. It asserts that the result has `status == "copied"` and a `renamed` path `issue-989.diverged-20261218T101500Z.jsonl` in the coordinator folder holding the old mirror bytes whole, and that the new mirror equals the source's committed bytes (the readable `repaired` event still selects the rename-and-recopy path, so selection and divergence for readable lines are unchanged).

Acceptance criteria:
- both tests pass with Task 1 applied, and both fail with `RecursionError` raised through `_install` (`decision_store.py:857`) or `_repaired_from` (`decision_store.py:788`) when the handler of Task 1 is reverted
- the first test shows the damaged line does not turn a kept mirror into an exception, and the second shows a readable `repaired` event after a damaged line still triggers the rename-and-recopy, matching the existing behavior covered by `tests/asks/test_decision_rollup.py`
- `uv run pytest tests/asks/test_decision_store.py tests/asks/test_decision_rollup.py -q` passes, with `tests/asks/test_decision_rollup.py` unmodified
- `uv run ruff check tests/asks/test_decision_store.py` reports no new error
- with Tasks 1 to 3 applied, `make lint`, `make test` and `make verify-sync` are run and their output is saved to `./artifacts/t3-make-checks.log`; `make lint` and `make test` report no failure in `src/superclaude/cli/asks/decision_store.py` or `tests/asks/test_decision_store.py`, and the only `make verify-sync` failure lines are `MISSING in .claude/` lines, the closing `Drift detected!` line that they cause and make's own error line for the `verify-sync` target; any other failure line, or any failure line other than those two closing lines that names a path outside `.claude/`, is a new failure
- only `tests/asks/test_decision_store.py` changes in this task, and the whole change stays within the two allowed files
