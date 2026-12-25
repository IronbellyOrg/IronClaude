# Task 1: the failing run before any script change

Run: `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py -q`, output in `./artifacts/t1-red.log`. Result line: `251 failed, 4963 passed, 1 warning in 303.06s`.

No script was changed before this run. Every failure below comes from a Task 1 test change; none has another reason.

## Failing tests by cause

| Count | Test | Task 1 change that makes it fail |
|---|---|---|
| 19 | `test_launch_level_guard.py::test_second_name_escape_rows_stay_refused` | second pass of `ESCAPE_BASH`: all 19 rows with the word; the guard allows the `orca-ide` form today |
| 1 | `test_launch_level_guard.py::test_second_name_task9_acceptance_rows` | second pass of the acceptance row `orca terminal send` (the two allowed rows pass) |
| 2 | `test_launch_level_guard.py::test_second_name_trn_routes_at_w` | second pass of the two route rows (`terminal send --text`, `computer type-text`) |
| 1 | `test_launch_level_guard.py::test_second_name_split_by_a_line_continuation_stays_refused` | second pass of corpus row `EDGE17-orca-continuation` |
| 1 | `test_launch_level_guard.py::test_script_is_executable_with_version_line` | expects version 7 |
| 1 | `test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree` | expects version 7 and version 6 absent |
| 67 | `test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused` | second pass of the refused address list: all 67 rows |
| 19 | `test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked` | second pass of the list of every other blocked word: all 19 rows |
| 4 | `test_launch_level_guard_worker.py::test_second_name_worker_done_body_keeps_its_reason` | second pass of the completion-message list: rows `backtick`, `dollar`, `line-break`, `over-8192-bytes` (rows `git-push` and `complete` pass) |
| 3 | `test_launch_level_guard_worker.py::test_both_names_are_refused_with_the_same_decision` | the three named refused `orca-ide` forms |
| 3 | `test_launch_level_guard_worker.py::test_both_names_get_the_same_exit_code_and_refusal_text` | parity test: the three refused forms (the allowed form passes) |
| 1 | `test_launch_level_guard_worker.py::test_a_body_that_holds_either_name_as_a_word_gets_the_same_verdict` | body-word test for the second name |
| 1 | `test_launch_level_guard_worker.py::test_a_send_whose_quoted_text_holds_the_first_names_send_words` | the newly allowed class (refused today under the second name; needs the owner's yes before Task 2) |
| 1 | `test_launch_level_guard_worker.py::test_worktree_create_with_agent_passes_one_guard_and_is_refused_by_the_other[orca-ide]` | the combined two-guard test (the `orca` case passes) |
| 30 | `test_require_orca_worktree_agent.py::test_blocked` | `BLOCK_MESSAGE` is the new exact refusal text |
| 30 | `test_require_orca_worktree_agent.py::test_blocked_with_the_second_name` | second pass of `BLOCKED` (28 rewritten rows) and the two new blocked cases; the two rewritten rows whose command word starts with a dollar sign (`subst-command-word`, `subst-command-word-after-chain`) are blocked today and fail on the refusal text only; `variable-command-word` and `braced-variable-command-word` hold no separate word to rewrite and are not repeated |
| 6 | `test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch` | the five old-version cases now expect "version: 7" in the reason, and the new stale case for version 6 |
| 1 | `test_issue_orca_worktree.py::test_ir4_rejects_pre_integration_guard_version` | expects "version: 7" in the reason |
| 60 | `test_issue_orca_worktree.py`, 39 other launch test functions (ids below) | the shared launch fixture (`tests/skills/test_issue_orca_worktree.py:1491`) now writes an installed guard that says version 7, which the script's constant (still version 6) reads as stale, so the launch is refused |

Total: 19 + 1 + 2 + 1 + 1 + 1 + 67 + 19 + 4 + 3 + 3 + 1 + 1 + 1 + 30 + 30 + 6 + 1 + 60 = 251.

How the last row was checked: one failure was read in the log (`test_la1_launch_argument_list_is_exact`: status `failed` in place of `launched`), and all of these tests build their worktree through the fixture that holds line 1491. It was not proved test by test; the Task 2 run, where the script constant becomes version 7, is the proof.

## Passing as required

No failure in: `test_second_name_none_rows_stay_allowed`, `test_second_name_send_in_an_ordinary_session_is_allowed`, `test_second_name_send_and_ask_stay_allowed`, `test_second_name_read_only_forms_stay_allowed`, `test_second_name_allowed_forms_and_lookalikes`, `test_allowed_with_the_second_name`, `test_the_name_helper_rewrites_only_the_separate_word`.

## Every failing test id

- `tests/hooks/test_launch_level_guard.py::test_script_is_executable_with_version_line`
- `tests/hooks/test_launch_level_guard.py::test_the_guard_and_its_mirror_carry_stamp_six_and_agree`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide agent launch --name w]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide agent launch --name -h x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide terminal send]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide terminal send --text approved]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide computer type-text approved]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide automations run x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide orchestration send x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide orchestration dispatch x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide worktree create --name x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[ls; orca-ide agent launch]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills install x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills update x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills share x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills installed foo]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide --json skills get x]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills get *]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills list *]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_escape_rows_stay_refused[orca-ide skills get orchestratio[n]]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_task9_acceptance_rows[payload0-LL-ESCAPE]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_trn_routes_at_w[TRN-4-orca-send]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_trn_routes_at_w[TRN-4-orca-type]`
- `tests/hooks/test_launch_level_guard.py::test_second_name_split_by_a_line_continuation_stays_refused`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command0]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command1]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command2]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command3]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command4]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command5]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command6]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide orchestration ask --from term_1d62 --question plan-ready --timeout-ms 600000 --To run:r1]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command8]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide orchestration ask --from term_1d62 --question plan-ready --timeout-ms 600000 --TO=run:r1]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command10]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command11]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command12]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command13]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command14]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command15]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command16]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command17]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command18]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command19]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command20]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command21]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command22]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command23]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command24]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command25]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command26]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command27]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command28]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command29]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide orchestration send \\\n--to dispatch:ctx_o --type heartbeat]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command31]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command32]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command33]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command34]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command35]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command36]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command37]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command38]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command39]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command40]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command41]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command42]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command43]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command44]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command45]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command46]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command47]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command48]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command49]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide orchestration ask --from term_1d62 --question plan-ready --timeout-ms 600000 --ru run_other]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command51]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide orchestration send x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command53]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command54]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command55]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command56]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command57]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command58]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command59]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[command60]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide --foo status orchestration send --to dispatch:ctx_o]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide --foo status orchestration send --to @all]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide --json orchestration send --to dispatch:ctx_o]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide --version orchestration send --to dispatch:ctx_o]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide *status orchestration send --to dispatch:ctx_o]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_address_forms_stay_refused[orca-ide ?tatus orchestration ask --to @all]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_worker_done_body_keeps_its_reason[backtick]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_worker_done_body_keeps_its_reason[dollar]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_worker_done_body_keeps_its_reason[line-break]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_worker_done_body_keeps_its_reason[over-8192-bytes]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide orchestration dispatch x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide orchestration reply --id msg_x --body hi]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide terminal send --text approved]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide worktree create --name x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide agent launch --name w]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide --foo status orchestration dispatch x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide --foo status worktree create --name x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide --foo worktree list worktree create]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide orchestration dispatch x --note --help]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide * --help]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide worktree list *]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide * status orchestration send --to dispatch:ctx_o]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide agent launch --name w --help]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide skills install x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide skills update x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide skills share x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide skills installed foo]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide skills get *]`
- `tests/hooks/test_launch_level_guard_worker.py::test_second_name_other_words_stay_blocked[orca-ide --json skills get x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_get_the_same_exit_code_and_refusal_text[to-option]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_get_the_same_exit_code_and_refusal_text[line-break]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_get_the_same_exit_code_and_refusal_text[dollar-in-quoted-body]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_are_refused_with_the_same_decision[orca worktree create --agent claude --prompt x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_are_refused_with_the_same_decision[orca terminal send --text x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_both_names_are_refused_with_the_same_decision[/usr/local/bin/orca orchestration worker-start --name x]`
- `tests/hooks/test_launch_level_guard_worker.py::test_a_send_whose_quoted_text_holds_the_first_names_send_words`
- `tests/hooks/test_launch_level_guard_worker.py::test_a_body_that_holds_either_name_as_a_word_gets_the_same_verdict`
- `tests/hooks/test_launch_level_guard_worker.py::test_worktree_create_with_agent_passes_one_guard_and_is_refused_by_the_other[orca-ide]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[bare-create]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[create-with-other-flags]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-cd-and]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[dollar-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[backtick-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[abs-path]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[env-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[sudo-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[command-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-pipe]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[second-line]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[after-comment-line]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[agent-first-bare-second]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[bare-first-agent-second]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[agent-in-other-command]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[inner-bare-in-agent-command]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[inner-bare-in-quoted-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subshell]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[if-condition]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[or-chain]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[background]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[assignment-prefix]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[redirect-after]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[continuation]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[global-option-first]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[shell-heredoc]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subst-command-word]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[variable-command-word]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[braced-variable-command-word]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked[subst-command-word-after-chain]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[bare-create]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[create-with-other-flags]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[after-cd-and]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[dollar-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[backtick-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[abs-path]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[env-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[sudo-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[command-wrapper]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[after-pipe]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[second-line]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[after-comment-line]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[agent-first-bare-second]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[bare-first-agent-second]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[agent-in-other-command]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[inner-bare-in-agent-command]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[inner-bare-in-quoted-subst]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[subshell]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[if-condition]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[or-chain]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[background]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[assignment-prefix]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[redirect-after]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[continuation]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[global-option-first]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[shell-heredoc]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[subst-command-word]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[subst-command-word-after-chain]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[ide-bare-create]`
- `tests/hooks/test_require_orca_worktree_agent.py::test_blocked_with_the_second_name[ide-abs-path]`
- `tests/skills/test_issue_orca_worktree.py::test_la1_launch_argument_list_is_exact`
- `tests/skills/test_issue_orca_worktree.py::test_la2_launch_record_is_private_and_published_before_the_launch[worktree-False-worktree]`
- `tests/skills/test_issue_orca_worktree.py::test_la2_launch_record_is_private_and_published_before_the_launch[full-False-full]`
- `tests/skills/test_issue_orca_worktree.py::test_la2_launch_record_is_private_and_published_before_the_launch[full-True-full-submit\nironbelly/issue-302\n]`
- `tests/skills/test_issue_orca_worktree.py::test_la2_launch_nonce_is_fresh_for_every_launch`
- `tests/skills/test_issue_orca_worktree.py::test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[nonzero]`
- `tests/skills/test_issue_orca_worktree.py::test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[ok-false]`
- `tests/skills/test_issue_orca_worktree.py::test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[not-json]`
- `tests/skills/test_issue_orca_worktree.py::test_la3_launch_failure_removes_the_record_and_prints_a_hand_command[timeout]`
- `tests/skills/test_issue_orca_worktree.py::test_la3_launch_with_an_unwritable_record_store_makes_no_launch_call`
- `tests/skills/test_issue_orca_worktree.py::test_la4_launch_record_update_failure_never_says_to_rerun_the_claim`
- `tests/skills/test_issue_orca_worktree.py::test_la4_launch_entry_is_written_even_when_the_shim_check_fails`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_passes_on_either_text[tag]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_passes_on_either_text[question]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_retries_up_to_five_times`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_passes_on_the_session_name_in_the_tab_title`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[other]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[no-stamp]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[no-clock]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[nonce-not-hex]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[stamp-too-long]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[none]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_ignores_a_title_that_is_not_ccsessions[int]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_title_may_appear_on_a_later_try`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_failure_keeps_the_launch_and_warns[no-match]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_failure_keeps_the_launch_and_warns[unreadable]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_shim_check_failure_keeps_the_launch_and_warns[no-tail]`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_without_a_terminal_handle_warns_and_reads_nothing`
- `tests/skills/test_issue_orca_worktree.py::test_la5_launch_handle_is_found_anywhere_in_the_result`
- `tests/skills/test_issue_orca_worktree.py::test_la6_launch_with_the_hook_installed_has_only_the_l2_warning[default]`
- `tests/skills/test_issue_orca_worktree.py::test_la6_launch_with_the_hook_installed_has_only_the_l2_warning[config-dir-same]`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_launched_result_states_the_release_and_both_layers`
- `tests/skills/test_issue_orca_worktree.py::test_launch_result_file_equals_the_printed_launched_json`
- `tests/skills/test_issue_orca_worktree.py::test_launch_result_file_is_not_rewritten_by_an_already_launched_call`
- `tests/skills/test_issue_orca_worktree.py::test_launch_result_file_write_failure_leaves_the_printed_json_unchanged`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_l2_status_follows_the_git_hook_path[no-file-absent]`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_l2_status_follows_the_git_hook_path[not-executable-absent]`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_l2_status_follows_the_git_hook_path[foreign-executable-absent]`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_l2_status_follows_the_git_hook_path[hooks-path-unsupported]`
- `tests/skills/test_issue_orca_worktree.py::test_ir6_l2_status_follows_the_git_hook_path[hooks-path-elsewhere-unsupported]`
- `tests/skills/test_issue_orca_worktree.py::test_ir7_l2_absent_warns_and_the_launch_proceeds`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_ok_changes_nothing_and_starts_no_agent[worktree]`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_ok_changes_nothing_and_starts_no_agent[full]`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_ok_changes_nothing_and_starts_no_agent[full-submit]`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_passes_a_held_chain_through_the_real_check`
- `tests/skills/test_issue_orca_worktree.py::test_enforce_exempts_a_rendered_stage_block_from_the_route_floor`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-five]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-four]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-one]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-six]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_each_failing_condition_refuses_the_launch[wrong-version-line-three]`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_rejects_pre_integration_guard_version`
- `tests/skills/test_issue_orca_worktree.py::test_ir4_non_linux_host_is_refused`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_launch_record_never_follows_a_planted_temp_symlink`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_launch_is_remembered_when_the_issue_is_reclaimed_inside_the_worktree`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_launch_is_remembered_in_the_worktree_for_a_later_main_checkout_claim`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_a_replacement_worktree_does_not_inherit_the_old_launch_entry`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_round2_prompt_of_a_live_launch_is_kept`
- `tests/skills/test_issue_orca_worktree.py::test_c9_handback_round_two_renders_past_a_kept_prompt`
- `tests/skills/test_issue_orca_worktree.py::test_pr425_round2_prompt_is_rendered_again_for_a_replacement_worktree`
- `tests/skills/test_issue_orca_worktree.py::test_launch_from_a_detached_head_works_below_full_submit_and_fails_at_it`
- `tests/skills/test_issue_orca_worktree.py::test_ws_the_file_exists_before_the_agent_starts_and_the_launch_accepts_it`
- `tests/skills/test_issue_orca_worktree.py::test_route_floor_pass_leaves_the_launch_as_before`
- `tests/skills/test_issue_orca_worktree.py::test_route_floor_a_rendered_stage_block_passes_whatever_the_chain_is`
- `tests/skills/test_issue_orca_worktree.py::test_route_floor_the_verb_handoff_create_and_launch_agree_on_a_held_chain`
