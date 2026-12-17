# Known failures (Task 14, 14 Dec 2026)

Run: `uv run pytest tests/skills tests/commands tests/core tests/recommend tests/docs -q` on branch `clayphi/issue-1269` (6916 passed, 4 skipped, 2 xfailed, 1 failed), plus `make lint` and `make lint-architecture` (both exit 0; the 5 architecture warnings are command-size warnings for other commands).

The one failure also fails on a clean copy of `origin/integration` (made with `git archive origin/integration | tar -x -C "$(mktemp -d)"`, no worktree; the folder `/tmp/ironclaude-clean-integ.*` is left in place):

- `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`: the test runs `git add .claude/settings.local.json` inside its temporary repository and git exits 1. It does not touch any file of this build; it fails the same way on `origin/integration` in this workspace (the `.claude/` path is refused by git here, apparently by an ignore rule outside the test's own repository).
