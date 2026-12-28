pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 1 vs 0 review findings cited
## Task 6: Make `superclaude dev-archive` work when `.dev` is a submodule
Acceptance criteria:
T6.AC1: With `.dev` as a submodule, `plan`, `pack --write --remove-originals --stage`, `list`, `read`, `search`, `restore --write` and `clean` with its real run work on a fixture and give the same results as with a plain folder, apart from the dates noted above; the new tests for `plan`, `pack`, `clean`, the staging and the unfetched refusal fail on the code before this change (`list`, `read`, `search` and `restore` read plain files and only need to pass).
T6.AC2: Staged paths land in the `.dev` repository's index, and nothing is staged in the main repository.
T6.AC3: The commit recorded in a list file is the `.dev` repository's, and a listed item changed since the dry run is left alone (no new refusal is added).
T6.AC4: A log named only by a file in `.dev`, only by a file under `docs/`, and only by a record on each repository's shared branch is kept by the real clean-up run (one test each).
T6.AC5: A run started inside `.dev` acts on the main repository's `.dev` (test).
T6.AC6: An unfetched `.dev` makes every subcommand refuse and write nothing (test).
T6.AC7: With `.dev` as a plain folder every existing test under `tests/dev_archive/` passes unchanged, and the symbolic link refusals added in the first pull request still hold.
T6.AC8: `docs/developer-guide/dev-archive.md` says how the command behaves with a submodule.
T6.AC9: Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/cli.py:24
Steps:
1. Re-apply the failed diff.
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/dev_archive/clean.py`, change the replacement sentence in `SUMMARY_HEAD_SUBMODULE` to ``"`git -C .dev show <commit>:<path without .dev/>` returns a deleted file listed below."``. This makes clear that the command covers only the rows under that heading.
3. In `append_summary` in the same file, add one branch between `if not old:` and `elif not old.endswith(b"\n"):`
   ```python
   elif head == SUMMARY_HEAD_SUBMODULE and head.encode() not in old:
       # rows above came from before .dev was its own repository; theirs stays true for them
       more = b"\n" + head.encode() + row
   ```
   The existing size limit check already counts the added heading. A row cannot be mistaken for the heading, because row text has its line breaks removed.
4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/dev_archive/test_submodule.py`, add one test using the `sub` fixture:
   - Before cleaning, write `.dev/runs/r1/CLEANUP-SUMMARY.md` as `clean.SUMMARY_HEAD` plus one dummy old row. Write `LOG`, then commit, share and run `clean_run`.
   - Assert that the file still starts with the old text unchanged. Assert that `clean.SUMMARY_HEAD_SUBMODULE` appears once, after the old row and before the new row. Assert that no `CLEANUP-SUMMARY-2.md` exists.
   - Write a second log, commit, share and run `clean_run` with a different temporary subfolder. Assert that the submodule heading still appears only once.
   - Check that the test fails without the step 3 branch.
5. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/docs/developer-guide/dev-archive.md`, under "Getting a deleted log file back", start the submodule sentence with "For a row written while `.dev` is a submodule". Then add: "A summary file started before the switch gets a second heading above its first new row. Rows above that heading are restored with the plain `git show` command in this repository, and rows below it with the `.dev` one."
6. Run `uv run pytest tests/dev_archive -q` and `uv run ruff check src/superclaude/cli/dev_archive tests/dev_archive`. I ran neither, since this was read-only advice. The one risk is that the re-review may expect the reviewer's new-file fix; this approach removes the same fault, which is new rows sitting under a command that does not work for them.
differs-by: The recovery command is set per section at the time a row is appended, inside the same summary file. The failed attempt set it only when a file was created, and the reviewer's suggested fix starts a new numbered file.
