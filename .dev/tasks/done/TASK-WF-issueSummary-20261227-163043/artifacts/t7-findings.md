# Issue 1778: one outcome line per finding (part 1 of 3)

- C-0724: fixed, the current story list is read (`number`); tests `test_the_story_list_the_planning_skill_builds_today_is_read_whole` and the current-shape flow test.
- C-0852: fixed, a title with no space is cut to 110; test `test_a_cut_title_never_passes_the_limit`.
- C-0819: fixed, derive takes only a task that holds the item template's fixed lines; test `test_a_hand_made_task_of_a_wanted_name_is_not_taken_and_its_subtasks_are_left_alone`.
- C-0820: fixed, a half-written last record line is cut off; test `test_a_half_written_last_record_line_is_cut_off_and_nothing_is_made_twice`.
- C-0821: fixed, an answer with no id is recorded unknown; test `test_a_create_answer_with_no_id_is_never_recorded_as_created`.
- C-0822: fixed, a partial apply stops with exit 1; test `test_a_refused_settle_write_is_a_stop_and_not_ok`.
- C-0851: fixed, written texts are kept; test `test_preparing_the_texts_again_keeps_what_was_written`.
- C-0861: limit documented, stronger tie not built, open (security finding, report before merge); test `test_the_headers_and_the_skill_say_the_checks_do_not_prove_an_approval`.
- C-0725: part 2
- C-0727: part 2
- C-0728: part 2
- C-0729: part 2
- C-0730: part 2
- C-0731: part 2
- C-0825: part 2
- C-0726: part 3
- C-0823: part 3
- C-0824: part 3
- C-0826: part 3
- C-0827: part 3
- C-0828: part 3
- C-0829: part 3
- C-0862: part 3
- C-0863: part 3

## Record

- No file was removed, moved or merged.
- `uv run pytest tests/skills -q -k iteration`: 550 passed, 1 skipped (562 passed with the command tests in one run, `./final-test-1.md`).
- `uv run pytest tests/commands -q -k iteration`: 12 passed.
- `make sync-dev` and `make verify-sync`: all components in sync. `make lint`: all checks passed.
- Changed files are the ClickUp skill, three planning skill headers, and three test files.
- The pull request is opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` and names issue 1778 with "Refs".

## Known notes

- A previous story read from the current story list has no title; unless the story is also in the new plan it stays empty in the review data of the run (the preview text prints no story titles there).
- Whether ClickUp rewrites bare links in a description is unverified; a retry would then stop without creating a duplicate.
- A person task's name holds its story count, so an added story changes the name (behaviour unchanged here).
