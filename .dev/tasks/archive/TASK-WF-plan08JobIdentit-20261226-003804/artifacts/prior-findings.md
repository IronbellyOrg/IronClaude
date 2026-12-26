```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 99
citations_revalidated: 99
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review, before any building, of the plan for issue 1775, part 08 (let an ordinary session, one with no launch record, end the job identity hook in the shell without starting Python). The hook is a small program that runs before each Bash call. Two independent reviewers read the plan against its source text, their cards were debated and merged, a fault-finding round looked for unstated assumptions, and every cited file line was read again by a separate checker.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 2 blocking findings, so the plan is repaired by the workflow's own repair route before it is offered for approval.
Risks: If the plan were built as it stands, then by reading the code (not by running it), a very large Bash call of a session with a launch record, on a machine that has `jq` but not `uv` (the tool that starts Python), would be let through where it is refused today, and the pull request would promise before and after test results that the plan collects for one test file only. Nothing was run by any reviewer; one small throwaway check of `jq` (a program that reads JSON, named above) was run by the session that led the review. One Medium finding (M5) comes from the fault-finding round and was not debated.

Verdict: FAIL. Blocking 2, Medium 3, Notes 2. All 7 merged findings survived the citation re-read.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md`. "Source" is `source.md` in the same folder. `scripts/` means `src/superclaude/hooks/scripts/`; "the script" is `scripts/launch-job-identity.sh`. "A recorded session" is a session with a launch record. The full text of every finding, with the exact wording of each correction, is in `.dev/reflect/pre-plan08JobIdentit-20261226000059/adversarial/merged-review-card.md`.

## Inferred requirements (Pass 2)

