argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=63 of=69 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t6-red-20261226T232224Z-a2393dc7.log sha256=a2393dc739c23ec6db7ca41be2c5f1aac2579e1477977ab25ca9bf25189c4cf6 bytes=5290 lines=69 redactions=0
@@ raw 7-69 sha256=705dfe600dbd7949b55e7a38d8365f2a3a16e537ee3616c07a5dd8517ea0b512
=================================== FAILURES ===================================
_____ test_trial_makes_one_short_call_without_tools_per_different_seat_id ______
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1140: in test_trial_makes_one_short_call_without_tools_per_different_seat_id
    code, seen, folder, work = tried()
                               ^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
_ test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields0] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1156: in test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other
    code, seen, folder, _ = tried({IDS[2]: fields})
                            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
_ test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1156: in test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other
    code, seen, folder, _ = tried({IDS[2]: fields})
                            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
_ test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields2] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1156: in test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other
    code, seen, folder, _ = tried({IDS[2]: fields})
                            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
_ test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields3] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1156: in test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other
    code, seen, folder, _ = tried({IDS[2]: fields})
                            ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
________________ test_trial_with_a_named_id_calls_only_that_id _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1167: in test_trial_with_a_named_id_calls_only_that_id
    code, seen, folder, _ = tried(ids=["muse-wonder-1.0"])
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1135: in go
    return run.trial(folder, work=work, **more), seen, folder, work
           ^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'trial'
_ test_the_reader_names_the_models_of_the_usage_table_and_whether_a_duration_was_given _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:1180: in test_the_reader_names_the_models_of_the_usage_table_and_whether_a_duration_was_given
    assert (got["models"], got["timed"]) == (["m"], True)
            ^^^^^^^^^^^^^
E   KeyError: 'models'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_makes_one_short_call_without_tools_per_different_seat_id
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_reports_an_id_that_was_not_served_by_itself_and_tries_no_other[fields3]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_trial_with_a_named_id_calls_only_that_id
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_reader_names_the_models_of_the_usage_table_and_whether_a_duration_was_given
7 failed, 413 passed in 48.95s
