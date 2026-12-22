# Reflect deviation patterns: issue-618

## pre-designSpec-20261222022423 (UC-1, ruff single version source plan, 2026-12-22)
- Recurring pattern: an acceptance check that needs a later task's result is placed in an earlier task (`uvx pre-commit run ruff-format --all-files` in the hook task, before the reformat task; a pull-request job log in the CI task). Read each check against the task order and ask "can this run when this task ends".
- Recurring pattern: a design check that names the whole-suite run (`make test`) is dropped when the plan splits the work into per-file tasks; grep the plan for each verification-table command.
- New pattern: a check that is true only because the text it tests is unchanged ("the fallback still runs") cannot catch a wrongly quoted new command; run the new command in both forms instead.
- New pattern: a launcher or script that goes into git needs the recorded mode checked with `git ls-files -s` (100755), not only `test -x` on disk.
- Process note: the Round 2.5 invariant probe added five medium findings (offline test dependency, CRLF difference, rebase drift, mode bit, version pattern) that neither reviewer card raised.

## pre-designSpecRev1-20261222031129 (UC-1, regenerated plan, second review, 2026-12-22)
- Recurring pattern: a fix written to satisfy a review finding collides with a plan-wide constraint written earlier (the `git add` needed for the mode check against "No task stages or commits anything"); when a new check needs an action, grep the Constraints section for a rule that forbids it.
- Recurring pattern: a check that finds text by line number breaks when an earlier task reformats the same file (the VG-4 line of a skill file after the Markdown reformat); locate by content, and make the editing task keep the marker.
- New pattern: a task that edits a docstring or text in a "pure" module is guarded by a static-grep test (`tests/pr_submit/test_static_grep.py` bans the words `git` and `gh` in `fsm.py`) that the task's own checks do not run; list the tests that pin the touched file, not only the tests named in the design.
- New pattern: temporary projects and clean copies need a stated location outside the worktree (the worktree's `extend-exclude` makes a format check pass vacuously; a `git archive` copy lacks the gitignored mirrors).
- Process note: after the first review's findings were fixed by regeneration, the second review's reviewers disagreed on grades (3 rows against 14) but agreed on all 24 diff points after two rounds once both read the executor protocol; reviewers over-graded checks that the executor can recover (the executor ignores `Depends on:` lines and measures changes by a tracked diff of product paths).
