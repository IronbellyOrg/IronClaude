# Finding outcomes, issue 1778 (24 findings)

- C-0724: fixed (75ab3ac46e, part 1), the current story list is read.
- C-0852: fixed (75ab3ac46e, part 1), a cut title with no space stays within 110 characters.
- C-0819: fixed (75ab3ac46e, part 1), the derive step takes a task only when it holds the skill's fixed item lines.
- C-0820: fixed (75ab3ac46e, part 1), a half-written last record line is cut off.
- C-0821: fixed (75ab3ac46e, part 1), a create answer with no id is recorded as unknown.
- C-0822: fixed (75ab3ac46e, part 1), a partial apply reports `stop` and exits 1.
- C-0851: fixed (75ab3ac46e, part 1), written texts are kept when prepared again.
- C-0861: limit documented (75ab3ac46e), stronger tie not built, open.
- C-0725: fixed, an unexpected error is one `E-ITER-INTERNAL` line and a non-JSON GitHub answer is `E-ITER-GH-READ` (`test_an_unexpected_error_is_one_line_and_one_record`, `test_a_github_answer_that_is_not_json_is_a_failed_read`).
- C-0727: fixed, an approval time without a zone is refused when recorded and when applied (`test_ruling_approve_refuses_a_time_without_a_zone`, `test_a_recorded_approval_time_without_a_zone_is_refused_with_no_write`).
- C-0728: fixed, team file values a later step cannot use are refused with their key path (`test_a_value_a_later_step_cannot_use_is_refused`).
- C-0729: fixed, a template is filled in one pass (`test_a_value_is_never_read_as_a_field`).
- C-0730: fixed, a missing or deleted prerequisite is `not-found` (`test_a_prerequisite_github_does_not_hold_is_not_found`).
- C-0731: fixed, a card ruling is checked when recorded (`test_a_card_ruling_no_step_can_read_is_refused`).
- C-0825: fixed, the apply notes get their heading (`test_the_apply_notes_get_one_heading`).
- C-0726: part 3
- C-0823: part 3
- C-0824: part 3
- C-0826: part 3
- C-0827: part 3
- C-0828: part 3
- C-0829: part 3
- C-0862: part 3
- C-0863: part 3

## Files

No file was removed, moved or merged.

## Checks

- `uv run pytest tests/skills -q -k iteration`: 583 passed, 1 skipped.
- `uv run pytest tests/commands -q -k iteration`: 12 passed.
- `make sync-dev && make verify-sync`: pass.
- `make lint`: pass. `ruff format --check src tests`: pass.
- Changed files (`git diff --cached --name-only`) outside the allowed list of `./source.md`: `scripts/lib/cards.py`, because the card word lists it used moved to `data/vocabulary.json` so that `rulings.py` reads the same lists. Also the task records under `.dev/tasks/`, which are always staged.

## Pull request

Opened with `/sc:pr-submit --monitor 3` against `integration` of `IronbellyOrg/IronClaude`; it refers to issue 1778 with "Refs".
