```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.755
citations_total: 104
citations_revalidated: 104
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review, before any building, of the plan for sub-issue 1820 of issue 1775 (repair the six "freshness" hook scripts: the per-turn context note, the count of changed files, the memory index, session ids that are unsafe as file names, and the locking of the file that records reads). The plan under review is the replacement written after the first plan failed its review with five blocking findings. Two independent reviewers read the new plan against its source text, their cards were debated and merged, a fault-finding round looked for unstated assumptions, and every cited file line was read again by a separate checker.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 1 blocking finding, so the plan is repaired by the workflow's own repair route before it is offered for approval.
Risks: If the plan were built as it stands, a builder who writes the tests exactly as listed would see several of them pass in the first run and would have to stop and ask under the plan's own stop rule, although nothing is wrong. Four weaker points leave single tests unable to fail, impossible for a correct repair to pass, or dependent on the worker's shell. All five blocking findings of the first review are repaired in this plan. Three of the Medium findings (M3, M4, M5) come from the fault-finding round and were not debated. No test or hook script was run by any reviewer.

Verdict: FAIL. Blocking 1, Medium 4, Notes 1. All 6 merged findings survived the citation re-read.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md`. "Source" is `source.md` in the same folder. `scripts/` means `src/superclaude/hooks/scripts/`. "Recorder" is `scripts/freshness-post-read.sh`, "edit check" is `scripts/freshness-pre-edit.sh`, "prompt script" is `scripts/freshness-user-prompt.sh`, "start script" is `scripts/freshness-session-start.sh`, "flag-clearing script" is `scripts/auggie-flag-clear.sh`, "the trim" is the step of the start script that shortens the file of recorded reads, `reads.jsonl`. The full text of every finding is in `.dev/reflect/pre-plan05FreshnessS-20261225140741/adversarial/merged-review-card.md`; where this report and that card differ, this report is right, because it carries the checker's corrections.

## Inferred requirements (Pass 2)

