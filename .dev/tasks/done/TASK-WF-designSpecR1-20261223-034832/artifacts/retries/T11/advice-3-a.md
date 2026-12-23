model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

Every short file name below is in `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T11/`. Source paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1591`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T11.AC1 | Met as wording (`review-2.md:5-5`), but the repair it names is unsafe (`review-2.md:10-10`). The text treats "absent from the start snapshot" as "this task created it" (`attempt-2.diff:164-164`). Ignored files are never in that snapshot, and `*.log` is ignored outside a few folders (`.gitignore:86-92`). `--from` really renames the source away (`src/superclaude/cli/evidence/spool.py:193-210`). | Make a copy the default repair. Allow `capture --from` on the file itself only when git proves the file is new. Keep both check points. |
| T11.AC2 | met (`review-2.md:6-6`) | Keep the managed-run test from the failed attempt (`attempt-2.diff:335-374`). |
| T11.AC3 | met (`review-2.md:7-7`). One small gap: the test finds the full copy by listing the storage folder and never checks that the `raw:` line names it (`attempt-2.diff:344-346`). | Add one assertion that the summary's `raw:` line names that file. |
| T11.AC4 | met (`review-2.md:8-8`) | Copy the changed files to the plugin mirror again after the new edits. |

differs-by: The default is reversed. A refused file is copied and left in place, and it is moved only when it is new raw output in the run's own evidence folder, the start snapshot is a real tree that lacks it, and `git check-ignore` shows that git does not ignore it. Both earlier attempts moved by default and tried to list exceptions.

steps:
1. Restore these files from the failed attempt with `git show dbccf0c1f149548fe03a3702caa74b1a369472c2:<path>`: under `src/superclaude/skills/sc-implement-protocol/`, the files `SKILL.md`, `refs/evidence.md`, `refs/managed-workspace.md` and `refs/ledger.md`; and `tests/skills/test_implement_evidence.py`. Keep everything that the steps below do not change.
2. Keep one narrow move; do not switch to copies only. Raw output that the task itself wrote in the package's `artifacts/` folder is normally not ignored (`.gitignore:90-92`), so leaving it there would put it in the commit. For every other refused file a copy is enough.
3. Do not use the reviewer's suggested rule (`review-2.md:10-10`) by itself. A task that appends to an old ignored log has that log on its own list of written files, and the snapshot still lacks it, so that rule would still move it.
4. In `refs/evidence.md`, replace the opening of the Repair section (`attempt-2.diff:164-164`) with this text:

   ```
   **Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.

   - It is in the evidence folder, and this task or a delegate it started wrote it there as new raw output. It is not an older file that was edited, renamed or copied, and not something the task has to deliver.
   - `git cat-file -t "$start"` prints `tree`, and `git cat-file -e "$start:<file>"` fails.
   - `git check-ignore -q --no-index -- <file>` exits 1, and this task changed no ignore rule. The start snapshot leaves out every file that git ignores, so for an ignored file its absence there proves nothing. A normal `git add` skips such a file too, so it has no need to move.

   Move:
   ```

   Remove the old fallback for a `$start` that is not a tree. That case now always copies.
5. Keep the existing fenced `--from` command and its list of kinds (`attempt-2.diff:166-170`). Replace the rest of the paragraph on line 170 with a "Copy:" paragraph placed before the existing fenced `-- cat <file>` command (`attempt-2.diff:172-174`). It says:
   - The original is never moved, edited or deleted. Take it off the check list and name it in no `evidence=` or `notes@` token.
   - Run the copy command only if the task needs the file as evidence, and cite the summary it writes.
   - That summary's `result:` and `exit code:` lines describe the copying, so never cite them as the result of the run that wrote the file. (An exit code of zero can give `pass` for kind `command`: `src/superclaude/cli/evidence/summarize.py:727-741`.)
   - If the task wrote the kept file and git does not ignore it, print one line naming it, because a commit that includes it can be refused.
6. Keep the paragraph on a refused `--from` (`attempt-2.diff:176-176`), with one change: when the file is still in place, use the copy command instead of trying the move again.
7. In `SKILL.md`, change only the repair clauses of the two check steps (`attempt-2.diff:121-121` and `attempt-2.diff:132-132`):
   - After Q1: "repair a refusal at once with `superclaude evidence capture --from` when the Repair rule in `refs/evidence.md` proves the file is new, else with the copy command there, which leaves the file in place".
   - After Q6: "repair with `capture --from` or the copy command, by the same rule".
   - Remove the phrase "only for a file this task created" and its twin after Q6. That phrase invited the wrong inference.
8. In `refs/managed-workspace.md`, fix the same defect in the delegate sentence (`attempt-2.diff:203-203`), which tells the executor to move each raw file with no ownership test. Say that each raw file the delegate left is handled by the Repair rule in `refs/evidence.md`: moved when that rule proves it is new, otherwise copied and left in place. Keep the text that raw output goes to `.dev/evidence/<slug>/` and that only the report or contract and the summaries are kept as the delegate's output.
9. In `tests/skills/test_implement_evidence.py`, add to the managed-run test an assertion that one summary line starts with `raw: ` followed by the repository-relative path of the spooled file and ` sha256=`.
10. In the same file, add a small helper that asserts the three git commands of step 4 appear in `refs/evidence.md`, then runs them with `bash -c`, with `start` in the environment and `<file>` filled in. It returns true only for `tree`, a failing `cat-file -e` and a `check-ignore` exit code of exactly 1.
11. Replace the last test (`attempt-2.diff:400-418`) with a parametrized one. Write a `.gitignore` holding `*.log`, `tmp/` and `!.dev/tasks/**/*.log`, create the old files, call `_package`, and use `git rev-parse HEAD^{tree}` as the start tree. In each case below the helper must return false, the check must refuse the file, the copy command must succeed, the original must keep its exact bytes, and the summary must pass the check:
    - an ignored `.dev/analysis/old.log` that existed before the start (the case in the open finding);
    - the same ignored file after the task appended lines to it;
    - the same ignored file added to the index with `git add -f` but not committed (this is why `--no-index` is needed);
    - an ignored `artifacts/tmp/old.log` inside the package;
    - a committed `.dev/tasks` log (the earlier finding);
    - an untracked log when `start` is a commit instead of a tree.
12. In the existing move test (`attempt-2.diff:377-397`), assert that the helper returns true for the new `t1-run.log` before the `--from` repair runs. Keep the check that a cited file stays in place.
13. Update the wording test (`attempt-2.diff:302-332`): keep its current assertions, and add that the Repair section says copying is the default and that `refs/managed-workspace.md` points to the Repair rule and no longer contains "move each such file".
14. Search the whole protocol folder for `--from`, `Move ` and `move each`. Confirm that every instruction to move a refused or raw evidence file goes through the Repair rule. Leave the retry ladder's own artifact moves alone.
15. Copy the four protocol files byte for byte to `plugins/superclaude/skills/sc-implement-protocol/`, then run `make sync-dev` and `make verify-sync`. Stage nothing under `.claude/`.
16. Run `uv run ruff check tests/skills/test_implement_evidence.py`, then `uv run pytest tests/skills tests/evidence`. This advice was written by reading only: no command was run, including the `git show` in step 1 and the git checks in step 4.
