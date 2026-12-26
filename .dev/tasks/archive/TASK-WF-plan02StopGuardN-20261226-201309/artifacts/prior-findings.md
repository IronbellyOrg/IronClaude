```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 116
citations_revalidated: 116
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review, before any building, of the plan for issue 1775, part 02. The worker stop guard is a script that runs when a worker session tries to stop and checks whether the worker still has an open task; in its enforce mode it can refuse the stop, in its default log mode it only records. Today it starts the Orca program (the program that runs and tracks worker sessions) only under the name `orca`. The plan makes it try `orca` first and `orca-ide` second. Two independent reviewers read the plan against its source text, their cards were debated and merged, a fault-finding round looked for unstated assumptions, and every file line this report cites was read again by a separate checker.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 2 blocking findings, so the plan is not offered for approval as it stands; the recommendations at the end say what to repair. One of the two findings ends in a question that the plan approval request must carry.
Risks: If the plan were built as it stands, its first command would save its evidence file in the wrong folder and two of the plan's own checks could not pass. The plan also says that no stop refused today becomes allowed. That is true for one stop, but the guard refuses at most twice per dispatch (one assignment of a task to a worker), and after the change both program names use up that same count, so in one sequence of three stops the third is refused today and allowed after the change. Nothing was run in this review; both findings are read from the code.

Verdict: FAIL. Blocking 2, Medium 4, Notes 1. All 7 merged findings survived the citation re-read; no citation was dropped, 5 were corrected and 9 wordings were narrowed.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md`. "Source" is `source.md` in the same folder. "The guard" is `src/superclaude/hooks/scripts/worker-stop-guard.sh`. "The capture tool" is `src/superclaude/cli/evidence/cli.py`, the code behind the command `superclaude evidence capture`, which runs a test command and saves a summary of its result. "The identity tests" are `tests/hooks/test_worker_stop_guard_identity.py`. A "fake" is a small stand-in program that a test puts in place of the real one. A "row" is one entry of the worker list the guard asks Orca for, or one line of the guard's own log; the "handle" names the worker's terminal. A "fresh stop" is a stop that arrives while no stop hook is already active. The full text of every finding is in `.dev/reflect/pre-plan02StopGuardN-20261226193146/adversarial/merged-review-card.md`.

## Inferred requirements (Pass 2)

