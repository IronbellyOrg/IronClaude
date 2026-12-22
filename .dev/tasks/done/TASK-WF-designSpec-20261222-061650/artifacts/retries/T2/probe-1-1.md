b51dc590f6ab2886c5d5f5b79f91107b10d1f894
family: task-instruction-extend-existing-test
defect form: a task instruction names an existing test to extend, and the diff adds a separate test instead.
search: git grep -n -F -e "test_a_merged_pr_with_a_deleted_branch_halts_before_the_push" -e "exit_report" -- tests/pr_submit/test_merge_guard_scenarios.py
before:
tests/pr_submit/test_merge_guard_scenarios.py:2845:def test_a_merged_pr_with_a_deleted_branch_halts_before_the_push(
(no exit_report call inside it; the new tests call exit_report at :2950, :2961, :2967, :2971, :2979, :2981, :2988, :3000)
coupled sites: the sibling test test_only_an_open_pr_with_its_branch_passes_the_open_check (parametrised on state and branch, same file) names the same fake PR states; no other site states the rule being fixed.
after: git grep -n -F -e exit_report -- tests/pr_submit/test_merge_guard_scenarios.py now also hits inside test_a_merged_pr_with_a_deleted_branch_halts_before_the_push (lines 2859 and 2860 of the edited file)
