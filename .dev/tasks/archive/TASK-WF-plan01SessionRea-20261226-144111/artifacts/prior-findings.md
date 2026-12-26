```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.82
citations_total: 132
citations_revalidated: 132
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 132` (the validator was asked for a full re-read and examined all 69 finding citations and all 63 inferred-requirement rows; three counts in N3 and N15 come from private session files it cannot open and are marked as such in the findings).
> - `citations_dropped: 0`. A report with no dropped citation is treated as suspicious, not clean: the validator did find two statements that its cited lines support only in part (N13: one false example, removed; N15: the cited plan line also supports the opposite reading, now said in the finding). Both findings keep their grade.
> - `citations_dropped_extrapolated: 0`
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the second plan for part 01 of the cost-recording experiment (a reader that turns saved session logs into rows of tokens and working time per task). The first plan failed its review with 14 blocking findings and was replaced. Two reviewers on different models read the second plan against its source text and the first review's findings, a structured debate merged their cards, and a fault finder looked for cases neither reviewer raised. The result is FAIL: 6 blocking findings, 10 medium findings and 4 notes. The 14 blocking findings of the first review are repaired in the text except one, which is repaired in part (N4).
What each answer does: No answer needed. The plan workflow repairs the six blocking findings on a copy of the plan and reviews the result again; a plan is replaced whole only after its first review.
Risks: A repair can bring a new fault, as two repairs of the first review did (N1 and N5); the repaired plan is reviewed again. Four findings (N4, N5, N13, N18) cite repository files outside the reviewed package. The counts quoted in N3 and N15 come from private session files on this machine that the citation check cannot open; those in N15 are marked indicative.

Verdict of the reviewed plan: **FAIL**. Coverage of the source by the plan (union of 63 inferred requirement rows): 52 of 63 matched mechanically (0.8254). The source carries no numbered requirement ids, so the parsed-only coverage figure is undefined (null) and the inferred rows are the denominator.

