pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 8: Write the row files and the result files, and check scope, size and evidence
Acceptance criteria:
T8.AC1:
- For the complete made-up run of Task 7, the last line of `result.md` is `PASS`, and for the stopped run it is `FAIL`, all five lines stand under the label `stage 1, 15 packages only` and every `stage2` package is listed with `stop rule`. For a run with no drafts, P2 and P3 read `no drafts` and the last line is `FAIL`. For an incomplete run the file holds the sentence `incomplete: this says nothing about whether drafts are useful`. `result.json` parses and holds the outcome with the same verdict and every number the test reads from `result.md`; the control warning line is printed when `warn` is true; the two-by-two table of `real` and the limits block are in `result.md` (review 2, Q13).
T8.AC2:
- The per-grade lines are printed, and changing every finding's grade leaves `outcome` and the last line unchanged; `outcome` is called without finding rows.
T8.AC3:
- The three counts of `fixed` ignore a row whose `fix_kind` is `before-landing` and whose `final_answer` is `needs a decision`; the recorded-findings number equals `drafts.recorded_count(answers)`; the split of P1 adds up to its count; the removed packages, the age groups and the not assessed findings of the made-up `cases` are printed; the sentence that findings per package are the kept findings of the cases file, answered or not, is printed (review 2, Q5). The share of `needs a decision` rows is printed with its numerator and denominator; a run with no answer row prints `no answers` and raises nothing; a row with `answer` `unanswered` and `final_answer` `needs a decision` is in the share and in the second number (review 2, Q6).
T8.AC4:
- With made-up `cases` whose stage packages hold 100 lines in all (kept, not assessed, skipped and unparsed together) of which 6 are unparsed, the warning line is printed; with 5 it is not; with a rule whose `unparsed_warn_percent` is 6 the first case prints no warning; the unparsed lines of a `pilot` package are in neither number; the count per package is printed for a package with 2 unparsed lines; `cases` with no stage package raises nothing and prints no warning.
T8.AC5:
- A usage row with `missing` token counts is printed as `missing`, the totals hold the other calls, and the verdict is the same as with numbers in that row.
T8.AC6:
- The cleared items of the test (a draft and a `decision` item) stand before the first pass line, in item id order, each with its kind and its source finding ids; the `decision` item does not change `p5`; a run with no cleared mark prints the block's heading with the word `none`.
T8.AC7:
- A draft joined from findings of two packages is counted in the package of its first source.
T8.AC8:
- A made-up token (put together in the test from parts) in an answer row's `reason` is not in the file `write_rows` wrote. With a made-up scanner that answers exit 1 for the whole file and for the third row alone, `write_rows` raises `RuntimeError`, leaves neither the file nor a part file, and the message holds the scan line and the number 3 and not the token; with a scanner that answers exit 1 for the whole file and exit 0 for every single row the message says that no row is flagged alone; with a scanner that answers exit 2 the message holds the exit code and no file is left. `read_rows(write_rows(...))` gives the masked rows back with the fields of the schema.
T8.AC9:
- `write_result` with a scanner that answers exit 1 raises `RuntimeError` and leaves none of the three files and no part file for the file it stopped on; a made-up token in a draft row's `problem` is in none of the three files after a clean run.
T8.AC10:
- A test that reads the text of `score.py` finds exactly one `.write_text(`, no `.write_bytes(` and no `open(`.
T8.AC11:
- `drafts-worth-filing.md` holds a draft both readers would file, with its `quote` field word for word (the test uses `quoted from src/b.py: <text>`); it does not hold one that only one reader would file, and not one that both would file and one reader marked `secret_text` `yes`.
T8.AC12:
- The new tests were run once before the code and failed (summarized as `./artifacts/t8-red.md`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass, and that last test run is summarized as `./artifacts/t8-green.md`.
T8.AC13:
- No-model check, after the tests pass: a search of `collect.py`, `readers.py` and `score.py` for `subprocess`, `gh`, `http`, `socket`, `urllib` and `requests` as whole words finds nothing, and the result is the first part of `./artifacts/t8-scope.md`.
T8.AC14:
- Scope check, after the lint passes: the two allowed places are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --name-only` is the next part of `./artifacts/t8-scope.md`. The check passes only when every line starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`, the only lines under the experiment folder are the seven new files and `pass-rule.json`, and no line holds `/local/`.
T8.AC15:
- Size record, after the scope check: `./artifacts/t8-scope.md` also holds the line counts of `collect.py`, `readers.py`, `prompts/reader.md`, `score.py`, `pass-rule.json` and the three new test files, one line with the counted lines of this plan (`collect.py` plus `readers.py` plus `prompts/reader.md` plus `score.py`) and one line with the running counted total (980 plus that number). More than 660 counted lines for this plan is reported to the coordinator with the number; a running total above 2,000 is a blocker to report.
T8.AC16:
- Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is summarized as `./artifacts/t8-evidence.md`. After the summary is written, `git add .dev/tasks/` is run once more, so the late files are staged. Nothing is committed by this task.
Steps:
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
differs-by: Staging becomes the closing gate of the task, not a middle step. No file is written after the last `git add`, and the task is handed to review only when git reports no difference between index and working tree in the two allowed places. Any later edit, including a fix pass, repeats that gate.
