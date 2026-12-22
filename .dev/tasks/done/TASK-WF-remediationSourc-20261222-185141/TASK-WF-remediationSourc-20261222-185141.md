---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-185141
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Limit handed-off record cleanup in issue_criteria.py append to the records beside the replaced block

Source: ./source.md
Goal: `append` removes the handed-off header line and handed-off record lines only when they sit directly after a criteria block it replaces, so a fenced example and an unrelated record elsewhere in the target survive, while the record format, the carried-record behaviour and the repository-splitting rule stay as they are.

## Constraints

- The only product file changed is `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the only test file changed is `tests/skills/test_issue_criteria.py`. The development copy under `.claude/` is refreshed by `make sync-dev` and is never staged or edited by hand.
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, the record format and the JSON summary printed by `append` (`status`, `items`, `replaced`, and `handed_off` when a record is carried) stay unchanged.
- The tests run the real script through the `run(...)` helper of `tests/skills/test_issue_criteria.py` and build criteria files with its `_block(tmp_path)` helper, which gives three items with ids `REQ-899001` to `REQ-899003`.

## Phase 1: Pin the contract with regression tests

## Task 1: Add the failing regression test for a fenced example and an unrelated record

Covers: REQ-1612002

In `tests/skills/test_issue_criteria.py`, after `test_a_block_inside_fenced_code_is_left_alone`, add a test named `test_append_keeps_a_fenced_handed_off_example_and_an_unrelated_record`. It builds a criteria file with `_block(tmp_path)` (a source with no handed-off records) and writes a target with no criteria block that holds a text fence containing the line `Handed off to Acme/other-repo: REQ-899001 (split file /w/d/split.md)`, a plain line `Handed off to Acme/x: REQ-899002 (split file /w/y.md)` outside any fence, and the fixed `Handed-off criteria (...)` header text taken from `ic._HANDED_HEADER`, placed once inside the fence. It runs `append`, asserts `replaced` is 0 and `handed_off` is absent from the summary, and asserts that all three lines are still in the target and the file still passes `verify`. Run the new test against the unfixed script and save the failing output to `./artifacts/t1-prefix.log`.

Acceptance criteria:
- The new test exists in `tests/skills/test_issue_criteria.py` and asserts that the fenced record line, the unrelated record line and the fenced header line survive an append whose source has no handed-off records.
- Run on the unfixed script, `uv run pytest tests/skills/test_issue_criteria.py -k fenced_handed_off_example -v` fails because those lines are missing, and the output is saved to `./artifacts/t1-prefix.log` (this is the proof for the criterion that the new test fails on today's code).
- Every other test in the file still passes on the unfixed script.

## Task 2: Add the adjacency and two-block tests

Depends on: Task 1

In `tests/skills/test_issue_criteria.py`, next to the test from Task 1, add `test_append_removes_only_the_records_directly_after_the_replaced_block` and `test_append_removes_the_record_run_after_each_replaced_block`. The first writes a target holding an old block directly followed by the header line and one record line, then a fenced record line and an unrelated record line further down, appends a source without records, and asserts the old block is replaced, the header and the record directly after it are gone, and the fenced and unrelated lines remain. The second writes a target of the form `before`, block, header, record, `middle`, block, header, record, `after` (blocks and lines taken from `_block` and `ic._HANDED_HEADER`), appends a source without records, and asserts `replaced` is 2, one block remains where the first stood, and both header and record runs are gone while `before`, `middle` and `after` remain. Before Task 3 starts, while the script is still unfixed, run `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` and save the output to `./artifacts/t3-mypy-baseline.log` (R1:M-1).

Acceptance criteria:
- Both tests exist in `tests/skills/test_issue_criteria.py` and build their targets from `_block(tmp_path)`, `ic._HANDED_HEADER` and records of the exact shape `Handed off to <owner/repo>: REQ-899001 (split file /path)`.
- The test for the run directly after a replaced block shows the fenced and the unrelated record lines kept, and the test for two blocks shows both record runs removed with one block left.
- The existing tests `test_append_carries_handed_off_lines_after_the_block_and_replaces_them`, `test_a_target_with_two_blocks_ends_with_one_where_the_first_stood` and `test_a_block_inside_fenced_code_is_left_alone` are not edited.

## Phase 2: Narrow the removal in cmd_append

## Task 3: Replace the whole-file handed-off filter with adjacency-only removal

Depends on: Task 2

Covers: REQ-1612001

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, function `cmd_append` (lines 554 to 592 before the change): delete the list comprehension that follows `record = _handed_off_lines(Path(args.criteria))` (lines 578 to 583), which drops every line equal to `_HANDED_HEADER` or matching `_HANDED_LINE` across the whole target. In the `if blocks:` branch, build the set of line indexes to drop from each `(start, end)` pair of `find_blocks(lines)`: the block lines themselves plus the contiguous run of lines starting at `end + 1` whose text (after `rstrip("\r\n")`) equals `_HANDED_HEADER` or matches `_HANDED_LINE`, stopping at the first line that is neither. Skip a line when its index is in that set, and keep the existing rule that the new block is written where the first old block stood. Leave the `else` branch (no block in the target) removing nothing. Keep `record = _handed_off_lines(...)` and the insertion of `_HANDED_HEADER` and the carried records directly after the new block. `find_blocks` already ignores fenced code, so fenced text is never adjacent to a block. The only callers are `build_parser` (`append.set_defaults(func=cmd_append)`) and `main` (`args.func(args)`); neither changes.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_criteria.py -v` passes in full, including the three tests from Tasks 1 and 2 and the existing carry, two-block and fenced-block tests; the output is saved to `./artifacts/t3-test.log`.
- Running `append` with a source that has no records on a target holding a fenced handed-off example and an unrelated record leaves both lines in the file, and the printed summary keeps its keys `status`, `items`, `replaced` (and `handed_off` only when a record is carried).
- `_handed_off_lines`, `_HANDED_HEADER`, `_HANDED_LINE`, `render_block`, `find_blocks` and `check_block` are unchanged, and `build_parser` and `main` are not edited.
- No new mypy errors (R1:M-1): `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` reports no error that is absent from the baseline `./artifacts/t3-mypy-baseline.log` saved before this task.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:605