The source has no labelled requirement ids, so all 29 rows were inferred from its sentences. The "Match result" column is the mechanical matcher's output and is a rough guide only: 27 of 29 matched (0.931). The two unmatched rows (INF-015, INF-024) are covered by the plan in other words (INF-015 by Plan:26 with Plan:105, INF-024 by Plan:21). The table has no row for the scheduling rule of Source:30 (finding M6).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | a Bash call in a session with no launch record starts neither `uv` nor Python. | Source:15 | Constraints (0.78) |
| INF-002 | `launch-job-identity.sh`, `tests/hooks/test_launch_job_identity.py`, and the plugin copy of the script. | Source:17 | Constraints (0.8) |
| INF-003 | The plugin copy of `launch-job-identity.sh`: an equality test requires it to match. | Source:19 | Constraints (0.71) |
| INF-004 | In hook mode only, the early check reads the hook input once into a variable and uses `jq` to get the session id. | Source:21 | Task 1 (0.77) |
| INF-005 | It exits 0 when the id is valid and no file or link of that name exists in `sessions/`. | Source:21 | Constraints (0.78) |
| INF-006 | That is the same early exit the Python code takes at lines 453-461. | Source:21 | Constraints (0.71) |
| INF-007 | In every case where it does not exit (no `jq`, a parse error, an invalid id, an existing record or link), it feeds exactly the bytes it read to Python. | Source:22 | Task 3 (0.73) |
| INF-008 | The branch for a missing `uv` (lines 25-54), which reads the same input, keeps its exit code. | Source:23 | Task 2 (0.9) |
| INF-009 | The direct modes with arguments read no input early. | Source:24 | Constraints (0.67) |
| INF-010 | The changed script is copied unchanged over its plugin copy. | Source:25 | Constraints (0.67) |
| INF-011 | with a launch store present and no record for the session, a fake `uv` on the path is never called. | Source:26 | Task 3 (0.8) |
| INF-012 | a governed event still returns the wrapped command byte for byte. | Source:27 | Constraints (0.75) |
| INF-013 | With `uv` missing, a governed event still exits as today. | Source:27 | Task 1 (1.0) |
| INF-014 | With a record, or a broken link in its place, `uv` is called. | Source:27 | Task 1 (0.83) |
| INF-015 | all existing identity tests pass unchanged, including damaged records, links and duplicate fields. | Source:28 | none (0.45) |
| INF-016 | The plugin equality test passes. | Source:28 | Constraints (0.75) |
| INF-017 | governed sessions still pay for the Python start. | Source:29 | Constraints (0.83) |
| INF-018 | What Claude Code does when the hook runs out of time was not tested. | Source:29 | Constraints (0.86) |
| INF-019 | No change may make a guard refuse less. | Source:35 | Constraints (1.0) |
| INF-020 | If one seems needed, stop and ask. | Source:35 | Constraints (0.6) |
| INF-021 | Each test of new behaviour is run and seen to fail before the fix. | Source:36 | Task 1 (0.71) |
| INF-022 | Tests start hook scripts only with a temporary home folder and made-up input. | Source:37 | Constraints (0.89) |
| INF-023 | No test is deleted, loosened or skipped to let a change through. | Source:38 | Constraints (0.71) |
| INF-024 | Only the files named above change. | Source:39 | none (0.5) |
| INF-025 | A further file needs a new line under "Extra files" first. | Source:39 | Constraints (1.0) |
| INF-026 | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. | Source:40 | Constraints (0.78) |
| INF-027 | `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. | Source:41 | Task 4 (0.86) |
| INF-028 | The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. | Source:42 | Constraints (0.67) |
| INF-029 | Its body names this sub-issue on one line with "Refs". | Source:42 | Constraints (0.6) |

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read) unless tagged otherwise. Nothing was run except where a line says so; "traced by reading" marks a claim that a run would confirm.

### Deviation D-M1: The read limit would let through a call that is refused today

- **Location:** Plan:79-80
- **Mapped tasklist item:** Task 2, Task 3
- **Spec section:** Source:23, Source:27, Source:35
- **Evidence:** today the branch for a missing `uv`, when `jq` is installed, reads the whole hook input with `jq` (`scripts/launch-job-identity.sh:31-36`) and refuses a Bash call with exit status 2 when the session's record is a regular file that passes the ownership and no-link checks (`scripts/launch-job-identity.sh:37-53`). Plan:79 keeps only the first 1048577 bytes of the input and Plan:80 gives those bytes to the same `jq` call. A JSON object that is cut off does not parse (run by the leading session: `jq -ers` on an object cut inside a string exits with status 5), and `scripts/launch-job-identity.sh:36` ends with `|| exit 0`, so the call is let through (traced by reading). Plan:80 says the exit statuses stay as they are. No test for a missing `uv` sends an event over the limit: not the new one (Plan:60) and not the existing ones (`tests/hooks/test_launch_job_identity.py:1064-1070` and `tests/hooks/test_launch_job_identity.py:1173-1223`).
- **Classification:** drift. Grade: Blocking (Safety).
- **Classification rationale:** Source:23 says this branch keeps its exit code and Source:35 says no change may make a guard refuse less. The affected action is a Bash call in a recorded session, on a machine that has `jq` but not `uv`, with a hook event whose JSON object runs past 1048577 bytes.
- **Default remediation:** script lines 20-24 stay first and lines 25-54 stay untouched, so the branch for a missing `uv` keeps reading its input itself with no size limit. The capped read and the early exit go after that branch, in hook mode only. Plan:73, Plan:79, Plan:80, Plan:87, Plan:93, Plan:99 and Plan:100 change to say so. Task 1 gains a test that passes before and after: only `jq` on the program search path, an event of a recorded session longer than 1048577 bytes with the cut inside the command text, expected exit status 2 and the line `launch job: UV is required for this invocation`.

### Deviation D-M2: The before and after results do not cover the same tests

- **Location:** Plan:34, Plan:62, Plan:122-123
- **Mapped tasklist item:** Constraints, Task 1, Task 4
- **Spec section:** Source:42
- **Evidence:** Plan:34 names two saved test runs as the source of the before and after results. Plan:62 runs one test file before the change. Plan:122 runs a larger set after the change, and Plan:123 has the coordinator's tests after the change only. Tests of that larger set use the changed script: `tests/hooks/test_launch_level_guard_with_identity.py:104` and `tests/hooks/test_launch_level_guard.py:1412-1431`.
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** Source:42 requires the pull request to list the tests run with before and after results. The two logs that Plan:34 names for that deliverable hold no before result for the other test files that are run, and correcting this changes Plan:34 and the acceptance criteria of Task 1.
- **Default remediation:** in Task 1, before any script change, also run both commands of Plan:122 and save the output as `./artifacts/t1-before.log`; ask the coordinator for the before result of the tests only the coordinator can run; stop and ask when a test that is not a new-behaviour test already fails; name the new log and the coordinator's result in Plan:34 and in Task 1's acceptance criteria. The full test run stays one run before the commit (Plan:31), and the pull request text says that the full run has an after result only.

### Deviation D-M3: Nothing proves the read limit

- **Location:** Plan:54, Plan:79
- **Mapped tasklist item:** Task 1, Task 2
- **Spec section:** none (the limit is the plan's own)
- **Evidence:** Plan:79 requires a read of at most 1048577 bytes. The only over-limit input (Plan:54) is compared on its first 1048577 bytes only, so a script with no limit passes every check.
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** a real gap in the checks; the source names no limit and no verdict depends on proving it.
- **Default remediation:** a Task 1 test of new behaviour that fails today: with the recording stand-in for `uv` (Plan:46) and an event of a recorded session of 1 MiB plus 5000 bytes, the recorded bytes are exactly the first 1048577 sent and the exit status is 7. Plan:48, Plan:54, Plan:66, Plan:85 and Plan:105 are updated (three failing cases before the change).

### Deviation D-M4: The time cost of a full-size real event is never measured

- **Location:** Plan:124, Plan:130
- **Mapped tasklist item:** Task 4
- **Spec section:** Source:29
- **Evidence:** Plan:124 times three inputs, and its largest is 1 MiB of spaces, which holds no `session_id`. The hook has 5 seconds (`src/superclaude/hooks/hooks.json:161`). Source:29 records that what happens after that time was not tested.
- **Classification:** drift. Grade: Medium, with the safety question left open.
- **Classification rationale:** the `jq` call the plan adds is never timed at full size, and the search for `session_id` is timed at full size only on a text that does not hold it. No timing was measured by anyone in this review.
- **Default remediation:** add to Plan:124 a JSON event of exactly 1048576 bytes that holds `session_id` once, for an unrecorded and for a recorded session, and one more in which `session_id` comes after the padding; five runs each, before and after, with `jq` and the real `uv`, recording the exit status; tell the coordinator before the commit if any time reaches 5 seconds; update the count in Plan:130.

### Deviation D-M5: No test holds the build to "anything exists at the record path"

- **Location:** Plan:57, Plan:99
- **Mapped tasklist item:** Task 1, Task 3
- **Spec section:** Source:35
- **Evidence:** Plan:99 states the right condition. Python asks only whether anything exists at the record path (`scripts/launch-job-identity.sh:459-461`). The planned inputs (Plan:54-60) hold a normal record and a broken link, nothing else, so a build that keeps the link test but looks for a regular file or a non-empty file in place of anything at the path passes every planned test and would exit 0 where Python refuses (traced by reading).
- **Classification:** drift. Grade: Medium. From the fault-finding round, not debated.
- **Classification rationale:** the plan text is right; a test is missing.
- **Default remediation:** add three inputs to the "same result as the Python text alone" test of Plan:57: a record replaced by a folder, an empty record file, a record with mode 000.

### Deviation D-M6: This review's coverage table omits the scheduling rule

- **Location:** the table under "Inferred requirements" above
- **Mapped tasklist item:** none
- **Spec section:** Source:30
- **Evidence:** Source:30 says which other parts this part may run beside. The table has no row for it.
- **Classification:** drift. Grade: Note.
- **Classification rationale:** a gap of the review's own table, not of the plan.
- **Default remediation:** none for the plan.

### Deviation D-M7: Loose statements in the plan text

- **Location:** Plan:25, Plan:54, Plan:79, Plan:88
- **Mapped tasklist item:** Constraints, Task 1, Task 2
- **Spec section:** none
- **Evidence:** Plan:79 names `LC_ALL=C` for the read and does not say that it must not reach the Python start. No input of Plan:54 ends in a NUL byte or is said to hold two in a row, and the one input over the limit is not said to use characters of more than one byte. Plan:25 says no temporary file is written, and Plan:88 checks the shell syntax and which programs are called, not whether a file is written.
- **Classification:** drift. Grade: Note.
- **Classification rationale:** wording and test-input points; none changes a verdict.
- **Default remediation:** none required. The plan repair may state that `LC_ALL=C` is set on the read command only.

## Limits and what was not checked

- No reviewer, advocate or checker ran a test, a make target or the hook. The one run is the leading session's throwaway `jq` check named in D-M1.
- Whether an event over 1 MiB ever reaches the hook on a machine without `uv` was not checked.
- No timing was measured.
- D-M5 comes from the fault-finding round and was not debated.
- The qa reviewer's count of adherent requirement units was not recomputed and is left out.

## Corrected citations (evidence validator)

No citation and no finding was dropped. The checker re-read 98 citations by its own count (72 in the deviations, 26 in the findings block) and corrected six. Its corrections added three citations (two ranges of the identity test file and Plan:105), which the checker itself had opened. This report's counting pattern finds 73 citations in the deviations as they now stand and 26 in the findings block, so the header says 99. All 29 table quotes match their source lines, and all 15 citations of the two reviewer cards hold. The corrections, all carried in the blocks above:

- D-M1, `scripts/launch-job-identity.sh:50-53`: the refusal needs `jq` to be installed and a record that is a regular file passing the ownership and no-link checks, so lines 37-53 are cited and the sentence says so.
- D-M1, Plan:60: the line names no event size; the sentence now says that no test for a missing `uv`, new or existing, sends an event over the limit.
- D-M2, Plan:34: the line gives no reason, it names two logs; the rationale now says those logs hold no before result for the other test files.
- D-M5, Plan:54-60: a build with no link test at all would fail the broken-link input; the sentence now names a build that keeps the link test.
- D-M7, Plan:54: the line does not say which characters its inputs use; the sentence is narrowed to what the line says.
- D-M7, Plan:88: the line also checks shell syntax; the sentence says so.

Seven sentences were narrowed without a citation fault: the first Risks sentence, the D-M1 heading and affected action, the D-M4 rationale (the search for `session_id` is timed at full size, but only on a text that does not hold it), the introduction of the requirements table, and the claims of M2 and M5 in the findings block. The checker also noted that Plan:105 must change with the lines named in D-M3; it is added there. The merged review card keeps its wording from before this check; where the two differ, this report is the corrected text.

Zero dropped citations is treated as suspicious by this protocol's own rule. The checker's reply (`artifacts/evidence-validator-reply.md`) shows it did re-read: it corrected six citations, narrowed seven sentences and lists the line ranges it opened. It could not check the `jq` run, which the leading session made itself.

## Panel record

- Engine: panel (requested and effective). Reviewers requested 2, resolved 2, complete 2: analyzer on claude-sonnet-5-6 and qa on claude-haiku-5-5 (pinned; both self-reports named a different model, and the qa reviewer's saved transcript names a third, see `panel/notes.md`).
- Card calibration: 0.83 (analyzer) and 0.77 (qa); first-pass card 0.84. The header's 0.80 is the mean of the two reviewer card scores.
- Merge: the debate skill, convergence 13 of 13 (1.00), status success. The fault-finding round left no HIGH item; its one MEDIUM item is D-M5.
- Cluster agreement 0.7083 (telemetry only); calibration coverage 6/6.
- Input hashes at the end equal the snapshot: no drift.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 99` = 0.00

