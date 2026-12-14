# Task 25 final gate: BLOCKED by a host /proc fault

Date: 2026-12-09 (UTC). Nothing was pushed and no pull request was opened.

## What happened

- Full suite on the tree with both parts: 276 failed, 34457 passed (log: ./pytest-after-final.log, comparison: ./final-compare.txt). The Part B run earlier the same day had 18 failed.
- final-compare.txt lists 273 regressions: tests/hooks/test_launch_level_pre_push.py (138), tests/hooks/test_launch_job_identity.py (67), tests/skills/test_issue_orca_worktree.py (61), tests/skills/test_issue_l2_install.py (3), tests/hooks/test_launch_level_guard_with_identity.py (3), tests/unit/test_ccsession_tiers.py::test_free_port_window_lies_below_the_ephemeral_range (1).
- Cause found: on this host, reads of /proc/sys/kernel/random/boot_id, /proc/uptime and /proc/sys/net/ipv4/ip_local_port_range fail with "Transport endpoint is not connected" (also outside the sandbox). launch-job-identity.sh reads boot_id and prints "launch job: supervisor failed" (traceback seen on a temp copy of the script: OSError 107 at the boot_id read).
- The fault did not clear in more than 2 hours of watching.

## Control run (baseline copy, same broken host)

The baseline commit 8ba750f63 was extracted with git archive to a temp folder and the same six test files were run there: 273 failed, 655 passed, 5 skipped. 272 of my 273 regressions also fail on the baseline copy; the 273rd (test_free_port_window_lies_below_the_ephemeral_range) is skipped there because it cannot read the port range file.

This shows the failures come from the host. It does not show that those tests pass, so the rule "no regression, shown by the regressed tests actually passing" is not met.

## What passes

- tests/unit/test_ccsession_tiers.py and tests/skills/test_model_alias_policy.py: 422 passed, 1 skipped when run alone.
- Focused set (Task 13 files plus the files that name MODEL-TIERS or CHANGELOG): 2158 passed, 1 skipped.
- The table checker (check_tables.py) reports zero mismatches.

## To resume

When `cat /proc/sys/kernel/random/boot_id` works again: rerun the full suite as Task 25 says (junit to /tmp/ember-tier4-runs/after-final.xml), rebuild final-compare.txt with compare_junit.py, then continue with make lint, make sync-dev, make verify-sync, the frozen check, final-gate.md and Tasks 26 to 28.
