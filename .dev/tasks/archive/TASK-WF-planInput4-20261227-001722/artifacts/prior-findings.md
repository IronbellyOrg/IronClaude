```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 231
citations_revalidated: 231
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review, made before anything is built, of the second plan for the sender of issue 1264 (a program that presses Escape and types one fixed resume line into an agent session proven to be stuck waiting for a model's answer). The first plan failed its review and was rebuilt once from a corrected source; this is the first review of the rebuilt plan. Two independent reviewers read the plan and the code, a debate merged their reviews, and a last step re-read the cited lines. The verdict on the plan is FAIL: 19 findings block it.

What each answer does: No answer needed. The plan was already rebuilt once, so blocking findings are now repaired one by one on a copy of the plan, for at most two more repair rounds.

Risks: built as written, the plan could press keys in a session that is not proven stuck, delete text a person typed, or stop a session and never restart it; it could also never act at all, or silence two other scheduled jobs. Nothing is built and no key was sent. Seven safety findings (M-02, M-07, M-10, M-11, M-13, M-15, M-16) rest partly on behaviour nobody observed, and four findings (M-16, M-17, M-20, M-21) came from the last check of the debate and were not debated. No test and no live session was run by this review.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "The plan must check this first and stop with a report if there is none." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:30` | Task 7 (ratio 0.71) |
| INF-002 | "The S12 rule for a session idle at a prompt after an API error must stay as it is." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:31` | Constraints (ratio 0.88) |
| INF-003 | "The first step of execution must bring the work branch up to date as the coordinator directs; the worker does not rebase." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:33` | Constraints (ratio 0.83) |
| INF-004 | "Any clause that is false, unknown or unreadable means the session is not touched and nothing is typed." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:37` | Constraints (ratio 1.00) |
| INF-005 | "Mark: the sweep row has retry state `hung` (the session's own log). A `helper_hung` row is never touched: it is reported only (fact 7)." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:39` | Constraints (ratio 0.88) |
| INF-006 | "Age: the run's first request is at least 1800 s old and its newest request at most 420 s old (fact 2). The existing mark thresholds stay unchanged." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:40` | Constraints (ratio 0.72) |
| INF-007 | "Confirmed: the same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:41` | Constraints (ratio 1.00) |
| INF-008 | "Fresh log, immediately before acting: the session log is read again; it holds no `assistant` or `user` record after the run's first request, and the run is still the current one." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:42` | Constraints (ratio 0.94) |
| INF-009 | "Fresh screen, immediately before acting: the terminal that the sweep pairs with the session is read again; the pairing is unchanged and the screen shows the client's busy status line (the text the hang test program already uses to decide)." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:43` | Constraints (ratio 0.72) |
| INF-010 | "Protected states: the row does not wait on a person or a permission prompt, has no open ask, is not settled or replaced, has no declared wait or sleep, and no earlier attempt is recorded for this incident." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:44` | Task 4 (ratio 1.00) |
| INF-011 | "Uncertain delivery or evidence never counts as proof." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:45` | Constraints (ratio 1.00) |
| INF-012 | "It fits the tick: the plan must say where its seconds come from (fact 4) and keep `validate` passing." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:50` | no task matched (ratio 0.42) |
| INF-013 | "Per incident: record the attempt durably before sending; at most 2 Escapes and 1 resume line; an unknown send result counts as spent; at the cap, report once (through the sweep report and the existing wake), never retry." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:51` | Task 7 (ratio 0.69) |
| INF-014 | "The resume line is fixed text that starts with `[coordinator`, never text copied from a log. For a person-started session the plan states the exact line and why the `[coordinator` prefix rule (contract line 207) still holds." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:52` | Constraints (ratio 0.77) |
| INF-015 | "The input box: a harness task observes, on the scripted gateway, whether clearing the input box before the resume line stops the old request text from being sent again; the sequence is fixed from that observation." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:53` | Task 2 (ratio 0.80) |
| INF-016 | "Docs: `docs/developer-guide/sweep-engine.md` and the engine runbook describe the job, the proof rule, the cap and the switch." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:56` | Task 9 (ratio 0.85) |
| INF-017 | "No key is sent to any real session during the plan's execution, except to the throwaway session the hang test program starts itself." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:60` | Constraints (ratio 0.81) |
| INF-018 | "No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:61` | Constraints (ratio 1.00) |
| INF-019 | "Never merge, never force push, never rebase." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:62` | Constraints (ratio 1.00) |
| INF-020 | "The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias" | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:63` | Constraints (ratio 1.00) |
| INF-021 | "The plan lists every field the sweep row gains and where each value comes from: session id, path of the session's own log, the paired terminal, session kind (coordinator, worker or unknown), and "own log read completely". It defines "read completely" as: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:77` | Task 3 (ratio 0.82) |
| INF-022 | "Before every key after the first, the sender waits for the screen to settle and reads the session log again. A second Escape needs a positive busy status line." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:78` | Task 6 (ratio 0.83) |
| INF-023 | "The screen read before the first Escape must show that the input box holds no unsent text. Unsent or unknown text means nothing is sent." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:79` | Constraints (ratio 0.86) |
| INF-024 | "Replaces the input-box bullet of "Required behaviour". After Escape the old request text is back in the input box (fact 3)." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:80` | Task 2 (ratio 0.69) |
| INF-025 | "The first Escape is sent only when the time left in this tick covers the whole sequence up to the resume line and its check. Every stop after the first Escape gets the final outcome "interrupted, not resumed" and is reported." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:81` | Task 5 (ratio 0.74) |
| INF-026 | "A tick with no candidate writes no output line and no attempt record; it does store the marks of this scan, because clause 3 of the proof rule needs them. The job never overwrites a damaged state file, sends nothing while one exists and names it in its output." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:82` | Task 4 (ratio 0.83) |
| INF-027 | "For each protected state of clause 6 (waits on a person, permission prompt, open ask, settled, replaced, declared wait or sleep) the plan names the published field that shows it and for which kinds of row that field exists. A state that has no source for a kind of row counts as unknown for that kind, so such rows are reported and not touched, unless the plan shows, with file and line, another clause of the proof rule that already excludes the state." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:83` | Constraints (ratio 0.78) |
| INF-028 | "Replaces the "fits the tick" bullet. The plan counts every terminal call of the full sequence (reads, keys, the checks of rule 2, the report)." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:84` | no task matched (ratio 0.53) |
| INF-029 | "Replaces "report once (through the sweep report and the existing wake)" in "Required behaviour": the existing wake covers worker rows only, so it cannot report a coordinator or a person-started session. Every final outcome (resumed; interrupted, not resumed; limit reached; not sent, with the failed clause) is recorded by the sender." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:85` | Task 7 (ratio 0.80) |
| INF-030 | "The acceptance check reads "every test file under `tests/` that reads `WORKER-CONTRACT.md`, directly or through a helper, passes"; no file count is quoted." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:86` | Task 8 (ratio 0.81) |
| INF-031 | "New clause of the proof rule: no helper log of the session was written after the run's first request. Unknown means not touched." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:87` | Constraints (ratio 0.93) |
| INF-032 | "Only a session with exactly one recorded terminal can be acted on. The sweep marks a session "started by a person" only when it finds no terminal record, so such a session is reported and never typed into." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:88` | Constraints (ratio 0.94) |
| INF-033 | "The job sends only when its checkout is the project's main checkout; a worktree checkout ends with sending off. Tested." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:89` | Task 6 (ratio 0.92) |
| INF-034 | "New part of clause 5: exactly one terminal record names the session, and no other session log of the same project folder was written after the run's first request (the existing typing command refuses in that case, `src/superclaude/cli/asks/decide_commands.py` lines 801 to 802). Otherwise nothing is sent." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:90` | Constraints (ratio 0.76) |
| INF-035 | "Only a missing or unusable sweep output gives no candidate. A degraded output is used row by row: each row is judged by whether its own log was read completely." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:91` | Task 6 (ratio 0.82) |
| INF-036 | ""Resumed" means: after the send, the session log holds a `user` record equal to the fixed resume line. Everything else is "interrupted, not resumed"." | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:92` | Constraints (ratio 0.67) |
| INF-037 | "An incident whose fresh check failed goes behind the other candidates on the next tick" | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:96` | Task 4 (ratio 0.73) |
| INF-038 | "The new row fields go into neither `WATCH_CONSUMED_FIELDS` nor `QUIET_FINGERPRINT_FIELDS` of `src/superclaude/cli/sweep/contract.py`" | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:97` | Task 3 (ratio 0.92) |
| INF-039 | "The plan says how the screen lines of the terminal read become the input of the shared busy check and tests it with the kept screen pictures under `tests/asks/fixtures/decide_screen/`" | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:98` | Task 5 (ratio 0.83) |
| INF-040 | "One attempt per session until that session has had a real reply (an `assistant` record) after the attempt; the limit per incident of "Required behaviour" stays as well" | `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:99` | Task 9 (ratio 0.67) |