"Plan" means `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/TASK-WF-plan01SessionRea-20261226-134114.md`. "Source" means `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "It proves nothing about savings yet, and it makes no paid call." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:5 | unmatched |
| INF-002 | "the reader is written against real files" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:9 | matched: Task 2 |
| INF-003 | "fails loudly on anything it does not recognise" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:9 | unmatched |
| INF-004 | "All files go under `.dev/eval-workspaces/exp-cost-recording/`." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:13 | matched: Task 2 |
| INF-005 | "No installed command, skill, agent or hook changes." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:13 | unmatched |
| INF-006 | "A reader (`expcost/sessions.py`) that takes a session file and gives back" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 10 |
| INF-007 | "with no message text" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 1 |
| INF-008 | "one record per model reply (which model was asked, which answered, the four kinds of token counts, first and last time)" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 8 |
| INF-009 | "every running total the client saved" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 4 |
| INF-010 | "the timestamped tool calls" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 1 |
| INF-011 | "the helper sessions (sub-agents) found under the session at any folder depth" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:15 | matched: Task 5 |
| INF-012 | "A row builder (`expcost/record.py`) that reads a finished task folder's record (`progress.md`) and the reply records" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:16 | matched: Task 10 |
| INF-013 | "writes rows per task, per round, per review and for work outside any task" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:16 | matched: Task 8 |
| INF-014 | "each with tokens per answering model, elapsed time and working time" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:16 | matched: Task 8 |
| INF-015 | "(parallel work counted once)" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:16 | matched: Task 8 |
| INF-016 | "One export, `helper_calls()`, that issue 1674 part 05 (the experiment on follow-up findings) can use later for tokens, model and time." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:17 | unmatched |
| INF-017 | "No file of issue 1674 is changed." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:17 | matched: Task 5 |
| INF-018 | "A reply written over several lines counts once." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:21 | matched: Task 3 |
| INF-019 | "Within one file, counts that stay equal or rise are fine and the last is used." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:21 | matched: Task 3 |
| INF-020 | "A falling, negative, malformed or conflicting count is an error, never a silent zero." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:21 | matched: Task 3 |
| INF-021 | "A task starts at the tool call that writes its start line to the task record." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:22 | matched: Task 4 |
| INF-022 | "It ends at the call that writes its first "complete" line, or its last "blocked" line if it never completes." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:22 | matched: Task 7 |
| INF-023 | "Later re-review lines for the same task are counted as work outside tasks." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:22 | matched: Task 7 |
| INF-024 | "Every line of the task record must match exactly one tool call." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:23 | matched: Task 6 |
| INF-025 | "If one does not, the reader says so and the package is not used." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:23 | matched: Task 6 |
| INF-026 | "A helper belongs to the task that started it." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:24 | matched: Task 8 |
| INF-027 | "A helper id with no file is an error." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:24 | matched: Task 2 |
| INF-028 | "A shell call that starts another model client is listed" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:25 | matched: Task 10 |
| INF-029 | "that package's rows are marked incomplete, because that work appears in no total." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:25 | matched: Task 9 |
| INF-030 | "On made-up session files with hand-counted values, every row matches exactly." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:29 | matched: Task 8 |
| INF-031 | "Task rows plus the "outside tasks" row add up to the whole package." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:30 | matched: Task 8 |
| INF-032 | "The export fills every field of the issue 1674 usage row except the three that only the caller knows." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:31 | matched: Task 5 |
| INF-033 | "No output contains message text (a marker string planted in the test files appears nowhere)." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:32 | matched: Task 9 |
| INF-034 | "`uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no network and no model call." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:33 | matched: Task 9 |
| INF-035 | "Only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` changed." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:34 | matched: Task 1 |
| INF-036 | "Tests written first (they fail before the code exists)" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:36 | matched: Task 6 |
| INF-037 | "A reply spread over three lines, plus a copy in a second file, counts once." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:38 | matched: Task 3 |
| INF-038 | "A falling count, a negative count and a malformed record each raise an error." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:39 | matched: Task 3 |
| INF-039 | "A helper file two folders down is found" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:40 | matched: Task 2 |
| INF-040 | "a missing helper file raises an error." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:40 | matched: Task 3 |
| INF-041 | "Two helpers working during the same minute give one minute of working time." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:41 | matched: Task 8 |
| INF-042 | "A second "complete" line after the final review goes to outside work." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:42 | matched: Task 7 |
| INF-043 | "One call that writes an end line and the next start line counts once, to the ending task." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:43 | matched: Task 7 |
| INF-044 | "A task record line with no matching call is reported." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:44 | matched: Task 6 |
| INF-045 | "A shell call that starts a model client marks the rows incomplete." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:45 | matched: Task 9 |
| INF-046 | "Real runs write through a shell variable set in the same command (`>> $PK/progress.md`, `>> $P/progress.md`) or through a relative path" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:61 | matched: Task 4 |
| INF-047 | "Any `Bash`, `Edit` or `Write` call that names the record file and holds a record prefix counts as a write." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:63 | matched: Task 4 |
| INF-048 | "Tool results are never read, so a refused or failed call counts as a write" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:65 | matched: Task 4 |
| INF-049 | "The plan does not say which record types carry tool calls and has no rule to drop a repeated `tool_use_id`." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:67 | unmatched |
| INF-050 | "Choose one rule and state it truthfully." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:69 | unmatched |
| INF-051 | "one retry writes three retry lines" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:71 | matched: Task 4 |
| INF-052 | "Task 5 gives the reply that makes the end-writing call to the ending task, while Task 6 places a reply by its last timestamp" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:73 | matched: Task 7 |
| INF-053 | "Compare against a listing taken before Task 1 instead." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:75 | unmatched |
| INF-054 | "A shell start of another model client is detected only for `claude` with `-p` or `--print`, and the only test is `claude -p`." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:77 | matched: Task 4 |
| INF-055 | "Review rows are keyed by task, while the source asks for rows per task, per round, per review." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:79 | unmatched |
| INF-056 | "one list of known record types used by every reader function, with an error on anything else" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:81 | matched: Task 3 |
| INF-057 | "There is no rule and no test for crossed counts" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:83 | matched: Task 1 |
| INF-058 | "Apply the restricted-content check to the captured measurement output and explicitly allow the evidence wrapper." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:85 | unmatched |
| INF-059 | "No step looks at real files before the reader is built" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:87 | matched: Task 2 |
| INF-060 | "Task 8 gives no outcome for finding no session files, or for fewer than three rejected candidates, and does not say which projects folders to search" | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:93 | unmatched |
| INF-061 | "The comparison `git diff --stat origin/integration` can print changes made by others to the sister experiment's folder, and it misses new untracked files there." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:95 | unmatched |
| INF-062 | "The outside row has no first or last bound." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:97 | matched: Task 8 |
| INF-063 | "The running totals are read but no task compares them with the reply sums." | .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/source.md:99 | matched: Task 8 |

## Findings

