## Closing: the rollout this tracker covers is done (backlog review, 2026-11-24)

Owner asked for this issue to be closed. Evidence from the review:

- The issue watcher is live on this host: enabled, polling every minute, with 284 real cycles on IronClaude since 2026-11-23 (280 exit 0, 2 `lock_missing`, 2 `launch_unknown`). The cron entry is installed (managed, rewritten on every boot).
- The reviewed shadow run, lock test and restart test were replaced by the automatic first-run check (`src/superclaude/cli/issue_watch/first_run.py`).
- The ship gate is closed (`GOVERNED_LEVELS_ALLOWED = False`, `launch.py:48`), so only Pipeline None launches.

Leftovers that are not part of the rollout (documentation and fixture hygiene), per the review:
1. The status line at `docs/designs/issue-watcher.md:3` still says the watcher has never run live.
2. `docs/designs/issue-watcher-setup.md` contradicts itself: section 14.1 forbids enabling before the live test, section 17 enables on a passing first-run check.
3. The live-test record was never written and the 20 assumed fixtures under `tests/issue_watch/fixtures/_assumed_shape/` were not replaced. The review says issue #717 already carries this (its items W4, W10, W11, W15); I did not re-check that claim.

Items 1 and 2 have no issue that I have verified. UNVERIFIED: the order of the first-run `worktree_invalid` result against the watcher being enabled.