All five numbered requirements of the issue (REQ-1264002, 004, 005, 006, 007) are named by a task, so coverage by id is 100%. Over the union with the inferred rows, 43 of 45 are matched to a task (96%); unmatched inferred rows: INF-012, INF-028. A match counts shared words, not delivery.

## How this review was made

- Reviewed plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md` (sha256 `3f138c23b18dfa02f08135e2b3aa29e865a9c10bb570c0566dd4cfbadef7fb22`) against `source.md` in the same folder (sha256 `a538ab0044d61a6a2d5752c6c82833874249ef846cc6bb57e9483b01089824e0`). The input files did not change during the review (tree hash `eab9040e...71c754`, 44 files, rechecked before this report).
- Tier 2 by rule 4. Reviewer 1 (analyzer) ran on claude-sonnet-5-6 and reported 15 findings, 9 of them marked blocking (FAIL). Reviewer 2 (qa) was pinned to claude-haiku-5-5 but its transcript shows gpt-6.1-sol served it; it reported 7 findings, 6 of them marked blocking (FAIL). The mismatch is recorded in `panel/notes.md`.
- Blind calibration of the two cards (claude-opus-5-6): 0.80 and 0.82. The lower value is reported as the confidence.
- Merge: structured debate (two rounds, a search for untested assumptions, scoring by a separate judge on claude-opus-5-6). The advocates agreed on 23 of 23 debated points (1.0, bar 0.80). The debate still ended as partial, because the search for untested assumptions raised 5 high-severity points after the last round; each is folded into a merged finding. Base card: reviewer 1. Artifacts: `adversarial/adversarial/`, merged review `adversarial/merged-review.md`.
- Evidence check (`raw/evidence-validator.md`): citations re-read by claude-sonnet-5-6 (the same model as reviewer 1): 231 (191 in the findings, repeats counted each time, and the 40 inferred rows); dropped: 0. 18 findings confirmed, 5 narrowed (M-07, M-10, M-12, M-13, M-22), none refuted; the corrections are listed after the findings and win over the finding text.
- Grades: 19 blocking (M-01, M-02, M-03, M-04, M-05, M-06, M-07, M-08, M-09, M-10, M-11, M-12, M-13, M-14, M-15, M-16, M-17, M-18, M-19), 0 non-blocking with a CRITICAL label, 3 Medium (M-20, M-21, M-22), 1 Note (M-23).

## Verdict

**FAIL.** 23 findings: 19 blocking, 3 Medium, 1 Note. A blocking finding must be fixed before the plan is carried out.

## Findings

| Id | Grade | Title | Plan tasks | Sources | Evidence check |
|---|---|---|---|---|---|
| M-01 | Blocking (Missing) | The test session cannot be reached by the terminal program, and its screen can never show the empty prompt | Task 2 | reviewer-1:F1, reviewer-2:F6 | confirmed |
| M-02 | Blocking (Safety) | The plan uses two opposite rules when the terminal read has no field for unsent text | Task 2, Task 5 | reviewer-1:F5, reviewer-2:F1 | confirmed |
| M-03 | Blocking (Missing) | No published field says whether a session has answered since the last attempt | Task 3, Task 4 | reviewer-1:F7, reviewer-2:F3 | confirmed |
| M-04 | Blocking (Missing) | The report shows an outcome only while the session is still marked, so a successful recovery never appears | Task 7 | reviewer-1:F8, reviewer-2:F4 | confirmed |
| M-05 | Blocking (Decision) | The calls that report an outcome are not counted, and the reused lookup keeps its own 30-second limit | Task 1, Task 6, Task 7 | reviewer-1:F13, reviewer-2:F5, invariant-probe:INV-011 | confirmed |
| M-06 | Blocking (Decision) | The rule for taking seconds from two other jobs can pass while both jobs stop working | Task 6 | reviewer-1:F6 | confirmed |
| M-07 | Blocking (Safety) | A message that waits in the busy session's queue is neither checked nor observed | Task 2, Task 5 | reviewer-1:F2 | narrowed |
| M-08 | Blocking (Decision) | When Escape makes the client write its own interrupt notice, the sender stops and never types the resume line | Task 2, Task 5 | reviewer-1:F3, invariant-probe:INV-006 | confirmed |
| M-09 | Blocking (Safety) | An open question outside the part of the log that was read counts as no question | Task 3, Task 4 | reviewer-1:F4 | confirmed |
| M-10 | Blocking (Safety) | The clearing step deletes text that was never compared with the old request | Task 2, Task 5 | reviewer-1:F9, invariant-probe:INV-005 | narrowed |
| M-11 | Blocking (Safety) | The clearing keys are also sent to an empty box, and an Escape inside them is not counted | Task 1, Task 2, Task 5 | reviewer-1:F10 | confirmed |
| M-12 | Blocking (Safety) | When the resume line and Enter are two commands, nothing is checked between them | Task 2, Task 5, Task 6 | reviewer-2:F2 | narrowed |
| M-13 | Blocking (Safety) | Helper activity is read once at the scan, can miss helpers, and does not see a silent one | Task 3, Task 5, Task 9 | debate:A-001, invariant-probe:INV-007, invariant-probe:INV-008 | narrowed |
| M-14 | Blocking (Decision) | The time check before the first Escape leaves out the log reads | Task 5, Task 6 | debate:A-002, invariant-probe:INV-001 | confirmed |
| M-15 | Blocking (Safety) | One switch can turn the sender on for every project of a workspace | Task 6, Task 9 | debate:A-003 | confirmed |
| M-16 | Blocking (Safety) | The screen check does not prove that the client on the screen is the stuck one | Task 2, Task 3, Task 5 | invariant-probe:INV-002, invariant-probe:INV-009 | confirmed |
| M-17 | Blocking (Decision) | Task 2 proves the clearing on a box the sender will never meet | Task 2 | invariant-probe:INV-003, invariant-probe:INV-004 | confirmed |
| M-18 | Blocking (Decision) | Two lines of Task 7 contradict each other on a missing outcome record | Task 7 | reviewer-1:F12 | confirmed |
| M-19 | Blocking (Decision) | With the switch off, a failed first check still sends a message | Task 5, Task 6, Task 7 | reviewer-1:F14 | confirmed |
| M-20 | Medium | Two sessions that always fail the first check can keep a third from being tried | Task 4, Task 6 | invariant-probe:INV-010 | confirmed |
| M-21 | Medium | One look after two seconds decides whether a session counts as resumed | Task 2, Task 5 | invariant-probe:INV-012 | confirmed |
| M-22 | Medium | Two limits on which sessions can be helped are missing from the printed limits | Task 7, Task 9 | reviewer-1:F11, invariant-probe:INV-013 | narrowed |
| M-23 | Note | "Not sent" is called not final, while the spec lists it among the final outcomes | Task 7 | reviewer-1:F15 | confirmed |

Short names: "Plan:N" is line N of `.dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md`. "Spec:N" is line N of `source.md` in the same folder. `sweep/`, `asks/`, `engine/` and `coord_watch/` are folders under `src/superclaude/cli/`. The "sweep" is the read-only scan of all agent sessions. A "tick" is one run of the scheduled engine, every few minutes. The "asks job" passes questions of sessions on to a person, and the "watcher" wakes the coordinator when something changes. The "terminal program" is Orca, which runs the terminals. The "test program" is `tests/skills/api_retry_hang_harness.py`, which starts a real client against a scripted stand-in server. P1 to P9 are the nine parts of the proof rule at Plan:20 to Plan:28. Checks A, B and C are the three checks of Task 5: before the first key, after an Escape, and after the resume line. `local-log-measurement.txt` is in the folder `adversarial/` beside this file.

### M-01: The test session cannot be reached by the terminal program, and its screen can never show the empty prompt

What is wrong: Task 2 must observe, through the terminal program, how unsent text is reported, which keys clear the input box and which form of Escape works. The test program runs its client in a private terminal of its own, so the terminal program has no handle for it. A handle alone would not be enough. The client is started in screen-reader mode, where the prompt is a `$` without a box, while the existing check for an empty prompt (`idle_prompt`) looks for a `❯` between two ruled lines. No kept capture of the test program holds that sign. The plan allows a blocked end, but with this setup a blocked end is the only honest one, and no task contains the step that would make the observations possible.

Grade: Blocking (Missing). The observations the spec requires have no step that makes them possible.

Shown by: Plan:70, Plan:72, Plan:74, Plan:76, Plan:81; Spec:79, Spec:80, Spec:92; `tests/skills/api_retry_hang_harness.py:280`, `tests/skills/api_retry_hang_harness.py:311`; `tests/skills/fixtures/api_retry_hang/PROVENANCE.md:9`; `tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty:30`; `asks/decide_worker.py:239-245`.

Smallest repair: Add a step to Task 2 in which the coordinator starts the same throwaway client, against the same stand-in server, in a terminal of the terminal program and without the screen-reader flag, records its handle, and shows that the busy check still works on that screen.

### M-02: The plan uses two opposite rules when the terminal read has no field for unsent text

What is wrong: The terminal program reports typed but unsent text in a field named `draft`. Check A treats a missing field as unknown and stops. After clearing, the plan relies on `idle_prompt`, which treats a missing field as an empty box, and then types. One of the two is wrong. Of the eight kept screen reads only the one with typed text has the field; the reads of an empty box and of a busy session do not. Those reads were trimmed, so they do not prove what the terminal program sends. If it leaves the field out for an empty box, the sender never acts on any session, while the planned test passes because it adds an empty field by hand. If a missing field can also mean "not known", the resume line can be typed into a box that was not shown to be empty. Task 2 asks whether the field is empty when nothing was typed, but the conditions for building the sender do not include the answer.

Grade: Blocking (Safety), open. The last check before typing can pass on unknown evidence. Which case is real was not observed.

Shown by: Plan:72, Plan:81, Plan:156, Plan:159, Plan:169; Spec:73, Spec:80; `asks/decide_worker.py:232`; `tests/asks/fixtures/decide_screen/idle-empty.json:4`; `tests/asks/fixtures/decide_screen/busy-working.json:4`; `tests/asks/fixtures/decide_screen/typed-unsent-text.json:21`; `.dev/tasks/done/TASK-WF-issueSummary-20261224-064144/artifacts/retries/T4/notes.md:3`.

Smallest repair: Let Task 2 save one untrimmed read of a box known to be empty and one of a box known to hold text, make a clear difference between them a condition for building, and use that one rule in the sender at check A, after clearing and in the tests. Do not change `idle_prompt` for its other callers. If the two reads cannot be told apart, the task ends blocked.

### M-03: No published field says whether a session has answered since the last attempt

What is wrong: P8 allows a new attempt on a session only after the assistant has answered since the last one. Task 4 may use published fields only, and the fields that Task 3 publishes do not include the time of a reply. The rule and its test case cannot be built as written. The two times that exist are traps. The sweep's time of the last assistant record also counts the error notices that the client writes itself, and the row's own "last reply" also counts helper logs (logs of background helper agents).

Grade: Blocking (Missing). The input for a required limit is absent.

Shown by: Plan:27, Plan:99, Plan:104, Plan:128, Plan:135; Spec:99; `sweep/models.py:348`; `sweep/probes.py:1376`; `sweep/classify.py:1163`; `tests/skills/api_retry_hang_harness.py:425`.

Smallest repair: Add to Task 3 the time of the session's own last assistant record that is not one of the client's own notices (their model name is `<synthetic>`), with null when unknown, and say that null means "no reply yet". Test three cases: a real reply, only an error notice, and a new run of requests without a reply.

### M-04: The report shows an outcome only while the session is still marked, so a successful recovery never appears

What is wrong: Task 7 adds the outcome as a column of the table of marked sessions. That table drops every row that is no longer marked. The resume line is a user record and ends the marked run, and the sender works after the sweep has run, so "resumed" is never shown. An interrupted session stops writing requests, so its mark ends at most 420 seconds after the last one, and its outcome is shown only by chance. A quiet tick also reuses the last report for up to 1800 seconds. When no coordinator Run (the named work record that messages are sent to) is found, the report is the only place left, and it shows nothing.

Grade: Blocking (Missing). The spec requires that the sweep report shows every final outcome.

Shown by: Plan:182, Plan:215, Plan:222; Spec:85; `sweep/report.py:755`; `sweep/probes.py:1308`; `sweep/classify.py:710`; `sweep/module.py:159`, `sweep/module.py:322`.

Smallest repair: Let the report list the recent final outcomes from the sender's record (for example of the last 24 hours) whether or not the session is still marked, and say that the list can be up to 1800 seconds old. Add a test with an action on one tick and a cleared mark on the next, also without a coordinator Run.

### M-05: The calls that report an outcome are not counted, and the reused lookup keeps its own 30-second limit

What is wrong: The spec asks for a count of every terminal call, the report included. Task 6 counts only the keys and their checks. Task 7 reuses `find_coordinator_run`, the lookup that finds the coordinator's Run. It calls the watcher's own runner with 30 seconds per call and not the sender's 4, and it refuses to start with less than 30 seconds left. It then answers "unreadable", and the plan does not say how that differs from "no Run found", in which case nothing is ever sent. The last check adds a condition: owed messages are sent before the sender acts, so a lookup that keeps failing can use up the sending time of every tick.

Grade: Blocking (Decision). The time limit per call and the quoted seconds do not hold for the path the plan names.

Shown by: Plan:54, Plan:182, Plan:184, Plan:217; Spec:84; `coord_watch/target.py:29`, `coord_watch/target.py:41`, `coord_watch/target.py:68`, `coord_watch/target.py:76`; `engine/orca.py:138`.

Smallest repair: Give the lookup its runner and its time limit as parameters whose defaults leave the watcher and the asks job unchanged. Count the lookup's read of the repository name, each page of the Run list and the send in the seconds file. Say that "unreadable" keeps the message owed, and set a limit on the message work of one tick so that it cannot stop the sending.

### M-06: The rule for taking seconds from two other jobs can pass while both jobs stop working

What is wrong: The sender needs up to 50 seconds and 5 are free, so 41 to 45 seconds must come from the asks job (45 seconds) and the watcher (60 seconds). That leaves them 60 to 64 seconds together. The plan's only floor is twice the longest recorded run time. Both jobs refuse to start a call to the terminal program with less than 30 seconds left. A job that normally takes 5 seconds could be cut to 10 under this rule, and it would then never send again, without an error. The planned tests check the sum of the limits and not whether the two jobs still send. With about 60 seconds for both, an honest result may well be "blocked", and the plan finds that out only after Tasks 1 to 5 are built. That last point is an inference; the run times were not measured here.

Grade: Blocking (Decision). The named rule for a named number does not protect what it is meant to protect.

Shown by: Plan:184, Plan:197; Spec:84; `coord_watch/send.py:41`; `coord_watch/target.py:41`, `coord_watch/target.py:73`; `coord_watch/module.py:150`; `asks/module.py:205`, `asks/module.py:217`, `asks/module.py:441`.

Smallest repair: Add to the rule that each job's limit must still leave 30 seconds at the start of its last call (30 seconds plus the longest recorded time before that call), and add a test per job that it still sends under its new limit. If this cannot be met, the task ends blocked with the numbers.

### M-07: A message that waits in the busy session's queue is neither checked nor observed

What is wrong: A message sent to a busy session is queued. It is not unsent text, and it is not yet a user record, so the proof passes. The log does show it: the client writes an "enqueue" record and later a "dequeue" or "remove" record. Nothing in the plan reads these records, and Task 2 does not observe what Escape does with a queued message. If Escape starts it, a second Escape would interrupt it. If Escape puts it into the input box, the clearing step would delete it. Both are speculation; nobody has observed either.

Grade: Blocking (Safety), open. A person's message could be interrupted or lost.

Shown by: Plan:23, Plan:24, Plan:72, Plan:156, Plan:159; Spec:79; `sweep/probes.py:1140`, `sweep/probes.py:1308`; `asks/decide_worker.py:98`; `local-log-measurement.txt:16-18`.

Smallest repair: Add to P4 that an enqueue record without a later dequeue or remove record means "not proven", with one test, and add a queued message to the observations of Task 2.

### M-08: When Escape makes the client write its own interrupt notice, the sender stops and never types the resume line

What is wrong: Check B reads the log after the Escape and stops on any new user record. The client can answer an Escape with a user record of its own, `[Request interrupted by user]`. The one observed run in which Escape wrote nothing was a hang on the first request of a turn, and Task 2 repeats only that case. In this machine's logs, three interrupts after a tool result, with request records in between, did write the notice; none of them was a proven hang. No condition for building the sender looks at this. The sender could therefore be built and accepted although it stops every session in which the client writes this notice and resumes none of them. "Interrupted, not resumed" is an allowed outcome of one attempt, not an accepted result for a whole class of sessions. The last check adds that excusing the notice as "not a reply" is not enough, because the run tracker that the plan reuses also ends the run on that record.

Grade: Blocking (Decision). The condition for building rests on a case that does not show the behaviour, and a required step (the resume line) is then not reached.

Shown by: Plan:23, Plan:70, Plan:81, Plan:156, Plan:158; Spec:28, Spec:92; `tests/sweep/test_api_retry.py:104`; `tests/skills/api_retry_hang_harness.py:563`, `tests/skills/api_retry_hang_harness.py:648`; `sweep/probes.py:1308`; `local-log-measurement.txt:8-9`.

Smallest repair: Let Task 2 also hang a request that follows a tool result and record what Escape writes. State check B as "no record after the run's first request except this one fixed notice, written after the sender's own Escape", without asking the tracker for a current run, and leave the sweep's tracker as it is. If the case cannot be observed, name it as a limit for the owner.

### M-09: An open question outside the part of the log that was read counts as no question

What is wrong: A session with an open question to a person must not be touched. For a very large log the sweep reads only the end. When that part holds no reply of a person, the sweep itself says that it does not know whether a question is open, and it publishes such rows in a list. The mark looks only at questions it has seen. The plan says the mark and P4 both exclude an open question. That is not true here, because P4 looks only at records after the run's first request and the question is older. The log can still count as "read completely" under the plan's definition. This is rare, because the sweep reads back up to 32 MiB.

Grade: Blocking (Safety). An unknown protected state is treated as "not present", against the plan's own first rule. The code path was checked; no live case was looked for.

Shown by: Plan:19, Plan:25, Plan:103, Plan:109, Plan:128; Spec:37, Spec:83; `sweep/probes.py:151`, `sweep/probes.py:1395`; `sweep/models.py:331`; `sweep/classify.py:730`; `sweep/report.py:1161`, `sweep/report.py:1191`.

Smallest repair: Make every row that is listed in `ask_coverage.unknown_rows` of the sweep output "not a candidate" with a reason of its own, correct the sentence at Plan:109, and add one test.

### M-10: The clearing step deletes text that was never compared with the old request

What is wrong: After the Escape, check B goes on to clearing when "the box-after-Escape state" is shown. The plan does not define this state. Nothing asks whether the text in the box is the old request, so text that a person typed after check A would be deleted. Read as "any unsent text", the state also matches a session that is still busy, because it is tested before the busy check. The last check adds that a plain comparison with the last request in the log can fail in real sessions. A typed slash command and a large paste are stored in another form than they were typed, and after an Escape in the middle of a turn the box may be empty.

Grade: Blocking (Safety), open. A person's text can be lost. How the box looks in these cases was not observed.

Shown by: Plan:73, Plan:158, Plan:159; Spec:28, Spec:79, Spec:80; `sweep/asks.py:48`, `sweep/asks.py:65`; `asks/decide_worker.py:42`.

Smallest repair: Test the busy state first. Then name three states of the box: empty; equal to the session's last request under one written way of comparing; anything else. Clear only in the second state, stop in the third, and settle the first together with M-11. Let Task 2 observe a slash command and a paste, and add a test in which a person's new text is in the box.

### M-11: The clearing keys are also sent to an empty box, and an Escape inside them is not counted

What is wrong: Check B goes on to clearing also when the box is already shown to be empty. Task 2 observes the clearing keys only on a box that holds the old request. What they do on an empty box is unknown; a key that clears text can have another meaning there. The client itself offers "esc again to clear", so a clearing form made of Escapes is a likely choice, and the plan does not say whether such Escapes count against the limit of 2 per incident.

Grade: Blocking (Safety), open. Keys with an unknown effect are sent to a live session.

Shown by: Plan:48, Plan:74, Plan:158, Plan:159, Plan:163; Spec:51, Spec:80; `tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty:30`.

Smallest repair: Let Task 2 send the clearing form to an empty box as well and allow the form only if nothing else happens. Count every Escape inside the form against the limit of 2. If the plan prefers to skip clearing on a box that is shown to be empty, it must say so as an explicit reading of Spec:80, which says that typing without clearing is never allowed.

### M-12: When the resume line and Enter are two commands, nothing is checked between them

What is wrong: The spec asks for a wait and a new read of the log before every key after the first. Task 2 may choose to send the text first and Enter after a pause, which is how the test program does it. Task 5 has one step for both, without a wait or a log read before Enter, and Task 6 counts the second command but not the wait. The sequence then takes 46 seconds and not the 44 that the plan sets as the highest value.

Grade: Blocking (Safety). A key is sent without the check that the spec requires before it.

Shown by: Plan:75, Plan:160, Plan:184; Spec:78; `tests/skills/api_retry_hang_harness.py:349`.

Smallest repair: Describe the two-command form as two recorded steps with a wait of 2 seconds and a log read between them, stop on any new record, add a test for it, and correct the count of seconds.

### M-13: Helper activity is read once at the scan, can miss helpers, and does not see a silent one

What is wrong: An Escape in the parent session also stops its background helpers, so P7 asks that no helper has written since the run began. The plan reads this only from the scan. Before the first key it reads the parent's log and the screen again, but not the helper logs, which are in a subfolder that the check of the log folder does not list. A helper that writes in between is not seen. The value to publish is not pinned down either. The sweep already holds a "newest helper write" time that leaves out the helpers of workflows and is empty when the listing fails, and an empty time passes the rule. The last check adds that a helper that runs one long command writes nothing meanwhile, so the sentence at Plan:255 that a parent with a helper at work is not touched is not true for it.

Grade: Blocking (Safety), open. The work of a running helper can be lost. No live case was observed.

Shown by: Plan:26, Plan:105, Plan:128, Plan:156, Plan:255; Spec:32, Spec:87; `sweep/probes.py:1480`, `sweep/probes.py:1489`, `sweep/probes.py:1492`, `sweep/probes.py:1525`, `sweep/probes.py:1555`, `sweep/probes.py:1686`.

Smallest repair: List the helper logs again in check A, workflow folders included, and stop on a write after the run's first request or on a failed listing. Name in Task 3 the listing that includes the workflow folders as the source, and test a late write in such a folder only. For a silent helper, either refuse when a helper log ends in a tool call without a result, or correct Plan:255 and tell the owner about this limit.

### M-14: The time check before the first Escape leaves out the log reads

What is wrong: The spec allows the first Escape only when the time left covers the whole sequence. The plan's check covers the terminal calls and the waits, 44 seconds, and not the log reads between them, although one read can go back 32 MiB. A sender that starts with exactly 44 seconds takes the time for its reads from its last calls, and those are the resume line and its check. The last check adds that the obvious repair alone would stop all sending. The job's limit is those 44 seconds plus 6 for file reads. If the check asks for all 50 of 50 seconds, it can never pass, because some time is always gone by then.

Grade: Blocking (Decision). The named start condition does not do what the spec asks for.

Shown by: Plan:155, Plan:184, Plan:186; Spec:81; `engine/contract.py:105`; `engine/worker.py:150`; `sweep/probes.py:151`.

Smallest repair: Let the start condition cover the calls, the waits and a stated time for the log reads, set the job's limit above it by a stated margin, take the added seconds under the rule of M-06 or end blocked, and add a test that starts the job with its real limit and reaches the Escape.

### M-15: One switch can turn the sender on for every project of a workspace

What is wrong: The switch is one environment variable. The engine can serve all projects of a folder from one start, and it gives every project's worker the same environment. Each project's main checkout passes the rule that only the main checkout sends. An approval for one supervised run in one project could therefore switch the keys on in all of them. Today the documented workspace line runs only the sweep, so nothing is switched on by this now. Whether the owner's "For all sessions" is meant to cover other projects is not recorded in the plan or the spec.

Grade: Blocking (Safety), open. Keys could be sent outside the scope that was approved.

Shown by: Plan:188, Plan:190, Plan:257; Spec:11, Spec:54; `engine/workspace.py:289`, `engine/workspace.py:299`; `engine/worker.py:401`; `docs/developer-guide/sweep-engine-runbook.md:109`.

Smallest repair: Say in Task 6 which projects the switch covers. The smallest form is a variable that holds the absolute path of the one main checkout where sending is on, tested with two projects in one workspace.

### M-16: The screen check does not prove that the client on the screen is the stuck one

What is wrong: The busy check was written for a stream of raw terminal bytes, in which the last status line is the newest. The plan gives it a picture of the whole screen, and it then accepts a busy status line anywhere on it. If a client was killed while busy, its old status line can stand above a shell prompt. The log has no new record, so the other checks pass until the newest request is 420 seconds old, and Escape goes to whatever runs there. The existing empty-prompt check names a case of this kind (a box left over above a shell prompt) and looks only at the last lines. A second gap is similar: the record that ties a terminal to a session is written by the session's own start and prompt hooks. If another program is started later in the same terminal without those hooks, the record still names the old session. Neither case was observed. This was not debated.

Grade: Blocking (Safety), open. A key can reach something that is not the proven session.

Shown by: Plan:24, Plan:109, Plan:151, Plan:156; `tests/skills/api_retry_hang_harness.py:443`, `tests/skills/api_retry_hang_harness.py:446`; `asks/decide_worker.py:47`, `asks/decide_worker.py:227`; `src/superclaude/skills/ccsession-tag/hooks/session-name.sh:189`.

Smallest repair: In the function that reads screen lines, look only at the last line that is not empty and require that it starts like a status line of the client. Add a test with the kept busy screen followed by a shell prompt. For the second gap, let Task 2 find out whether the terminal program can name the running program, else name the gap as a limit for the owner.

### M-17: Task 2 proves the clearing on a box the sender will never meet

What is wrong: The first observation types text into the busy session without sending it. The same run then presses Escape and records what is in the box and how it is cleared. The sender, however, presses Escape only when the box is empty. Whether the client puts the old request back in the same way when the box already holds text was not observed. The request in the test is also one short line, while real requests often have many lines or are pasted. A key that clears one line may leave the others. The conditions for building could then be met, and on real sessions the sender would press Escape, fail the check for an empty box and leave the session interrupted. This was not debated.

Grade: Blocking (Decision). The conditions for building rest on a state that is not the one the sender uses.

Shown by: Plan:72, Plan:73, Plan:74, Plan:81, Plan:156; `tests/skills/api_retry_hang_harness.py:563`.

Smallest repair: Observe the unsent text in a run of its own. For the Escape and the clearing, use a box that is shown to be empty before the Escape, with one request of several lines and one that is large enough to count as a paste, and require that the clearing form empties the box in both.

### M-18: Two lines of Task 7 contradict each other on a missing outcome record

What is wrong: The task text says that a missing or unreadable record file gives an empty column and one explaining line. The acceptance check says that with no file the section is otherwise byte-identical to today's, and that only an unreadable file gives the line. No program meets both. The check also cannot pass as worded, because the same task adds new sentences to that section. The first card's original claim, that a report made in a worktree should say why its column is empty, was given up in the debate, because no spec line asks for outcomes across checkouts.

Grade: Blocking (Decision). An acceptance check must change.

Shown by: Plan:215, Plan:222.

Smallest repair: Say in both places that a missing file is normal and gives an empty column without a line, that an unreadable file gives the line, and that the test compares everything except the new column and the new sentences.

### M-19: With the switch off, a failed first check still sends a message

What is wrong: With the switch off, Task 5 still runs check A and records the clause that failed. Task 7 sends one message to the coordinator for the first such entry. Task 6 says that with the switch off the job starts no send command and records at most `would_act` (the note that it would have acted). The plan ends with the sender off, so this conflict concerns the state in which the job will really run.

Grade: Blocking (Decision). A required behaviour and an acceptance check exclude each other.

Shown by: Plan:163, Plan:198, Plan:203, Plan:213, Plan:223.

Smallest repair: Say in Tasks 5, 6 and 7 that with the switch off the job writes its record and sends nothing at all, neither keys nor messages, and add a test with a failing check A while the switch is off.

### M-20: Two sessions that always fail the first check can keep a third from being tried

What is wrong: A session whose check failed goes behind the others, but only for one tick. With two older sessions that always fail, the first is tried on one tick, the second on the next, then the first again. A third session that could be helped is never tried. The planned test with two sessions passes all the same. This was not debated.

Grade: Medium. The spec's own ordering rule is met; the gap is in its effect.

Shown by: Plan:128, Plan:130, Plan:138, Plan:182; Spec:96.

Smallest repair: Order the candidates by the time of their last failed check, never failed first, and test it with three sessions.

### M-21: One look after two seconds decides whether a session counts as resumed

What is wrong: Check C reads the log once, 2 seconds after the resume line. If the record is written later, a session that is working again is reported as interrupted and not resumed. The observations come from a client in a minimal mode, and real sessions can run extra programs at each prompt. Whether these delay the record was not checked. This was not debated.

Grade: Medium. The report can be wrong; no key depends on it.

Shown by: Plan:161, Plan:163; Spec:92; `tests/skills/api_retry_hang_harness.py:280`.

Smallest repair: Look for the record several times up to a stated limit inside the counted seconds, and let Task 2 record how long it takes in a normal session.

### M-22: Two limits on which sessions can be helped are missing from the printed limits

What is wrong: The sender never acts when another session in the same log folder has written since the run began, for example a coordinator and a person in one checkout. The rule is binding and is part of the proof rule, but the lists of limits for the report, the documents and the owner do not say what it means in practice. A session in manual permission mode is also never helped, because its status line does not hold the words that the busy check looks for. No task says so.

Grade: Medium. The stop is on the safe side; the owner is not told how often it can apply.

Shown by: Plan:24, Plan:215, Plan:255, Plan:259; Spec:90; `tests/skills/api_retry_hang_harness.py:36`; `tests/asks/fixtures/decide_screen/typed-unsent-text.json:19`.

Smallest repair: Add one sentence for each limit to the list of Task 9, to the report limits of Task 7 and to the note for the coordinator.

### M-23: "Not sent" is called not final, while the spec lists it among the final outcomes

What is wrong: The spec names "not sent, with the failed clause" as a final outcome. The plan calls it not final, because the same incident can be tried again on a later tick. It is still recorded, shown and reported once, so only the word differs.

Grade: Note. Wording only.

Shown by: Plan:213; Spec:85, Spec:96.

Smallest repair: Say that "not sent" is a recorded outcome after which the incident can still be tried again.

### Corrections from the evidence check

- **M-07**: Supported: a queued message passes the proof, nothing reads the queue records, and Task 2 does not observe it (Plan:23, Plan:72; `local-log-measurement.txt:16-18`). The statement "if Escape starts it, a second Escape would interrupt it" holds only if the started message writes no user record within 2 seconds, because Plan:158 reads the log again before a second Escape.
- **M-10**: Supported: the plan names the box state after Escape only by pointing at the observation of the old request text (Plan:73, Plan:158). It gives no rule for recognising or comparing it, so text typed after the first check is not excluded before clearing. "The plan does not define this state" is too strong.
- **M-12**: Supported: Task 5 reads no log between the text and Enter (Plan:160), against Spec:78, and Plan:184 counts both commands but no wait for that gap. "Without a wait" is too strong: Plan:75 makes the pause part of the two-command way.
- **M-13**: Supported: helper logs are read only at the scan, the existing newest-write time skips workflow helpers (`sweep/probes.py:1480-1492` against `:1525` and `:1555`), and a silent helper is not seen. The statement that an empty time passes the rule after a failed listing is dropped: Plan:128 requires a complete helper list and Plan:105 makes it incomplete on a listing error.
- **M-22**: Supported: the other-session-log limit (Plan:24) is missing from the limit lists at Plan:215, Plan:255 and Plan:259. That a busy manual-mode session is never helped is an inference; no busy manual-mode screen is cited.
- **M-02 (note)**: The cited retry note says only that the kept screen reads were cut to the last 14 rows; it does not show that a field was removed. What the terminal program sends for an empty box stays unobserved.
- **M-06 (note)**: "Without an error" means no failure; the tick would still show as degraded with a reason.

### Dropped in the merge

- Reviewer 2, F7 (two obligations have no row of their own in the coverage matrix). The statement is true, but it is about the record of the review run and not about the plan. The reviewer says so and finds both obligations covered.

No other card finding was dropped as a whole. These parts of kept findings were given up: reviewer 2's repair "require an explicitly empty string" (see M-02), reviewer 2's rejection of the finding about the seconds (see M-06), reviewer 1's certainty that no sender will be built (see M-01), and reviewer 1's claim about reports made in a worktree (see M-18).

## Not checked

- What the client really does when Escape reaches a session with a queued message (M-07), a session partway through a turn (M-08) or a parent session with helpers at work (M-13), and what the terminal program reports for an empty input box (M-02).
- The recorded run times of the asks job and the watcher (M-06).
- The task matches and ratios of the inferred rows beyond the quotes.
- No test was run and no session was started by this review.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 231` = 0.00

