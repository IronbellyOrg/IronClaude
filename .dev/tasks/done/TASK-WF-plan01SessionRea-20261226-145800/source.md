# Part 01 of issue 1666: the session reader and the per-task rows

## In plain words

Background: issue 1666 wants to know what each task of a work loop costs in tokens and time. The client program already saves a log of every conversation (a "session file"). This part builds the code that reads those logs and turns them into one row per task. It proves nothing about savings yet, and it makes no paid call.

What each answer does: Go: this part is planned, built and sent as one pull request. No go: nothing is built and every later part waits.

Risks: the session file format is not documented, so the reader is written against real files and fails loudly on anything it does not recognise.

## What it delivers

All files go under `.dev/eval-workspaces/exp-cost-recording/`. No installed command, skill, agent or hook changes.

1. A reader (`expcost/sessions.py`) that takes a session file and gives back, with no message text: one record per model reply (which model was asked, which answered, the four kinds of token counts, first and last time), every running total the client saved, the timestamped tool calls, and the helper sessions (sub-agents) found under the session at any folder depth.
2. A row builder (`expcost/record.py`) that reads a finished task folder's record (`progress.md`) and the reply records, and writes rows per task, per round, per review and for work outside any task, each with tokens per answering model, elapsed time and working time (parallel work counted once).
3. One export, `helper_calls()`, that issue 1674 part 05 (the experiment on follow-up findings) can use later for tokens, model and time. No file of issue 1674 is changed.

The rules it follows:

- A reply written over several lines counts once. Within one file, counts that stay equal or rise are fine and the last is used. A falling, negative, malformed or conflicting count is an error, never a silent zero.
- A task starts at the tool call that writes its start line to the task record. It ends at the call that writes its first "complete" line, or its last "blocked" line if it never completes. Later re-review lines for the same task are counted as work outside tasks.
- Every line of the task record must match exactly one tool call. If one does not, the reader says so and the package is not used.
- A helper belongs to the task that started it. A helper id with no file is an error.
- A shell call that starts another model client is listed, and that package's rows are marked incomplete, because that work appears in no total.

## Acceptance checks

