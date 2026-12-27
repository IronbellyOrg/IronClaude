argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=222 of=223 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/t2-red-20261227T152021Z-ad1e22e8.log sha256=ad1e22e83fb5cf8c80a568c5866e28022b2f3236f4c511795e8e0a7411cab90e bytes=16250 lines=223 redactions=0
@@ raw 2-223 sha256=0232b1498281406af2be181e3481bded666b86ce9dbb9b5963e614a6c06ad994
=================================== FAILURES ===================================
_____ test_a_used_study_name_is_refused_and_no_file_changes[only_a_marker] _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:275: in test_a_used_study_name_is_refused_and_no_file_changes
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_ test_a_used_study_name_is_refused_and_no_file_changes[only_a_launch_record] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:275: in test_a_used_study_name_is_refused_and_no_file_changes
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
__ test_a_used_study_name_is_refused_and_no_file_changes[only_a_private_link] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:275: in test_a_used_study_name_is_refused_and_no_file_changes
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
___ test_a_used_study_name_is_refused_and_no_file_changes[only_a_scored_row] ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:275: in test_a_used_study_name_is_refused_and_no_file_changes
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
____ test_a_used_study_name_is_refused_and_no_file_changes[unreadable_rows] ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:275: in test_a_used_study_name_is_refused_and_no_file_changes
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_ test_unscored_rows_and_an_empty_private_folder_do_not_refuse_and_a_second_name_is_accepted _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:281: in test_unscored_rows_and_an_empty_private_folder_do_not_refuse_and_a_second_name_is_accepted
    record = freeze.freeze(made.repo, made.experiment, STUDY)
             ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________ test_a_study_name_that_is_not_plain_is_refused[] _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:291: in test_a_study_name_that_is_not_plain_is_refused
    refused(made, study)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_____________ test_a_study_name_that_is_not_plain_is_refused[../x] _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:291: in test_a_study_name_that_is_not_plain_is_refused
    refused(made, study)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
___________ test_a_study_name_that_is_not_plain_is_refused[.hidden] ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:291: in test_a_study_name_that_is_not_plain_is_refused
    refused(made, study)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_____________ test_a_study_name_that_is_not_plain_is_refused[a b] ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:291: in test_a_study_name_that_is_not_plain_is_refused
    refused(made, study)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_____________ test_a_study_name_that_is_not_plain_is_refused[a/b] ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:291: in test_a_study_name_that_is_not_plain_is_refused
    refused(made, study)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
______________ test_a_folder_outside_a_git_repository_is_refused _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:296: in test_a_folder_outside_a_git_repository_is_refused
    refused(tree)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
____ test_a_marker_that_was_committed_once_still_refuses[deleted_from_disk] ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:313: in test_a_marker_that_was_committed_once_still_refuses
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_ test_a_marker_that_was_committed_once_still_refuses[deleted_in_a_later_commit] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:313: in test_a_marker_that_was_committed_once_still_refuses
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
____ test_a_marker_of_a_merged_side_branch_and_a_shallow_clone_are_refused _____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:324: in test_a_marker_of_a_merged_side_branch_and_a_shallow_clone_are_refused
    refused(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:236: in refused
    freeze.freeze(tree.repo, tree.experiment, study)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_ test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was[False] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:342: in test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was
    freeze.freeze(made.repo, made.experiment, STUDY)
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_ test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was[True] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:334: in test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was
    freeze.freeze(made.repo, made.experiment, "earlier")
    ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
____ test_a_start_passes_after_the_freeze_file_and_the_marker_are_committed ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:355: in test_a_start_passes_after_the_freeze_file_and_the_marker_are_committed
    root_hash = frozen(made)
                ^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
______________________ test_a_start_is_refused[no_marker] ______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change0] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change1] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change2] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change3] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change4] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_______________________ test_a_start_is_refused[change5] _______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
_____________________ test_a_start_is_refused[change_case] _____________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
____________________ test_a_start_is_refused[linked_marker] ____________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:403: in test_a_start_is_refused
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
______ test_a_start_is_refused_when_superclaude_is_loaded_from_elsewhere _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:411: in test_a_start_is_refused_when_superclaude_is_loaded_from_elsewhere
    frozen(made)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:351: in frozen
    return freeze.freeze(tree.repo, tree.experiment, STUDY)["root_hash"]
           ^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'freeze'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_used_study_name_is_refused_and_no_file_changes[only_a_marker]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_used_study_name_is_refused_and_no_file_changes[only_a_launch_record]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_used_study_name_is_refused_and_no_file_changes[only_a_private_link]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_used_study_name_is_refused_and_no_file_changes[only_a_scored_row]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_used_study_name_is_refused_and_no_file_changes[unreadable_rows]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_unscored_rows_and_an_empty_private_folder_do_not_refuse_and_a_second_name_is_accepted
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_study_name_that_is_not_plain_is_refused[]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_study_name_that_is_not_plain_is_refused[../x]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_study_name_that_is_not_plain_is_refused[.hidden]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_study_name_that_is_not_plain_is_refused[a b]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_study_name_that_is_not_plain_is_refused[a/b]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_folder_outside_a_git_repository_is_refused
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_was_committed_once_still_refuses[deleted_from_disk]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_was_committed_once_still_refuses[deleted_in_a_later_commit]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_of_a_merged_side_branch_and_a_shallow_clone_are_refused
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was[False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_failed_marker_write_leaves_no_marker_and_the_freeze_file_as_it_was[True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_passes_after_the_freeze_file_and_the_marker_are_committed
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[no_marker]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change3]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change4]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change5]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[change_case]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused[linked_marker]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_start_is_refused_when_superclaude_is_loaded_from_elsewhere
28 failed, 36 passed in 1.27s