## Recommendations

Each recommendation is the smallest repair of one blocking finding, taken from the "Smallest repair" line of the finding above.

### Recommendation R-001: repair M-01

- **File:** the plan, Task 2
- **Change:** Add a step to Task 2 in which the coordinator starts the same throwaway client, against the same stand-in server, in a terminal of the terminal program and without the screen-reader flag, records its handle, and shows that the busy check still works on that screen.
- **Verifier:** the next review finds no open M-01.
- **Linked finding(s):** M-01
- **Priority:** P0

### Recommendation R-002: repair M-02

- **File:** the plan, Task 2, Task 5
- **Change:** Let Task 2 save one untrimmed read of a box known to be empty and one of a box known to hold text, make a clear difference between them a condition for building, and use that one rule in the sender at check A, after clearing and in the tests. Do not change `idle_prompt` for its other callers. If the two reads cannot be told apart, the task ends blocked.
- **Verifier:** the next review finds no open M-02.
- **Linked finding(s):** M-02
- **Priority:** P0

### Recommendation R-003: repair M-03

- **File:** the plan, Task 3, Task 4
- **Change:** Add to Task 3 the time of the session's own last assistant record that is not one of the client's own notices (their model name is `<synthetic>`), with null when unknown, and say that null means "no reply yet". Test three cases: a real reply, only an error notice, and a new run of requests without a reply.
- **Verifier:** the next review finds no open M-03.
- **Linked finding(s):** M-03
- **Priority:** P0

