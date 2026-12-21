# Remediation: Troubleshoot Report - sweep run deletes git-tracked reports under .dev/sweeps

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/REPORT.md

Impact warning: `_trim_history` has 1 production caller (`_trim` in src/superclaude/cli/sweep/module.py, reached from `output_step` and `quiet_step`) and 3 direct test callers in tests/sweep/test_quiet_publication.py (impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/impact/impact.md).

## Summary

`_trim_history` in src/superclaude/cli/sweep/commands.py unlinks every regular file in the default sweep folder whose name matches the report pattern and whose name time is more than an hour old, and nothing in it asks git whether the file is tracked. The four committed reports under `.dev/sweeps/` match the pattern and are old, so the next sweep that publishes in the default folder deletes them. The supported fix is to read git's tracked-file list through the existing allow-listed `ls-files -z` call and skip any tracked name; if git cannot be read, nothing is deleted. No live repro was run, so the cause rests on the source reading plus a read-only listing. This is the default the issue itself states (the pruner skips any file that git tracks); the four existing reports are not moved, deleted or untracked.

## Files

- src/superclaude/cli/sweep/commands.py - change `_trim_history` only: read the tracked list lazily at the first file that would be deleted by calling `probes._git(output_dir, *probes.LS_FILES, timeout=10.0, binary=True)` (cwd is the sweep folder, so names are relative and the listing stays small), split on NUL, skip a name when `os.fsencode(name)` is in the set, and on `probes.GitCallFailed` stop deleting and return one line `[sweep publish] could not remove old report: <sanitize(exc)>`. Keep the signature, the newest-pair rule, the regular-file check, the one-hour retention and the `run` call shape. Add a comment that marks the 10-second timeout as a literal.
- tests/sweep/test_trim_tracked.py - new unit tests using the `patch_git` fixture (old tracked pair survives while an old untracked pair is removed; `GitCallFailed` removes nothing and returns one line; the git call is `("ls-files", "-z")` with the sweep folder as cwd; a trim with nothing old makes no git call; the newest-pair rule still holds with a tracked name).
- tests/sweep/test_trim_tracked_real_git.py - new test marked `integration` (only that mark may start a process in the sweep suite, tests/sweep/conftest.py:31): in a temporary `git init` checkout with committed old reports under `.dev/sweeps/`, run `superclaude sweep run --root <checkout>` with the Orca seams faked and assert `git status --porcelain .dev/sweeps` shows no deletions while an old untracked report is removed.
- tests/sweep/test_quiet_publication.py - give the three direct `_trim_history` tests (lines 196, 211, 221) the `patch_git` fixture so they start no process.
- tests/sweep/test_project_scope.py - no edit expected: its `seen <= admitted` check (lines 224-227) lists every git working directory, but its fixture seeds no old report, so the lazy tracked-list read never runs there; run the file to confirm, and allow the sweep folder (`<root>/.dev/sweeps`) as a working directory only if it fails.
- docs/developer-guide/sweep-engine.md - optional: one sentence that a git-tracked report is never removed.

## Acceptance

- On a checkout that tracks old timestamped reports under `.dev/sweeps/`, `superclaude sweep run --root <checkout>` leaves `git status --porcelain .dev/sweeps` empty, apart from the new untracked report files (issue criterion REQ-1278001).
- A regression test in `tests/` covers `_trim_history` with a git-tracked old report (issue criterion REQ-1278002).
- An old untracked report is still removed after one hour, the newest report pair is still kept by the quiet tick, and symlinks, folders, unrelated names and custom output folders are still left alone.
- A failed or incomplete git check never permits a deletion: it returns one stderr line and deletes nothing.
- No new git argument is added: `probes.ALLOWED_GIT` and its pinned tests (tests/sweep/test_probes_allowlist.py:445-448 and :3356) stay unchanged.
- The change is limited to the files listed under Files.
- No new lint or type errors introduced; `make lint` and the sweep tests (`uv run pytest tests/sweep -v`) pass.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/impact/impact.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/issues/1278/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure - spec section 5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-223455 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-223455/)
- Review report: .dev/reflect/pre-remediationSourc-20261220223715/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261220-232853 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-232853/)
- Review report: .dev/reflect/pre-remediationSourc-20261220223715/rereview-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
