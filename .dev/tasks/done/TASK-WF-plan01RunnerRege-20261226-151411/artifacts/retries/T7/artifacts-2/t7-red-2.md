argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=102 of=103 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t7-red-2-20261226T161842Z-ea26cc91.log sha256=ea26cc91fe1819e77df089f66c2164c3d2930cd409679f178fd9f0b98087c2de bytes=7897 lines=103 redactions=0
@@ raw 2-103 sha256=14c0c88e411b6a4a4bdfc5f698365dbd5d9eeed9fc1400e3780e1bbf8020e044
=================================== FAILURES ===================================
___ test_a_clean_job_sends_the_three_commands_with_paths_from_the_contracts ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:34: in test_a_clean_job_sends_the_three_commands_with_paths_from_the_contracts
    run_dir, sent, steps = job(tmp_path, "clean")
                           ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_______ test_a_blocked_review_with_a_revised_copy_gets_one_second_review _______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:47: in test_a_blocked_review_with_a_revised_copy_gets_one_second_review
    run_dir, sent, steps = job(tmp_path, "review-fail-once")
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
__________ test_a_second_blocked_review_ends_the_job_without_a_build ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:54: in test_a_second_blocked_review_ends_the_job_without_a_build
    _, sent, steps = job(tmp_path, "review-fail-twice")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_ test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build[review-no-copy-no revised copy] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:63: in test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build
    _, sent, steps = job(tmp_path, scenario)
                     ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_ test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build[review-failed-review failed] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:63: in test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build
    _, sent, steps = job(tmp_path, scenario)
                     ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
__________ test_a_contract_that_names_another_command_fails_the_step ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:69: in test_a_contract_that_names_another_command_fails_the_step
    _, sent, steps = job(tmp_path, "wrong-command")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_____________________ test_a_failed_plan_starts_no_review ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:75: in test_a_failed_plan_starts_no_review
    _, sent, steps = job(tmp_path, "plan-failed")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_____ test_a_contract_in_a_sub_folder_of_the_report_folder_is_not_counted ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:81: in test_a_contract_in_a_sub_folder_of_the_report_folder_is_not_counted
    _, sent, steps = job(tmp_path, "nested-contract")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:26: in job
    run_dir = run.run_job(
              ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'run_job'
_ test_the_package_verdict_and_the_saved_copy_are_checked[clean-sed -i s/PASS/FAIL/ .dev/tasks/to-do/TASK-WF-standin/return-contract.yaml-1-package verdict FAIL] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:94: in test_the_package_verdict_and_the_saved_copy_are_checked
    wrapper.write_text(f'#!/bin/sh\n"{run.STANDIN}" "$@" || exit $?\n{after}\n')
                                      ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'STANDIN'
_ test_the_package_verdict_and_the_saved_copy_are_checked[review-fail-once-rm -rf .dev/job/2-review-1/spec-2-no saved copy] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:94: in test_the_package_verdict_and_the_saved_copy_are_checked
    wrapper.write_text(f'#!/bin/sh\n"{run.STANDIN}" "$@" || exit $?\n{after}\n')
                                      ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'STANDIN'
______ test_a_revised_copy_named_only_at_the_top_level_is_no_revised_copy ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:103: in test_a_revised_copy_named_only_at_the_top_level_is_no_revised_copy
    assert run.revised_copy({"worker_status": "blocked", "revised_copy": "x.md"}) is None
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'revised_copy'
____________ test_the_session_gets_only_the_environment_of_the_box _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:115: in test_the_session_gets_only_the_environment_of_the_box
    command = session(True).build_command()
              ^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:113: in session
    return run.JobSession(box, "1-plan", PLAN_CMD, (60, 5, 150), live=live, scenario="clean")
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'JobSession'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_clean_job_sends_the_three_commands_with_paths_from_the_contracts
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_blocked_review_with_a_revised_copy_gets_one_second_review
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_second_blocked_review_ends_the_job_without_a_build
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build[review-no-copy-no revised copy]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build[review-failed-review failed]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_that_names_another_command_fails_the_step
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_failed_plan_starts_no_review
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_contract_in_a_sub_folder_of_the_report_folder_is_not_counted
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_the_package_verdict_and_the_saved_copy_are_checked[clean-sed -i s/PASS/FAIL/ .dev/tasks/to-do/TASK-WF-standin/return-contract.yaml-1-package verdict FAIL]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_the_package_verdict_and_the_saved_copy_are_checked[review-fail-once-rm -rf .dev/job/2-review-1/spec-2-no saved copy]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_a_revised_copy_named_only_at_the_top_level_is_no_revised_copy
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py::test_the_session_gets_only_the_environment_of_the_box
12 failed in 0.91s
