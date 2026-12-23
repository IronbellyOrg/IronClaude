pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 12: Candidate S-08, one seed repository built once
Acceptance criteria:
- T12.AC1: With the change applied the three files pass alone and with `-n 4 --dist worksteal`, the collected ids are unchanged, and local setup seconds before and after are in the note.
- T12.AC2: The note says no owner approval is needed.
Steps:
1. Copy the current S-08 files to a folder under /tmp/impl/s3/ (done: /tmp/impl/s3/t12saved/).
2. Apply the saved patch unchanged; regenerate S-08.patch with `git diff --` on the three files and compare with the saved copy. If any byte differs, rerun everything.
3. Search tests/ for imports of the three changed files; three other test files import from them.
4. With the patch applied run `uv run pytest tests/hooks/test_launch_level_guard_worker.py -q --durations=0 -p no:cacheprovider` and compare the issue-worktree ids again.
5. Write S-08-run.txt from the saved copy, say the runs come from the previous attempt with the same patch, keep the issue-worktree lines 3.7 s and 5.4 s, name three borrowing files and add the step 4 result.
6. Write S-08.md from the saved copy: the Passes bullet says what each of the three borrowing files uses and that the last two never build a seed repository; say "table" for LEAKS; say "The patch skips, moves or removes no test"; replace the unmeasured cause in the saving bullet with "167.9 of the hook file's 197.2 setup seconds remain; each test still runs the hook installer".
7. Remove the patch, run `git apply --check --verbose` and `git status --short --` on the three files, write S-08-check.txt.
8. Search the note and the record for `Repo` and "two other" and check every hit against the line that uses the name.
differs-by: each statement about a borrowing file is written from that file's own import and use lines, found by a fresh search.