The source has no requirement id per sentence, so all 32 rows were inferred from its sentences: INF-001 to INF-025 from the part text and its rules, and INF-026 to INF-032 from its section "Notes added before planning". The "Match result" column is the mechanical matcher's output and is a rough guide only: 25 of 32 matched (0.781). The seven unmatched rows are covered by the plan in other words: INF-002 by Plan:34 and Plan:39, INF-008 by Plan:23, Plan:32 and Plan:34, INF-009 by Plan:36, INF-012 and INF-031 by Plan:66, INF-016 by Plan:20, and INF-027 by Plan:19 (the approval request itself is a later step and is not part of the plan).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the worker stop guard (a hook that runs when a worker tries to stop and checks for an open task) finds Orca under either name. | Source:15 | Task 3 (0.62) |
| INF-002 | It refuses a stop only in enforce mode; its default mode only logs. | Source:15 | none (0.5) |
| INF-003 | `worker-stop-guard.sh` (lines 10, 177, 203 and 303-304), `tests/hooks/test_worker_stop_guard.py` (line 104), `tests/hooks/test_worker_stop_guard_identity.py`. | Source:17 | Task 2 (0.8) |
| INF-004 | inside the existing four-second time budget. | Source:20 | Task 3 (0.6) |
| INF-005 | All three places use that choice: the program-present check (line 203), the call (line 177) and the logged "on path" field (lines 303-304). | Source:21 | Task 2 (0.73) |
| INF-006 | The log row keeps the first program's reason and exit code unless the second finds an open task. | Source:22 | Task 1 (0.64) |
| INF-007 | The line `worker-stop-guard-version` (line 10, now 3) is raised, together with the test that pins it (`tests/hooks/test_worker_stop_guard.py:104`). | Source:23 | Task 2 (0.73) |
| INF-008 | fake programs (small stand-ins) sit on a closed path (a program search path that holds only links and fakes), and the guard runs in enforce mode. | Source:24 | none (0.5) |
| INF-009 | With only `orca-ide` present, the guard resolves the worker and blocks. | Source:25 | none (0.5) |
| INF-010 | with only `orca` present, the guard makes the same calls and writes the same rows as today. | Source:27 | Task 3 (1.0) |
| INF-011 | both test files pass, and no existing expected verdict changes. | Source:28 | Constraints (0.71) |
| INF-012 | The deliverable checks again that this script has no plugin copy. | Source:28 | none (0.5) |
| INF-013 | the deliverable must show by test that this case is no worse than today, or stop and ask. | Source:29 | Task 3 (0.75) |
| INF-014 | if a test cannot show that the used-up-budget case is no worse than today. | Source:31 | Task 3 (1.0) |
| INF-015 | No change may make a guard refuse less. | Source:35 | Constraints (1.0) |
| INF-016 | If one seems needed, stop and ask. | Source:35 | none (0.4) |
| INF-017 | Each test of new behaviour is run and seen to fail before the fix. | Source:36 | Constraints (0.86) |
| INF-018 | Tests start hook scripts only with a temporary home folder and made-up input. | Source:37 | Constraints (0.89) |
| INF-019 | No test is deleted, loosened or skipped to let a change through. | Source:38 | Constraints (0.71) |
| INF-020 | Only the files named above change. | Source:39 | Task 2 (1.0) |
| INF-021 | A further file needs a new line under "Extra files" first. | Source:39 | Constraints (1.0) |
| INF-022 | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. | Source:40 | Constraints (1.0) |
| INF-023 | `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. | Source:41 | Task 3 (0.86) |
| INF-024 | The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. | Source:42 | Task 4 (0.67) |
| INF-025 | Its body names this sub-issue on one line with "Refs". | Source:42 | Task 4 (0.8) |
| INF-026 | `orca` is tried first, exactly as today, and `orca-ide` second, only when `orca` did not show an open task for this terminal. | Source:46 | Constraints (0.91) |
| INF-027 | The plan approval ask names this choice, and a later coordinator answer replaces it. | Source:46 | none (0.5) |
| INF-028 | the log row keeps the reason and exit code of `orca` (the first program) unless `orca-ide` (the second) finds an open task | Source:47 | Task 1 (0.73) |
| INF-029 | both present, `orca-ide` shows an open task while `orca` exits non-zero, prints bad JSON, has no row, has a closed row, or answers slowly over several pages without using up the budget | Source:47 | Task 1 (0.8) |
| INF-030 | A test pins that every case blocked today with `orca` alone is still blocked when `orca-ide` is also present, whatever `orca-ide` does. | Source:48 | Task 3 (0.83) |
| INF-031 | the deliverable checks that again. | Source:49 | none (0.33) |
| INF-032 | Three more test files start the script with a fake `orca` and must keep passing unchanged: `tests/hooks/test_worker_stop_guard_block.py`, `tests/hooks/test_worker_stop_guard_cap.py` and `tests/hooks/test_worker_stop_guard.py` (its `orca_on_path` test at line 342). | Source:51 | Task 2 (0.71) |

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read) unless tagged otherwise. Nothing was run; "traced by reading" marks a claim that a run would confirm.

### Deviation D-M1: Task 1's command saves its evidence in the wrong folder

- **Location:** Plan:43, Plan:44, Plan:98, Plan:107
- **Mapped tasklist item:** Task 1, Task 4
- **Spec section:** Source:36, Source:42
- **Evidence:** Plan:43 requires the summary "saved as `./artifacts/t1-red.md`" and gives the command with `--out t1-red.md`. The capture tool turns that value into a full path from the folder it is started in (`src/superclaude/cli/evidence/cli.py:245`), and it starts the test command without naming another folder (`src/superclaude/cli/evidence/cli.py:136`), so the command has to be started in the repository root for the test path `tests/hooks/test_worker_stop_guard_identity.py` to be found. The summary then lands in the repository root (traced by reading). Plan:44 and Plan:98 read the file from `./artifacts/t1-red.md`, and Plan:107 allows changes only in three named files and under `.dev/`.
- **Classification:** drift. Grade: Blocking (Missing). Both reviewers found it independently.
- **Classification rationale:** the saved record that the new tests fail before the script changes is required by Plan:43, and the pull request must give before and after results (Source:42); the record is absent from its required place when the command is run as written; the checks of Plan:43 and Plan:107 then cannot pass.
- **Default remediation:** at Plan:43 the command reads `--out .dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/artifacts/t1-red.md`, run from the repository root.

### Deviation D-M2: The limit of two blocks is shared by both programs, so one sentence of the plan is false

- **Location:** Plan:15, Plan:20, Plan:85, Plan:99
- **Mapped tasklist item:** Goal, Constraints, Task 3, Task 4
- **Spec section:** Source:35, Source:48
- **Evidence:** the guard blocks at most twice per dispatch (Orca's identifier for one assignment of a task to a worker): its comment says so (`src/superclaude/hooks/scripts/worker-stop-guard.sh:246-250`), the count is two folders named after the dispatch id (`src/superclaude/hooks/scripts/worker-stop-guard.sh:262-268`), and when both exist the stop is allowed with the reason `cap_reached` (`src/superclaude/hooks/scripts/worker-stop-guard.sh:275-277`). A folder is taken only in enforce mode and only when the worker was recognised (`src/superclaude/hooks/scripts/worker-stop-guard.sh:279-281`). A stop that arrives while a stop hook is already active is let through before any check (`src/superclaude/hooks/scripts/worker-stop-guard.sh:131`). After the change a block that comes through `orca-ide` takes a folder of the same count (Plan:56 changes who is asked, not the count). Sequence, traced by reading: enforce mode, both programs on the path, the same dispatch id from both. (1) On a fresh stop `orca` exits with an error and `orca-ide` shows the open task: blocked after the change, allowed today. (2) The same on a second fresh stop: blocked after the change (second folder), allowed today. (3) On a third fresh stop `orca` shows the open task: blocked today (first folder), allowed after the change as `cap_reached`. Over these three stops one is blocked today and two after the change. Today's second block would come only on a later stop where `orca` shows the task. The total never goes down. Plan:15 says "no stop that is refused today becomes allowed", Plan:20 tells the builder to stop and ask when a test shows such a stop, Plan:85 requires proof that "every stop blocked with `orca` alone is still blocked", and Plan:99 puts "the statement that no stop refused before is allowed now" into the pull request notes.
- **Classification:** drift. Grade: Blocking (Decision). It comes from the fault-finding round and was not debated; the fault-finder rated it MEDIUM and the session leading the review graded it blocking (`.dev/reflect/pre-plan02StopGuardN-20261226193146/adversarial/adversarial/probe-resolution.md`).
- **Classification rationale:** the sentence is the plan's stated reason for being safe and it is false as worded for this sequence. The design of issue 1775 says that no change makes a guard refuse less (`.dev/issues/1775/design-spec.md:124`), and the worker's brief adds that such a change needs the owner's own yes first (the brief is not a file of this checkout; this is the leading session's word). Whether two earlier refusals at the price of one later refusal count as refusing less is a decision that is not the worker's, and the plan does not put it to anyone.
- **Default remediation:** Plan:15 and Plan:20 are worded for a single stop (a stop that is blocked today with `orca` stays blocked) and say that across several stops of one task the limit of two blocks is shared by both programs, so a block that `orca-ide` causes earlier can use up a block that `orca` alone would have caused later, and that the number of blocks for a dispatch never drops. A new line under Constraints says that this shared limit is named in the plan approval request with the guard lines and that no script change starts before the coordinator's word on it. Task 3 gains a test of the sequence above (the third stop allowed, the row showing `would_block` false, the reason `cap_reached` and 2 blocks) and its counterpart with only `orca` on the path (the first two stops allowed, the third blocked). Plan:85 names that test and is worded for a single stop. Plan:99 lists the sequence as a verdict that changed, in both directions.

### Deviation D-M3: Required behaviours of Task 2 have no test

- **Location:** Plan:36, Plan:37, Plan:39, Plan:43, Plan:56, Plan:79, Plan:80
- **Mapped tasklist item:** Task 1, Task 2, Task 3
- **Spec section:** Source:26, Source:47
- **Evidence:** Plan:56 requires the second program to be tried after any failed first try, "a timeout" included, "with a fresh cursor and page count". (a) A script that skips `orca-ide` after `orca` timed out passes every planned test: Plan:79 "accepts either outcome for the stop" and Plan:80 expects the stop to be allowed. (b) A script that hands the page marker of `orca` to `orca-ide` passes: no planned case with both programs checks what `orca-ide` was sent, and the guard keeps a marker only from a page that has no row for the handle (`src/superclaude/hooks/scripts/worker-stop-guard.sh:230-231`), which among the planned cases that go on to call `orca-ide` only the slow three-page case of Plan:37 is sure to have. (c) With only `orca-ide` present every planned test that checks the identity result shows an open task (Plan:36, Plan:39; Plan:81 checks only the on-path field), so a script that puts back the saved first-try values even when `orca` is absent, and so writes back the starting values (`src/superclaude/hooks/scripts/worker-stop-guard.sh:146`, `src/superclaude/hooks/scripts/worker-stop-guard.sh:149`) passes, and it would log that nothing was checked on the machines this change is for.
- **Classification:** drift. Grade: Medium. Found by the analyzer reviewer; widened by the debate and the fault-finding round.
- **Classification rationale:** the behaviour is stated at Plan:56 and only its proof is missing. A script with these faults does not block less than today.
- **Default remediation:** Task 1 gains a case with both programs where `orca` ends at once with status 124, which the guard records as a timeout (`src/superclaude/hooks/scripts/worker-stop-guard.sh:184-186`), and `orca-ide` shows an open task: the stop must block and `orca-ide` must have received exactly one call with the arguments `ARGS_FIRST`. In the slow three-page case of Plan:37 the third page of `orca` says there is more and carries a marker, `orca` must have received three calls and `orca-ide` exactly `ARGS_FIRST`. Task 1 gains a case with only `orca-ide` present that exits with status 3: the stop is allowed and the row shows `identity_reason` `orca_exit_nonzero` and `orca_exit` 3. Plan:43 says "every both-present block case" in place of "the five both-present block cases". Plan:79 stays as it is.

### Deviation D-M4: The slow three-page case names no delay

- **Location:** Plan:37
- **Mapped tasklist item:** Task 1
- **Spec section:** Source:47
- **Evidence:** Plan:37 asks for three slow pages, "each call delayed, all three inside the budget", and names no delay. The guard starts no call with less than 1000 ms left of its 4000 ms and gives a call at most the remaining time less 500 ms (`src/superclaude/hooks/scripts/worker-stop-guard.sh:167-173`). With a delay near one second per page the three calls of `orca` leave `orca-ide` no call, and a correct script fails the test (traced by reading).
- **Classification:** drift. Grade: Medium. Found by both reviewers and by the first-pass card.
- **Classification rationale:** a passing test depends on a test input the plan does not state; a shorter delay satisfies the intended case.
- **Default remediation:** Plan:37 names about 0.3 s per page and requires that the three calls of `orca` leave at least two seconds of the budget for `orca-ide`.

### Deviation D-M5: The unchanged-row comparison does not say what the second program answers

- **Location:** Plan:77
- **Mapped tasklist item:** Task 3
- **Spec section:** Source:27
- **Evidence:** Plan:77 compares the rows of a run with only `orca` and a run with both programs for three `orca` behaviours, one of them "a closed row". In that case Plan:56 has `orca-ide` called, and if it showed an open task the rows would differ by design. Plan:77 states what `orca-ide` must have received only "for the two open cases".
- **Classification:** drift. Grade: Medium. Found by both reviewers and by the first-pass card.
- **Classification rationale:** the equality check lacks an input condition; a workable input exists.
- **Default remediation:** Plan:77 says that `orca-ide` answers with no row for the handle in these comparisons and that in the closed-row case it must have been called once.

### Deviation D-M6: Two capture steps lack options the tool requires

- **Location:** Plan:62, Plan:84
- **Mapped tasklist item:** Task 2, Task 3
- **Spec section:** Source:42
- **Evidence:** Plan:62 and Plan:84 end "with `superclaude evidence capture --kind pytest`" and give neither `--out` nor `--owner`. The tool requires both (`src/superclaude/cli/evidence/cli.py:300-301`).
- **Classification:** drift. Grade: Medium. Raised by both advocates in the debate; in neither reviewer card.
- **Classification rationale:** the destination is named in each sentence, so the tool would only refuse to run until the options are added.
- **Default remediation:** Plan:62 and Plan:84 give the commands in full, with `--out .dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/artifacts/t2-green.md` and `--out .dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/artifacts/t3-budget.md`, `--owner TASK-WF-plan02StopGuardN-20261226-192729`, and the test command after `--`.

### Deviation D-M7: Notes

- **Location:** Plan:24, Plan:26, Plan:34, Plan:39, Plan:43, Plan:81
- **Mapped tasklist item:** Constraints, Task 1, Task 3
- **Spec section:** Source:36
- **Evidence:** Plan:34 says the new tests are "all in enforce mode" and Plan:39 asks for one "in log mode". The `orca_on_path` test of Plan:81 is added after the script change although Plan:26 wants each test of new behaviour seen to fail first. The capture tool ends with the status of the run it captured (`src/superclaude/cli/evidence/cli.py:343`), so a non-zero end of the expected failing run of Plan:43 is normal and the plan does not say so. The path where the guard's own filter of the worker list fails (`src/superclaude/hooks/scripts/worker-stop-guard.sh:210-215`) has no test for the second try. No test gives the second program more than three pages, so its limit of Plan:24 is not pinned. The existing fake takes its behaviour and its call log from two variables that both programs would share (`tests/hooks/test_worker_stop_guard_identity.py:38-41`), so the new helper needs its own fake text. The five-second checks are measured from before the script starts, and the guard's clock starts inside it (`src/superclaude/hooks/scripts/worker-stop-guard.sh:30`).
- **Classification:** drift. Grade: Note.
- **Classification rationale:** gaps of form or of proof that no named check rests on.
- **Default remediation:** none required. Follow-up candidate from the first-pass card: when both names lead to the same program and it shows no open task, the guard asks it twice.

## Limits and what was not checked

- No reviewer, advocate, checker or the session leading the review ran a test, a make target or the guard. Every statement about behaviour and timing is read from the code.
- D-M2 was not run and was not debated: it rests on the guard lines cited and on one row of the fault-finding round. Its remediation asks for a test that would show it.
- The changed guard does not exist yet, so every statement about behaviour after the change is traced by reading.
- That the plan breaks no existing test was read by the reviewers from the test files, not shown by a run.
- No timing was measured.
- The plan approval request that must name the order of the two names (Source:46) and the shared limit of D-M2 is a later step and was not checked.

## Corrected citations (evidence validator)

The checker re-read 95 citations in the deviations and 21 in the findings block (the one quoted text matches word for word), the 32 table quotes (all match their source line) and the 8 line references of the sentence above the table. It dropped none. It checked both blocking findings step by step against the code: for D-M1 every step holds; for D-M2 the result of each of the three stops holds, and one closing sentence did not (the first item below). The header counts 116 citations, all re-read and kept. A report with no dropped citation is unusual; the corrections below are what the re-read changed, all carried in the text above:

- D-M2, evidence: the draft said the number of blocked stops is two in both cases. Over the three stops described, one is blocked today and two after the change; today's second block would come only on a later stop. The text says so now. The finding stands: the third stop is blocked today and allowed after the change.
- D-M2 and the plain words: the guard counts its two blocks per dispatch (one assignment of a task to a worker), not per task; worded so now, also in row M2 of the findings block.
- D-M2, rationale: the rule that a guard must not refuse less now carries its citation (`.dev/issues/1775/design-spec.md:124`); the part about the owner's own yes comes from the worker's brief, which is not a file of this checkout.
- D-M1, rationale: Source:36 asks only that each new test is seen to fail, not for a saved record; the sentence now cites Plan:43 and Source:42.
- D-M3, evidence (b) and (c): narrowed. Another planned case (the open row on page two of Plan:77) also has a first page without a row for the handle, but it never calls the second program; and a script that put back the starting values in every case would fail the planned test of Plan:38, so the sentence now names the script that does so only when the first program is absent. Plan:81 has a test with only the second program that checks only the on-path field.
- Findings block, row M3: Source:46 replaced by Source:47, the line the deviation itself gives.
- Above the table: rows INF-024 and INF-025 come from the rules (Source:42), not from the notes; INF-008 is covered by Plan:34 as well; the source carries one id, "(FR-3)" at Source:16, so the sentence now says it has no requirement id per sentence.
- Limits: the approval request is named at Source:46, not at Plan:19.
- Panel record: the open rows of the fault-finding round are carried by D-M2, D-M3, D-M4 and D-M7.

The checker could not check anything that needs a run (test results, timing, the tool's refusal when options are missing, the changed-file check), nor the panel record's model names, scores and hashes. The merged review card keeps its wording from before this check (its line 97 has the sentence corrected in the first item); where the two differ, this report is the corrected text.

## Panel record

- Engine: panel (requested and effective). Reviewers requested 2, resolved 2, complete 2: analyzer on claude-sonnet-5-6 and qa on claude-haiku-5-5 (pinned; the qa reviewer's saved transcript names gpt-6.1-sol, see `panel/notes.md`).
- Card calibration: 0.82 (analyzer) and 0.76 (qa); first-pass card 0.81. The header's 0.79 is the mean of the two reviewer card scores.
- Merge: the debate skill, convergence 8 of 8 (1.00), status success, base the qa card after a tiebreak. The fault-finding round left no HIGH item open; its seven open rows are carried by D-M2, D-M3, D-M4 and D-M7.
- Cluster agreement 1.0 (telemetry only); calibration coverage 9/9.
- Input hashes at the end equal the snapshot: no drift.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 116` = 0.00

