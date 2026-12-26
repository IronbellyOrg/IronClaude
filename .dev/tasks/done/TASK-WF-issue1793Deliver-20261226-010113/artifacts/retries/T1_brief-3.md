pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 1: Record the frozen behaviours, the sizes and the test baseline
Acceptance criteria:
T1.AC1: - `./artifacts/t1-frozen-behaviours.md` exists and was written before any change to a delivery file: it holds the output of `git status --short -- src tests`, which is empty.
T1.AC2: - `make sync-dev` and `make verify-sync` exited 0 (`./artifacts/t1-sync.log`), and the record shows that the sha256 of each project copy equals the sha256 of its source file.
T1.AC3: - The record holds the four line counts.
T1.AC4: - The record has 18 rows: the 17 behaviours of FR-3.3 point 2 and the evidence row. Every row names at least one test that exists and passes in `./artifacts/t1-baseline-test.log`. A row for which no passing test can be named is not accepted: the task stops there, no delivery file is changed, and the row is reported to the coordinator.
T1.AC5: - `./artifacts/t1-baseline-test.log` ends with zero failed tests.
Steps:
1. Run `git status --short -- src tests`. If it prints anything, stop and report. Create a new `PKG/artifacts/t1-frozen-behaviours.md` with the four part headings and this output. Do not copy text from the old record.
2. Run `make sync-dev` and `make verify-sync` into `PKG/artifacts/t1-sync.log`, with an `rc=` line after each. Paste the four sha256 values and the output of `grep -n -E 'rc=|in sync'` on that log.
3. Paste the `wc -l` output for the four files of part two.
4. Write part three as 18 rows with the columns: number, behaviour (copied from line 463 of the requirements file; row 18 is evidence), test file and name, and asserted lines. Start from the plan's list (PKG/TASK-WF-issue1793Deliver-20261226-010113.md:51-68). Fill the last column with `sed -n` or `grep -n` output from the test file. Where an assertion loops over a constant, copy the constant's lines too. Put long quotes in a numbered block under the table. Add no "checks that" or "covers" sentence.
5. Keep the tests that attempt 2 added to rows 2 and 3, because the reviewer marked those earlier findings resolved (PKG/artifacts/retries/T1/review-2.md:41-46). For row 3 these are `test_wave1_one_diff_command_per_mode` and `test_wave3_report_header`.
6. For row 10, copy ENGINE:881-897 and ENGINE:787-799. Under it, paste a `grep -n 'Base ↔ Head'` on ENGINE, which shows the label and no fixed form for its values. Also list the output contract fields of SKILL:58-66 that no quoted assertion names.
7. For row 2, run `grep -n -i -E 'stop|refus|failed'` on SKILL and COMMAND and save the full output in the record. Add the bullets of SKILL:38-45 and the `failed` row at SKILL:419, because some of those lines lack the word "stop". Mark every hit either "stop" with a stop name, or "not a stop" with a reason of a few words (for example SKILL:178, COMMAND:51).
8. Group the stops into one table: stop, every line where it is worded, asserted lines, and words no test asserts. Check these starting pairs against the files:
   - Target cannot be resolved: SKILL:38, SKILL:419, COMMAND:30. Only the outcome-table reason is asserted (`test_wave3_outcome_table`, ENGINE:820 and ENGINE:917-920). The stop wording is not.
   - Not in a git working tree: SKILL:39, SKILL:104, COMMAND:66, COMMAND:164. ENGINE:192-194 and `test_command_examples_and_flow` (ENGINE:1210-1211) assert the check, not the stop wording.
   - `gh` not logged in: SKILL:40, SKILL:105, SKILL:510, COMMAND:66, COMMAND:164. ENGINE:198 and ENGINE:1211 assert the check, not the stop wording.
   - Other repository: SKILL:41, SKILL:107, SKILL:513. ENGINE:207, ENGINE:1110.
   - Commit cannot be fetched: SKILL:42, SKILL:109, SKILL:110, SKILL:514. ENGINE:218, ENGINE:226, ENGINE:1108.
   - Right-hand side other than `HEAD`: SKILL:43, SKILL:113. ENGINE:250 asserts the lead-in and `STOP:` only.
   - Size: SKILL:44, SKILL:169, SKILL:172, SKILL:175, SKILL:524. ENGINE:379, ENGINE:381-382, ENGINE:1118-1122.
   - `--revagent`: SKILL:45, SKILL:99, SKILL:100, SKILL:511, SKILL:512, COMMAND:57, COMMAND:65. ENGINE:195, ENGINE:1123, REVAGENT:81, REVAGENT:88, REVAGENT:97-99, REVAGENT:106.
   - Head moves twice: SKILL:150, SKILL:515. ENGINE:316, ENGINE:1109.
   - No changed files here while GitHub reports some: SKILL:155, SKILL:160. `test_wave1_file_count_rows_and_empty_diff` (ENGINE:320), lines ENGINE:322 and ENGINE:334.
   - Only binary files, or every pass failed: SKILL:419. ENGINE:825-826.
   - Worker-mode refusals: COMMAND:139, COMMAND:141. ENGINE:1189 (checksum of the section).
   - `sc:workflow` unavailable: SKILL:522. I found no assertion for it in the files that test this command.
9. For every "no test asserts" entry, paste the `grep -rn -F '<words>' tests` command and its result. If a hit reads the command or the skill, name that test instead. List these entries in the task report so the coordinator sees them.
10. Name every test used in step 8 in row 2 itself, `test_wave1_file_count_rows_and_empty_diff`, `test_wave3_outcome_table` and `test_command_examples_and_flow` included. If any of the 18 rows ends with no passing test, stop and report it, as the criterion requires.
11. Write the baseline command as the first line of `PKG/artifacts/t1-baseline-test.log`, run it exactly as in the plan with nothing added, and append its output and an `rc=` line. Paste the summary line with its `grep -n` number.
12. The baseline is quiet and names no test. So run the named tests once more by node id with `-v`, as a separate check labelled as such, and paste the PASSED lines into part four. This does not replace the baseline log.
13. Before handing over, recheck by command: each quoted line equals `sed -n '<n>p'` of its file, each named test has a `def` line, and each search hit of step 7 has a mark. Delete any remaining sentence that summarises a test or mentions a later task's cuts. Finish with `git status --short -- src tests`, which must print nothing.
differs-by: The record contains no sentence written by the implementer about what a test covers. Coverage is shown only by assertion lines copied by command with their line numbers, and the stop list comes from a recorded search instead of from reading. Both earlier attempts wrote and then reworded summaries.