## Recommendations

### Recommendation R-001: Repair the two blocking findings on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1 and D-M2.
- **Verifier:** A re-review of the changed lines marks both resolved.
- **Linked deviation(s):** D-M1, D-M2
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M3 to D-M5.
- **Verifier:** The final review shows none repeated.
- **Linked deviation(s):** D-M3, D-M4, D-M5
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"The 1048577-byte read limit also cuts the input of the jq call used when uv is missing, so an oversized event of a recorded session that is refused with exit 2 today would exit 0.","refs":["INF-008","INF-013","INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":79,"line_end":80},{"role":"code","path":"src/superclaude/hooks/scripts/launch-job-identity.sh","line_start":31,"line_end":36},{"role":"code","path":"src/superclaude/hooks/scripts/launch-job-identity.sh","line_start":50,"line_end":53},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":23,"line_end":23,"quote":"keeps its exit code"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":27,"line_end":27,"quote":"With `uv` missing, a governed event still exits as today."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":35,"line_end":35,"quote":"No change may make a guard refuse less."}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Only one test file is run before the change while a larger set and the coordinator's tests are run after it, so the pull request cannot list before results for all the tests run.","refs":["INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":122,"line_end":123},{"role":"code","path":"tests/hooks/test_launch_level_guard_with_identity.py","line_start":104,"line_end":104},{"role":"code","path":"tests/hooks/test_launch_level_guard.py","line_start":1412,"line_end":1431},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":42,"line_end":42,"quote":"the tests run with before and after results"}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No acceptance check proves the 1048577-byte read limit, because the only over-limit test compares the prefix alone and a script with no limit passes.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":79,"line_end":79}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"No timing covers a full-size JSON event that holds session_id, so it is unverified that the added shell work stays inside the hook's 5 seconds.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":124,"line_end":124},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":130,"line_end":130},{"role":"code","path":"src/superclaude/hooks/hooks.json","line_start":161,"line_end":161},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":29,"line_end":29,"quote":"What Claude Code does when the hook runs out of time was not tested."}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No planned test fails if the early exit keeps the link test but looks for a regular or non-empty record file in place of anything at the record path, a build that exits 0 where Python refuses.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":99,"line_end":99},{"role":"code","path":"src/superclaude/hooks/scripts/launch-job-identity.sh","line_start":459,"line_end":461}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The coverage table of this review has no row for the scheduling rule of the source, and no change to the plan is asked.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/source.md","line_start":30,"line_end":30,"quote":"**Parallel with:** all except D12."}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan leaves four small points loose: the reach of the byte-wise locale setting, inputs ending in or doubling a NUL byte, multi-byte text over the limit, and a check for temporary files.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":79,"line_end":79},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261225-235526/TASK-WF-plan08JobIdentit-20261225-235526.md","line_start":88,"line_end":88}]}
```