1. **N1, Blocking (Decision):** A task's span holds its end instant (the instant rule and the span rule), and the overlap rule raises `OverlappingTasks` when one task's start lies inside another's span. One call that writes task 1's `complete` line and task 2's start line gives task 2 a start equal to task 1's end, which lies inside task 1's span. So the check that this case gives two adjacent tasks cannot pass together with the check that an inside start raises, and the source's test "one call that writes an end line and the next start line counts once, to the ending task" is not met; real packages written that way are rejected. Repair: raise only when `start_a <= start_b < end_a`. A strict `start_a < start_b` alone would let two tasks with the same start count the same replies twice. Citations: plan 199-202, 212-214; source 43.

2. **N2, Blocking (Decision):** The Constraints say the three modules "import nothing from the repository", and the import test fails on any module that is not in the standard library. `expcost/record.py` must use `RECORD_LINE_PATTERN` and the reader functions of `expcost/sessions.py`, so it must import the package's own module, and correct code fails the test. Repair: allow the package's own modules (`expcost` and its submodules) in the constraint and in the test; keep `superclaude` and every third-party module forbidden. Citations: plan 21, 160, 225, 270.

3. **N3, Blocking (Decision):** The real-package check reads every session file in which the package folder name occurs, and replies are placed by time alone. A coordinator or a parallel session that only mentions the package during a task adds its tokens to that task's row; the equality check of the last task still passes because both sides hold those tokens. Such a session can also get the package rejected: a write with an `unknown` path takes part in matching, and (measured by the fault finder and confirmed by the review coordinator) 22 helper files of this repository's coordinator session hold a record of type `fork-context-ref`, which is not in the list of known types, and name helper ids that have no file. The "Known limits" text admits only other work in the same session. Repair, in two passes because the selection needs the matching and the matching needs the selection: (1) select the sessions that hold at least one call whose resolved `record_path` ends with this package's `progress.md`, plus their helper files; (2) admit calls with an `unknown` path only from selected sessions. Report how many sessions were left out; count, and do not raise, strict-reader errors found in left-out sessions; state whether client starts in left-out sessions are looked at; add a test with a concurrent session that only mentions the package name. State the remaining limit: a session that worked on a task and wrote no record line is missed. Citations: plan 166, 228, 281, 287, 292; source 30.

4. **N4, Blocking (Missing):** The client-start rule matches the word `superclaude` followed by exactly one word and then `run`. `superclaude review decide eval run` has three words in between and does not match, yet it starts model clients: the `run` command is forwarded to the runner (`src/superclaude/cli/review/decide/eval/cli.py` line 68), whose default process class is `ClaudeProcess` (`src/superclaude/cli/review/decide/eval/runner_env.py` line 132), which builds `claude --print` (`src/superclaude/cli/pipeline/process.py` lines 141 to 142). Rows then say complete, against the source rule that such a package is marked incomplete, while the plan's own check still passes because it tests only `superclaude reflect run`. Repair: match `superclaude`, any number of words, then `run` as a separate word, and add `superclaude review decide eval run` to the checks. The base card's claim that the `calibrate` and `judge` commands also start clients was not traced and is dropped. Citations: plan 115, 128; source 25; `src/superclaude/cli/review/decide/eval/cli.py` 68; `src/superclaude/cli/review/decide/eval/runner_env.py` 132; `src/superclaude/cli/pipeline/process.py` 141-142.

5. **N5, Blocking (Decision):** A `review` row is made for every review helper, with an empty task id when it falls outside every task. That also covers the time range of the `other` row, which the plan itself calls not the package's work: the planning session names the package folder and runs plan reviewers, so those appear as package reviews and cannot be told from the final review. Repair: make review rows only for reviews whose start instant lies in the package window, and number the reviews after that filter. The repair has a consequence the plan must state: the window ends at the latest matched record line, so a final review counts only when a record line follows it. The executor appends the `FINAL:` line after the final review (`src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` lines 55 to 59), so the made-up package of the row test needs a `FINAL:` record line after its last review helper, or its "review started after the last task ends" case falls outside the window. Citations: plan 237-239, 250-252; source 16; `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` 55-59.

6. **N6, Blocking (Decision):** `wall_s` is "seconds from the first to the last event of the row", and the reply that writes the start line is outside the task it starts. A task that starts at second 0 and whose only reply is one completion reply at second 60 therefore reports 0 elapsed seconds, not 60. The source asks for elapsed time per task with a defined start and end. Repair: for `task` and `round` rows `wall_s` is the end of the span minus its start. The repair must also say what `wall_s` means for the `review`, `outside` and `other` rows (they have no single span), and how it relates to `work_s`: a helper placed whole can have replies after its task's end, so `work_s` can be larger than a span-based `wall_s` unless the rule says otherwise. Add the 0-to-60 case as a test. Citations: plan 197-199, 242-244; source 16, 22.