### Recommendation R-004: repair M-04

- **File:** the plan, Task 7
- **Change:** Let the report list the recent final outcomes from the sender's record (for example of the last 24 hours) whether or not the session is still marked, and say that the list can be up to 1800 seconds old. Add a test with an action on one tick and a cleared mark on the next, also without a coordinator Run.
- **Verifier:** the next review finds no open M-04.
- **Linked finding(s):** M-04
- **Priority:** P0

### Recommendation R-005: repair M-05

- **File:** the plan, Task 1, Task 6, Task 7
- **Change:** Give the lookup its runner and its time limit as parameters whose defaults leave the watcher and the asks job unchanged. Count the lookup's read of the repository name, each page of the Run list and the send in the seconds file. Say that "unreadable" keeps the message owed, and set a limit on the message work of one tick so that it cannot stop the sending.
- **Verifier:** the next review finds no open M-05.
- **Linked finding(s):** M-05
- **Priority:** P0

### Recommendation R-006: repair M-06

- **File:** the plan, Task 6
- **Change:** Add to the rule that each job's limit must still leave 30 seconds at the start of its last call (30 seconds plus the longest recorded time before that call), and add a test per job that it still sends under its new limit. If this cannot be met, the task ends blocked with the numbers.
- **Verifier:** the next review finds no open M-06.
- **Linked finding(s):** M-06
- **Priority:** P0

