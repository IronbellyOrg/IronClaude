model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Not missed: marked met (review-2.md:3). | Rebuild the pass-line, control, limits and verdict output as in attempt-2.md:136-166, 222-226 and 231-243, with the tests at attempt-2.md:335-381. |
| T8.AC2 | Not missed: marked met (review-2.md:4). | Keep the per-grade lines as print only (attempt-2.md:182-186) and `outcome` without finding rows. Keep the test at attempt-2.md:384-394. |
| T8.AC3 | Not missed: marked met (review-2.md:5). | Keep attempt-2.md:148-157, 187-188 and 210-220, with the test at attempt-2.md:397-425. |
| T8.AC4 | Not missed: marked met (review-2.md:6). | Keep the whole-number comparison over stage packages only (attempt-2.md:197-209), with the tests at attempt-2.md:428-451. |
| T8.AC5 | Not missed: marked met (review-2.md:7). | Keep the word `missing` printed and left out of the sums (attempt-2.md:189-207), with the test at attempt-2.md:454-470. |
| T8.AC6 | Not missed: marked met (review-2.md:8). | Keep the cleared block first, with `none` when empty (attempt-2.md:135 and 222), with the test at attempt-2.md:473-482. |
| T8.AC7 | Not missed: marked met (review-2.md:9). | Keep the count by the item's `package` (attempt-2.md:168-176), with the test at attempt-2.md:485-490. |
| T8.AC8 | Marked met in the working tree (review-2.md:10), but the staged copy still held the old reader without the repair (review-2.md:19). | Rebuild with the repair from the start: `quoting=csv.QUOTE_ALL` (attempt-2.md:88), `read_bytes().decode("utf-8")` with `newline=""` (attempt-2.md:108), and the test value holding `\r\n` and a lone `\r` (attempt-2.md:494). |
| T8.AC9 | Not missed: marked met (review-2.md:11). | Keep the all-or-none write (attempt-2.md:245-254) and the part-file cleanup (attempt-2.md:72-78), with the test at attempt-2.md:513-523. |
| T8.AC10 | Not missed: marked met (review-2.md:12). | Keep `_write` as the only writer (attempt-2.md:68-83) and the text test at attempt-2.md:526-528. |
| T8.AC11 | Not missed: marked met (review-2.md:13). | Keep the selection and the unchanged `quote` field (attempt-2.md:234-240), with the test at attempt-2.md:531-540. |
| T8.AC12 | Not missed: marked met (review-2.md:14); the last run shows 302 passed (extras-2.md:8). | The code is rebuilt, so make the red, green and lint records again, in that order, before the first staging. |
| T8.AC13 | Not missed: marked met (review-2.md:15). | Search the rebuilt files again after the green run. Keep the searched words out of comments and docstrings too. |
| T8.AC14 | The repair and its records were written after the last `git add`, so the index held the old code (review-2.md:16 and review-2.md:19). | Finish every code, test and record change first, then stage both places by name and take the name list. Stage both places again after the last file write and prove that index and working tree agree. |
| T8.AC15 | Not missed: marked met (review-2.md:17). | Count the lines of the rebuilt files again after the scope check. Attempt 2 stood at exactly 660 counted lines, so a longer `score.py` must be reported with its number. |
| T8.AC16 | The staged check and the last staging ran before the repair, so they covered the old index (review-2.md:18 and review-2.md:19). | Run the check on the final index, write its summary, stage again, then rerun the check with no file write after it. |

differs-by: Staging becomes the closing gate of the task, not a middle step. No file is written after the last `git add`, and the task is handed to review only when git reports no difference between index and working tree in the two allowed places. Any later edit, including a fix pass, repeats that gate.

steps:
1. Confirm that `.dev/eval-workspaces/exp-finding-followups/score.py` and `test_score.py` are at the task start: `score.py` holds no `write_rows` and no `write_result`. Do not edit any other file of the experiment folder.
2. Extend `test_score.py` first with the imports, helpers and 12 tests shown at attempt-2.md:262-270 and attempt-2.md:280-540. Include the carriage-return value at attempt-2.md:494 from the start.
3. Run the red test: `uv run superclaude evidence capture --kind pytest --out .dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-red.md --owner TASK-WF-planSource0506-20261226-194909 -- uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`. The 12 new tests must fail because the writer functions do not exist, and the older tests must pass.
4. Extend `score.py` as shown at attempt-2.md:16-61 and attempt-2.md:64-254. This includes the change of `secret` to one value per reader (attempt-2.md:44-45 and 53-54) and both carriage-return repairs (attempt-2.md:88 and 108). Do not build the three minor notes (review-2.md:20-22): they do not block, and `score.py` has no spare lines within the plan's aim.
5. Run the same capture command with `--out` ending in `t8-green.md`. Then run it with `--kind lint`, `--out` ending in `t8-lint.md` and the command `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. If either fails, fix the code and repeat this step.
6. Read `artifacts/codegraph.md` and correct its Task 8 lines only where the rebuild differs from them. After this step the code, the tests and this file are final. If any of them changes later, go back to step 5.
7. Run the whole-word search of T8.AC13 on `collect.py`, `readers.py` and `score.py`. Write its result as the first part of a fresh `artifacts/t8-scope.md`.
8. Run `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`, then `git -c core.quotePath=false diff --cached --name-only`. Write that new output and the three checks of T8.AC14 as the next part of `t8-scope.md`. Do not reuse the old list or its count of 104.
9. Count the lines of the files named in T8.AC15 and write the size record into `t8-scope.md`, with the plan total and the running total. Report the number to the coordinator if the plan total is above 660.
10. Run `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` again, then `uv run superclaude evidence check --staged`. It must exit 0. Write `artifacts/t8-evidence.md` with the command, the exit code, the output and the true number of staged files. This is the last file write of the task.
11. Close the task in this order, writing no file:
    - Run `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`.
    - Run `git add .dev/tasks/`.
    - Run `uv run superclaude evidence check --staged`, which must exit 0.
    - Run `git diff --name-only -- .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`, which must print nothing.
    - Run `git ls-files --others --exclude-standard -- .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`, which must print nothing.
    - Run `git show :.dev/eval-workspaces/exp-finding-followups/score.py` and confirm it holds `quoting=csv.QUOTE_ALL` and `read_bytes().decode("utf-8")`.
    - Run the name list of step 8 again. If it names a file that `t8-scope.md` does not list, repeat from step 8.
12. If anything under the two places changes after step 11 and before the review, handle it by kind. For a code or test change, repeat steps 5 to 11. For a record, ledger or reviewer prompt file, repeat step 11. Commit nothing.