7. **N7, Medium:** Only `helper_calls` raises `MissingHelper`. `rows` reads files through `helper_files` and is not said to call `helper_calls` or to raise for a helper id with no file; its task has no missing-helper check. The plan's outcome text does list "a missing helper file" among the intended rejections, so the intent is visible, which is why the debate graded this Medium, not blocking. Repair: state that `rows` raises `MissingHelper` for a helper id named by a selected session with no file, and add that check to the row tests. Citations: plan 137-139, 225, 285; source 24.

8. **N8, Medium:** The record-line pattern is tried on the command text. A command that builds the line from a shell variable (for example `"T$N: start sha="`) holds no literal task id, so the call writes a line the pattern does not find and the package is rejected with a record line no call wrote. Repair: either resolve an id variable set in the same command, as the path rule already does, or name this as a known limit that rejects the package. Citations: plan 105, 110.

9. **N9, Medium:** A taking-part call flagged `removes_lines` raises `UnmatchedRecord`; the next rule says an `Edit` with an error result wrote nothing and is dropped. For a refused edit that would have removed a line the two rules disagree. Repair: state that dropping refused `Edit` and `Write` calls comes first. Citations: plan 168, 170.

10. **N10, Medium:** `is_review` is true when a helper's `name` or `description` matches `\breview`. A fix helper described as "fix review findings" matches too and becomes a review row. Repair: narrow the pattern (for example the reviewer agent types plus names that start with `review`), or name it as a known limit beside the one the README already lists. Citations: plan 137.

11. **N11, Medium:** A helper that writes no record line is placed whole where its start call falls, including its replies after the package's last record line. Client starts are collected only when their instant lies in the package window. A helper started inside a task that starts a model client after the window is counted as task work and leaves every row marked complete. Repair: apply the client-start check to every call of a helper whose replies are counted, and add a test with a late start. Graded Medium in the debate: it needs a helper that outlives the last record line. Citations: plan 229, 264; source 24-25.

12. **N12, Medium:** The instant of a record line is the instant of the reply that made the call. When one reply writes a task's start line and its `complete` line (two calls in one reply, or one call), start equals end, the span `(start, end]` holds nothing, the task row is empty and its round has zero length. No rule and no test covers it. Repair: state the outcome (an empty task row with zero tokens, or an error) and test it. Citations: plan 33, 199-200.

13. **N13, Medium:** For kind `command` the evidence writer keeps output lines 1 to 20, the last 40 and error-like lines (`src/superclaude/cli/evidence/summarize.py` lines 372 to 395), heads each kept block with a line `@@ raw a-b sha256=...` and adds `@@ cut N lines; see raw` when it cut (lines 818 to 831). The plan allows only "the command line and its header lines" above the output. A baseline with more than 60 changed paths or a survey with more than 60 output lines loses its middle lines, and the scope check then reads an incomplete baseline. Repair: read the full output from the raw copy the summary names in its `raw:` header line, and allow the `@@` lines in the two "holds only" checks. Citations: plan 26, 47, 67-68, 293; `src/superclaude/cli/evidence/summarize.py` 372-395; `src/superclaude/cli/evidence/summarize.py` 818-831.

14. **N14, Medium:** The stop rule is "fewer than 99 of 100 non-synthetic `assistant` records have all of `timestamp`, `requestedModel`, `message.id` and the four count names". `survey` returns, for `assistant` records, how many have each field, and how many are synthetic; it does not return how many non-synthetic records have all of them together, and the test checks only the counts named. The rule cannot be evaluated from the output. Repair: add that joint count to `survey` and to its test. Citations: plan 59, 63, 66.

15. **N15, Medium:** A target `$NAME/...` is resolved only when the same command holds `NAME=<value>` with no `$` and no backquote in the value. The plan's measurement ("of 1487 writes through a variable, 1485 set the variable in the same command") counts where the variable is set, not whether its value is a literal. The fault finder's own counts, which are indicative only because they were taken outside its read-only brief, are that 58 of 106 shell writes resolve and 1 of 12 packages pairs fully. Unresolved targets become `unknown`, and two packages' `unknown` calls together raise the error. Medium, not blocking, because the last task already says that a real way of writing the record that the rules get wrong is fixed there with a new test. The same plan line also lists "an `unknown` path shared by two packages" among the rejections that stay rejected, so it is not settled which of the two an unresolved path is; the plan should say that the path rule is the first place to look and that the quoted measurement does not prove it. Citations: plan 113, 285.

