review: 3 of 4

The plan under review (the candidate) is `/home/coder/workspaces/worktrees/IronClaude/issue-1264/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034636/TASK-WF-issueSummary-20261225-034636.md`. "plan:NN" below means line NN of that file.

## Evidence: changed lines

### BEFORE (baseline)

```text
6: slug: TASK-WF-issueSummary-20261225-030742
15: Goal: The timed sweep marks every session [...] the coordinator is woken once per incident and not again while it is unchanged, [...] built only after the owner's three answers arrive.
26: - Words used below. A retry record is [...] An incident is one run of retries of one session, named by the session id plus the timestamp of the run's first retry record.
36: The gateway has three behaviours [...] (the settle time used by Task 8).
41: - `tests/skills/fixtures/api_retry_hang/` holds, for each of the two scenarios, [...] and which file is which.
42: - `./artifacts/t1-escape-reaction.md` states for each scenario, [...] whether the session answered the resume prompt after the switch to `answer`.
43: - A unit test of the gateway shows [...] for the next request without a restart.
56: In `src/superclaude/cli/sweep/models.py` add [...] No error text is read or stored.
58: For helper logs, reuse the listing of `_helper_logs` [...] this task changes no discovery rule and no allowlist.
62: - One named test each shows the run is emptied by: [...] is not a retry record.
63: - A test with 21 candidate helper logs [...] is neither read nor counted.
75: A log is hung in retry at scan time when all of these hold. [...] An ended turn is never marked, because its assistant notice empties the run.
79: The change watcher compares a fixed field list [...] `src/superclaude/cli/coord_watch/changes.py` is not edited.
82: - `tests/sweep/test_api_retry.py` has one named case each for: [...] (still `hung`, the silence is measured from the retry record).
84: - `tests/coord_watch/test_changes.py` gains a case [...] and the same two cases for a row with no Orca worker record.
116: The recovery block states: eligibility is a conjunction, [...] so the sweep does not count it as a person's reply.
135: The sender will decide from the output of [...] go to `tests/unstick/fixtures/terminal_read/`.
137: Add `src/superclaude/cli/unstick/screen.py` [...] and `unknown` never allows a key.
140: - `tests/unstick/test_screen.py` maps each of the six saved samples [...] does not produce `empty_prompt`.
152: Add `incidents.py` and `eligibility.py` to the package [...] The eligibility check never marks the incident spent.
154: `unstick` imports from `sweep` and `engine`; [...] so the change watcher wakes the coordinator exactly once.
158: - `tests/unstick/test_eligibility.py` has one named case [...] leaves the incident unspent.
159: - `tests/sweep/test_api_retry.py` gains cases for `hung_attempt_spent` (set only with `reported_at`), [...] produces exactly one change.
174: The sender handles one incident per call, [...] When `reported_at` is already set, the call starts no process and writes nothing.
176: The entry point follows the sender decision. [...] to `docs/developer-guide/sweep-engine-runbook.md`.
180: - `tests/unstick/test_sender.py`, with a fake runner, [...] and no resend after an unknown result.
181: - The same file shows the cap sequence [...] With two marked rows where the older is refused, the newer is handled.
194: Gate: all three decisions are recorded, [...] is quoted in `./artifacts/owner-decisions.md`.
196: This task changes no file outside `./artifacts/`. [...] The executor asks the coordinator for the run and records what comes back.
```

### AFTER (candidate)