### Recommendation R-007: repair M-07

- **File:** the plan, Task 2, Task 5
- **Change:** Add to P4 that an enqueue record without a later dequeue or remove record means "not proven", with one test, and add a queued message to the observations of Task 2.
- **Verifier:** the next review finds no open M-07.
- **Linked finding(s):** M-07
- **Priority:** P0

### Recommendation R-008: repair M-08

- **File:** the plan, Task 2, Task 5
- **Change:** Let Task 2 also hang a request that follows a tool result and record what Escape writes. State check B as "no record after the run's first request except this one fixed notice, written after the sender's own Escape", without asking the tracker for a current run, and leave the sweep's tracker as it is. If the case cannot be observed, name it as a limit for the owner.
- **Verifier:** the next review finds no open M-08.
- **Linked finding(s):** M-08
- **Priority:** P0

### Recommendation R-009: repair M-09

- **File:** the plan, Task 3, Task 4
- **Change:** Make every row that is listed in `ask_coverage.unknown_rows` of the sweep output "not a candidate" with a reason of its own, correct the sentence at Plan:109, and add one test.
- **Verifier:** the next review finds no open M-09.
- **Linked finding(s):** M-09
- **Priority:** P0

### Recommendation R-010: repair M-10

- **File:** the plan, Task 2, Task 5
- **Change:** Test the busy state first. Then name three states of the box: empty; equal to the session's last request under one written way of comparing; anything else. Clear only in the second state, stop in the third, and settle the first together with M-11. Let Task 2 observe a slash command and a paste, and add a test in which a person's new text is in the box.
- **Verifier:** the next review finds no open M-10.
- **Linked finding(s):** M-10
- **Priority:** P0

