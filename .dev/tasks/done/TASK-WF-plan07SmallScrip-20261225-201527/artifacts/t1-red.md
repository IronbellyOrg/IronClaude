# Task 1: the failing run before any script change

Run: `uv run pytest tests/skills/test_sc_recommend_routing_contract.py tests/hooks/test_ask_format_check.py tests/hooks/test_ic_launcher_args.py -v`
Saved as `./artifacts/t1-red.log` (182 lines). Result line (`./artifacts/t1-red.log:182`): 5 failed, 120 passed.

## Failing tests (new behaviour) and their cause in today's scripts

- `tests/skills/test_sc_recommend_routing_contract.py::test_hook_prints_the_reminder_as_json_the_model_receives` (`./artifacts/t1-red.log:37`): the script prints the reminder as plain text with `cat <<'EOF'`, `src/superclaude/hooks/scripts/sc-recommend-phase0.sh:38`, so the output is not JSON.
- `tests/hooks/test_ask_format_check.py::test_a_plain_task_command_starts_no_checker[orca orchestration task-list --json]` (`./artifacts/t1-red.log:118`): the condition `*ask*` at `src/superclaude/hooks/scripts/ask-format-check.sh:272` matches the letters `ask` inside `task-list`, so the Python check starts.
- `tests/hooks/test_ask_format_check.py::test_a_plain_task_command_starts_no_checker[orca orchestration task-create --title x]` (`./artifacts/t1-red.log:119`): the same line 272 matches `ask` inside `task-create`.
- `tests/hooks/test_ask_format_check.py::test_a_question_flag_without_the_word_ask_in_the_command_is_checked` (`./artifacts/t1-red.log:120`): the command holds no `ask`, so `src/superclaude/hooks/scripts/ask-format-check.sh:273` ends the script before the check. (The word `tasks` in the description lets the input pass the raw test at line 132.)
- `tests/hooks/test_ic_launcher_args.py::test_both_start_lines_expand_the_argument_array_in_the_safe_form` (`./artifacts/t1-red.log:130`): `src/superclaude/scripts/ic:128` and `:130` expand the array as a bare `"${claude_args[@]}"`.

## New tests that pass today (must pass before and after)

- `test_a_command_that_may_hold_a_question_reaches_the_checker`, seven commands (`./artifacts/t1-red.log:121-127`): `ask` after a space, a tab and a line break; `ask` after a quote; `task-show --question x`; `task-show --ques"tion" 'x'`; `task-show --ques\tion x` with a real backslash.
- `test_an_orchestration_ask_keeps_its_printed_result`, two commands (`./artifacts/t1-red.log:128-129`): the plain ask and the ask after another command on a second line, each with the replies `GOOD` and `BAD`.
- `test_the_stand_in_claude_receives_exactly_these_arguments`, four argument cases (`./artifacts/t1-red.log:131-134`).

## Tests that existed before this task

All pass: the 120 passed tests are the 13 new passing cases above plus 107 earlier ones; the 5 failures are all new tests. The earlier `test_bash_orchestration_ask_good_and_bad` passes at `./artifacts/t1-red.log:90`.
