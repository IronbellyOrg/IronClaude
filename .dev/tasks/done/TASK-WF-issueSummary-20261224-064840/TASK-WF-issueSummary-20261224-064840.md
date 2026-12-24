---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-064840
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Compare the results of renamed tests and refuse new tests that did not pass

Source: ./source.md
Goal: `scripts/ci_selection.py check --phase compare` no longer accepts a renamed test whose result changed, or a new test that did not pass, because a name was listed as expected.

## Constraints

- Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.

## Phase 1: Rename lines are read

## Task 1: Read rename lines from the expected-differences file

In `scripts/ci_selection.py`, next to `load_expected` (line 970), add one small helper that splits an entry of the form `old-id -> new-id` into its two ids and returns nothing for any other entry. Both sides must be full node ids (a `.py` path followed by `::`), so that a plain id with ` -> ` inside a parameter stays a plain entry. `load_expected` keeps returning entry to reason, so a rename line is one entry keyed by the whole `old-id -> new-id` text. It raises `InputError` when two different rename lines use the same old id or the same new id, because two old tests must never be accepted as one new test. Update its docstring.

Add tests in `tests/ci_support/test_selection_check.py` beside `test_the_expected_file_is_read_with_a_tab_before_the_reason`.

Acceptance criteria:
- A rename line with and without a tab reason is read, and the helper returns its two ids.
- A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames.
- A file with two rename lines that share an old id, or share a new id, raises `InputError` (the command exits 2).
- The existing test of `load_expected` passes unchanged, and `_cmd_check` (line 1214) needs no change.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 2: Paired results are compared

## Task 2: Compare the two results of each rename pair

Depends on: Task 1

In `check_compare` (`scripts/ci_selection.py:1033`), a rename pair applies to a compared entry when the old id is only in its baseline and the new id is only in its candidate. An applied pair replaces the two one-sided differences and marks the expected entry as used. Equal results give one note naming both ids with the reason. Different results are one difference, `old-id -> new-id: <old result> became <new result>`, reported like a changed result under an unchanged name: the expected file never accepts it, and a ledger row that approves a loss and covers either id still does. A pair that does not apply stays an "unused expected entry" note, and the ids are compared as before.

Covers: REQ-1691002

Acceptance criteria:
- A pair with the same result (`passed` to `passed`, and `skipped` to `skipped`) gives no problem and one note that names both ids, and the command exits 0.
- A pair going from `passed` to `skipped` is a problem whose text names both ids and both results.
- A pair going from `skipped` to `passed` is a problem without a ledger row and accepted with one.
- A pair whose old id is still in the candidate, or whose new id is already in the baseline, is listed as unused and hides no difference.
- The existing compare tests pass unchanged, including `test_an_expected_file_does_not_cover_a_changed_outcome_or_an_unlisted_file`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 3: New tests that did not pass are refused

## Task 3: Refuse a candidate-only result other than passed

Depends on: Task 2

In `check_compare`, a test that is only in the candidate, or is the new id of an applied rename pair with a different result, and whose result is not `passed`, is a problem that neither the expected file (by id or by whole file) nor a ledger row can accept. The only accepted non-passing new test is the new id of an applied rename pair with the same result. Word the problem line so that it stays true when a ledger row exists (it must not say "no ledger row" for these). Update the `check_compare` docstring, the compare paragraph of `CHECK_EPILOG` (line 1248) and the `--expected` help (line 2040).

A file skipped as a whole records no test ids (F1). So an expected entry is also a problem when its file (for a rename line, the new id's file) is in `skipped_files` of any candidate `record.json`, whether or not a rename pair applies and whatever the ledger says. The problem line names the whole entry (F1).

Add tests in `tests/ci_support/test_selection_check.py` beside the expected-file tests.

Covers: REQ-1691001, REQ-1691003, REQ-1691004

Acceptance criteria:
- With the old and new ids listed as two plain lines, a test going from `passed` to `skipped` under a new name makes the command exit 1, and its output names both ids (the old one on its expected note, the new one on the failure line).
- With the same two ids paired by a rename line, the command exits 1 and the failure line names both.
- A new test that did not pass fails when its id is listed, when its whole file is listed, and when a ledger row that approves a loss covers it; a pair going from `passed` to `failed` also fails with a ledger row.
- A new test that passed and is listed as expected is still a note and not a problem.
- A passed test renamed into a file skipped as a whole makes the command exit 1 and name both ids, in one test with two plain lines and one with a rename line plus a ledger row that approves a loss (F1).
- `uv run pytest tests/ci_support/test_selection_check.py` passes.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 4: The guide matches the tool

## Task 4: Describe rename lines and the result rules in the developer guide

Depends on: Task 3

In `docs/developer-guide/test-suite-and-ci.md`, rewrite the compare part of the `check` bullet (line 88). Say how to write `old-id -> new-id` with the optional tab and reason, that the two results are compared inside one lane or lane group, that the expected file never accepts a changed result while a ledger row still can, and that a new test that did not pass is refused whatever the expected file or the ledger says, unless a rename line pairs it with an old test with the same result. Remove the unqualified claim "a changed outcome is never accepted".

Covers: REQ-1691005

Acceptance criteria:
- Every sentence about compare in that bullet is true of the code after Task 3.
- The bullet shows the rename line format.
- No other section of the guide changes.
