# Remediation source: issue 1639, make three mode tests check git's stored mode

Source report: /home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/issues/1639/worker-debug/REPORT.md (status success, tier 1, confidence 0.95, remediation target: test).

## Summary

Three tests assert that two tracked scripts have exactly mode 0o755 on disk. A checkout made under umask 077 (as in a new Orca worktree) gives mode 700, so the tests fail although git stores 100755 and the owner can run the file. The scripts are correct; change the tests so each checks the mode git stores (100755) and that the owner can execute the file, and still fails when git stores 100644 or the owner cannot execute it. No source script and no file mode changes.

Reproduced: copying the two scripts and the three test files under umask 077 into a private temporary folder gave mode 700 and `3 failed` with `assert 448 == 493`.

## Files to change

- `tests/hooks/test_ask_format_check.py` (lines 184-187, `test_the_script_is_executable_and_stored_as_755`): replace the exact `== 0o755` assertion; keep `os.access(HOOK, os.X_OK)`.
- `tests/hooks/test_ask_format_check_registration.py` (lines 78-81, `test_the_script_is_a_file_with_mode_755`): replace the exact `== 0o755` assertion; keep `SCRIPT.is_file()` and `os.access`.
- `tests/skills/test_release_testing_build_template.py` (lines 311-317, `test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`): replace the exact `== 0o755` assertion; keep the `#!/bin/bash\n` first-line check, the `bash -n` syntax check, and the test-only replacement-script setting (`SCRIPT` at line 274).
- One new shared helper module under `tests/` (a small function that takes the repository root and a repo-relative path), with its own test file for the regression cases below. Both `tests/hooks` and `tests/skills` already import from `tests` (for example `tests.skills.release_testing_fakes`), so a module under `tests/` is importable by all three tests.

Do not change: tests that create or install their own files and compare exact modes (`tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_issue_l2_install.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/engine/*`, `tests/cli/test_coordinator_standing_store.py`, `tests/issue_watch/*`); and the `os.access(..., X_OK)` checks on other tracked hooks (they already pass under mode 700).

## Required behavior of the helper

1. Read the stored mode with `git ls-files -s -- <path>` run in the repository root (the index mode, not the on-disk bits); require `100755`.
2. Require the owner execute bit on disk: `stat.S_IMODE(path.stat().st_mode) & stat.S_IXUSR`.
3. When the repository root is not a git work tree (no `.git`, for example a source archive), skip with an explicit reason; never pass silently. When `git` is missing from PATH inside a git work tree, fail with a clear message.
4. Fail with a message that names the path, the stored mode and the missing permission.

## Acceptance criteria

- REQ-1639001: The three tests pass in a checkout made under umask 077 and still fail when git stores the file as 100644 or the owner cannot execute it. Cover with helper tests in a temporary git repository (`tmp_path`, `git init`): (a) a file stored 100755 whose on-disk mode is 700 passes; (b) a file stored 100644 fails; (c) a file stored 100755 with the owner execute bit removed fails; (d) a file created under `umask 077` and stored 100755 passes.
- REQ-1639002: Any other test that compares a tracked file's exact mode is listed and changed the same way. The audit in REPORT.md found none beyond the three above; the implementation re-runs the audit (`rg` for `S_IMODE`, `st_mode`, `0o755`, `0o700`, `os.access`) and records the list in its ledger.
- REQ-1639003: `make test` passes in a new worktree with no manual `chmod`. (Not run by this plan: the owner runs it in a fresh worktree after the pull request. In this worktree the plan runs the three tests, the helper tests and `make lint`.)

## References

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1639
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/issues/1639/issue-summary.md
- Report: /home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/issues/1639/worker-debug/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1639/.dev/issues/1639/worker-debug/audit.log
- Earlier guidance: docs/memory/reflect/deviation-patterns-issue-618.md line 7 (check the recorded mode with `git ls-files -s`, 100755, not only `test -x`).
- Impact: not run. The fix names only test functions and a new test helper (no production symbol), and the codegraph index was not fresh (graph:absent).

## Pipeline Hardening

pipeline_hardening_applicable: false. Reason: test-only change; it crosses no runtime, generated-artifact, shared-contract or review-input boundary. Boundary scan: no CLI or subprocess delivery change, no parser, no gate or status enum, no persisted state.
