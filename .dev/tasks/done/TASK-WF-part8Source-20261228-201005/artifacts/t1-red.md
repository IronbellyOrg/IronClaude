argv: uv run pytest tests/pr_submit/test_detection_contract.py tests/pr_submit/test_contract_setup_pr_submit_integration.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=136 of=143 truncated=no
raw: .dev/evidence/TASK-WF-part8Source-20261228-201005/t1-red-20261228T202913Z-b5ae049d.log sha256=b5ae049d4f89a64c1fe14ad84223ff02bd38886f95539170de01c69c0dc663a2 bytes=9558 lines=143 redactions=0
@@ raw 2-118 sha256=f9067e184b5d94265e56349e28376c28a34f50d7b43ba899e0f665fe71da2ff2
=================================== FAILURES ===================================
_________________ test_tracked_override_is_ignored_and_logged __________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:637: in test_tracked_override_is_ignored_and_logged
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_____________________ test_tracked_folder_link_is_ignored ______________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:652: in test_tracked_folder_link_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
____________________ test_link_to_a_tracked_file_is_ignored ____________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:660: in test_link_to_a_tracked_file_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_ test_other_letter_case_in_the_index_is_ignored[.dev/pr-monitor/Detection-Contract.locked.md] _
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:674: in test_other_letter_case_in_the_index_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_ test_other_letter_case_in_the_index_is_ignored[.dev/PR-Monitor/detection-contract.locked.md] _
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:674: in test_other_letter_case_in_the_index_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
____________ test_look_alike_character_in_a_tracked_name_is_ignored ____________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:682: in test_look_alike_character_in_a_tracked_name_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
____________ test_tracked_by_the_outer_repository_over_a_nested_one ____________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:689: in test_tracked_by_the_outer_repository_over_a_nested_one
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
________________ test_tracked_by_a_nested_repository_is_ignored ________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:696: in test_tracked_by_a_nested_repository_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
____________________ test_tracked_by_a_submodule_is_ignored ____________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:713: in test_tracked_by_a_submodule_is_ignored
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
________________ test_no_repository_gives_the_shipped_contract _________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:749: in test_no_repository_gives_the_shipped_contract
    assert _armed_in(tmp_path, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_______ test_git_that_cannot_answer_gives_the_shipped_contract[failure0] _______
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:763: in test_git_that_cannot_answer_gives_the_shipped_contract
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_______ test_git_that_cannot_answer_gives_the_shipped_contract[failure1] _______
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:763: in test_git_that_cannot_answer_gives_the_shipped_contract
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_____________ test_unreadable_git_entry_gives_the_shipped_contract _____________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:769: in test_unreadable_git_entry_gives_the_shipped_contract
    assert _armed_in(tmp_path, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_________ test_broken_git_folder_does_not_apply_local_settings[empty] __________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:794: in test_broken_git_folder_does_not_apply_local_settings
    assert _armed_in(folder, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
_______ test_broken_git_folder_does_not_apply_local_settings[half-made] ________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:794: in test_broken_git_folder_does_not_apply_local_settings
    assert _armed_in(folder, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
__________________ test_git_call_carries_both_safety_settings __________________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:812: in test_git_call_carries_both_safety_settings
    assert calls
E   assert []
________ test_git_environment_of_the_caller_does_not_change_the_answer _________
/home/coder/workspaces/worktrees/IronClaude/issue-1774/tests/pr_submit/test_detection_contract.py:822: in test_git_environment_of_the_caller_does_not_change_the_answer
    assert _armed_in(repo, monkeypatch) == SHIPPED
E   AssertionError: assert 'custom-bot[bot]' == 'augmentcode[bot]'
E     
E     - augmentcode[bot]
E     + custom-bot[bot]
@@ raw 125-143 sha256=16803107680fd83d43c267bbac2f8af570a5a91193d3730ac118a1247e4fe38f
=========================== short test summary info ============================
FAILED tests/pr_submit/test_detection_contract.py::test_tracked_override_is_ignored_and_logged
FAILED tests/pr_submit/test_detection_contract.py::test_tracked_folder_link_is_ignored
FAILED tests/pr_submit/test_detection_contract.py::test_link_to_a_tracked_file_is_ignored
FAILED tests/pr_submit/test_detection_contract.py::test_other_letter_case_in_the_index_is_ignored[.dev/pr-monitor/Detection-Contract.locked.md]
FAILED tests/pr_submit/test_detection_contract.py::test_other_letter_case_in_the_index_is_ignored[.dev/PR-Monitor/detection-contract.locked.md]
FAILED tests/pr_submit/test_detection_contract.py::test_look_alike_character_in_a_tracked_name_is_ignored
FAILED tests/pr_submit/test_detection_contract.py::test_tracked_by_the_outer_repository_over_a_nested_one
FAILED tests/pr_submit/test_detection_contract.py::test_tracked_by_a_nested_repository_is_ignored
FAILED tests/pr_submit/test_detection_contract.py::test_tracked_by_a_submodule_is_ignored
FAILED tests/pr_submit/test_detection_contract.py::test_no_repository_gives_the_shipped_contract
FAILED tests/pr_submit/test_detection_contract.py::test_git_that_cannot_answer_gives_the_shipped_contract[failure0]
FAILED tests/pr_submit/test_detection_contract.py::test_git_that_cannot_answer_gives_the_shipped_contract[failure1]
FAILED tests/pr_submit/test_detection_contract.py::test_unreadable_git_entry_gives_the_shipped_contract
FAILED tests/pr_submit/test_detection_contract.py::test_broken_git_folder_does_not_apply_local_settings[empty]
FAILED tests/pr_submit/test_detection_contract.py::test_broken_git_folder_does_not_apply_local_settings[half-made]
FAILED tests/pr_submit/test_detection_contract.py::test_git_call_carries_both_safety_settings
FAILED tests/pr_submit/test_detection_contract.py::test_git_environment_of_the_caller_does_not_change_the_answer
17 failed, 46 passed, 1 warning in 1.51s
