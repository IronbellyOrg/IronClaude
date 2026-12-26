argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=51 of=52 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t6-red-20261226T154759Z-24251111.log sha256=242511111b4d3dcb36a4cd1e2ff17e583c323875d59b95d1ae475e6b8782db40 bytes=3908 lines=52 redactions=0
@@ raw 2-52 sha256=af62374fe31dbd2eb6d285c25862e1188988f2f5ba12fc45bc8bc2a80d937262
=================================== FAILURES ===================================
___________ test_protected_hashes_follow_the_suite_files_of_the_job ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:23: in test_protected_hashes_follow_the_suite_files_of_the_job
    before = sandbox.protected_hashes(box, SUITE)
             ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'protected_hashes'
___________________ test_collect_keeps_a_redacted_run_folder ___________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:57: in test_collect_keeps_a_redacted_run_folder
    sandbox.collect(box, run_dir)
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
__________________ test_collect_works_when_a_run_left_nothing __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:73: in test_collect_works_when_a_run_left_nothing
    sandbox.collect(box, tmp_path / "run-2")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
______________________ test_remove_deletes_the_job_folder ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:80: in test_remove_deletes_the_job_folder
    sandbox.remove(box)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
_________ test_remove_refuses_a_folder_that_is_not_a_job_folder[other] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:90: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
_____ test_remove_refuses_a_folder_that_is_not_a_job_folder[job-zzzzzzzz] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:90: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
______ test_remove_refuses_a_folder_that_is_not_a_job_folder[job-0123456] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:90: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
____________ test_remove_refuses_a_job_named_folder_it_did_not_make ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:100: in test_remove_refuses_a_job_named_folder_it_did_not_make
    sandbox.remove(dataclasses.replace(box, root=bare))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_protected_hashes_follow_the_suite_files_of_the_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_keeps_a_redacted_run_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_works_when_a_run_left_nothing
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_deletes_the_job_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[other]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[job-zzzzzzzz]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[job-0123456]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_job_named_folder_it_did_not_make
8 failed in 2.57s
