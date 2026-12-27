argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=105 of=111 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t5-red-20261226T231237Z-78eeac6b.log sha256=78eeac6bb19f609e1f874d75320eb81bdbb5a7ba0d8711c7c1f1e90e50d2aa5a bytes=8666 lines=111 redactions=0
@@ raw 7-111 sha256=c7fe31062e82fb2d59fa33984a46fb902066d85bc6e57ea271024286b8dfc024
=================================== FAILURES ===================================
___ test_run_holds_the_four_runs_of_the_pilot_case_and_leaves_no_work_entry ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:939: in test_run_holds_the_four_runs_of_the_pilot_case_and_leaves_no_work_entry
    code, models, out = bench()
                        ^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
_________________ test_a_stopped_run_goes_on_where_it_stopped __________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:964: in test_a_stopped_run_goes_on_where_it_stopped
    bench(Models(executor=stops))
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
______________ test_a_side_that_breaks_once_is_run_again_at_once _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:977: in test_a_side_that_breaks_once_is_run_again_at_once
    code, models, out = bench(Models(executor=[BREAK, deliver, deliver, deliver, deliver]))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
__ test_a_side_that_breaks_twice_pauses_the_command_and_its_pair_is_left_out ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:985: in test_a_side_that_breaks_twice_pauses_the_command_and_its_pair_is_left_out
    code, models, out = bench(Models(executor=[BREAK, BREAK]))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
____ test_a_side_with_one_broken_line_in_the_file_gets_exactly_one_more_run ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:999: in test_a_side_with_one_broken_line_in_the_file_gets_exactly_one_more_run
    code, models, out = bench(Models(executor=[BREAK, deliver]))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
_ test_a_judge_gets_the_two_records_of_a_pair_and_its_lines_are_appended_once __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1006: in test_a_judge_gets_the_two_records_of_a_pair_and_its_lines_are_appended_once
    code, models, out = bench(judge=judge_of(seen))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
____ test_a_stop_between_the_mark_and_the_append_is_made_good_exactly_once _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1027: in test_a_stop_between_the_mark_and_the_append_is_made_good_exactly_once
    bench(judge=judge_of(seen))
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
___ test_held_records_of_another_kind_or_another_freeze_text_are_left_alone ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1046: in test_held_records_of_another_kind_or_another_freeze_text_are_left_alone
    bench()
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
________________ test_run_starts_no_call_without_what_it_needs _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1069: in test_run_starts_no_call_without_what_it_needs
    refused("the scored run needs the freeze of part 07", pilot=False)
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1066: in refused
    code, models, out = bench(**more)
                        ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
_ test_leftovers_named_xsf_are_removed_and_other_entries_of_the_work_folder_stay _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1091: in test_leftovers_named_xsf_are_removed_and_other_entries_of_the_work_folder_stay
    code, _, _ = bench(Models(adviser_a=lambda spec: seen.append((work / "xsf-dead").exists()) or first))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
_________ test_a_terminate_signal_ends_the_command_through_its_cleanup _________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1099: in test_a_terminate_signal_ends_the_command_through_its_cleanup
    bench(Models(executor=lambda spec: os.kill(os.getpid(), signal.SIGTERM)))
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:908: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_cases'
_____________ test_the_command_run_has_the_options_pilot_and_work ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1107: in test_the_command_run_has_the_options_pilot_and_work
    assert "--pilot" in out and "--work" in out
E   AssertionError: assert ('--pilot' in '')
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_run_holds_the_four_runs_of_the_pilot_case_and_leaves_no_work_entry
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_stopped_run_goes_on_where_it_stopped
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_side_that_breaks_once_is_run_again_at_once
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_side_that_breaks_twice_pauses_the_command_and_its_pair_is_left_out
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_side_with_one_broken_line_in_the_file_gets_exactly_one_more_run
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_judge_gets_the_two_records_of_a_pair_and_its_lines_are_appended_once
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_stop_between_the_mark_and_the_append_is_made_good_exactly_once
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_held_records_of_another_kind_or_another_freeze_text_are_left_alone
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_run_starts_no_call_without_what_it_needs
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_leftovers_named_xsf_are_removed_and_other_entries_of_the_work_folder_stay
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_terminate_signal_ends_the_command_through_its_cleanup
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_command_run_has_the_options_pilot_and_work
12 failed, 401 passed in 53.13s
