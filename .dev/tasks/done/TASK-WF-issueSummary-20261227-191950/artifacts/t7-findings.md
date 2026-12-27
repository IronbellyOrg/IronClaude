# Finding outcomes, issue 1778 (24 findings)

- C-0724: fixed (75ab3ac46e, part 1), the current story list is read.
- C-0852: fixed (75ab3ac46e, part 1), a cut title with no space stays within 110 characters.
- C-0819: fixed (75ab3ac46e, part 1), the derive step takes a task only when it holds the skill's fixed item lines.
- C-0820: fixed (75ab3ac46e, part 1), a half-written last record line is cut off.
- C-0821: fixed (75ab3ac46e, part 1), a create answer with no id is recorded as unknown.
- C-0822: fixed (75ab3ac46e, part 1), a partial apply reports `stop` and exits 1.
- C-0851: fixed (75ab3ac46e, part 1), written texts are kept when prepared again.
- C-0861: limit documented (75ab3ac46e), stronger tie not built, open.
- C-0725: fixed (d4a80d7abb, part 2), an unexpected error is one line.
- C-0727: fixed (d4a80d7abb, part 2), an approval time without a zone is refused.
- C-0728: fixed (d4a80d7abb and f90548eac5, part 2), unusable team file values are refused.
- C-0729: fixed (d4a80d7abb, part 2), a template is filled in one pass.
- C-0730: fixed (d4a80d7abb, part 2), a missing prerequisite is `not-found`.
- C-0731: fixed (d4a80d7abb, part 2), a card ruling is checked when recorded.
- C-0825: fixed (d4a80d7abb, part 2), the apply notes get their heading.
- C-0726: fixed, a refresh marks waves not ended before it writes (`test_a_refresh_that_fails_resumes_at_wave_1_and_the_next_one_at_wave_2`).
- C-0823: fixed, `status` writes its line to the run record (`test_status_writes_its_line_to_the_record`).
- C-0824: fixed, kept judgments are saved by signature (`test_a_second_pairs_before_check_links_keeps_every_judgment`).
- C-0826: fixed, glued and grouped write flags are refused (`test_a_glued_write_or_repository_flag_is_refused`).
- C-0827: fixed, each text is scanned once for references (`test_a_reference_is_found_by_the_same_rules`).
- C-0828: fixed, closed pull requests are read no further than the start date (`test_closed_pull_requests_are_read_no_further_than_the_first_old_page`).
- C-0829: fixed, a pull stopped while writing leaves no current snapshot (`test_a_pull_stopped_while_writing_leaves_no_current_snapshot`).
- C-0862: fixed, run files are written whole, steps unfinish before writing, and one step holds a run at a time (`test_run_writes.py`).
- C-0863: fixed, the write plan is current by content (`test_the_write_plan_is_current_by_content_not_by_file_time`).

## Files

No file was removed, moved or merged. One test file was added: `tests/skills/iteration_plan/test_run_writes.py`.

## Checks

- `uv run pytest tests/skills -q -k iteration`: 626 passed, 1 skipped.
- `uv run pytest tests/commands -q -k iteration`: 12 passed.
- `make sync-dev && make verify-sync`: pass.
- `make lint`: pass. `ruff format --check src tests`: pass.
- Changed files (`git diff --cached --name-only`) outside the allowed list of `./source.md`: `scripts/lib/cards.py`, `closeout.py`, `handoffs.py`, `intake.py` and `live.py`, because their run-file writes go through the new whole-file write or skip its temporary files; `scripts/lib/rulings.py`, `gh.py` and `links.py` are listed there. `tests/skills/iteration_plan/test_run_writes.py`, the new tests; `test_select.py` and `test_assign.py`, the stopped-write tests. Also the task records under `.dev/tasks/`, which are always staged.

## Pull request

Opened with `/sc:pr-submit --monitor 3` against `integration` of `IronbellyOrg/IronClaude`; it refers to issue 1778 with "Refs".