- On made-up session files with hand-counted values, every row matches exactly.
- Task rows plus the "outside tasks" row add up to the whole package.
- The export fills every field of the issue 1674 usage row except the three that only the caller knows.
- No output contains message text (a marker string planted in the test files appears nowhere).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no network and no model call.
- Only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` changed.

## Tests written first (they fail before the code exists)

- A reply spread over three lines, plus a copy in a second file, counts once.
- A falling count, a negative count and a malformed record each raise an error.
- A helper file two folders down is found; a missing helper file raises an error.
- Two helpers working during the same minute give one minute of working time.
- A second "complete" line after the final review goes to outside work.
- One call that writes an end line and the next start line counts once, to the ending task.
- A task record line with no matching call is reported.
- A shell call that starts a model client marks the rows incomplete.

## What it needs first

Nothing. It is the first part.

## May it run in parallel with another part?

No. Every other part waits for it.

## Findings of the review of the first plan (regeneration input)

The first plan for this part (`TASK-WF-plan01SessionRea-20261226-130259`) failed its review. In the findings below, "plan lines" are lines of that first plan and "source lines" are lines of this file above this section. "Measured" means counts taken from saved session files of this repository (counts only, no message text).

### Blocking findings the new plan must fix

- **M1, Blocking (Decision):** A write to the task record (`progress.md`) is recognised only when the call's input names a literal path that ends in the package folder name followed by `/progress.md`. Real runs write through a shell variable set in the same command (`>> $PK/progress.md`, `>> $P/progress.md`) or through a relative path, so most record lines match no call and the package is left out. Measured: 1485 of 1487 variable targets are set in the same command, and about 300 more writes use a relative path, which cannot be resolved because `tool_calls` returns no working folder; the value given to a variable is also not shown to be a literal path that holds the package folder name. Task 8 then cannot get `rows: ok` and can pass only on its named-error branch, proving nothing. Citations: plan lines 68, 106; source line 23.

- **M2, Blocking (Decision):** Any `Bash`, `Edit` or `Write` call that names the record file and holds a record prefix counts as a write. That includes a search such as `grep 'T1: start sha=' .../progress.md`, an edit whose unchanged old text repeats earlier lines, and a rewrite of the whole file, so valid packages raise the unmatched-record error. This contradicts the plan's own read-only check, and no acceptance line covers an edit whose old and new text both hold an earlier start line; about 300 record writes go through the edit tool (measured), so this is a regular path. Citations: plan lines 68-74, 106; source line 23.

- **M3, Blocking (Missing):** Tool results are never read, so a refused or failed call counts as a write: a refused edit followed by a retry gives two "writes", or the failed one supplies the task's start or end time. Measured: 95 of 1491 record-writing calls came back as an error. No rule says what an errored call means when it may still have appended its line (a shell command can append and fail afterwards), so "skip every errored call" is not a correct repair either. Citations: plan lines 68, 106, 149; source lines 22-23.

- **M4, Blocking (Decision):** The plan does not say which record types carry tool calls and has no rule to drop a repeated `tool_use_id`. Real files repeat every tool call inside request-copy records (type `api-request-blob`, measured), and a reply copied into a second file repeats its calls. The pooled list of all session files and helper files therefore holds one call several times, and matching raises the unmatched-record error on a valid package. Citations: plan lines 55, 68, 106; source line 38.

- **M5, Blocking (Decision):** The plan counts zero for a gap over 300 seconds and states that this is the rule of the existing `measure` function. That code (`src/superclaude/cli/estimate/active_time.py` line 98; the plan cites line 88) counts `min(gap, cap)`, so a long gap adds 300, not zero. The stated reason for the rule is false, and the acceptance check "a gap of 301 seconds adds nothing" is wrong for the rule it claims to copy. Choose one rule and state it truthfully. Citations: plan lines 128, 136.

- **M6, Blocking (Decision):** Each `retry` line is treated as a round end, but one retry writes three retry lines (`step=open`, `step=revert`, `step=review`; `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` lines 93 to 96). "Blocked, one retry, complete" yields five rounds instead of two. The plan also never says which replies and helpers go into which round. Citations: plan lines 108, 124-126; source line 16.

- **M7, Blocking (Decision):** Task 5 gives the reply that makes the end-writing call to the ending task, while Task 6 places a reply by its last timestamp, and `task_spans` returns only times, so it cannot apply the first rule. A reply with more output after the record write then falls outside the task, and a start reply can fall inside. For a record line written from inside a helper, the helper-placement rule (by the time of the call that started the helper) conflicts with both: a helper started before task 1's start line that writes task 1's start and end lines puts all of its replies in the outside row. Citations: plan lines 108, 116, 126; source line 22.

- **M8, Blocking (Decision):** The `git status --short` checks allow no path outside two folders. The session's starting snapshot already lists untracked `.dev/brainstorms/20261226-121050-exp-cost-recording/`, `.dev/issues/1666/` and `.dev/reflect/...`, which this work did not create, so the checks fail for reasons outside the tasks, and deleting those folders to pass would lose work. Compare against a listing taken before Task 1 instead. Citations: plan lines 41, 167.

- **M9, Blocking (Missing):** A shell start of another model client is detected only for `claude` with `-p` or `--print`, and the only test is `claude -p`. A `codex exec` or other client launch leaves the package marked complete although that work is in no total. The repository's own program starts the client from Python (`src/superclaude/cli/pipeline/process.py` lines 141 to 142), so a shell call that runs `superclaude ...` starts a client with no client name in the command. A pattern widened to every `claude` command would instead mark harmless calls such as `claude --version` and `claude mcp list`. Citations: plan lines 68, 144-148; source lines 25, 45.

- **M10, Blocking (Missing):** Review rows are keyed by task, while the source asks for rows per task, per round, per review. Several reviews of one task share one row, a final review started after the last task ends gets none, and the test fixture holds only one review helper, so no test can catch either case. The unit "one review" is also not defined: the plan marks a review per helper start call, so a review made of several reviewer helpers, a review done by the main session and a helper started by a reviewer each have no stated treatment. Citations: plan lines 84, 124-126, 134; source line 16.

- **M11, Blocking (Decision):** Records of unknown types are skipped, and the plan writes that into the README as a known limit, against the source's "fails loudly on anything it does not recognise". A renamed reply record type would give silent zero totals. Repair agreed in the debate: one list of known record types used by every reader function, with an error on anything else (raising on every unknown type with no list would reject every real file, because real files hold at least one extra type). Citations: plan lines 51, 159; source line 9.

- **M12, Blocking (Missing):** Copies of one reply in two files are resolved by keeping "the copy with the highest counts". There is no rule and no test for crossed counts (one copy higher on input tokens, the other on output tokens, so neither is highest) or for copies with different answering models. The source calls a conflicting count an error, never a silent zero. Citations: plan lines 51-57; source line 21.

- **M13, Blocking (Decision):** The summary must be written by `superclaude evidence capture` and must "contain only the items listed". That writer adds a command line and five header lines (`src/superclaude/cli/evidence/summarize.py` lines 697 to 716), so correct work fails the check. The added command is the plan's own command, not session content, so this is an acceptance check that correct work fails, not a leak. Apply the restricted-content check to the captured measurement output and explicitly allow the evidence wrapper. Citations: plan lines 161, 166.

- **M14, Blocking (Missing):** No step looks at real files before the reader is built; the only step that opens real files is Task 8, the last one. Task 8 passes on "the named error for each of three packages tried". With a strict list of known record types, or with the recognition defects above, the task can pass without one real package read, against the source's "the reader is written against real files". Citations: plan lines 24, 161, 165; source line 9.

### Findings the new plan must not repeat

The Medium findings, and the finding that carried the reviewer label CRITICAL (M1, listed above):

- **M15, Medium:** Task 8 gives no outcome for finding no session files, or for fewer than three rejected candidates, and does not say which projects folders to search (each worktree has its own). Correct code cannot pass in those cases. Saved session files exist on this machine, so the failing case depends on machine state and the grade is Medium. Citations: plan lines 161-165.

- **M16, Medium:** The comparison `git diff --stat origin/integration` can print changes made by others to the sister experiment's folder, and it misses new untracked files there. It fails only if others change that folder, which is why it is graded separately from M8. Citations: plan line 95.

- **M17, Medium:** The outside row has no first or last bound. A session that also ran another package, or planning before the first start line, puts all of that work in this package's outside row, and "add up to the whole package" is met with numbers that are not the package's. Citations: plan lines 124, 126, 135, 161; source lines 22, 30.

- **M18, Medium:** The check "task rows plus the outside row equal the sum over all merged replies" compares two values from the same merged list, so it only proves the split is complete. A reply the reader dropped (skipped type, wrong copy kept) is missing from both sides. The running totals are read but no task compares them with the reply sums. Citations: plan lines 66, 135, 165; source lines 15, 30.

## Revision 1

- Replaces package: TASK-WF-plan01SessionRea-20261226-134114 (archived under .dev/tasks/archive/TASK-WF-plan01SessionRea-20261226-134114/)
- Review report: .dev/reflect/pre-plan01SessionRea-20261226135200/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan01SessionRea-20261226-144111 (archived under .dev/tasks/archive/TASK-WF-plan01SessionRea-20261226-144111/)
- Review report: .dev/reflect/rereview-plan01SessionRea-20261226144111/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-plan01SessionRea-20261226-144837 (archived under .dev/tasks/archive/TASK-WF-plan01SessionRea-20261226-144837/)
- Review report: .dev/reflect/rereview-plan01SessionRea-20261226144837/review-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