## Recommendations

### Recommendation R-001: Repair the two blocking findings on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1 and D-M2.
- **Verifier:** A re-review of the changed lines marks both resolved.
- **Linked deviation(s):** D-M1, D-M2
- **Priority:** P0

### Recommendation R-002: Put the shared limit of two blocks to the coordinator in the plan approval request

- **File:** the plan approval request (not part of the plan)
- **Change:** The request names the sequence of D-M2 with the guard lines 246 to 281 and asks whether it counts as the guard refusing less.
- **Verifier:** The coordinator's answer is on record before any script change.
- **Linked deviation(s):** D-M2
- **Priority:** P0

### Recommendation R-003: Repair the Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M3 to D-M6.
- **Verifier:** The final review shows none repeated.
- **Linked deviation(s):** D-M3, D-M4, D-M5, D-M6
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 requires its failing-first summary in the package artifacts folder, but its command passes --out t1-red.md, which lands at the repository root. Task 1's check then fails, Task 4 cannot read the file and the final changed-file check sees an extra file.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":43,"line_end":44,"quote":"--out t1-red.md"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":98,"line_end":98},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":107,"line_end":107}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The limit of two blocks per dispatch is shared by both programs, so a block caused earlier through orca-ide can use up a block that orca alone would have caused later. The plan's statement that no stop refused today becomes allowed is false as worded across several stops.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":99,"line_end":99}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 requires behaviours that no planned test proves: the second try after an orca timeout, a fresh page marker for orca-ide, and orca-ide's own reason and exit code when only it is present.","refs":["C-0867"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":56,"line_end":56},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":79,"line_end":80},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":37,"line_end":37},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":43,"line_end":43},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/source.md","line_start":47,"line_end":47}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The slow three-page case names no delay, so a delay near one second per page leaves no room for orca-ide and a correct script fails the test.","refs":["INF-004","INF-029"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":32,"line_end":37},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/source.md","line_start":47,"line_end":47}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The comparison of rows with and without orca-ide does not say what orca-ide answers. In the closed-row case it is called, and an open task there would make the rows differ by design.","refs":["INF-010","INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":75,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":56,"line_end":56},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/source.md","line_start":47,"line_end":47}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Two capture steps give neither --out nor --owner, and the capture tool requires both.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":84,"line_end":84}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Notes: the plan says all new tests run in enforce mode but asks for one in log mode, and it adds one new-behaviour test after the script change. Further notes cover untested paths, the shared fake, timing room and a double call.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":34,"line_end":39},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/TASK-WF-plan02StopGuardN-20261226-192729.md","line_start":81,"line_end":81},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02StopGuardN-20261226-192729/source.md","line_start":36,"line_end":36}]}
```