### Recommendation R-011: repair M-11

- **File:** the plan, Task 1, Task 2, Task 5
- **Change:** Let Task 2 send the clearing form to an empty box as well and allow the form only if nothing else happens. Count every Escape inside the form against the limit of 2. If the plan prefers to skip clearing on a box that is shown to be empty, it must say so as an explicit reading of Spec:80, which says that typing without clearing is never allowed.
- **Verifier:** the next review finds no open M-11.
- **Linked finding(s):** M-11
- **Priority:** P0

### Recommendation R-012: repair M-12

- **File:** the plan, Task 2, Task 5, Task 6
- **Change:** Describe the two-command form as two recorded steps with a wait of 2 seconds and a log read between them, stop on any new record, add a test for it, and correct the count of seconds.
- **Verifier:** the next review finds no open M-12.
- **Linked finding(s):** M-12
- **Priority:** P0

### Recommendation R-013: repair M-13

- **File:** the plan, Task 3, Task 5, Task 9
- **Change:** List the helper logs again in check A, workflow folders included, and stop on a write after the run's first request or on a failed listing. Name in Task 3 the listing that includes the workflow folders as the source, and test a late write in such a folder only. For a silent helper, either refuse when a helper log ends in a tool call without a result, or correct Plan:255 and tell the owner about this limit.
- **Verifier:** the next review finds no open M-13.
- **Linked finding(s):** M-13
- **Priority:** P0