```text
6: slug: TASK-WF-issueSummary-20261225-034636
15: Goal: The timed sweep marks every session [...] for every row the change watcher reads in full (M-03), and not again while it is unchanged, [...] built only after the owner's three answers arrive.
26: - Words used below. A retry record is [...] a new incident begins only after a reply newer than the last attempt (M-05).
36: The gateway has three behaviours [...] The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all, [...] (the settle time used by Task 8).
41: - `tests/skills/fixtures/api_retry_hang/` holds, for each of the two hang scenarios, [...] and which file is which.
42: - `./artifacts/t1-escape-reaction.md` states for each scenario, [...] and Tasks 5 to 9 are not built) (M-01), whether the capture reaches the mark under the test of Task 3 (M-02), [...] after the switch to `answer`.
43: - A unit test of the gateway shows [...] and that `tool_request` returns each of the two tool calls (M-10).
56: In `src/superclaude/cli/sweep/models.py` add [...] plus `last_real_reply_at` (timestamp of the newest reply, None when the tail holds none) (M-05). [...] No error text is read or stored.
58: For helper logs, only helper logs modified inside the sweep's own window [...] lists `helper logs` as unscanned with the reason `listing failed` (M-16). [...] this task changes no discovery rule and no allowlist.
62: - One named test each [...] A test shows `last_real_reply_at` skips a `<synthetic>` notice and is None without a reply (M-05).
63: - A test with 21 candidate helper logs [...] One test each covers a log in a workflow folder and a failed listing (M-16).
75: A log is hung in retry at scan time [...] is at least `RETRY_RUN_AGE_S` (900 seconds), whether or not further retry records arrived (M-01). [...] A helper log counts only when the parent's own log holds no record newer than that helper's newest retry record; [...] An ended turn is never marked, because its assistant notice empties the run.
79: The change watcher compares [...] is shown in the report section only and wakes nobody; the section prints how many marked rows are in that state (M-03).
82: - `tests/sweep/test_api_retry.py` has one named case each for: [...] (still `hung`, they do not end the run).
84: - `tests/coord_watch/test_changes.py` gains a case [...] appears in the report section and gives no change (M-03).
116: The recovery block states: eligibility [...] one exception (M-08): a session whose id is listed in the switch file is covered whatever the person-started answer is, and only that session; [...] so the sweep does not count it as a person's reply.
135: The sender will decide [...] with the gateway in `tool_request` (M-10). The saved files and a `PROVENANCE.md` go to `tests/unstick/fixtures/terminal_read/`.
137: Add `src/superclaude/cli/unstick/screen.py` [...] Typed text wins: a busy screen with text in the input box is `input_present` (M-09); [...] and `unknown` never allows a key.
140: - `tests/unstick/test_screen.py` maps each of the seven saved samples (M-09) [...] does not produce `empty_prompt`.
152: Add `incidents.py` and `eligibility.py` to the package [...] and `empty_prompt` for the prompt (M-07).
154: `unstick` imports from `sweep` and `engine`; [...] and maps only a missing value to `none` (M-04).
158: - `tests/unstick/test_eligibility.py` has one named case [...] and an unlisted one is refused (M-08).
159: - `tests/sweep/test_api_retry.py` gains cases for `hung_attempt_spent` (set only with a `spent_at` later than the newest reply) [...] produces exactly one change.
174: The sender handles one incident per call, [...] Run the eligibility check before each of the three sends (M-07). [...] the report at the cap is the retry state of Task 7 (M-04).
176: The entry point follows the sender decision. [...] The command has a required option `--declared-wait none|active` [...] to `docs/developer-guide/sweep-engine-runbook.md`.
180: - `tests/unstick/test_sender.py`, with a fake runner, [...] one at a time between two sends, and nothing further is sent (M-07).
181: - The same file shows the cap sequence [...] With two marked rows where the older is refused, the newer is handled.
194: Gate: all three decisions are recorded, [...] without those words this task is `not run` (M-08).
196: This task changes no file outside `./artifacts/`. [...] The executor asks the coordinator for the run and records what comes back.
```

## Prior blocking findings

- **M-01** (one silence limit could not both catch a hang and prove the request was dead): resolved. plan:75 now tests how old the retry run is and states its two limits, and plan:36, 42 and 82 add the slow-reply scenario, a stop rule and a test built from a real capture.
- **M-02** (the live proof could not reach the marked state): resolved. plan:196 uses only a test-server behaviour that a capture shows reaches the mark, otherwise the task is `not run`.
- **M-03** (some marked sessions never wake the coordinator): resolved. plan:15 and 79 say which rows wake nobody, and plan:84 tests with output from the real classify and report functions; the code agrees (`classify.py:1084-1085`, `observation.py:91-101`).
- **M-04** (the report at the attempt limit is never made): open. One failed outcome is still unreported, as described below.
- **M-05** (the attempt limit reset on a repeat hang): resolved. plan:26, 56, 116 and 152 count per session and renew only on a real reply.
- **M-06** (declared waits were not protected): resolved. plan:116, 152 and 176 add the three refusals and a data source; two smaller gaps are N-04 and N-05.
- **M-07** (only the terminal was rechecked between sends): resolved. plan:152, 174 and 180 recheck before all three sends and test it.
- **M-08** (the live run relied on an exception no task built): resolved. plan:116, 152, 158 and 194 build and test it; what the exception now does to the rules is N-01.
- **M-09** (the sender could type into an idle session): resolved. plan:152 accepts only a busy screen first, and plan:137, 140 and 180 cover typed text and the idle case.
- **M-10** (two screen samples had no setup): resolved. plan:36, 43 and 135 add the tool-request behaviour and name the setup.
- **M-16** (helpers started by workflows were neither checked nor counted): resolved. plan:58 and 63 list those folders and count a failed listing; `probes.py:1425-1428` already tells "no folder" apart from "failed".
- **M-17** (a dead helper marked a healthy session): resolved. plan:75 and 82 ignore a helper once the parent has written since, and state the two limits.

