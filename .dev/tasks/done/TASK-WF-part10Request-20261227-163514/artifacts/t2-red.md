argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=239 of=240 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t2-red-20261227T170632Z-7a0f2b33.log sha256=7a0f2b33a3dc93855bcbe7c78fa15676db58386eb10dca1cd5900cbe1f5f8884 bytes=17488 lines=240 redactions=0
@@ raw 2-240 sha256=7ba913fcad317ca5ada731517b5f93bb8bf1929baf7c2d47f5cdcc496a4a0c1f
=================================== FAILURES ===================================
__________________ test_a_call_with_one_served_line_is_valid ___________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:82: in test_a_call_with_one_served_line_is_valid
    found = run(tmp_path, Fake())
            ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______________ test_a_call_past_the_time_limit_has_one_attempt ________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:89: in test_a_call_past_the_time_limit_has_one_attempt
    found = run(tmp_path, fake)
            ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
__________ test_an_invalid_call_is_given_its_reason[how0-other_model] __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______ test_an_invalid_call_is_given_its_reason[how1-model_not_proven] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______ test_an_invalid_call_is_given_its_reason[how2-model_not_proven] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
__________ test_an_invalid_call_is_given_its_reason[how3-error_exit] ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
__________ test_an_invalid_call_is_given_its_reason[how4-rate_limit] ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_________ test_an_invalid_call_is_given_its_reason[how5-gateway_error] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______ test_an_invalid_call_is_given_its_reason[how6-connection_fault] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______ test_an_invalid_call_is_given_its_reason[how7-connection_fault] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
________ test_an_invalid_call_is_given_its_reason[how8-error_no_reply] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:109: in test_an_invalid_call_is_given_its_reason
    found = run(tmp_path, Fake(how))
            ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______ test_a_retried_call_returns_every_attempt_with_its_own_counters ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:116: in test_a_retried_call_returns_every_attempt_with_its_own_counters
    found = run(tmp_path, fake)
            ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
_______________ test_a_counter_missing_three_times_ends_the_call _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:128: in test_a_counter_missing_three_times_ends_the_call
    found = run(tmp_path, Fake({"stream": stream(usage=None)}))
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
______________ test_a_proxy_that_does_not_start_gives_its_reason _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:139: in test_a_proxy_that_does_not_start_gives_its_reason
    found = run(tmp_path, fake)
            ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
___________ test_a_program_that_does_not_start_says_so_on_both_runs ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:146: in test_a_program_that_does_not_start_says_so_on_both_runs
    found = run(tmp_path, fake)
            ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
________________ test_another_refusal_of_the_supervisor_goes_on ________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:152: in test_another_refusal_of_the_supervisor_goes_on
    run(tmp_path, Fake())
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
______ test_a_finished_unit_returns_the_same_entries_and_launches_nothing ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:159: in test_a_finished_unit_returns_the_same_entries_and_launches_nothing
    first, fake = run(tmp_path, Fake()), Fake()
                  ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
________ test_a_reply_without_a_completion_record_is_not_launched_again ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:166: in test_a_reply_without_a_completion_record_is_not_launched_again
    run(tmp_path, Fake({"stop": True}))
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
______ test_a_second_stop_after_the_retry_finished_launches_no_third_call ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:174: in test_a_second_stop_after_the_retry_finished_launches_no_third_call
    run(tmp_path, Fake({"stop": True}))
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
__________________ test_the_proxy_gets_an_empty_cache_folder ___________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:205: in test_the_proxy_gets_an_empty_cache_folder
    run(tmp_path, fake)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:70: in run
    private, study_id="s1", freeze_root="root", deps=fake.deps(tmp_path), upstream="https://up.invalid",
                                                     ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py:55: in deps
    return calls.call_deps(
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.calls' has no attribute 'call_deps'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_call_with_one_served_line_is_valid
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_call_past_the_time_limit_has_one_attempt
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how0-other_model]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how1-model_not_proven]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how2-model_not_proven]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how3-error_exit]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how4-rate_limit]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how5-gateway_error]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how6-connection_fault]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how7-connection_fault]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_an_invalid_call_is_given_its_reason[how8-error_no_reply]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_retried_call_returns_every_attempt_with_its_own_counters
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_counter_missing_three_times_ends_the_call
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_proxy_that_does_not_start_gives_its_reason
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_program_that_does_not_start_says_so_on_both_runs
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_another_refusal_of_the_supervisor_goes_on
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_finished_unit_returns_the_same_entries_and_launches_nothing
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_reply_without_a_completion_record_is_not_launched_again
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_a_second_stop_after_the_retry_finished_launches_no_third_call
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_call.py::test_the_proxy_gets_an_empty_cache_folder
20 failed in 0.82s
