model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT launch path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Marked met (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:4), but the scope finding F2.2 (review-2.md:11 in that folder) sits in the same code: an unquoted value is cut at 500 characters (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:87). | Delete `_UNQUOTED_REACH` and its comment. Read with `_UNQUOTED.match(text, start)[0]`. Add a long unquoted catching test. |
| T2.AC2 | Not missed (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:5). | Regenerate the red log from the reverted scanner. Give both long-value tests an underscore-joined name, so they also fail there. |
| T2.AC3 | The nested-block text has its brace on the name's line, so it passes without the same-line rule (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:146). Not yet reported: the `true` case ends in a comma (attempt-2.diff:153), so the list-start rule (attempt-2.diff:90-92) hides it even with the literal exemption removed. | Replace the nested-block text (step 3). Write the `true` case as `"token": true}`. |
| T2.AC4 | Not missed (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:7). | Keep the `exempt-then-real` case. |
| T2.AC5 | Marked met (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/review-2.md:8), but the `true` case proves nothing (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/attempt-2.diff:153). | Same two test fixes, then the removal check in step 6. |
| T2.AC6 | Not missed (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/extras-2.log:4). | Rerun the file after the change. |

differs-by: no length limit on any value. Attempt 1 capped all values, attempt 2 capped unquoted ones, and the reviewer's suggested fix keeps a cap for later names.

Why the cap is not needed: the 72 s came from re-reading the line for open quotes once per name (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T2/approach-2.md:3, a claim), and `_read_marks` fixes that. If an unquoted run holds a second name with its joiner, that colon or equals sign means the run is not a list of names (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/TASK-WF-issueSummary-20261224-202441.md:47). The first name is then normally reported and the scan stops. The main exception is a run of `$(` or `${` values (line 45 of that plan), which step 4 times.

steps:
1. From the reverted files, re-add the tests of attempt-2.diff with the edits in steps 2 to 4. Leave the scanner alone for now.
2. Replace the long quoted test with one parametrized catching test using an underscore-joined name. One case is a quoted value with an early space and over 600 characters. The other is an unquoted value: one letter, a comma, 600 letters, one digit. Build both by string multiplication and give them ids.
3. Set `nested-block` to `"api_token:\n  region: eu"` and `true` to `'"token": true}'`.
4. Parametrize the speed test with two repeated units, 8000 times each: the existing empty-value unit, and `"_tok" + "en=$("`. Both expect `[]` in under 10 s.
5. Run the test file and save counts and failing test ids only to `artifacts/t2-red.log`. The first speed case is slow here, over a minute. The second passes before the change, so it will not be listed. Then apply the scanner part of attempt-2.diff with these edits:
   - Remove `_UNQUOTED_REACH`, its comment and its use.
   - Set `new_shape = bool(named[1]) or text[max(named.start() - 1, 0) : named.start()] == "_"`, which fixes F2.3.
   - Keep `_read_marks` reading up to `named.end()` after the joiner matches, and keep the uncapped `_QUOTED.match(text, start)`. These hold F1.1 and F1.2 closed.
6. Temporarily remove each of these in turn and confirm a named test fails, then restore it: the three narrowing rules, each of the five literals, and the reference exemption. For the same-line rule, both `heading-then-sentence` and `nested-block` must fail.
7. Run `uv run pytest tests/skills/test_issue_post_guards.py` and ruff on both files.

Not checked: I ran nothing, so the `$(` speed case is reasoned, not measured. If it exceeds 10 s, report it and do not bring the cap back.