16. **N16, Medium:** The reply that writes only a start line is outside the task it starts. For the first task its instant equals the window's `first`, which the window `(first, last]` leaves out, so that reply goes to `other`; for a later task it goes to `outside`. A helper started by the same reply is placed whole by that instant and follows it, although it does the task's work. Repair: state where the start-writing reply goes for the first task, and place a helper started by the start-writing reply in the task it starts; add a test. Citations: plan 33, 199, 203, 228-229.

17. **N17, Note:** The command-line entries are written `python -m expcost.survey` and `python -m expcost.realcheck`; the project instructions allow only `uv run python`. The survey entry says "run from the experiment root"; the real-package command does not say where it runs, and `expcost` is importable only from the experiment folder. Citations: plan 59, 279, 283.

18. **N18, Note:** The base commit is read from "the first output line of" the baseline file. The file starts with the evidence writer's command line and header lines (`src/superclaude/cli/evidence/summarize.py` lines 697 to 716), so "first line of the file" would be wrong; the commit id is line 1 of the captured output and is always kept, so the baseline works. Wording only: say "the first line of the captured output". Citations: plan 40, 47, 149; `src/superclaude/cli/evidence/summarize.py` 697-716.

19. **N19, Note:** The supplied list of inferred requirements holds no row for the source sections "What it needs first" and "May it run in parallel with another part?". The plan covers the waiting rule in its Constraints. This is a gap in the review's coverage records, not in the plan; not verified against the coverage file by the reviewers. Citations: plan 20; source 47-53.

20. **N20, Note:** `survey` reports `type` values "not in the list of known record types of the Constraints", but the constant `KNOWN_TYPES` is written one task later in `expcost/sessions.py`; the survey must carry its own copy, and only the README list is compared with the constant by a test. Say where the survey's copy lives and compare it too, or move the constant to the survey's task. Citations: plan 59, 63, 78, 291.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 132` = 0.00

## Recommendations

### Recommendation R-001: Repair the six blocking findings N1 to N6 on a copy of the plan

- **File:** .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/TASK-WF-plan01SessionRea-20261226-134114.md
- **Change:** Change the overlap rule to raise only when `start_a <= start_b < end_a` (N1); allow the package's own modules in the import rule and its test (N2); select sessions in two passes by a resolved record write, report the sessions left out and test a session that only mentions the package (N3); widen the client-start pattern to `superclaude`, any words, `run`, and test `superclaude review decide eval run` (N4); limit review rows to the package window, number them after that filter and put a `FINAL:` line after the last review in the test package (N5); define elapsed time for task and round rows as span end minus span start, say what it is for the other row kinds and how it relates to working time, and test the 0-to-60 case (N6).
- **Verifier:** A re-review of the repaired plan reports none of N1 to N6 as open.
- **Linked deviation(s):** none (pre-execution review; findings N1 to N6)
- **Priority:** P0

### Recommendation R-002: Repair the medium findings N7 to N16 in the one separate pass

- **File:** .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/TASK-WF-plan01SessionRea-20261226-134114.md
- **Change:** State that `rows` raises `MissingHelper` and test it (N7); resolve or name as a limit a record line built from a shell variable (N8); say that refused edits are dropped before the removed-line rule (N9); narrow the review name pattern or name the limit (N10); apply the client-start check to every counted helper (N11); state the outcome of a task with an empty span (N12); read the raw copy of each evidence summary and allow its `@@` lines (N13); add the joint field count the survey's stop rule needs (N14); say that the path rule is the first place to look when a real package is rejected and that the quoted measurement does not prove it (N15); place the start-writing reply and a helper it starts (N16).
- **Verifier:** The final review of the repaired plan lists none of N7 to N16 again.
- **Linked deviation(s):** none (findings N7 to N16)
- **Priority:** P1

### Recommendation R-003: Notes N17 to N20, recorded and not repaired

- **File:** .dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-134114/TASK-WF-plan01SessionRea-20261226-134114.md
- **Change:** None required by the workflow. If the plan is edited for another reason: start the two entries through `uv run` and name the run folder (N17), say "first line of the captured output" (N18), add coverage rows for source lines 47 to 53 (N19), and keep one list of known record types (N20).
- **Verifier:** Read the plan's command lines and its Constraints.
- **Linked deviation(s):** none (findings N17 to N20)
- **Priority:** P2
