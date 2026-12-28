review: 3 of 4

In short: all 19 earlier blocking findings are resolved in the text, no new blocking finding was found, and 8 Medium weaknesses are listed for follow-up. The one the owner should hear before building is R3-7: the sender will very likely not fit the scheduled run's 240-second limit.

Short names used below. All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1264/`.
- **Plan** is the revised plan, `.dev/tasks/to-do/TASK-WF-planInput4-20261227-001722/TASK-WF-planInput4-20261227-001722.md`.
- **Old** is the earlier plan, `.dev/tasks/archive/TASK-WF-planInput4-20261226-231200/TASK-WF-planInput4-20261226-231200.md`.
- **Spec** is `.dev/tasks/to-do/TASK-WF-planInput4-20261227-001722/source.md`.
- `probes.py`, `decide_worker.py` and `target.py` are `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/asks/decide_worker.py` and `src/superclaude/cli/coord_watch/target.py`.

## Evidence block

Changed sentences only, cut with "...". The number is the line in Old (BEFORE) or Plan (AFTER).

```text
Header
BEFORE (baseline)
6    slug: TASK-WF-planInput4-20261226-231200
AFTER (candidate)
6    slug: TASK-WF-planInput4-20261227-001722

Constraints
BEFORE (baseline)
23   ...and the run is still the current one.
26   ...No helper log of the session was written after the run's first request.
27   ...not followed in its log by an `assistant` record.
AFTER (candidate)
23   ...A message still queued (...) means not proven (M-07). After the sender's own Escape one record is excepted: ...the run is then not asked to be current (M-08).
26   ...no helper log, whatever its age, may end in a tool call without a result, because ...
27   ...a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).

Task 2
BEFORE (baseline)
72   ...before the Escape, text is typed into the busy session without Enter...
73   ...(the old request text of fact 3).
74   ...(an empty, idle prompt), and with which sequence.
76   - O5, Escape form: the harness sends the Escape byte itself...
81   ...reports unsent text while the session is busy (O1); a clearing sequence...
85   ...gives O1 to O6 with...
AFTER (candidate)
72   ...in a run of its own with no Escape (M-17)... write down as one rule what in a read proves the box empty (M-02).
73   ...after a slash command and after a large paste... a form that does not match is stopped there and Task 9 names it as a limit (M-10).
74   ...is allowed only if nothing else happens there (M-11). O2, O3 and O5 use a box shown to be empty before the Escape...
76   ...the Escape is sent with the Orca form of Task 1 to the terminal named below (M-01).
78   - O7, queued message: ...record what Escape does with it (M-07).
79   - O8, Escape after a tool result: ...If this cannot be observed, no record is excepted and Task 9 names that limit for the owner (M-08).
80   - O9, running program: ...When one does, check A also requires it to be the client...
82   ...does every read, key and send of the probe on that handle (M-01).
86   ...can be told apart (M-02)... did nothing else on an empty box (M-11)... on a screen read of that terminal (M-01).
90   ...gives O1 to O9 (M-07)...

Task 3
BEFORE (baseline)
105  ...helper logs that the sweep listed, and...
109  ...an open ask is excluded by the mark itself (`retry_of`, line 729) and again by P4;...
AFTER (candidate)
110  - `last_reply_at`: ...null means no reply yet (M-03).
111  ...listed with `_helper_run_logs` (... which includes workflow folders, M-13)...
115  ...a row whose ask coverage is unknown is excluded by Task 4 (M-09);...
121  - Tests show `last_reply_at` set by a real reply, null for a log with only an error notice, and not moved by a new run of requests without a reply (M-03).

Task 4
BEFORE (baseline)
135  ...a session with an earlier attempt and no `assistant` record since...
AFTER (candidate)
135  ...is `not_candidate` with a reason of its own (M-09)... cleared only by a `last_reply_at` later than it (M-03)...
142  ...a row listed in `ask_coverage.unknown_rows` (M-09)... no real reply since (M-03)...