### Recommendation R-014: repair M-14

- **File:** the plan, Task 5, Task 6
- **Change:** Let the start condition cover the calls, the waits and a stated time for the log reads, set the job's limit above it by a stated margin, take the added seconds under the rule of M-06 or end blocked, and add a test that starts the job with its real limit and reaches the Escape.
- **Verifier:** the next review finds no open M-14.
- **Linked finding(s):** M-14
- **Priority:** P0

### Recommendation R-015: repair M-15

- **File:** the plan, Task 6, Task 9
- **Change:** Say in Task 6 which projects the switch covers. The smallest form is a variable that holds the absolute path of the one main checkout where sending is on, tested with two projects in one workspace.
- **Verifier:** the next review finds no open M-15.
- **Linked finding(s):** M-15
- **Priority:** P0

### Recommendation R-016: repair M-16

- **File:** the plan, Task 2, Task 3, Task 5
- **Change:** In the function that reads screen lines, look only at the last line that is not empty and require that it starts like a status line of the client. Add a test with the kept busy screen followed by a shell prompt. For the second gap, let Task 2 find out whether the terminal program can name the running program, else name the gap as a limit for the owner.
- **Verifier:** the next review finds no open M-16.
- **Linked finding(s):** M-16
- **Priority:** P0

### Recommendation R-017: repair M-17

- **File:** the plan, Task 2
- **Change:** Observe the unsent text in a run of its own. For the Escape and the clearing, use a box that is shown to be empty before the Escape, with one request of several lines and one that is large enough to count as a paste, and require that the clearing form empties the box in both.
- **Verifier:** the next review finds no open M-17.
- **Linked finding(s):** M-17
- **Priority:** P0

### Recommendation R-018: repair M-18

- **File:** the plan, Task 7
- **Change:** Say in both places that a missing file is normal and gives an empty column without a line, that an unreadable file gives the line, and that the test compares everything except the new column and the new sentences.
- **Verifier:** the next review finds no open M-18.
- **Linked finding(s):** M-18
- **Priority:** P0

### Recommendation R-019: repair M-19

- **File:** the plan, Task 5, Task 6, Task 7
- **Change:** Say in Tasks 5, 6 and 7 that with the switch off the job writes its record and sends nothing at all, neither keys nor messages, and add a test with a failing check A while the switch is off.
- **Verifier:** the next review finds no open M-19.
- **Linked finding(s):** M-19
- **Priority:** P0

## Findings block

