# Review of TASK-WF-regenerateSource-20261203-124916 (after the regenerate)

Verdict: FAIL. Two reviewers (opus slot and haiku slot), merged. The six blockers of the previous package (F1, F2, F3, N2, R3-QA-01, R3-QA-02) are fixed. Counts after merging duplicates: blocking 8, label_high 3, medium 7.

## Blocking findings

- NB1 (Task 6, Safety): a nested repository that has its own submodules keeps their object stores under `.git/modules/<name>/objects/`. Those packs are compressed, `first_secret` cannot read them, and the nested scans do not reach them. Fix: refuse the save when the nested `.git` holds any object store besides the top-level `objects/`, or run both scans in each store.
- NB2 (Tasks 7 and 8, Safety): phase 1 scans the objects of `HEAD --not --remotes`, phase 2 runs `git bundle create` and looks the refs up again. A commit can land between them while a process or terminal is live, and it would be bundled unscanned. Fix: record the HEAD id and the scanned object list in phase 1, re-read both after `bundle create`, refuse unless identical.
- NB3 (Task 7, Safety): `git diff --binary` writes a binary change as base85 lines that do not start with `+`, so the added-line scan never sees the staged content, and `first_secret` reads only the working file. A token staged in a binary file with a clean working copy and no local commit is published in the staged patch. Fix: scan the raw staged bytes (an allowlisted read of the index blob) before writing; add a test with a clean working copy.
- NB4 (Task 6, Safety): `SECRET_CONTENT_RES` matches token shapes only, so a nested `config` with `https://user:password@host/r` passes. Fix: add a URL-credential check for the nested `config`, `FETCH_HEAD` and `logs/*`, name only in the refusal, and test with a plain password.
- NB5 (Task 5, Decision): the plan says an unknown local-only count is a "plain keep, never exit 69", while its own acceptance line says a failed fetch is a failed lookup, and `tests/worktree_cleanup/test_verbs.py` pins "every unreadable fact is a lookup failure (exit 69)". Fix: make the unknown-count keep an unread fact that exits 69 and say so in one place.
- NB6 (Tasks 4 and 7, Decision): `git apply --check --reverse <patch file>` needs a file, but phase 1 writes nothing. Fix: verify from a private temporary file outside the evidence clone (add the shape), or allow standard input; state which.
- NB7 (Task 7, Decision): `first_secret` reads the whole changed file, which contradicts the acceptance check that an edit next to an existing token-shaped fixture is not refused. Fix: for tracked edits scan the added lines of the patch and the name only, and keep whole-file `first_secret` for untracked or new files; make the instruction and the acceptance check agree.
- NB8 (Constraints, Decision): the plan tells every new test to use a `case` fixture from `tests/worktree_cleanup/conftest.py`; only `wc` is there, `case` is local to `test_archive.py`. Fix: name the real fixture per test module, or add a task that moves `case` into conftest.

## High-impact weaknesses (not blocking)

- H1 (Tasks 7 and 9): splitting a bundle or patch into parts conflicts with the ban on remove, unlink and rmtree calls in `tests/worktree_cleanup/test_runner.py`, and a rollback `git apply` needs one whole file. State the method.
- H2 (Task 8): reuse of an earlier folder compares a bundle digest that is not known before writing; use the tip commit id plus the sorted object list.
- H3 (Tasks 6 and 7): say that a failed or unparseable scan command refuses the save.

## Medium findings

- M1 Task 6 needs the bytes-returning run that Task 7 adds. M2 the Task 3 dry run and Task 6 acceptance need Tasks 5 and 8. M3 the patch check needs a private temporary file. M4 the runner has no register for worktree folders. M5 the output size cap has no number. M6 `_count_files` does not count a symlink to a directory. M7 the Task 11 test skips once the package moves to the archive.

## Notes

N1 `ProcScan` is frozen, so a note per worktree must be added at scan time. N2 the Task 3 and Task 4 dependencies are not needed.

## Route

`remediate.py route --blocking 8 --label-high 3 --medium 7 --regenerated-already` printed `escalate`. A second regenerate in one run is not allowed. The package is marked FAIL with the blockers above.