Task 5
BEFORE (baseline)
151  ...joins the screen lines with newlines and calls it.
155  ...at 4 s per call, which is `UNSTICK_STEP_BUDGET_S` of Task 6.
156  ...and `draft` is empty. A missing `draft` key is unknown.
158  If `idle_prompt` or the box-after-Escape state of Task 2's observation O2 is shown, go on to clearing...
159  ...the client's prompt as the last thing on the screen). Anything else ends...
160  - Record the step `resume`, then type the fixed resume line in the way fixed in Task 2.
163  ...`act.py` runs check A, sends nothing and records `would_act` or the failed clause.
169  ...passes check A through the line-joining function...
AFTER (candidate)
158  ...answers from the last line that is not empty only... else the first function reads that line (M-16)...
162  ...its waits and the time for its log reads (M-14)...
163  ...an unreadable log or a failed listing stops the step (M-13)... the box is empty by the rule Task 2 wrote from O1...
165  Test the busy check first... The first two go on to clearing, the third ends with outcome `interrupted_not_resumed` and no key...
166  ...and the empty-box rule of check A must hold (M-02)...
167  ...two recorded steps... any new record ends with `interrupted_not_resumed` and no Enter (M-12).
170  ...when the form would exceed that, it is not sent and the outcome is `interrupted_not_resumed` (M-11)... neither keys nor messages (M-19).
175  ...or holds a message still queued (M-07)...
176  ...that the same screen followed by a shell prompt line does not (M-16)...
178  - ...a person's new text in the box after the Escape sends no clearing key and ends `interrupted_not_resumed` (M-10).
179  - ...each stop at check A with nothing sent (M-13).
180  - ...a record that appears between them stops the step with no Enter (M-12).
181  - It shows the excepted notice written after the Escape does not stop the step, and that the same record before the first Escape... does (M-08).
183  ...counting those inside the clearing form (M-11)...

Task 6
BEFORE (baseline)
182  ...send the messages of Task 7 that are still owed; then, only if the time left covers...
184  ...set `UNSTICK_STEP_BUDGET_S` to it (at most 44). The job's `timeout_s` is that value plus 6...
190  ...is exactly `1` in the engine's process...
203  ...records at most `would_act`; evidence...
AFTER (candidate)
193  ...then, with the time left, send the messages of Task 7 that are still owed, so that message work can never stop the sending (M-05).
195  ...a margin of 6 s for what runs before the sequence (M-14)... a test per lowered job shows it still sends under its new limit (M-06)...
201  ...holds the absolute path of this project's main checkout... (M-15).
209  ...another project's main checkout nothing is sent...
210  - A test starts the job with its real `timeout_s`... and reaches the first Escape (M-14).
215  ...records at most `would_act` or the failed clause, with no message (M-19)...

Task 7
BEFORE (baseline)
215  ...gains one column, "Recovery"...
222  ...with no file the column is empty and the section is otherwise byte-identical to today's...
AFTER (candidate)
227  ...a short list, "Recent recovery outcomes"... up to 1800 s old... A missing file is normal and gives no list and no line...
229  ...An `unreadable` result keeps the message owed (M-05)... an entry written while it is off never owes one (M-19).
233  - ...a lookup that keeps failing does not stop the acting step (M-05).
235  ...with no file the report equals today's apart from the new sentences of the limits... (M-18)...
236  ...With the switch off the same failing check writes its record and sends no message and no key (M-19).

