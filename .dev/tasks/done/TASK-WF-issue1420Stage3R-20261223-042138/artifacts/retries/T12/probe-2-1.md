58cb06b8fa337cc06ab3e903a711b5f41e678d0c

family fixture-reexport (review r2-1): a changed fixture or helper that another test file borrows.
search: grep -rn -e 'import test_issue_orca_worktree' -e 'import test_launch_level_pre_push' tests
before:
tests/hooks/test_launch_level_guard_l2_tokens.py:13:from tests.hooks import test_launch_level_pre_push as l2
tests/skills/test_issue_l2_install.py:589:from tests.skills import test_issue_orca_worktree as launch_tests  # noqa: E402
coupled: the two files that borrow fixtures or the Repo class must be run with the patch applied
after:
$ uv run pytest tests/skills/test_issue_l2_install.py -q --durations=0 -p no:cacheprovider
  exit 0; setup seconds 1.2; ================== 58 passed, 2 skipped, 1 warning in 10.88s ===================
$ uv run pytest tests/hooks/test_launch_level_guard_l2_tokens.py -q --durations=0 -p no:cacheprovider
  exit 0; setup seconds 0.0; ======================== 139 passed, 1 warning in 3.91s ========================