The source has no labelled requirement ids, so all 53 rows were inferred from its sentences: rows INF-001 to INF-040 from the issue text and its rules, rows INF-041 to INF-053 from the repairs that the source's last section demands of this replacement plan. The "Match result" column is the mechanical matcher's output and is a rough guide only: 47 of 53 matched (0.8868). The six unmatched rows (INF-001, INF-003, INF-015, INF-028, INF-035, INF-038) are covered by the plan in other words, as the first-pass card lists.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | a per-turn context note that is true, and state files that hostile or concurrent input cannot damage. | Source:15 | none (0.45) |
| INF-002 | The last two scripts are equal today, so each needs one new line there, and no plugin file changes. | Source:17 | Constraints (0.73) |
| INF-003 | records that two more scripts now differ from their plugin copies. | Source:19 | none (0.5) |
| INF-004 | The server test accepts `auggie` or `litellm`. | Source:21 | Task 1 (1.0) |
| INF-005 | The "project not indexed" warning names both search tools, so that it names the one the host has. | Source:21 | Task 2 (0.62) |
| INF-006 | The count pattern becomes `^(.M\|M.) `. | Source:22 | Task 2 (1.0) |
| INF-007 | The memory index shows the `description:` value of the header (the block at the top of a memory file) when there is one, else the first non-blank line after the header. | Source:23 | Task 1 (0.8) |
| INF-008 | A description that spans lines shows its first text line. | Source:23 | Task 1 (0.86) |
| INF-009 | A session id is "unsafe" when it is empty or holds any character outside `[A-Za-z0-9._-]` | Source:24 | Constraints (1.0) |
| INF-010 | A missing id stays `unknown`, as today. | Source:24 | Constraints (1.0) |
| INF-011 | For an unsafe id, the counters (turns, last prompt time, background agents, tool calls) use the file name `unknown` | Source:25 | Task 3 (0.8) |
| INF-012 | the read recorder (`freshness-post-read.sh`) exits before any write | Source:25 | Task 1 (1.0) |
| INF-013 | the reminder block (`freshness-session-start.sh:132-140`, `freshness-user-prompt.sh:134-192`) is skipped | Source:25 | Task 3 (0.71) |
| INF-014 | the deleting script (`auggie-flag-clear.sh`) exits before line 24 | Source:25 | Constraints (0.67) |
| INF-015 | the edit gate (the check before an edit) still compares the raw id. | Source:25 | none (0.57) |
| INF-016 | takes `reads.jsonl.lock` before it creates its temporary file, never rewrites when it cannot get the lock, and leaves no temporary file behind. | Source:26 | Task 4 (0.92) |
| INF-017 | The writer releases its per-session counter lock, waits at most half a second for the shared lock, then appends in any case. | Source:26 | Task 4 (1.0) |
| INF-018 | On a host without `flock` (the system tool that locks a file) both behave as today. | Source:26 | Constraints (1.0) |
| INF-019 | A shared safe name would record the read and allow the edit, which is a guard refusing less. | Source:27 | Constraints (1.0) |
| INF-020 | After the fix the edit is refused, which is more refusal. | Source:28 | Constraints (0.8) |
| INF-021 | a trim never removes a line written under the lock. | Source:29 | Constraints (1.0) |
| INF-022 | the `litellm` entry in the settings proves that the gateway is registered, not that code search works. | Source:30 | Constraints (0.89) |
| INF-023 | A registration in a project file is not read. | Source:30 | Constraints (1.0) |
| INF-024 | With only `litellm` registered and the project listed, the reminder line appears, and a resumed session creates its pending file. | Source:32 | Task 1 (0.92) |
| INF-025 | A repository with an untracked file `a M b` and an added file `x M y`, and nothing modified, reports `0M`. | Source:33 | Task 1 (1.0) |
| INF-026 | A memory file with a header never yields `---`. | Source:34 | Task 1 (0.8) |
| INF-027 | For the ids `a/b` and `../../x`, a Read followed by an Edit of an existing file is refused, and marker files placed outside the state folder keep their bytes, for each script in the file list. | Source:35 | Task 1 (0.75) |
| INF-028 | A forced overlap of a trim and an append, using a process barrier (both processes wait for each other at a set point, so sleeps are not the proof) and two sessions. | Source:36 | none (0.47) |
| INF-029 | Also a lock timeout, and the branch without `flock`. | Source:36 | Constraints (0.75) |
| INF-030 | for `a.b`, a normal id and a missing id, the verdicts are the same as before. | Source:37 | Task 1 (0.83) |
| INF-031 | the tests above pass, and with neither server registered no reminder appears. | Source:38 | Task 1 (1.0) |
| INF-032 | No change may make a guard refuse less. | Source:44 | Constraints (1.0) |
| INF-033 | Each test of new behaviour is run and seen to fail before the fix. | Source:45 | Task 1 (0.71) |
| INF-034 | Tests start hook scripts only with a temporary home folder and made-up input. | Source:46 | Constraints (1.0) |
| INF-035 | No test is deleted, loosened or skipped to let a change through. | Source:47 | none (0.57) |
| INF-036 | Only the files named above change. A further file needs a new line under "Extra files" first. | Source:48 | Constraints (0.78) |
| INF-037 | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. | Source:49 | Constraints (0.78) |
| INF-038 | `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. | Source:50 | none (0.57) |
| INF-039 | The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. | Source:51 | Constraints (0.67) |
| INF-040 | Its body names this sub-issue on one line with "Refs". | Source:51 | Constraints (0.6) |
| INF-041 | the short text also names both tools and keeps the dismiss file path; the limit only decides which of the two texts is shown | Source:70 | Task 2 (0.92) |
| INF-042 | one test case with long paths (asserting both names and the words "dismiss state") and one with short paths (home plus project of 30 characters or fewer, asserting both names and the words "re-arm warning") | Source:70 | Task 1 (0.94) |
| INF-043 | each case states what makes the warning appear (a pending file or an elapsed time over the threshold), uses a fresh home, and runs without the environment variables `AUGGIE_FIRST_DISABLE` and `AUGGIE_FIRST_THRESHOLD`. | Source:70 | Task 1 (0.79) |
| INF-044 | state the whole class from the facts above in the constraints and in the pull request handoff, say "on a host with `flock`" where the plan describes today's behaviour for `a/b`, and add the ids `a b` and the empty id to the read-then-edit test. | Source:71 | Constraints (0.67) |
| INF-045 | after a recorder run for an existing file with no session id, an Edit of that file with each of the ids `a/b`, `../../x`, `a b` and the empty id exits 2. | Source:72 | Constraints (1.0) |
| INF-046 | The task text says the edit check keeps the raw id for its lookup and only the counter file name uses `unknown`. | Source:72 | Task 1 (0.86) |
| INF-047 | after a recorder run for an existing file with each of those four ids, an Edit of that file with no session id exits 2, and `reads.jsonl` holds no record whose `session_id` is `unknown`. | Source:73 | Task 1 (1.0) |
| INF-048 | inside the temporary home, no new file appears outside the state folder and the `logs` folder | Source:74 | Task 1 (1.0) |
| INF-049 | One marker case per script with the set-up from the facts above (`auggie-flag-clear.sh`: create `state/auggie-first-pending` first; `freshness-session-start.sh`: `source: resume` with `auggie` registered); the failing-run list names each script's marker case; an id without `/` (`a b`) is among the unsafe ids. | Source:78 | Task 1 (0.83) |
| INF-050 | Hold the trim after it has read `reads.jsonl` and before it replaces it (a stand-in for the trim's `mv`); release it when the recorder has reached its wait for `reads.jsonl.lock` or has exited, whichever comes first; know the trim has ended from its standard output closing; the leftover-file check says "other than `reads.jsonl.lock`"; the plan says that on the repaired code the overlap result depends on the trim finishing within the recorder's half-second wait. | Source:79 | Task 1 (0.61) |
| INF-051 | The recorder's whole run with the lock held is measured in the timeout test and recorded. | Source:80 | Task 4 (0.9) |
| INF-052 | the file is also written into the sub-issue text under "Extra files" before it is changed. | Source:81 | Constraints (1.0) |
| INF-053 | the plan does not edit it and records it as a follow-up for the coordinator in the pull request handoff. | Source:82 | Constraints (0.75) |

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read) unless tagged otherwise. No test or hook script was run; "traced by reading" marks a claim that a run would confirm.

### Deviation D-M1: The stop rule of Task 1 stops a correct run

- **Location:** Plan:71, Plan:49, Plan:51, Plan:52, Plan:55, Plan:69-70, Plan:90
- **Mapped tasklist item:** Task 1
- **Spec section:** Source:45, Source:38
- **Evidence:** Plan:71 orders a stop and a question when "A test of new behaviour that passes today" is not one of four named cases (the read-then-edit case for `a/b`, the counter case for `a/b`, the half-second writer case and the no-`flock` case). These listed cases pass on today's scripts and are not among the four (traced by reading, not run). (1) Plan:51, the second count case with one really modified file: today's pattern at `scripts/freshness-user-prompt.sh:71` counts a modified file once, so it reports `1M` already when the second case uses a repository without the two specially named files (Plan:51 does not say; with them present today's script would report `3M`). (2) Plan:52, a memory file with no header: `scripts/freshness-session-start.sh:66` already shows its first line. (3) Plan:49, neither server registered: `scripts/freshness-user-prompt.sh:155-159` and `scripts/freshness-session-start.sh:134-138` set the flag only when `auggie` is registered, so no reminder line and no pending file appear today; Plan:90 treats this as a test of its own. (4) Inside Plan:55: for the id `a/b` the prompt script's reminder block is not triggered, because neither a pending file nor a last-prompt file can exist under a folder `a` that nothing creates (`scripts/freshness-user-prompt.sh:143-151`, `scripts/freshness-user-prompt.sh:48-58`), and the start script's write of the pending file fails for the same reason (`scripts/freshness-session-start.sh:140`); the flag-clearing script only removes a file and writes a log row, so for the id `a b` it creates nothing under the state folder (`scripts/auggie-flag-clear.sh:24-30`); and the per-turn reminder for the id `a b` does not appear when nothing triggers it (see D-M3). Plan:70 names single cases (the `0M` count apart from the `1M` case of the same bullet) while Plan:69 says "a test for every bullet", so the plan never says which unit the stop rule applies to.
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** Source:45 asks only that each test of new behaviour is seen to fail before the fix, and Source:38 treats the neither-server case as an acceptance check. Correcting this changes the named acceptance check at Plan:71: as written, a builder who writes each listed case as its own test (the unit that the exceptions of Plan:71 use) must stop and ask although nothing is wrong.
- **Default remediation:** (a) say that the `1M` case uses its own repository with only the modified file, and move the `1M` case, the no-header memory case and the neither-server case into the "must pass before and after" group; (b) add to the exceptions of Plan:71 the parts of Plan:55 that pass today, named one by one; (c) say in Plan:71 that the rule applies per listed case, and that the stop applies to a case of the must-fail list of Plan:70 that passes.

### Deviation D-M2: The lock-timeout test states no test data

- **Location:** Plan:57, Plan:70-71, Plan:134
- **Mapped tasklist item:** Task 1, Task 4
- **Spec section:** Source:26, Source:36
- **Evidence:** the trim runs only above 5000 lines (`scripts/freshness-session-start.sh:36`), carries on after a failed wait for the lock (`scripts/freshness-session-start.sh:42`), filters every line through `jq -c` and keeps the result only when it is not empty (`scripts/freshness-session-start.sh:44-46`), and moves the result over the file (`scripts/freshness-session-start.sh:47`). With records that all survive and are written as `jq -c` prints them (as the recorder writes them), today's rewrite gives the same bytes and leaves no temporary file, so both assertions of Plan:57 pass on today's code (traced by reading; the first-pass card reports a one-line round trip through the filter in a throwaway folder that gave the same bytes).
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** The correction changes only the test description at Plan:57; Plan:70, Plan:71 and Plan:134 keep their words, and Plan:70 screens out a weak test in Task 1 by listing the timeout case among those that must fail. One reviewer graded it blocking; its own debate advocate withdrew that grade. The other advocate called it a close call.
- **Default remediation:** Plan:57 states the data: more than 5000 lines, at least one recent record that the trim keeps, at least one record that the trim drops (an expired one, or a line that is not valid JSON such as a cut-off record; not a bare number or string); the test's own limit has a stated margin above the trim's 5-second wait; the failure in the first run is attributed to changed bytes, not to the test's limit.

### Deviation D-M3: The unsafe-id reminder case of the prompt script has nothing that triggers the reminder

- **Location:** Plan:55, Plan:54, Plan:106
- **Mapped tasklist item:** Task 1, Task 3
- **Spec section:** Source:25
- **Evidence:** the reminder block of the prompt script does nothing unless a pending file for the session exists or the time since the last prompt is over the threshold (`scripts/freshness-user-prompt.sh:145-153`). Plan:55 states no trigger, unlike Plan:50. In a fresh home the case passes today and would also pass a build that never skips the block. The line that removes the pending file, `scripts/freshness-user-prompt.sh:181`, is reached only with a server registered and the project not listed, which the marker case of the prompt script at Plan:54 ("need none") does not set up (traced by reading, not debated, not run).
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** The skip of the prompt script's reminder block for an unsafe id (Plan:106) has no test that can fail. No planned test reaches it, although the source's marker check (Source:35) covers the file that `scripts/freshness-user-prompt.sh:181` removes for `../../x`. No build that slips through is weaker than today's code.
- **Default remediation:** in Plan:55 the prompt-script case first places a pending file named from the id (`a b.txt`), with `auggie` registered and the project listed; today the line `auggie_first_required=1` appears, after the repair it does not; the check "no file named from the id" counts only files the script creates.

### Deviation D-M4: "The counters the script keeps" is not defined per script

- **Location:** Plan:55, Plan:108, Plan:28
- **Mapped tasklist item:** Task 1, Task 3
- **Spec section:** Source:25
- **Evidence:** Plan:55 says that after a run of each of the six scripts "the counters the script keeps are in the files named `unknown.txt`". After a correct repair the recorder writes nothing for an unsafe id (Plan:108), the flag-clearing script keeps no counter, and the prompt script only reads the count of background agents (`scripts/freshness-user-prompt.sh:62-64`); its own counters are the turn count (`scripts/freshness-user-prompt.sh:30`) and the time of the last prompt (`scripts/freshness-user-prompt.sh:48`). The start script seeds three files (`scripts/freshness-session-start.sh:19-22`); the edit check keeps one (`scripts/freshness-pre-edit.sh:39`); the stop script keeps one (`scripts/freshness-subagent-stop.sh:11`) (not debated).
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** Read word for word, a Task 1 test may assert a counter file that a correct Task 3 never creates, and Plan:28 orders a stop and a question when a Task 1 test turns out to be wrong, so the run would stop at Task 3. It depends on the builder's reading, so it does not block. The first-pass card raised the same point as a note (T1-F2).
- **Default remediation:** Plan:55 names the files: prompt script `turns/unknown.txt` and `last-prompt-ts/unknown.txt`; start script the three seeded files; edit check `tool-call-counter/unknown.txt`; stop script `bg-agents/unknown.txt`; the recorder and the flag-clearing script create no file at all.

### Deviation D-M5: Only the two warning cases clear the two switch-off variables

- **Location:** Plan:45, Plan:50
- **Mapped tasklist item:** Task 1
- **Spec section:** n/a
- **Evidence:** Plan:50 removes `AUGGIE_FIRST_DISABLE` and `AUGGIE_FIRST_THRESHOLD` from the environment for the two warning cases only. Both reminder blocks and the flag-clearing script switch off on the first variable (`scripts/freshness-user-prompt.sh:134`, `scripts/freshness-session-start.sh:122`, `scripts/auggie-flag-clear.sh:8`), and the helper that Plan:45 names as the model copies the whole environment (`tests/hooks/test_freshness_pre_edit_create_case.py:25`) (not debated).
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** With the variable set in the worker's shell the server test of Plan:49 fails before and after the repair and some marker cases pass today. The existing tests share the weakness, and nothing named rests on it.
- **Default remediation:** Plan:45 says that every case runs with both variables removed from the environment.

### Deviation D-M6: Two points of form

- **Location:** Plan:56-57, Plan:72, Plan:66
- **Mapped tasklist item:** Task 1
- **Spec section:** n/a
- **Evidence:** (a) the overlap and timeout tests need the `flock` program and the plan states no skip rule for a host without it; the existing lock test has one (`tests/hooks/test_freshness_subagent_start_policy.py:73`). (b) Plan:72 says the diff of Task 1 holds only the new test file, while Task 1 also writes two files in the package (Plan:66); Plan:157 says "plus this package".
- **Classification:** drift. Grade: Note.
- **Classification rationale:** Form only; the builder can settle both from the text.
- **Default remediation:** None required.

## Notes of the first-pass card

The first-pass card (`t1-card.md`, calibrated at 0.85) found no blocker, one Medium and five notes. Its Medium (T1-F1) is D-M2. Its note T1-F2 is D-M4, which the fault-finding round raised to Medium. The other four notes stay notes and are not counted in the verdict line. The merged card mentions only T1-F4, to say that it is not a real problem:

- T1-F3: the server test at Plan:49 sets up a pending file and then says a resumed session "creates" it; the file must be absent before the resumed run. Plan:45 (a fresh home per case) lets the builder settle it.
- T1-F4: the overlap test at Plan:56 watches the recorder's wait through a stand-in for `flock`; the recorder calls `flock` once for its own counter lock first (`scripts/freshness-post-read.sh:35`), and the plan does not say how the stand-in tells the two calls apart (the analyzer reviewer and the merged card judged this not a real problem, because only the shared-lock wait takes a time-limit argument).
- T1-F5: Tasks 3 and 4 cite script lines as they are today (Plan:105-109, Plan:124-126); earlier tasks add lines, so the numbers move. The plan does not say the numbers are those of the starting commit.
- T1-F6: the comment at `scripts/freshness-session-start.sh:60` becomes untrue after Task 2 and may not be changed under the plan's own rule of no change outside the named locations.

## What holds

- All five blocking findings and all five Medium findings of the first review have plan text that repairs them; D-M2 is a further gap in one of the lock tests that the first review did not name. The analyzer reviewer and the first-pass card checked the repairs fault by fault; the qa reviewer stated it in one sentence.
- Every item of the must-fail list at Plan:70 can fail on today's code, and the "must pass before and after" group passes today and after a correct repair (fault-finding round, traced by reading).
- No build that follows the plan's task text and passes every planned test makes the edit check refuse less than today. One build stays untested: an edit check that strips unsafe characters before the lookup would pass every planned test and refuse less; it contradicts Plan:109.

## Limits and what was not checked

- No test, no make target and no hook was run. The traces of script behaviour come from reading; the first-pass card ran only a one-line round trip through the trim's filter and a small warning-length calculation.
- D-M3, D-M4 and D-M5 come from the fault-finding round and were not debated.
- The grade of D-M2 was a close call in the debate.
- Two shell behaviours were reasoned and not observed: that `bash` carries on after a failed attempt to open the lock file (the traced path for the `a/b` exception of Plan:71 goes through it, though by reading nothing is written either way), and the exit code of `jq` on a line that is not an object.
- The plugin copies of the scripts were compared by eye by one reviewer, not byte for byte.
- One reviewer read the coverage table from this review's output folder, not from the task package.

## Corrected citations (evidence validator)

No citation and no finding was dropped. The checker re-read 98 citations, confirmed 94 and corrected four; its corrections and narrowed sentences added six citations, which the orchestrator read, so the total is 104. All 53 table quotes match their source lines. The corrections, all carried in the blocks above:

- D-M3 and D-M4, source line: the rule they rest on (the reminder block is skipped and the counters use the name `unknown` for an unsafe id) is at Source:25, not Source:35.
- D-M4, Plan:28: it orders a stop and a question when a Task 1 test turns out to be wrong; it does not forbid every change.
- First-pass note T1-F5: the script lines are cited at Plan:105-109 and Plan:124-126.

Twelve sentences were narrowed without a citation fault. The ones that matter: (1) one build stays untested, an edit check that strips unsafe characters before its lookup, which would refuse less and contradicts Plan:109; (2) D-M2 is a new gap, not a remainder of the first review's finding on the lock tests; (3) the `1M` case of D-M1 passes today only when it uses its own repository, which Plan:51 does not say; (4) the stop of D-M1 follows only when each listed case is its own test, the unit the exceptions of Plan:71 use; (5) today's script accepts only `auggie` as the registered server, so the trigger in the remediation of D-M3 names it; (6) the first-pass card did run two small things (a one-line round trip through the trim's filter and a warning-length calculation), so the report no longer says that nothing at all was run.

Zero dropped citations is treated as suspicious by this protocol's own rule. The checker's reply shows it did re-read: it corrected four citations, narrowed twelve sentences and traced the sub-claims of D-M1 and D-M2 line by line. Its full reply is in `artifacts/ev-raw.md`.

## Panel record

- Engine: panel (requested and effective). Reviewers requested 2, resolved 2, complete 2: analyzer on claude-sonnet-5-6 and qa on claude-haiku-5-5 (pinned; both self-reports named a different model, see `panel/notes.md`).
- Card calibration: 0.81 (analyzer) and 0.70 (qa); first-pass card 0.85. The header's 0.755 is the mean of the two reviewer card scores.
- Merge: the debate skill, convergence 10 of 10 (1.00), status success. The fault-finding round listed 22 rows: 16 handled in the debate, 6 not (none HIGH; three MEDIUM, carried as D-M3, D-M4 and D-M5; three LOW, two of them in D-M6). No unresolved debate point.
- Cluster agreement 0.5 (telemetry only); calibration coverage 3/3; all 3 reviewer findings kept.
- Input hashes at the end equal the snapshot: no drift.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 104` = 0.00

