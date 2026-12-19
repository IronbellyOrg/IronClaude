f626935930ba8ab63e2188a0f8cea72fea594ee0
## family missing-new-test
defect: the task text asks for one new test and the diff only renames expected tokens
cmd: grep -n -F -e checks_pending tests/skills/test_release_testing_promote.py
before:
(no hit)
after:
764:    line = run_refused(res, "checks_pending")
773:    [("polling", "checks_pending"), ("findings", "checks_not_green")],
775:def test_a_slow_ci_is_checks_pending_and_a_red_check_is_checks_not_green(
808:    line = run_refused(res, "checks_pending")
1218:    line = run_refused(merge_cmd(repo, poll), "checks_pending")
