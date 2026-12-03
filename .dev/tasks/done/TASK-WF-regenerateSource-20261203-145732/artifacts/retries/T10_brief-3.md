pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 10: Document --as in the command file and the user guide
Acceptance criteria:
- `src/superclaude/commands/worktrees.md` shows `--as` in the argument hint, Usage, Options and Boundaries, with no em or en dash, and `make verify-sync` passes.
- `tests/commands/test_worktrees_command.py` passes, including the unchanged coordinator tests, and a new test fails when the person-only sentence is removed.
- `docs/user-guide/commands.md` lists `--as` for `archive` and `retire` and says plain `archive` writes to the evidence repository without `--apply`, `archive --as` does not (it is a dry run without `--apply`), and `prune` without `--apply` writes only its local report files.
- `src/superclaude/commands/worktrees.md` carries the same three-way description as the user guide, and the pinned assertion in `tests/commands/test_worktrees_command.py` checks it.
Steps:
1. Start from the Task 10 start state. Fill in this table by reading scripts/worktree_cleanup.py, and put it in the approach notes, not in the docs:
   - **Rule 1:** For both verbs and all labels it stays as written, except that the label `detached` stops the "detached HEAD" keep for a detached or branchless worktree (line 2014).
   - **Rule 2:** `oneoff`, `abandoned`, `cancelled` and `detached` skip it (line 2044). `closed-pr<N>` needs pull request N to be found, to be on this worktree's branch and to be closed without merging. `landed-pr<N>` needs the same but merged. A failed lookup keeps the worktree (lines 2019-2039). This holds for both verbs.
   - **Rule 3:** For all labels it keeps the worktree only when the count of commits on no remote branch could not be read (lines 2069-2074). Both verbs.
   - **Rule 4:** Unchanged. It refuses archive too, because archive refuses on any rule below 6 (line 4632).
   - **Rule 5:** Changed tracked files no longer keep the worktree (line 2107). The rest of the rule is unchanged.
   - **Rules 6, 7 and 8:** `retire --as` applies them unchanged. Archive never checks them (line 4632). Instead, `archive --as` refuses when the process scan failed or any process is inside, even with an Orca terminal open (lines 4636-4654). A nested checkout does not stop it.
   - **Other differences:** `archive --as` without `--apply` is a dry run (lines 4655-4664). The save adds patches and a bundle (lines 3390-3392). A possible secret refuses the save (lines 2927-3018).
2. Map each row to a test that already pins it, and list the mapping in the approach notes: tests/worktree_cleanup/test_rules.py lines 912, 934, 944, 970 and 995, and tests/worktree_cleanup/test_verbs.py lines 897, 930, 942 and 953. A claim with no pinning test or exact code line is not written.
3. Write one shared block, named `RULES_UNDER_AS` in the test file. It should say: under `--as <label>`, rule 1 no longer keeps a detached worktree when the label is `detached`; rule 2 is the label (`closed-pr<N>` needs pull request N on this branch closed without merging, `landed-pr<N>` needs it merged, the other four labels need no pull request); rule 3 keeps the worktree only when the commits on no remote branch could not be counted; rule 5 no longer keeps changed tracked files. For `retire --as` the other rules apply as written. Do not tie secrets or failed saves to rule 5, and do not write "the other rules still apply" without the `retire` limit.
4. src/superclaude/commands/worktrees.md:
   - Add `[--as <label>]` to the `argument-hint`.
   - Add it to the Usage lines for `archive` and `retire` only.
   - In the description and the opening paragraph, add only the sentence about a stated reason, then the shared block.
   - Replace the "one verb that writes" sentence with the `THREE_WAY` sentence, word for word.
5. Options row for `--as` in the command file. It names the six labels, the person-only rule, and that `archive --as` is a dry run until `--apply` and then also saves patches and a bundle. For what is refused, list only checked items: a possible secret refuses the save; an open issue refuses both verbs; a process inside refuses `archive --as` even with an Orca terminal open, and `retire --as` as without `--as`. Add that `retire --as` keeps the idle-floor and pinning keeps, and that a nested checkout is saved by `archive --as` but still kept by `retire --as`.
6. In the Boundaries section, add the person-only sentence under "Will Not:", exactly as the task gives it.
7. docs/user-guide/commands.md: update the summary table row and the syntax line, use the same `--as` row and the `THREE_WAY` sentence, and in the eight-rules paragraph replace the attempt-2 ending with the shared block.
8. tests/commands/test_worktrees_command.py:
   - Update the argument-hint assertion and the assertion around lines 119-121 so it checks `THREE_WAY`.
   - Keep the attempt-2 tests for the person-only sentence, the six labels and Usage (prune takes no `--as`).
   - Add a test that `RULES_UNDER_AS` appears in both files.
   - Add a test that reads scripts/worktree_cleanup.py as text and checks that it contains `REASON_FIXED = ("oneoff", "abandoned", "cancelled", "detached")` and `(closed|landed)-pr[0-9]+`.
   - Leave the coordinator, STOP and `RUN_LINE` tests unchanged.
9. Check that the three edited files contain no em dash or en dash.
10. Run `make sync-dev` and `make verify-sync`, then `uv run pytest tests/commands/test_worktrees_command.py tests/worktree_cleanup -q` and the full suite, then `make lint`. Record the verify-sync output with the other results. Never stage anything under `.claude/`.
11. Before handing off, check every sentence added in step 3 and step 5 against its table row and the matching code line. If any sentence has no row, delete it.
differs-by: Before writing any prose, build a table of label × rule × verb (archive or retire) by reading the code. Write the result once as one shared block of exactly four rule changes, used word for word in both files and pinned by a test. No sentence about the rules is written from memory of the plan, and nothing is described that the code does not do.