## Phase 3: Cover the edge cases

## Task 4: Add tests for line endings, a final unterminated record and a separated record

Depends on: Task 3

In `tests/skills/test_issue_criteria.py`, add `test_append_replaces_a_crlf_record_run_after_the_block`, `test_append_handles_a_last_record_line_without_a_newline` and `test_a_record_separated_from_the_block_by_a_blank_line_is_kept`. The first writes a target with the old block followed by a header line and a record line ending in `\r\n`, appends a source that carries one valid record, and asserts the target ends with the new block, the header and exactly one copy of the carried record. The second writes a target whose last line is a record directly after the old block with no trailing newline, appends a source without records, and asserts the record is gone and the file passes `verify`. The third writes a target with a blank line between the old block and a record, appends a source without records, and asserts the record line is still there (a record that is not directly after the block is user text), documenting the narrower rule.

Acceptance criteria:
- The three tests exist and pass with `uv run pytest tests/skills/test_issue_criteria.py -v`; the output is saved to `./artifacts/t4-test.log`.
- A repeated append of a source with a record leaves one copy of the header and one copy of each record after the block (the idempotence the existing carry test relies on is still true for CRLF input).
- No product file is changed by this task.

## Phase 4: Document the contract and run the gates

## Task 5: Update the append contract text and refresh the development copy

Depends on: Task 4

Covers: REQ-1612003

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, update the `append` entry of the module docstring (lines 17 to 20 before the change) so it says that `append` removes every block from the target outside fenced code, writes the one block where the first stood (else at the end), and also removes the handed-off header and record lines that sit directly after each removed block, leaving every other line of the target, fenced code included, untouched. Change no code in this task. Then run `make sync-dev` so the generated development copy of the script matches the source (that copy is never edited by hand and never staged) and save the output of the checks to `./artifacts/t5-gates.log`.

Acceptance criteria:
- The docstring names the adjacent-record removal and the untouched fenced code, and the only differences from the previous file in this task are docstring lines.
- `make lint` and `make verify-sync` both pass, and their output is saved to `./artifacts/t5-gates.log`.
- `uv run pytest tests/skills/test_issue_criteria.py -v` still passes after the docstring edit.
- No new mypy errors (R1:M-1): `uv run --extra dev mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` reports no error that is absent from the baseline `./artifacts/t3-mypy-baseline.log` saved before Task 3.
- `git status --short` shows no `.claude/` path (the development copy is ignored by git), and the tracked files it lists are the source script and the test file, with `.dev/tasks` staged.
