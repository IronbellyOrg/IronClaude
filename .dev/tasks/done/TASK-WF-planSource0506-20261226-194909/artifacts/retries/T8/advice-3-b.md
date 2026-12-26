model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT T1 model from the Agent call on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Not missed: marked met (review-2.md:3). | Rebuild unchanged. Keep the verdict as the last line of `result.md`, and `result.json` built from the same blocks as `result.md` (attempt-2.md:221-254). Keep the tests at attempt-2.md:335-381. |
| T8.AC2 | Not missed: marked met (review-2.md:4). | Rebuild unchanged. Keep the per-grade lines, with the grade read only in the block builder and never passed to `outcome` (attempt-2.md:182-186). Keep the test at attempt-2.md:384-394. |
| T8.AC3 | Not missed: marked met (review-2.md:5). | Rebuild unchanged. Keep the waiting-rows share, the "never answered" number and the `fixed` counts filtered on `final_answer` (attempt-2.md:148-157, 187-188, 210-220). Keep the test at attempt-2.md:397-425. |
| T8.AC4 | Not missed: marked met (review-2.md:6). | Rebuild unchanged. Keep both numbers taken from stage packages only, and the limit read from the rule (attempt-2.md:197-209). Keep the test at attempt-2.md:428-451. |
| T8.AC5 | Not missed: marked met (review-2.md:7). | Rebuild unchanged. Keep the comparison through `str(number)` and the sum through `int(number)`, so rows read back from a file also work (attempt-2.md:189-196). Keep the test at attempt-2.md:454-470. |
| T8.AC6 | Not missed: marked met (review-2.md:8). | Rebuild unchanged. Keep the cleared block first, with the word `none` when it is empty (attempt-2.md:135, 221-222). Keep the test at attempt-2.md:473-482. |
| T8.AC7 | Not missed: marked met (review-2.md:9). | Rebuild unchanged. Keep the per-package count keyed on the item's `package` (attempt-2.md:167-176). Keep the test at attempt-2.md:485-490. |
| T8.AC8 | Marked met in attempt 2 (review-2.md:10). F1.1 is resolved (review-2.md:2), but only in the working tree (review-2.md:19). | Write the repaired form from the start: `newline=""` in the write (attempt-2.md:73), `quoting=csv.QUOTE_ALL` (attempt-2.md:88) and `read_bytes().decode("utf-8")` in `read_rows` (attempt-2.md:108). Keep the test value with `\r\n` and a lone `\r` (attempt-2.md:494). |
| T8.AC9 | Not missed: marked met (review-2.md:11). | Rebuild unchanged. Keep the part-file removal in `finally` and the removal of all three files on any failure (attempt-2.md:72-83, 245-254). Keep the test at attempt-2.md:513-523. |
| T8.AC10 | Not missed: marked met (review-2.md:12). | Rebuild unchanged. Keep the single write call (attempt-2.md:73) and the test at attempt-2.md:526-528. |
| T8.AC11 | Not missed: marked met (review-2.md:13). | Rebuild unchanged. Keep the per-reader `secret` list and both of its uses (attempt-2.md:44-45, 53-54, 238). Keep the test at attempt-2.md:531-540. |
| T8.AC12 | Not missed: marked met (review-2.md:14). The later passing run is at extras-2.md:8. | The code is reverted, so make a new failing run before any code is written and a new passing run on the final code. Write them over `t8-red.md` and `t8-green.md`. Refresh `t8-lint.md` too. |
| T8.AC13 | Not missed: marked met (review-2.md:15). | Repeat the search on the final three files and rewrite the first part of `t8-scope.md`. |
| T8.AC14 | The files were staged before the F1.1 repair and not again after it. The index kept the old `score.py`, the old test and the old run records (review-2.md:16, review-2.md:19). | Run the staging command only after the last code edit, test run and lint. Take the listing from that index. Prove with read-only commands that the index equals the working tree. |
| T8.AC15 | Not missed: marked met (review-2.md:17). | Count the lines again on the final files and rewrite the size part. The same code gives 660 counted lines, so add no line to `score.py`. |
| T8.AC16 | The staged evidence check ran on the index from before the repair, and the closing `git add .dev/tasks/` was not repeated after the later edits (review-2.md:18, review-2.md:19). | Run the check on the final index, write its summary, and run `git add .dev/tasks/` after that. Then repeat the check without writing any file. |