```findings-merged
{"id": "M-01", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Missing)", "class": "missing-requirement", "plan_tasks": ["Task 2"], "sources": ["reviewer-1:F1", "reviewer-2:F6"], "title": "The test session cannot be reached by the terminal program, and its screen can never show the empty prompt", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:70", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:72", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:74", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:76", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:81", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:79", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:80", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:92", "tests/skills/api_retry_hang_harness.py:280", "tests/skills/api_retry_hang_harness.py:311", "tests/skills/fixtures/api_retry_hang/PROVENANCE.md:9", "tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty:30", "src/superclaude/cli/asks/decide_worker.py:239"]}
{"id": "M-02", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 2", "Task 5"], "sources": ["reviewer-1:F5", "reviewer-2:F1"], "title": "The plan uses two opposite rules when the terminal read has no field for unsent text", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:72", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:81", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:159", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:169", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:73", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:80", "src/superclaude/cli/asks/decide_worker.py:232", "tests/asks/fixtures/decide_screen/idle-empty.json:4", "tests/asks/fixtures/decide_screen/busy-working.json:4", "tests/asks/fixtures/decide_screen/typed-unsent-text.json:21", ".dev/tasks/done/TASK-WF-issueSummary-20261224-064144/artifacts/retries/T4/notes.md:3"]}
{"id": "M-03", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Missing)", "class": "missing-requirement", "plan_tasks": ["Task 3", "Task 4"], "sources": ["reviewer-1:F7", "reviewer-2:F3"], "title": "No published field says whether a session has answered since the last attempt", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:27", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:99", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:104", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:128", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:135", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:99", "src/superclaude/cli/sweep/models.py:348", "src/superclaude/cli/sweep/probes.py:1376", "src/superclaude/cli/sweep/classify.py:1163", "tests/skills/api_retry_hang_harness.py:425"]}
{"id": "M-04", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Missing)", "class": "missing-requirement", "plan_tasks": ["Task 7"], "sources": ["reviewer-1:F8", "reviewer-2:F4"], "title": "The report shows an outcome only while the session is still marked, so a successful recovery never appears", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:182", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:215", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:222", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:85", "src/superclaude/cli/sweep/report.py:755", "src/superclaude/cli/sweep/probes.py:1308", "src/superclaude/cli/sweep/classify.py:710", "src/superclaude/cli/sweep/module.py:159", "src/superclaude/cli/sweep/module.py:322"]}
{"id": "M-05", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Decision)", "class": "contradiction", "plan_tasks": ["Task 1", "Task 6", "Task 7"], "sources": ["reviewer-1:F13", "reviewer-2:F5", "invariant-probe:INV-011"], "title": "The calls that report an outcome are not counted, and the reused lookup keeps its own 30-second limit", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:54", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:182", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:184", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:217", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:84", "src/superclaude/cli/coord_watch/target.py:29", "src/superclaude/cli/coord_watch/target.py:41", "src/superclaude/cli/coord_watch/target.py:68", "src/superclaude/cli/coord_watch/target.py:76", "src/superclaude/cli/engine/orca.py:138"]}
{"id": "M-06", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Decision)", "class": "other", "plan_tasks": ["Task 6"], "sources": ["reviewer-1:F6"], "title": "The rule for taking seconds from two other jobs can pass while both jobs stop working", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:184", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:197", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:84", "src/superclaude/cli/coord_watch/send.py:41", "src/superclaude/cli/coord_watch/target.py:41", "src/superclaude/cli/coord_watch/target.py:73", "src/superclaude/cli/coord_watch/module.py:150", "src/superclaude/cli/asks/module.py:205", "src/superclaude/cli/asks/module.py:217", "src/superclaude/cli/asks/module.py:441"]}
{"id": "M-07", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "data-loss", "plan_tasks": ["Task 2", "Task 5"], "sources": ["reviewer-1:F2"], "title": "A message that waits in the busy session's queue is neither checked nor observed", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:23", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:24", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:72", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:159", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:79", "src/superclaude/cli/sweep/probes.py:1140", "src/superclaude/cli/sweep/probes.py:1308", "src/superclaude/cli/asks/decide_worker.py:98", ".dev/reflect/pre-issue1264-20261226231901/adversarial/adversarial/local-log-measurement.txt:16"]}
{"id": "M-08", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Decision)", "class": "other", "plan_tasks": ["Task 2", "Task 5"], "sources": ["reviewer-1:F3", "invariant-probe:INV-006"], "title": "When Escape makes the client write its own interrupt notice, the sender stops and never types the resume line", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:23", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:70", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:81", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:158", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:28", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:92", "tests/sweep/test_api_retry.py:104", "tests/skills/api_retry_hang_harness.py:563", "tests/skills/api_retry_hang_harness.py:648", "src/superclaude/cli/sweep/probes.py:1308", ".dev/reflect/pre-issue1264-20261226231901/adversarial/adversarial/local-log-measurement.txt:8"]}
{"id": "M-09", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 3", "Task 4"], "sources": ["reviewer-1:F4"], "title": "An open question outside the part of the log that was read counts as no question", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:19", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:25", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:103", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:109", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:128", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:37", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:83", "src/superclaude/cli/sweep/probes.py:151", "src/superclaude/cli/sweep/probes.py:1395", "src/superclaude/cli/sweep/models.py:331", "src/superclaude/cli/sweep/classify.py:730", "src/superclaude/cli/sweep/report.py:1161", "src/superclaude/cli/sweep/report.py:1191"]}
{"id": "M-10", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "data-loss", "plan_tasks": ["Task 2", "Task 5"], "sources": ["reviewer-1:F9", "invariant-probe:INV-005"], "title": "The clearing step deletes text that was never compared with the old request", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:73", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:158", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:159", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:28", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:79", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:80", "src/superclaude/cli/sweep/asks.py:48", "src/superclaude/cli/sweep/asks.py:65", "src/superclaude/cli/asks/decide_worker.py:42"]}
{"id": "M-11", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 1", "Task 2", "Task 5"], "sources": ["reviewer-1:F10"], "title": "The clearing keys are also sent to an empty box, and an Escape inside them is not counted", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:48", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:74", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:158", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:159", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:163", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:51", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:80", "tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty:30"]}
{"id": "M-12", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 2", "Task 5", "Task 6"], "sources": ["reviewer-2:F2"], "title": "When the resume line and Enter are two commands, nothing is checked between them", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:75", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:160", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:184", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:78", "tests/skills/api_retry_hang_harness.py:349"]}
{"id": "M-13", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "data-loss", "plan_tasks": ["Task 3", "Task 5", "Task 9"], "sources": ["debate:A-001", "invariant-probe:INV-007", "invariant-probe:INV-008"], "title": "Helper activity is read once at the scan, can miss helpers, and does not see a silent one", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:26", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:105", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:128", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:255", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:32", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:87", "src/superclaude/cli/sweep/probes.py:1480", "src/superclaude/cli/sweep/probes.py:1489", "src/superclaude/cli/sweep/probes.py:1492", "src/superclaude/cli/sweep/probes.py:1525", "src/superclaude/cli/sweep/probes.py:1555", "src/superclaude/cli/sweep/probes.py:1686"]}
{"id": "M-14", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Decision)", "class": "other", "plan_tasks": ["Task 5", "Task 6"], "sources": ["debate:A-002", "invariant-probe:INV-001"], "title": "The time check before the first Escape leaves out the log reads", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:155", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:184", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:186", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:81", "src/superclaude/cli/engine/contract.py:105", "src/superclaude/cli/engine/worker.py:150", "src/superclaude/cli/sweep/probes.py:151"]}
{"id": "M-15", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 6", "Task 9"], "sources": ["debate:A-003"], "title": "One switch can turn the sender on for every project of a workspace", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:188", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:190", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:257", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:11", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:54", "src/superclaude/cli/engine/workspace.py:289", "src/superclaude/cli/engine/workspace.py:299", "src/superclaude/cli/engine/worker.py:401", "docs/developer-guide/sweep-engine-runbook.md:109"]}
{"id": "M-16", "severity": "CRITICAL", "blocking": true, "grade": "Blocking (Safety)", "class": "safety", "plan_tasks": ["Task 2", "Task 3", "Task 5"], "sources": ["invariant-probe:INV-002", "invariant-probe:INV-009"], "title": "The screen check does not prove that the client on the screen is the stuck one", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:24", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:109", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:151", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", "tests/skills/api_retry_hang_harness.py:443", "tests/skills/api_retry_hang_harness.py:446", "src/superclaude/cli/asks/decide_worker.py:47", "src/superclaude/cli/asks/decide_worker.py:227", "src/superclaude/skills/ccsession-tag/hooks/session-name.sh:189"]}
{"id": "M-17", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Decision)", "class": "other", "plan_tasks": ["Task 2"], "sources": ["invariant-probe:INV-003", "invariant-probe:INV-004"], "title": "Task 2 proves the clearing on a box the sender will never meet", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:72", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:73", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:74", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:81", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:156", "tests/skills/api_retry_hang_harness.py:563"]}
{"id": "M-18", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Decision)", "class": "contradiction", "plan_tasks": ["Task 7"], "sources": ["reviewer-1:F12"], "title": "Two lines of Task 7 contradict each other on a missing outcome record", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:215", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:222"]}
{"id": "M-19", "severity": "MAJOR", "blocking": true, "grade": "Blocking (Decision)", "class": "contradiction", "plan_tasks": ["Task 5", "Task 6", "Task 7"], "sources": ["reviewer-1:F14"], "title": "With the switch off, a failed first check still sends a message", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:163", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:198", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:203", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:213", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:223"]}
{"id": "M-20", "severity": "MINOR", "blocking": false, "grade": "Medium", "class": "other", "plan_tasks": ["Task 4", "Task 6"], "sources": ["invariant-probe:INV-010"], "title": "Two sessions that always fail the first check can keep a third from being tried", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:128", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:130", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:138", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:182", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:96"]}
{"id": "M-21", "severity": "MINOR", "blocking": false, "grade": "Medium", "class": "other", "plan_tasks": ["Task 2", "Task 5"], "sources": ["invariant-probe:INV-012"], "title": "One look after two seconds decides whether a session counts as resumed", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:161", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:163", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:92", "tests/skills/api_retry_hang_harness.py:280"]}
{"id": "M-22", "severity": "MINOR", "blocking": false, "grade": "Medium", "class": "other", "plan_tasks": ["Task 7", "Task 9"], "sources": ["reviewer-1:F11", "invariant-probe:INV-013"], "title": "Two limits on which sessions can be helped are missing from the printed limits", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:24", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:215", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:255", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:259", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:90", "tests/skills/api_retry_hang_harness.py:36", "tests/asks/fixtures/decide_screen/typed-unsent-text.json:19"]}
{"id": "M-23", "severity": "MINOR", "blocking": false, "grade": "Note", "class": "contradiction", "plan_tasks": ["Task 7"], "sources": ["reviewer-1:F15"], "title": "\"Not sent\" is called not final, while the spec lists it among the final outcomes", "citations": [".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md:213", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:85", ".dev/tasks/to-do/TASK-WF-planInput4-20261226-231200/source.md:96"]}
```