Task 9
BEFORE (baseline)
255  ...a parent with a helper at work is not touched...
AFTER (candidate)
268  ...names the one main checkout that sends (M-15)... (also when that helper died long ago), is not touched...
```

## Prior blocking findings

| Id | What the defect was | Status | Text that decides it |
|---|---|---|---|
| M-01 | The test session could not be reached by the terminal program | resolved | Plan:82 starts the same throwaway client in a real terminal without screen-reader mode. Plan:86 requires a busy reading there. |
| M-02 | Two opposite rules for a missing unsent-text field | resolved | Plan:72 and Plan:86 require one observed empty-box rule, or the task blocks. Plan:163 and Plan:166 use it. |
| M-03 | No published field said whether a session had replied | resolved | Plan:110 adds `last_reply_at`. Plan:135 uses it. Plan:121 tests three cases. |
| M-04 | A successful recovery never showed in the report | resolved | Plan:227 lists 24 hours of outcomes, marked or not. Plan:235 tests a cleared mark. |
| M-05 | Report calls were uncounted and kept a 30-second limit | resolved | Plan:229 gives the lookup its own runner and limit. Plan:193 moves messages after acting. Plan:195 counts them. |
| M-06 | Time could be taken from two jobs until they stopped working | resolved | Plan:195 keeps a 30-second floor at each job's last call, with a test per job. This matches `target.py:39-42`. |
| M-07 | A queued message was not checked or observed | resolved | Plan:23, Plan:78, Plan:175. |
| M-08 | The client's interrupt notice would stop the sender | resolved | Plan:23 and Plan:165 except that one record. Plan:79 observes it or names the limit. See R3-1. |
| M-09 | An unseen open question counted as no question | resolved | Plan:135 refuses listed rows. Row ids are cleaned the same way on both sides (`src/superclaude/cli/sweep/report.py:1174-1179` and `:1327`). |
| M-10 | Clearing deleted text nobody compared | resolved | Plan:165 tests busy first and clears only an empty box or the old request. Plan:178 tests new text. See R3-3. |
| M-11 | Clearing keys reached an empty box and Escapes went uncounted | resolved | Plan:74, Plan:86, Plan:170. See R3-2. |
| M-12 | No check between the resume line and Enter | resolved | Plan:167 and Plan:180. The ceiling is now 46 seconds (Plan:195). |
| M-13 | Helper activity was read once and could be missed | resolved | Plan:26, Plan:111, Plan:163, Plan:179, Plan:268. |
| M-14 | The time check left out the log reads | resolved | Plan:162, Plan:195, Plan:210. |
| M-15 | One switch could turn on every project | resolved | Plan:201 and Plan:209. |
| M-16 | The screen check did not prove which program was there | resolved | Plan:158 reads only the last non-empty line. Plan:176 tests a shell prompt. Plan:80 covers the running program. See R3-4. |
| M-17 | Clearing was proven on a box the sender never meets | resolved | Plan:72 and Plan:74. |
| M-18 | Two lines contradicted each other on a missing record file | resolved | Plan:227 and Plan:235 agree. |
| M-19 | A message was sent with the switch off | resolved | Plan:170, Plan:215, Plan:229, Plan:236. |

## Findings

No finding is blocking. Each one below is Medium: it needs a particular observation result, or it asks for something the plan never states.

**R3-1. Medium. origin=changed. Plan:181, Plan:79, Plan:90.**
An implementer who finds that the interrupt notice cannot be observed excepts no record. The implementer then has no notice for the test "the excepted notice written after the Escape does not stop the step". Plan:90 also asks for a capture line behind every observation, or a blocked end. A reasonable reader treats the first as not applicable and records the failed attempt for the second, so this is not blocking.
Evidence: Plan:79, Plan:90, Plan:181.

**R3-2. Medium. origin=changed. Plan:170, Plan:86.**
If the clearing form Task 2 finds is two Escapes, the sender passes the build conditions and can never send it. The first Escape is already counted, so the total would be three. Every hung session would end interrupted and not resumed. This needs that observation result, and the M-11 empty-box test may well reject such a form anyway.
Evidence: Plan:74, Plan:86, Plan:170; `tests/skills/fixtures/api_retry_hang/silent-3-after-escape.pty:30` (as cited by the prior report).

**R3-3. Medium. origin=changed. Plan:73, Plan:86, Plan:165.**
The build conditions do not require that the comparison matches even a plain restored request. If Task 2 finds it does not match, the sender is still built. It would then stop without resuming in the normal observed case, where Escape puts the old request back (Spec:28). This needs that observation result, and the plan states no such condition.
Evidence: Plan:73, Plan:86, Plan:165; Spec:80.

**R3-4. Medium. origin=changed. Plan:80, Plan:163, Plan:195.**
Task 2 says the first check must confirm the running program, when that can be read. Task 5 lists the first check without this step and has no test for it. An implementer working from Task 5 alone could leave it out. The extra call would also make "at most 9 terminal calls ... 46 s" wrong: it would be 10 calls and 50 s.
Evidence: Plan:80, Plan:163, Plan:175, Plan:195.

**R3-5. Medium. origin=changed. Plan:268.**
Task 9 says it names "every limit", but its list leaves out limits Task 2 says it names: unmatched box forms, an unobservable interrupt notice, and a terminal whose program cannot be read. It also omits a new reach limit: a queued message, including a queued background-job notice, blocks any action (Plan:23). The owner could be told less than the truth about which sessions get help.
Evidence: Plan:23, Plan:73, Plan:79, Plan:80, Plan:268, Plan:275.

**R3-6. Medium. origin=changed. Plan:229.**
The Run lookup and the report send now get the same 4-second limit as terminal calls. Task 2 measures only terminal reads and sends. If listing Runs takes longer than 4 seconds, the message stays owed forever. A slow send is marked unknown and never retried. The outcome still shows in the sweep report. Nobody has measured these calls.
Evidence: Plan:53, Plan:77, Plan:229; `target.py:66-87`.

**R3-7. Medium. origin=changed. Plan:195.**
By the plan's own numbers, Task 6 will very likely end blocked, after Tasks 1 to 5 are built.
- The two other jobs have 105 seconds. With the new 30-second floor they can give up at most 45 seconds minus their longest run times.
- The sender's time budget therefore has to be at most 44 seconds minus those run times.
- With text and Enter sent apart, the budget is 46 seconds plus log reads, so it cannot fit.
- With one command, it is 40 seconds plus log reads. It fits only if reads and both run times total 4 seconds or less.

The spec allows a blocked end here (correction 8, "the budget is changed only on the owner's word"), so this is not blocking. I did not measure any run time.
Evidence: Plan:195; Spec:84; `target.py:39-42`; `.dev/tasks/to-do/TASK-WF-planInput4-20261227-001722/artifacts/revision-log.md:43-46`.

**R3-8. Medium. origin=changed. Plan:229.**
If a run dies after an Escape and the switch is turned off before the next run, the closing outcome is never messaged to the coordinator. A message already owed is also held while the switch is off. The report list still shows the outcome.
Evidence: Plan:197, Plan:229; Spec:85.

## Follow-up candidates

All Medium. There are no Notes.

| Id | Smallest fix |
|---|---|
| R3-1 | Say both test and artifact rules apply only when a notice was observed. Say "not observed" is a valid entry. |
| R3-2 | Make "the clearing form holds at most one Escape" a build condition. |
| R3-3 | Make "the comparison matches a restored multi-line request" a build condition. |
| R3-4 | Add the running-program check and one test to Task 5. Drop "at most" from the count in Task 6. |
| R3-5 | Add the missing limits to the Task 9 list and to the note for the coordinator. |
| R3-6 | Let Task 2 also time one Run listing and one report send. |
| R3-7 | Measure the two jobs' run times before Task 1 and tell the owner the numbers. |
| R3-8 | Allow messages for incidents whose keys were sent while the switch was on. |

## What I covered

- Read: the whitespace-ignoring diff, the whole Plan, the prior report, the Spec including its binding corrections, and the reviser's log as context.
- Checked against code: the request-run tracker, log reading and helper listing in `probes.py`; the screen, typed-line and prompt-text functions in `decide_worker.py`; `target.py`; the time helper in `src/superclaude/cli/engine/contract.py`; the Run-list reader and runner in `src/superclaude/cli/engine/orca.py`; the report's question-coverage lists and row ids; the sweep job's 1800-second reuse and its output; the test program; and the kept screen reads.
- Self-check: searches found the quoted fragments at the stated lines in both Old and Plan.
- Not done: I ran no commands or tests, did not verify any of the three sha256 values, and observed no client or terminal behaviour.
- Considered and not raised: the helper-log reads added to the first check have no fixed count in the time estimate. Each is small, so I see no likely wrong outcome.

verdict: PASS

scoped PASS: changed lines + prior blockers; 4 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R3-1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "It shows the excepted notice written after the Escape does not stop the step", "refs": ["M-08"], "claim": "If the interrupt notice cannot be observed, no record is excepted and the named test has no notice to use."}
{"id": "R3-2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "when the form would exceed that, it is not sent and the outcome is `interrupted_not_resumed` (M-11)", "refs": ["M-11"], "claim": "A two-Escape clearing form would pass the build conditions and never be sent, leaving every acted-on session interrupted."}
{"id": "R3-3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "a form that does not match is stopped there and Task 9 names it as a limit (M-10).", "refs": ["M-10"], "claim": "The sender can be built even if the comparison never matches a plain restored request, so it would interrupt and not resume."}
{"id": "R3-4", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "When one does, check A also requires it to be the client, its form joins the list of Task 1 and Task 6 counts it", "refs": ["M-16"], "claim": "Task 5 omits the running-program check and its test, so the check could be left out."}
{"id": "R3-5", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "It names every limit: one run on one client version on a scripted gateway stands behind the key behaviour (Task 2);", "refs": ["M-07", "M-08", "M-10", "M-16"], "claim": "The Task 9 limit list omits limits Task 2 assigns to it and the queued-message reach limit."}
{"id": "R3-6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the sender passes its `checked_runner` and `UNSTICK_CALL_TIMEOUT_S`. An `unreadable` result keeps the message owed (M-05).", "refs": ["M-05"], "claim": "An unmeasured Run listing slower than 4 seconds would leave the coordinator message owed forever."}
{"id": "R3-7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "So 5 s are free and the rest of the job's `timeout_s` must come from the asks job and the watcher job together (M-14).", "refs": ["M-06", "M-14"], "claim": "Task 6 will very likely end blocked only after Tasks 1 to 5 are built."}
{"id": "R3-8", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "With the switch off the job sends no message, and an entry written while it is off never owes one (M-19).", "refs": ["M-19"], "claim": "An interrupted session closed after the switch is turned off is never messaged to the coordinator."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "resolved"}
{"prior": "M-04", "status": "resolved"}
{"prior": "M-05", "status": "resolved"}
{"prior": "M-06", "status": "resolved"}
{"prior": "M-07", "status": "resolved"}
{"prior": "M-08", "status": "resolved"}
{"prior": "M-09", "status": "resolved"}
{"prior": "M-10", "status": "resolved"}
{"prior": "M-11", "status": "resolved"}
{"prior": "M-12", "status": "resolved"}
{"prior": "M-13", "status": "resolved"}
{"prior": "M-14", "status": "resolved"}
{"prior": "M-15", "status": "resolved"}
{"prior": "M-16", "status": "resolved"}
{"prior": "M-17", "status": "resolved"}
{"prior": "M-18", "status": "resolved"}
{"prior": "M-19", "status": "resolved"}
```