## Blocking findings

### M-04 (still open): a session can be interrupted and left stopped with no report
MAJOR, blocking, origin=changed. plan:154 and plan:174.

The sender presses Escape, which writes an interrupt notice and ends the retry run. It may then not type the resume prompt, because the screen is not an empty prompt, the recheck refuses, or the send fails. The only report is the value `hung_attempt_spent`, and a row gets it only "when it meets the hung test". This row no longer does, so it reads `none`, the same as a recovery.

plan:154 says "That covers both failed outcomes"; this third outcome is not covered. The earlier review's recommendation named only those two, so the reviser followed it, but the defect remains.

Grading sentence: an implementer who follows the stated text as written builds a sender that can press Escape, not send the prompt, and leave the session stopped with its row reading `none`, and that is wrong because no report at the attempt limit is ever made (REQ-1264002) and nothing retries it.

Repair: give a used-up attempt with no newer real reply a reported value even when the retry run is empty (unless the sender recorded a confirmed, submitted prompt), and test "Escape sent, prompt not sent".

### N-01: the listed-session exception overrides a "report only" answer
MAJOR, blocking, origin=changed. plan:116, 123 and 152; `src/superclaude/core/WORKER-CONTRACT.md:160`.

- plan:116 adds that a session listed in the switch file (the list of sessions the sender may act on) is covered "whatever the person-started answer is".
- The same line amends contract line 160 ("A person-started session is never messaged") only when the owner's decision covers some such sessions. Under "report only", line 160 stays absolute while the new block allows typing into a listed one.
- plan:123 requires the block's wording on person-started sessions to match the recorded answers, which it then cannot.
- The owner's go is required to list `all` (plan:172) and for the live run (plan:194), but not to list a single id at any other time.

Grading sentence: an implementer who follows the stated text as written, with the answer "report only", writes a contract that both forbids and allows messaging the same session and builds that bypass into the eligibility check, and that is wrong because the two rules contradict each other and the second overrides the owner's decision.

Repair: apply the exception only to a session the owner has named in a chat go quoted in the decisions file, and add the line 160 clause for that case whatever the general answer is. The earlier review asked for this exception, but also said it falls under the owner's answer.

## Follow-up candidates (Medium and notes, none blocking)

- **N-02**, Medium, origin=changed, plan:36 and 61. The capture now runs 16 minutes past the first retry. If Claude Code gives up after a few minutes and writes its error notice, the saved `error` log has an empty retry run and the Task 2 check fails. UNVERIFIED: the client's retry timing is not in the repository. Fix: also save the log at the first retry record.
- **N-03**, Medium, origin=changed, plan:36 and 42. If the 20-minute slow reply is one block of text and the client writes its record only when the block ends, the gap is about 20 minutes. The stop rule would then always fire and Tasks 5 to 9 would never be built. UNVERIFIED; the result may be correct, but expect it.
- **N-04**, Medium, origin=changed, plan:116 and 152. The contract block says a frozen plan is refused when unknown, but Task 7 refuses only when the policy is `frozen`. An unreadable contract gives no policy (`classify.py:677-690`), so it passes.
- **N-05**, Medium, origin=changed, plan:176. The background job passes "declared wait unknown" for worker rows; what it passes for coordinator and person-started rows is not said.
- **N-06**, Medium, origin=changed (depends on plan:75), plan:152. "Evidence changed" is not defined. Sessions with retries still arriving are now marked, so a recheck that compares the newest record would refuse exactly those.
- **N-07**, Medium, origin=changed, plan:75, 172 and 176. "Sending to real sessions stays off" is carried only as "never list `all`". Listed real sessions are still sent to, and the switch-on step in the runbook does not mention the unknown limit on a healthy request.
- **N-08**, Medium, origin=changed (depends on plan:75), plan:58. Only the last 64 KiB of a helper log is read. If retry records are large and keep arriving, the oldest visible one is recent and the 900-second age may never be reached. UNVERIFIED: record size not measured.
- **N-09**, Note, origin=changed, plan:75 and 56. The report must list hung helper logs by file name, but the retry record as described holds no file name. The test at plan:82 will force the field in.

