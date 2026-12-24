model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Attempt 1 counted a prefixed quoted key's opening quote as still open (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-1.md:8). Attempt 2 fixed this (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:4). | Reuse attempt 2's name pattern, `_read_marks` and catching tests (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:8-132), with the edits in the steps. |
| T2.AC2 | Not missed (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:5), but the revert means the log must be made again. | Write the tests first, then record counts and test ids only. |
| T2.AC3 | The nested-block input has its brace on the name's line, so the length rule keeps it quiet, not the same-line rule (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:146). Three more inputs are quiet for the wrong reason: `true,` is also covered by the list-start rule (same file:153), `${{` is only three characters (same file:159), and `the` is only three characters (same file:167). | Replace all four inputs (step 5). |
| T2.AC4 | Not missed (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:7). | Keep the `exempt-then-real` case. |
| T2.AC5 | Marked met (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:8), but only the heading case tested the same-line rule, and nothing tested `true` alone (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:153). | The step 5 inputs close both gaps. Step 7 proves each rule by removing it. |
| T2.AC6 | Tests passed, but none had a long unquoted value, so the 500-character cut went unseen (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:87, .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:11). | Remove the cut and add the step 4 tests. |

differs-by: no value has a length limit. Attempt 1 cut every value at 500 characters and attempt 2 cut unquoted ones. The review's suggested fix still cuts later names in a run, which also breaks the Task 1 value rule.

steps:
1. Tests first, in tests/skills/test_issue_post_guards.py after `test_lists_and_ordinary_text_stay_quiet`: re-add attempt 2's tests and `import time` (attempt-2.diff:104-182), changed as in steps 4 and 5.
2. In src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py, re-apply attempt 2's scanner change without `_UNQUOTED_REACH` and its comment. Read the unquoted value as `token = _UNQUOTED.match(text, start)[0]`, then `value = token.rstrip(",;")`, and keep the list-start check after it.
3. Two small corrections in the same code:
   - Test the underscore with `text[max(named.start() - 1, 0) : named.start()] == "_"`, which fixes F2.3.
   - Start the name pattern with `(?<![^\W_])` instead of `(?<![A-Za-z0-9])`, so an accented letter before a name also blocks it, as the task text requires.
4. Long-value catching tests, built with string repetition and underscore-joined names so they also fail before the change:
   - a colon, then two letters, a comma, 600 letters and one digit;
   - the same value given to a second underscore-joined name that directly follows `db_token=$(`, which proves later names are read in full;
   - the existing long quoted case, with its name changed to a prefixed one.
5. Quiet inputs to replace:
   - nested block: `deploy_token:\n  name: ci`;
   - `true`: `"token": true}`;
   - Actions reference: `my_token: ${{secrets.X}}`;
   - backticked name: `` `token`: required ``.
6. Run the new tests before the scanner edit and write `artifacts/t2-red.log`. Then make the edit and run the whole test file.
7. Remove each of these in turn, confirm a test fails, and restore it: the "is" ban, the same-line rule, the list-start rule, each of the five literals, and each reference form.
8. Time one 65,000-character line of repeated `db_token=$(`. Dropping the limit should be safe: a run holding a later name and joiner contains `:` or `=`, so it is not a name list and is normally reported at once. Runs starting with `$(` or `${` are the main ones read again per name. I have not run this. If it takes over 10 seconds, report it and do not add a limit back.