differs-by: Staging, scope listing, size record and evidence check become one closing sequence that runs only after the last edit, restarts from its first step after any later edit, and ends only when read-only commands show that the index equals the working tree.

steps:
1. Confirm that `score.py` and `test_score.py` in `.dev/eval-workspaces/exp-finding-followups/` are at the task start: `score.py` has no `_write`, and `test_score.py` has no Task 8 section. The index may still hold attempt 1's code. Leave it alone, because step 8 replaces it.
2. Extend `test_score.py` first. Add the imports (attempt-2.md:262-270), then the helpers and the 12 tests (attempt-2.md:280-540). Include the carriage-return value of attempt-2.md:494 from the start.
3. Before touching `score.py`, make the failing run: `uv run superclaude evidence capture --kind pytest --out .dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-red.md --owner TASK-WF-planSource0506-20261226-194909 -- uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`. Check that only the 12 new tests fail, because the writer functions do not exist yet.
4. Extend `score.py` in this order:
   - the docstring and imports (attempt-2.md:20-35)
   - the per-reader `secret` list and its use in `lines` (attempt-2.md:44-54)
   - `ScanHit`, `_write`, `_csv`, `write_rows` and `read_rows` in the repaired form (attempt-2.md:64-108)
   - the constants and small helpers (attempt-2.md:111-126)
   - `_blocks` (attempt-2.md:129-226)
   - `write_result` (attempt-2.md:229-254)

   Keep the file at 345 lines or fewer. Do not build the three minor notes (review-2.md:20-22). They do not block, and extra lines would push the plan over 660.
5. Run the tests and the lint without capturing them, and fix until both pass. Check that `artifacts/codegraph.md` still describes the code as built, and make any correction to it now. This is the last step that may edit code, tests or `codegraph.md`.
6. Start of the closing sequence. Capture the final test run with the command of step 3, but with `--out` ending in `artifacts/t8-green.md`. Then capture the lint: `uv run superclaude evidence capture --kind lint --out .dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-lint.md --owner TASK-WF-planSource0506-20261226-194909 -- uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. Both must exit 0.
7. Search `collect.py`, `readers.py` and `score.py` for the six whole words of T8.AC13. Write the result as the first part of a fresh `artifacts/t8-scope.md`.
8. Run `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`. Then run `git -c core.quotePath=false diff --cached --name-only` and write its full output, with the new line count, as the next part of `t8-scope.md`. Apply the three checks of T8.AC14 to that output. Do not reuse the old listing.
9. Count the lines of the eight files named in T8.AC15. Write the size part of `t8-scope.md` with the plan total and the running total. Report to the coordinator if the plan total is above 660.
10. Run `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` again, so the finished `t8-scope.md` is in the index. Then run `uv run superclaude evidence check --staged`. It must exit 0.
11. Write `artifacts/t8-evidence.md` with the command, its exit code, its output and what was staged at that moment. Then run `git add .dev/tasks/`.
12. Prove the end state with these commands, and write none of their output to a file under the two places:
    - `uv run superclaude evidence check --staged` exits 0.
    - `git diff --exit-code --stat -- .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` prints nothing and exits 0.
    - `git status --short -- .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` shows no `AM`, `MM` or `??` line.
    - `git show :.dev/eval-workspaces/exp-finding-followups/score.py` holds `quoting=csv.QUOTE_ALL` and `read_bytes().decode("utf-8")`.

    Report these results in the reply text only.
13. If anything under the experiment folder, or any `t8-*` file or `codegraph.md`, is edited after step 6 other than by steps 7 to 11 themselves (a fix pass included), start again at step 6. If the coordinator only adds its own run records under `.dev/tasks/` (ledger, prompts, extras), it runs `git add .dev/tasks/` and repeats step 12 just before the review starts.