## What I covered

- **Read:** the supplied diff, the candidate, the prior report, `source.md` and the revision log.
- **Code checked by reading:** `sweep/classify.py` (row building, person-started notes, freeze policy), `sweep/probes.py:1282-1534`, `coord_watch/observation.py:60-539`, `WORKER-CONTRACT.md:140-244` and the API-error capture notes.
- **Not done:** no sha256 checks (no commands), the baseline file was not opened (the diff stood in), no tests, no check of how Claude Code retries or logs, and M-11 to M-15 were not revisited.
- **Delivery:** the launch guard blocked my message to `team-lead`, so this reply is the only copy of the report.

verdict: FAIL

## Findings block

```findings-v1
{"id": "M-04", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "That covers both failed outcomes (M-04): after an Escape that did nothing the row changes to `hung_attempt_spent` at the next scan", "refs": ["REQ-1264002"], "claim": "When Escape ends the retry run but the resume prompt is not sent, the session stays stopped, its row reads none and no report is ever made."}
{"id": "N-01", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a session whose id is listed in the switch file is covered whatever the person-started answer is, and only that session", "refs": ["REQ-1264003", "REQ-1264004"], "claim": "Under a report-only answer the contract both forbids messaging a person-started session and lets the sender type into any listed one with no owner go."}
{"id": "N-02", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "The capture during the hang runs until 16 minutes after the first retry record, or 40 minutes in all", "refs": ["REQ-1264001"], "claim": "If the client gives up before the capture ends, the saved error log has an empty retry run and the Task 2 capture check fails."}
{"id": "N-03", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A further gateway behaviour `slow` (a valid answer sent in small pieces over 20 minutes)", "refs": ["REQ-1264002"], "claim": "A single-block slow reply will probably leave a 20 minute gap, so Tasks 5 to 9 would never be built."}
{"id": "N-04", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "the plan is not frozen, no declared wait and no sleeping worker, each refused when unknown (M-06)", "refs": ["REQ-1264003"], "claim": "An unreadable worker contract gives no policy, so the eligibility check does not refuse a possibly frozen plan."}
{"id": "N-05", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the engine job has no source and passes `unknown` for worker rows, so it only records `would send` for them", "refs": ["REQ-1264003"], "claim": "The declared-wait value the background job passes for non-worker rows is undefined."}
{"id": "N-06", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The refusals are: evidence changed; newest retry record older than 2 hours", "refs": ["REQ-1264002"], "claim": "Evidence changed is undefined and may refuse every session whose retries are still arriving."}
{"id": "N-07", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "sending to real sessions stays off (the switch file never holds `all`) while the upper bound of a healthy request is unknown", "refs": ["REQ-1264003"], "claim": "Listed real sessions can still be sent to and the switch-on step does not carry the unknown-limit condition."}
{"id": "N-08", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "each at most its last 64 KiB, inside the sweep's existing Budget", "refs": ["REQ-1264001"], "claim": "A truncated helper log may never show a retry run 900 seconds old."}
{"id": "N-09", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the report section lists every hung helper log by file name", "refs": ["REQ-1264001"], "claim": "The described retry record holds no file name for the report to list."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "resolved"}
{"prior": "M-04", "status": "open"}
{"prior": "M-05", "status": "resolved"}
{"prior": "M-06", "status": "resolved"}
{"prior": "M-07", "status": "resolved"}
{"prior": "M-08", "status": "resolved"}
{"prior": "M-09", "status": "resolved"}
{"prior": "M-10", "status": "resolved"}
{"prior": "M-16", "status": "resolved"}
{"prior": "M-17", "status": "resolved"}
```