argv: uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=87 of=88 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/t6-red-20261226T161144Z-47ef9f58.log sha256=47ef9f58e32a7b503d0962fd69c969c609319846eb7fb136275e995f31da252c bytes=6680 lines=88 redactions=2
@@ raw 2-88 sha256=341b935705ba903bebb522ed0a792a18f438115307f137a0312aa9bfe90b0236
=================================== FAILURES ===================================
___________ test_protected_hashes_follow_the_suite_files_of_the_job ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:31: in test_protected_hashes_follow_the_suite_files_of_the_job
    before = sandbox.protected_hashes(box, SUITE)
             ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'protected_hashes'
___________________ test_collect_keeps_a_redacted_run_folder ___________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:65: in test_collect_keeps_a_redacted_run_folder
    sandbox.collect(box, run_dir)
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
_____________ test_collect_redacts_a_file_with_a_broken_character ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:85: in test_collect_redacts_a_file_with_a_broken_character
    sandbox.collect(box, tmp_path / "run-3")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
_________ test_collect_does_not_follow_a_source_folder_that_is_a_link __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:96: in test_collect_does_not_follow_a_source_folder_that_is_a_link
    sandbox.collect(box, tmp_path / "run-4")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
_________________ test_collect_redacts_link_targets_and_names __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:108: in test_collect_redacts_link_targets_and_names
    sandbox.collect(box, tmp_path / "run-5")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
_ test_collect_never_writes_through_a_link[d-fake-gateway-token-0123456789-d-[REDACTED]] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:126: in test_collect_never_writes_through_a_link
    sandbox.collect(box, tmp_path / "run-6")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
_ test_collect_never_writes_through_a_link[[redacted:sk-key][REDACTED]] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:126: in test_collect_never_writes_through_a_link
    sandbox.collect(box, tmp_path / "run-6")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
___________ test_collect_keeps_entries_whose_cleaned_names_are_equal ___________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:141: in test_collect_keeps_entries_whose_cleaned_names_are_equal
    sandbox.collect(box, tmp_path / "run-7")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
__________________ test_collect_works_when_a_run_left_nothing __________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:152: in test_collect_works_when_a_run_left_nothing
    sandbox.collect(box, tmp_path / "run-2")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'collect'
______________________ test_remove_deletes_the_job_folder ______________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:159: in test_remove_deletes_the_job_folder
    sandbox.remove(box)
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
_________ test_remove_refuses_a_folder_that_is_not_a_job_folder[other] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:169: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
_____ test_remove_refuses_a_folder_that_is_not_a_job_folder[job-zzzzzzzz] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:169: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
______ test_remove_refuses_a_folder_that_is_not_a_job_folder[job-0123456] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:169: in test_remove_refuses_a_folder_that_is_not_a_job_folder
    sandbox.remove(dataclasses.replace(box, root=other))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
____________ test_remove_refuses_a_job_named_folder_it_did_not_make ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:179: in test_remove_refuses_a_job_named_folder_it_did_not_make
    sandbox.remove(dataclasses.replace(box, root=bare))
    ^^^^^^^^^^^^^^
E   AttributeError: module 'sandbox' has no attribute 'remove'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_protected_hashes_follow_the_suite_files_of_the_job
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_keeps_a_redacted_run_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_redacts_a_file_with_a_broken_character
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_does_not_follow_a_source_folder_that_is_a_link
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_redacts_link_targets_and_names
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_never_writes_through_a_link[d-fake-gateway-token-0123456789-d-[REDACTED]]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_never_writes_through_a_link[[redacted:sk-key][REDACTED]]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_keeps_entries_whose_cleaned_names_are_equal
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_collect_works_when_a_run_left_nothing
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_deletes_the_job_folder
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[other]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[job-zzzzzzzz]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_folder_that_is_not_a_job_folder[job-0123456]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py::test_remove_refuses_a_job_named_folder_it_did_not_make
14 failed in 8.83s
