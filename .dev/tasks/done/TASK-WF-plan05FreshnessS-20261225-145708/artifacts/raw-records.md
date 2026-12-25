# Raw records kept out of git

Owner rule of 2026-12-23, relayed by the coordinator during issue 1616, his words: "no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts".

One generated log of this package is longer than 1000 lines. It was moved, unchanged, to a folder that git ignores. Where a file of this package cites `./artifacts/full-run.log`, read the file below.

| File | Lines | sha256 | Location |
|---|---|---|---|
| full-run.log (the one full `make test` run before the commit) | 2014 | 399555940085e2b585855be7aa55570c1ef042d1d8ebc9f709909f629a4837b2 | `.dev/eval-runs/issue-1775/plan05/full-run.log` in the worktree `/home/coder/workspaces/worktrees/IronClaude/issue-1775` |

Its result, copied from its last lines: `9 failed, 52594 passed, 93 skipped, 10 xfailed, 45 warnings in 4366.74s (1:12:46)`, `rc=2`. The 9 failures (log lines 2003 to 2011) are all in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`. Their rerun with the session's own CCSESSION, ANTHROPIC and CLAUDE variables unset is `./artifacts/full-run-rerun.log`: `892 passed`, `rc=0`.

## After the update of the branch

The plan names `./artifacts/full-run-after-update.log` for the repeated run after the coordinator merged `origin/integration` into the branch (head `c8b7bbb69`). That log is also longer than 1000 lines and was written straight to the ignored folder.

| File | Lines | sha256 | Location |
|---|---|---|---|
| full-run-after-update.log (the full `make test` run on head `c8b7bbb69`) | 2072 | 16f77b579d168a0ac804513841b0c9c4c4847b73b7826db2a1ea93630425fdbc | `.dev/eval-runs/issue-1775/plan05/full-run-after-update.log` in the same worktree |

Its result, copied from its last lines: `9 failed, 53942 passed, 93 skipped, 10 xfailed, 45 warnings in 4779.54s (1:19:39)`, `rc=2`. The 9 failures (log lines 2061 to 2069) are the same 9 tests in the same two files. Their rerun with the session variables unset is `./artifacts/full-run-after-update-rerun.log`: `892 passed`, `rc=0`. The sync commands of that step are in `./artifacts/sync-after-update.log` (both `rc=0`).

The worktree must be archived and the archive verified before the worktree is removed, or this log is lost.
