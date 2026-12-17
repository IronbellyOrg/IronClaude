# Plan review 1 (substitute for the advisory /sc:reflect --mode pre)

Reviewer: one fresh read-only `reflect-reviewer` agent, 2026-12-15 (about 06:03 UTC), against `.dev/issues/1387/review.md`, `issue-summary.md` and the plan. It re-Read the code the tasks name. Verdict on the first draft: FAIL, 4 Blocking, 8 Notes. Every item below was repaired in the plan the same session (the reviewer's full reply was returned in chat; this file keeps the substance).

## Blocking (all repaired)

- B1 Tasks 3 and 4 together failed REQ-1387008: the scope leg failed on staged `.dev/tasks` files and the pinned commit line takes the whole index. Repair: the scope leg allows `.dev/tasks/` paths (index and merge commit) and reports their count; the skill gets a new typed pathspec commit bullet after the pinned bullets (Task 11); a classification row for it in tests/skills/test_worker_contract.py.
- B2 The SOURCE_TAGS read of release.sh is inline in the `before` subcommand and can not be sourced. Repair: Task 8 extracts that regex line by text, runs it in bash on fixtures, and compares the normalized pattern with the script's.
- B3 Task 14 did not depend on Task 8. Repair: Task 14 now depends on Tasks 8, 10 and 13.
- B4 Acceptance REQ-1387003, 1387004 and 1387007 had no home. Repair: Task 14 ledger columns now hold the plain-English meaning, links and the remaining check of an owner gate, with every part of a multi-part finding; Task 14 also writes `.dev/issues/1387/practice-check.md` for the eight comparison skills.

## Notes (all folded into the tasks)

- N1 The skill's Wave 1 stops every no-version run, so the command's "run it again after the merge" sentence stays true only with the version typed; Task 5 looks up the pending version before `_tree_step`; Tasks 5, 11 and 12 now agree.
- N2 conftest needs a two-parent `rev-list` answer, a staged-paths answer and a generator answer (Tasks 2, 4, 6).
- N3 promote.sh is not source-safe; Task 9 uses the harness of tests/skills/test_release_testing_promote.py.
- N4 Task 11 hazards named: backticked slash commands in Waves, the `git merge` family text scan, the write-verb audit of refs files, the Will Not Do line about choosing a version.
- N5 No `git merge-base`, `git tag` or `git branch` phrase in script texts (Tasks 1 and 5).
- N6 The check help string and the SHAPE position of `state=` are specified (Tasks 3 and 4).
- N7 Task 7 reads the repository copy of the changelog template.
- N8 The two-pull-request split is stated in Task 14 (Tasks 1 to 10 first; Tasks 11 to 13 after 1381 merges).

## Not checked by the reviewer

Whether PR 1381 is merged (it is open as of this run), other repo-wide tests that scan new refs files, and the full classification table of tests/skills/test_worker_contract.py.