## Recommendations

### Recommendation R-001: Repair the blocking finding on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1.
- **Verifier:** A re-review of the changed lines marks it resolved.
- **Linked deviation(s):** D-M1
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M2 to D-M5.
- **Verifier:** The final review shows none repeated.
- **Linked deviation(s):** D-M2, D-M3, D-M4, D-M5
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Plan line 71 orders a stop when a test of new behaviour passes today, but the 1M case, the no-header memory case, the neither-server case and parts of the unsafe-id counter and reminder case pass today and are not excepted, so a correct run must stop.","refs":["INF-031","INF-033"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":71,"line_end":71,"quote":"A test of new behaviour that passes today"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":49,"line_end":52},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":55,"line_end":55},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":69,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":90,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/source.md","line_start":45,"line_end":45},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/source.md","line_start":38,"line_end":38}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The lock-timeout test states no test data, so with compact records that all survive the trim it passes on the code of today and cannot tell a rewrite made without the lock from no rewrite.","refs":["INF-016","INF-029"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":70,"line_end":71},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":134,"line_end":134},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/source.md","line_start":26,"line_end":26},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/source.md","line_start":36,"line_end":36}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The unsafe-id reminder case of the per-turn script sets nothing that triggers the reminder, so it passes today and would pass a build that never skips the block.","refs":["INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":55,"line_end":55},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":54,"line_end":54},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":106,"line_end":106}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The counter case does not say which script keeps which counter file, so a test written word for word can assert a file that a correct repair never creates.","refs":["INF-011","INF-012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":55,"line_end":55},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":108,"line_end":108},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":28,"line_end":28}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Only the two warning cases remove the two switch-off variables from the environment, so the other reminder, marker and flag-clearing cases depend on the shell of the worker.","refs":["INF-034"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":50,"line_end":50},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":45,"line_end":45}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan states no skip rule for the two lock tests on a host without flock, and line 72 says the diff of Task 1 holds only the test file although the task also writes two files in the package.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":56,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-140314/TASK-WF-plan05FreshnessS-20261225-140314.md","line_start":66,"line_end":66}]}
```
