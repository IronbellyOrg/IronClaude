df769336205d1008ffc4be476323581ee44f3d30
Review one task for spec compliance.

Task brief: ## Task 8: Add the narrow exception to the worker contract and the coordinator rules, with a regression test

Covers: REQ-1264004

Depends on: Task 6

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one section, "Request-loop recovery", that states the proof rule P1 to P9 of the Constraints in full, the limits (2 Escapes, 1 clearing, 1 resume line per incident, unknown is spent, one attempt per session until it has had a reply), the fixed resume line of `src/superclaude/cli/unstick/policy.py`, that only the engine job `unstick` may do this, only from the main checkout and only with its switch on, and its reach in plain words: it acts on a session with exactly one recorded terminal, whatever its kind; a session with no recorded terminal, which is how the sweep sees most sessions a person started, is reported and never typed into; a `helper_hung` row is never touched. Quote the owner: owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B1 - yes.  For all sessions, engine job". Then make the four rules that forbid it today point at that section as their one exception, changing nothing else in them: the input veto ("never interrupt; never type into a busy", line 202), the sentence that the observer and the sweep never type (line 234; they still do not, the sender is a separate job), "Protected sessions and waits" (line 238) and "A person-started session is never messaged" (line 160). The S12 row (line 192) and the "API-error continuation" paragraph keep their wording; add one sentence there that says S12 is the idle-at-prompt case and the new section is the busy case, and that neither widens the other.

Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md` at the rule "Interrupt a worker or answer any of its permission prompts": the coordinator session itself still never interrupts; add that the engine's `unstick` job may, under the contract section, and that the coordinator reads its `[UNSTICK]` report and does not repeat the attempt. Use installed paths (`~/.claude/WORKER-CONTRACT.md`) in these primitives, never a `src/superclaude/` path. Mirror any copy of these files under `plugins/superclaude/` if one exists. Run `make sync-dev` and `make verify-sync`.

Add `tests/core/test_request_loop_recovery_contract.py`.

Acceptance criteria:
- The new test passes and asserts, from the text of the three files: the contract section exists and names each of P1 to P9, the limits, the reach sentence and the fixed resume line (compared with the literal in `src/superclaude/cli/unstick/policy.py`, so the two cannot drift); each of the four rules carries the pointer to the section; the S12 row and the "API-error continuation" paragraph still hold their pre-change sentences (compared with a copy of those sentences kept in the test); the coordinator skill and command still say the coordinator never interrupts a worker.
- The new test also asserts both cases by behaviour, with the code of Tasks 4 and 5: a busy session that meets P1 to P9 is acted on; a session idle at a prompt after an API error (screen `idle-empty.json`) is not acted on by the sender, with the reason that P5 failed.
- `make verify-sync` passes; every test file under `tests/` that reads `WORKER-CONTRACT.md`, directly or through a helper, passes (find them with a search for the file name and for the helpers that load it, and list them in `./artifacts/t8-contract-tests.md`); `grep -rn 'src/superclaude' src/superclaude/skills/sc-coordinator-protocol src/superclaude/commands/coordinator.md` shows no new hit.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:234


AC ids, in order of the bullets: T8.AC1, T8.AC2, T8.AC3, T8.AC4
Global constraints: ## Constraints

- Proof rule. A session is proven hung only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
- (P1) Mark. The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
- (P2) Age. The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
- (P3) Confirmed. The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans. "Read completely" means: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request.
- (P4) Fresh log. Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, and the run is still the current one. A message still queued (a `queue-operation` record `enqueue` that no later `dequeue` or `remove` record answers, one for one) means not proven (M-07). After the sender's own Escape one record is excepted: the client's interrupt notice as Task 2 recorded it, written after that Escape; the run is then not asked to be current (M-08).
- (P5) Fresh screen and same conversation. Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw; no other session log in the same log folder was written after the run's first request (stricter than the check `session_moved` of `src/superclaude/cli/asks/decide_worker.py` line 191, which only asks whether another log is the newest); the screen positively shows the client's busy status line; and the terminal read reports no unsent text in the input box.
- (P6) Protected states. The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt, and has no declared wait or sleep. Task 3 names the source of each state for each kind of row; a state without a source for a kind of row makes rows of that kind report-only.
- (P7) Helpers. No helper log of the session was written after the run's first request. At check A the helper logs are listed again, and no helper log last written less than `HELPER_OPEN_CALL_MAX_AGE_S` = 7200 s before the check may end in a tool call without a result, because a helper running one long command writes nothing; an older one does not block (F5 of coord-review2); a failed listing or an unreadable log means not proven (M-13).
- (P8) Limits. No step is recorded for this incident, and no attempt is recorded for this session that is not followed in its log by a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).
- (P9) Uncertain delivery or evidence never counts as proof.
- Only a session with exactly one recorded terminal can be acted on. The sweep calls a session "started by a person" only when it finds no terminal record (`src/superclaude/cli/sweep/classify.py` lines 1140 to 1145), so such a session is reported and never typed into. This is the widest reading of the owner's "For all sessions" (owner, in chat, 2026-12-26 22:03 UTC, as relayed by the coordinator) that the terminal records allow.
- The job sends only from the project's main checkout and only with its switch on. The sender is off by default; this plan never switches it on and makes no supervised live run. Both need the owner's go in chat.
- No key is sent to any real session while this plan is executed. The only session that receives keys is the throwaway session the hang test program (`tests/skills/api_retry_hang_harness.py`) starts itself against its scripted stand-in gateway.
- The resume line is fixed text that starts with `[coordinator`. No text read from a log or a screen is ever typed, and the line is typed only into an input box shown to be empty.
- The sweep (`src/superclaude/cli/sweep/`) and the change watcher (`src/superclaude/cli/coord_watch/`) gain no send or key command. The mark thresholds in `src/superclaude/cli/sweep/models.py`, `retry_of` and the watcher's wake rule do not change. The tick budget (`TICK_BUDGET_S`) and the kill time (`TERM_AFTER_S`) go from 240 s to 300 s in Task 6; no job limit changes (F1; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", which supersedes fact 4 and correction 8 of `./source.md` on 240 s, and "Revision 2: the budget is 300 seconds", which replaces its numbers, F3).
- The S12 rule of `src/superclaude/core/WORKER-CONTRACT.md` for a session idle at a prompt after an API error keeps its wording and its cap.
- Edit rules and skills under `src/superclaude/`, then run `make sync-dev`; nothing under `.claude/` is staged. `.dev/tasks/` is staged.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit. Never merge, never force push, never rebase.
- The work branch must contain origin/integration before Task 1 starts (the checkout was 230 commits behind on 2026-12-26). The worker asks the coordinator to bring it up to date and does not rebase. Line numbers in this plan are those of commit 1724d02ba; after the update each task finds its place by the quoted name, not by the number.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, 2026-12-26, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.
- The launch guard of a worker session refuses commands that name the Orca program (the program that runs the terminals) outside its mail commands, and commands that start Claude Code. Where a task needs such a command's output, the worker asks the coordinator to run it and records who ran it; it never works around the guard.
- A task that ends blocked writes its artifact, reports blocked to the coordinator and builds nothing further. Blocked is a valid end of this plan.


Start sha: df769336205d1008ffc4be476323581ee44f3d30
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t8-contract-tests.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t8-contract-tests.md
new file mode 100644
index 0000000000..5d7dd45e16
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t8-contract-tests.md
@@ -0,0 +1,15 @@
+# Task 8: the test files that read the worker contract
+
+Found on 2026-12-27 by searching `tests/**/*.py` for the file name `WORKER-CONTRACT` (27 files, the new one included below is the 28th).
+
+Loaded through helpers: `tests/skills/api_error_coordinator_sim.py` and `tests/paid/harness.py` / `tests/paid/overlay.py` read it for their callers.
+
+| Folder | Files | Run for this task |
+|---|---|---|
+| `tests/core` | `test_how_we_work_routing_table.py`, `test_how_we_work_worktree_policy.py`, `test_request_loop_recovery_contract.py` (new) | yes |
+| `tests/skills` | `test_worker_contract.py`, `test_worker_contract_decide.py`, `test_spec_panel_stoprule.py`, `test_spec_panel_stoprule_unattended.py`, `test_launch_prompt_handoff.py`, `test_issue_protocol.py`, `test_issue_handoff_agreement.py`, `test_run_use_procedure.py`, `test_implement_unattended.py`, `test_implement_commit_rules.py`, `test_coordinator_startup_contract.py`, `test_closeout_protocol.py`, `test_confirmation_channels.py`, `test_api_error_detection_run.py`, `api_error_coordinator_sim.py` | yes |
+| `tests/sweep` | `test_report.py`, `test_cli_contract.py`, `test_asks.py` | yes |
+| `tests/docs` | `test_post_release_docs.py` | yes |
+| `tests/commands` | `test_worktrees_command.py` | yes |
+| `tests/issue_pipeline` | `test_brief.py`, `test_start_fault.py` | no: the launch guard refused the combined command that listed this folder; left to the hosted checks |
+| `tests/paid` | `test_harness.py`, `test_terminal_asks_real.py`, `harness.py`, `overlay.py` | no: paid folder, not run from this session |
diff --git a/src/superclaude/commands/coordinator.md b/src/superclaude/commands/coordinator.md
index 8a2535b1a8..222bc187c1 100644
--- a/src/superclaude/commands/coordinator.md
+++ b/src/superclaude/commands/coordinator.md
@@ -49,7 +49,7 @@ The skill writes each output file (a work report entry, an escalation, a hand-ba
 - Treat an assignment as the trigger to start work.
 - Hold a standing permission to merge or to close an issue, except the owner's own pull requests under standing order O5.
 - Restart work that was handed back without a new approval from the person.
-- Interrupt a worker or answer any of its permission prompts.
+- Interrupt a worker or answer any of its permission prompts. The coordinator session itself never interrupts; the engine's `unstick` job may, under **Request-loop recovery** in `~/.claude/WORKER-CONTRACT.md`. The coordinator reads its `[UNSTICK]` report and does not repeat the attempt.
 - Tag or publish a release.
 - Run as a worker.
 - Read or relay the sessions of another project.
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index d54fb519d6..b968bb0ac8 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -157,7 +157,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 **Terminal asks (S14).** A worker terminal whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20), or that stops at a pending interactive selection (an `AskUserQuestion` with no result yet), and whose ask id has no later answer, is state S14. It applies to every open worker terminal, with or without a Dispatch, including a session a person started.
 
 - **Delivery limit: 10 minutes on both channels** (15 minutes when degraded), measured from the time of the marker record, or of the selection's tool use, to an owner-visible relay. The relay is a message to the person whose first line is `[ASK-RELAY] <ask id>`, followed by the question word for word and, for a selection, every option label in the order shown. A message that only reached a mailbox, or a line in a report nobody read, is not a relay.
-- The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person. One exception (issue 1685): a screen question of a worker that `superclaude asks decide route` proved is this coordinator's own may get a Decide answer, typed only by `superclaude asks decide type-answer` (see "Decide on a relayed Dispatch question" below); it is a recommendation and closes nothing.
+- The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. (One exception to messaging: **Request-loop recovery** below.) Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person. One exception (issue 1685): a screen question of a worker that `superclaude asks decide route` proved is this coordinator's own may get a Decide answer, typed only by `superclaude asks decide type-answer` (see "Decide on a relayed Dispatch question" below); it is a recommendation and closes nothing.
 - **One ask, one relay.** The ask id is the dedupe key (WC-20). An ask that also arrived as a `question` on the Dispatch channel is one ask: the coordinator relays it once. The polling channel suppresses its own relay for an ask only while a durable delivery receipt for that id exists; with no receipt, polling relays it, so a lost push cannot leave an ask unseen.
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes. An ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply.
 - Plain owner replies: when the owner's reply to a relayed question carries no `q-` code, record it with `superclaude asks answer <ask id or code> --channel chat --transcript <own transcript> --record <uuid>`, where `<uuid>` is the owner's own record. The owner need not type a code. Say which question the reply closed. If the command refuses (exit 2, reason `ambiguous`), the coordinator: (1) tells the owner what was refused; (2) re-reads the original relay and the owner's record and checks them against the refusal's `detail` and `candidates` (with `window_start_uuid` and `owner_record`) to confirm the ambiguity is genuine; if one relay was clearly answered, it reports a recording defect and never records by other means; (3) explains which interpretations remain; (4) suggests one clearer reply naming the question, for the owner to send as written, in a message that starts again with the `[ASK-RELAY] <ask id>` line and the question word for word (the refused reply opened a new relay window, so without that line the clearer reply is refused as `no_relay_evidence` unless the ask is the only open entry). The owner's words are kept exactly as typed. The suggestion is never recorded as the owner's answer and is never an approval; only the owner's next reply is recorded, as a new record with its own uuid.
@@ -199,7 +199,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
 - A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto. The same holds for a reply that carries a Decide answer: A3 types nothing for it.
 - A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
-- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3. The line `superclaude asks decide type-answer` types is held to the same veto, and only that command types it.
+- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3. The line `superclaude asks decide type-answer` types is held to the same veto, and only that command types it. One exception to this veto: **Request-loop recovery** below.
 - A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, while A2 (the read-only probe) and A4 (the report to the person at 15 minutes) still run.
 - A reply that carries a Decide answer, sent with `orca orchestration reply`, is never copied into a terminal either (issue 1685): A1b and A3 type nothing for it, because they do not check whether the person typed there, while A2 and A4 still run, so an unacknowledged answer still reaches the person. This does not limit `superclaude asks decide type-answer`, which answers a screen question and makes that check itself.
 - A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
@@ -231,11 +231,11 @@ The nudge, typed with `--wait-submit` and its receipt logged:
 [coordinator liveness check <UTC time>] If a step is running, ignore this and continue. If your turn ended before worker_done, continue with your next Command: line now. If all Command: lines are done, send worker_done per WC-5. Do not restart finished steps.
 ```
 
-**API-error continuation.** This is the single contract-owned errored-state response for the in-session coordinator; a playbook points here rather than copying its rule. The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb.
+**API-error continuation.** This is the single contract-owned errored-state response for the in-session coordinator; a playbook points here rather than copying its rule. The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb. (The one engine job that types is separate from both: **Request-loop recovery** below.) S12 is the idle-at-prompt case and Request-loop recovery is the busy case; neither widens the other.
 
 - **Presentation and evidence limits.** An isolated interactive CLI/fake-gateway comparison showed silent within-request failover staying busy with an interrupt indicator, then answering without another user message. A terminal API halt showed an `API Error` and a retry-ready prompt; its transcript carried a synthetic assistant `isApiErrorMessage: true` with a terminal stop reason. Ordinary automatic retries can instead produce `system/api_retry` events before a backup answer. These observations are not a screen-text classifier or proof of real worker recovery; CLI wording may vary. Empty input, an old error, a proxy failure count, a retry event or elapsed silence alone is never permission to type.
 - **Eligibility is a conjunction.** L1 must establish a terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, including W, transcript age, no `worker_done`, an empty prompt, no running tool and no pending ask. Positive current screen/transcript evidence must also establish that the turn has ended and automatic retry/backoff and silent failover have ended: no busy/thinking/streaming/in-flight request or interrupt indicator. Refresh the evidence immediately before sending. If any condition, including failover completion, is stale or unknown, use S11, send nothing and report the missing evidence through L5; never fall back to the generic S3 nudge or L3 ask on API-error text.
-- **Protected sessions and waits.** Never send this message to a busy, unknown or person/permission-prompt session, a worker with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt or a blocked/frozen plan. Preserve declared silence and future retry-after/cooldown windows; probe-only observation inside a declared window never authorizes input. Exited or unknown liveness while sleeping is not permission to poke or restart.
+- **Protected sessions and waits.** Never send this message to a busy, unknown or person/permission-prompt session, a worker with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt or a blocked/frozen plan. (One exception, for a busy session only: **Request-loop recovery** below.) Preserve declared silence and future retry-after/cooldown windows; probe-only observation inside a declared window never authorizes input. Exited or unknown liveness while sleeping is not permission to poke or restart.
 - **Timing stays unchanged.** Inspect eligibility at the next existing sweep after the W/S3 conditions are met, normally 10-15 minutes from last semantic progress at the minimum W, longer for declared waits. Preserve the costly-probe limit and every existing deadline. A timer never proves failover completion.
 - **One shared allowance.** This message consumes the existing L2 nudge allowance; the L2 table is the sole numeric cap authority, shared with ordinary nudges rather than an extra retry budget. Identify the incident by its terminal error event and the current Task ID, Dispatch ID and lineage. Before input, durably record that identity, evidence times, send intent and the spent allowance in run notes; if recording fails, send nothing. Recheck eligibility immediately before the actual send and veto input if it changed. After the attempt, append the receipt or an explicit unknown outcome. Interruption, uncertain receipt or no proven turn start never refunds the allowance; retain it across sweeps and coordinator resumes. If accounting cannot be recovered, send nothing and report. A new incident requires substantive resumed work followed by a distinct terminal API-error halt; a timer, another sweep, repeated error text or an uncertain receipt cannot reset it. Proxy failure counts and the CLI's automatic retry count neither spend nor reset this coordinator allowance.
 - **Send, observe, report.** Send the message below through the existing L2 typed-send path with `--wait-submit`, once for the incident and only while eligible. Input acceptance is not recovery: observe substantive semantic progress at subsequent sweeps without interrupting resumed work. On repeated error, no progress or exhausted allowance, use L5, never a second L3 text, retry loop or L4 restart based on the API error. Report no progress by the existing 15-minute deadline after last semantic progress, or at the next sweep if it already passed; sending or receiving a receipt does not reset that clock. Report identity, evidence, allowance, send outcome and progress or uncertainty.
@@ -245,6 +245,30 @@ The nudge, typed with `--wait-submit` and its receipt logged:
 [coordinator API-error recovery <incident>] Your last turn ended on an API error. Retry the interrupted request and continue your existing brief from the first unfinished step. Verify any uncertain tool effect before repeating it; do not restart finished steps. If all Command: lines are done, send worker_done per WC-5.
 ```
 
+**Request-loop recovery (issue 1264).** A session can stay busy for hours on a model request that is never answered. One engine job, `unstick`, may end that: it presses Escape and types one fixed line. Nothing else may, and the coordinator itself never does. Owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B1 - yes.  For all sessions, engine job". The job sends only from the project's main checkout, and only when `SUPERCLAUDE_UNSTICK_SEND` in the engine's process holds that checkout's absolute path. It is off otherwise, and switching it on needs the owner's go in chat.
+
+A session is **proven hung** only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
+
+- **P1 Mark.** The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
+- **P2 Age.** The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
+- **P3 Confirmed.** The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans.
+- **P4 Fresh log.** Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, the run is still the current one and no message is queued. After the job's own Escape the client's one interrupt notice is excepted.
+- **P5 Fresh screen and same conversation.** Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw, no other session log in the same log folder was written after the run's first request, the program in the terminal is the client, the screen shows the client's busy status line and the input box holds no unsent text.
+- **P6 Protected states.** The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt and has no declared wait or sleep.
+- **P7 Helpers.** No helper log of the session was written after the run's first request, and no helper log written less than 7200 s ago ends in a tool call without a result.
+- **P8 Limits.** No step is recorded for this incident, and no earlier attempt on this session is left without a real reply after it.
+- **P9 Uncertainty.** Uncertain delivery or evidence never counts as proof.
+
+**Limits.** At most 2 Escapes, 1 clearing of the input box and 1 resume line per incident, ever. A send with an unknown result is spent. One attempt per session until it has had a reply. The box is cleared only when it is empty or holds the old request, and Enter is pressed only when it holds exactly the fixed line:
+
+```text
+[coordinator automatic recovery] Your model request got no answer and was interrupted by a fixed rule, not by a person. Continue the task you were doing from the first unfinished step; check any uncertain tool effect before repeating it.
+```
+
+**Reach.** The job acts on a session with exactly one recorded terminal, whatever its kind. A session with no recorded terminal, which is how the sweep sees most sessions a person started, is reported and never typed into. A `helper_hung` row is never touched. Every outcome is recorded, listed in the sweep report and sent once to the coordinator Run as a `[UNSTICK]` status message; the coordinator reads it and does not repeat the attempt.
+
+**Not covered.** A worker session resumed in another terminal can read as not replaced, and no clause excludes it. A retry made as a new Task with no link to the old one is not seen either.
+
 **The resume note.** An L4 restart puts this note in the new Task's brief, after the guard line and before the `Command:` lines. The new Task gets its own report directory; the old one is read-only input. For `/sc:implement`, its own `E-RESUME-NEEDED` re-run takes priority.
 
 ```text
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index 3708dad6b2..b9b8940e07 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -112,7 +112,7 @@ Every stop below ends the same way, except `E-COORD-NOT-A-PERSON-SESSION` (a wor
 - Treat an assignment as the trigger to start work.
 - Hold a standing permission to merge or to close an issue, except the owner's own pull requests under standing order O5.
 - Restart work that was handed back without a new approval from the person.
-- Interrupt a worker or answer any of its permission prompts.
+- Interrupt a worker or answer any of its permission prompts. The coordinator session itself never interrupts; the engine's `unstick` job may, under **Request-loop recovery** in `~/.claude/WORKER-CONTRACT.md`. The coordinator reads its `[UNSTICK]` report and does not repeat the attempt.
 - Tag or publish a release.
 - Run as a worker.
 - Read or relay the sessions of another project.
diff --git a/tests/core/test_request_loop_recovery_contract.py b/tests/core/test_request_loop_recovery_contract.py
new file mode 100644
index 0000000000..301e513a3b
--- /dev/null
+++ b/tests/core/test_request_loop_recovery_contract.py
@@ -0,0 +1,126 @@
+"""The narrow exception that lets the ``unstick`` job type, in the rules and in the code (issue 1264)."""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.unstick import act, proof
+from superclaude.cli.unstick.policy import RESUME_LINE
+from tests.unstick.test_act import IDLE, KEYS
+from tests.unstick.test_module import Lab, outcome
+
+SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
+CONTRACT = (SRC / "core" / "WORKER-CONTRACT.md").read_text(encoding="utf-8")
+TITLE = "Request-loop recovery"
+
+
+def block(start: str, stop: str) -> str:
+    begin = CONTRACT.index(start)
+    return CONTRACT[begin : CONTRACT.index(stop, begin + len(start))]
+
+
+SECTION = block(f"**{TITLE} (issue 1264).**", "**Not covered.**")
+
+
+def line_with(words: str) -> str:
+    (line,) = [text for text in CONTRACT.splitlines() if words in text]
+    return line
+
+
+def test_the_section_states_every_clause_the_limits_the_reach_and_the_line():
+    assert re.findall(r"^- \*\*(P\d) ", SECTION, re.M) == [
+        f"P{n}" for n in range(1, 10)
+    ]
+    for words in (
+        f"at least {proof.RUN_MIN_AGE_S} s old",
+        f"at most {proof.NEWEST_REQUEST_MAX_AGE_S} s old",
+        f"less than {act.HELPER_OPEN_CALL_MAX_AGE_S} s ago",
+        "At most 2 Escapes, 1 clearing of the input box and 1 resume line per incident",
+        "A send with an unknown result is spent.",
+        "One attempt per session until it has had a reply.",
+        "exactly one recorded terminal, whatever its kind",
+        "is reported and never typed into",
+        "A `helper_hung` row is never touched.",
+        "only from the project's main checkout",
+        "`SUPERCLAUDE_UNSTICK_SEND`",
+        'verbatim: "B1 - yes.  For all sessions, engine job"',
+    ):
+        assert words in SECTION, words
+    assert f"```text\n{RESUME_LINE}\n```" in SECTION
+
+
+@pytest.mark.parametrize(
+    "rule",
+    [
+        "A person-started session is never messaged (WC-16)",
+        "- Input veto: never interrupt; never type into a busy",
+        "The read-only observer and model-free sweep never type",
+        "- **Protected sessions and waits.**",
+    ],
+)
+def test_each_rule_that_forbids_it_points_at_the_section(rule):
+    assert f"**{TITLE}** below" in line_with(rule)
+
+
+# Sentences as they read before this change (commit 2e8e3d343e).
+BEFORE = (
+    "| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 "
+    "idle-at-prompt condition, with retry/failover completion positively established | L1, then "
+    "**API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart "
+    "on this error |",
+    "**API-error continuation.** This is the single contract-owned errored-state response for the "
+    "in-session coordinator; a playbook points here rather than copying its rule. The read-only "
+    "observer and model-free sweep never type, detect this state themselves or acquire a send "
+    "verb.",
+    "Never send this message to a busy, unknown or person/permission-prompt session, a worker "
+    "with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt "
+    "or a blocked/frozen plan.",
+    "A timer never proves failover completion.",
+)
+
+
+@pytest.mark.parametrize(
+    "sentence", BEFORE, ids=["s12", "intro", "protected", "timing"]
+)
+def test_the_api_error_rules_keep_their_sentences(sentence):
+    assert sentence in CONTRACT
+
+
+def test_the_two_cases_are_kept_apart():
+    assert "neither widens the other" in line_with("**API-error continuation.**")
+
+
+@pytest.mark.parametrize(
+    "path",
+    ["commands/coordinator.md", "skills/sc-coordinator-protocol/SKILL.md"],
+)
+def test_the_coordinator_itself_still_never_interrupts(path):
+    text = (SRC / path).read_text(encoding="utf-8")
+    (line,) = [t for t in text.splitlines() if "Interrupt a worker" in t]
+    assert "The coordinator session itself never interrupts" in line
+    assert "`unstick` job" in line and "`~/.claude/WORKER-CONTRACT.md`" in line
+    assert "does not repeat the attempt" in line
+
+
+@pytest.fixture
+def lab(tmp_path, monkeypatch):
+    built = Lab(tmp_path, monkeypatch)
+    built.switch()
+    built.tick()  # the first scan only marks
+    return built
+
+
+def test_a_busy_session_that_meets_every_clause_is_acted_on(lab):
+    assert outcome(lab.tick()) == "resumed"
+    assert lab.term.sent == KEYS
+
+
+def test_a_session_idle_at_a_prompt_after_an_api_error_is_left_alone(lab):
+    """P5 fails: the screen shows no busy status line. That case stays with S12."""
+    lab.term.screen = IDLE
+    got = lab.tick()
+    assert (outcome(got), got.payload["clause"]) == ("not_sent", "screen_not_busy")
+    assert lab.term.sent == []

--- new file tests/core/test_request_loop_recovery_contract.py ---
"""The narrow exception that lets the ``unstick`` job type, in the rules and in the code (issue 1264)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.unstick import act, proof
from superclaude.cli.unstick.policy import RESUME_LINE
from tests.unstick.test_act import IDLE, KEYS
from tests.unstick.test_module import Lab, outcome

SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
CONTRACT = (SRC / "core" / "WORKER-CONTRACT.md").read_text(encoding="utf-8")
TITLE = "Request-loop recovery"


def block(start: str, stop: str) -> str:
    begin = CONTRACT.index(start)
    return CONTRACT[begin : CONTRACT.index(stop, begin + len(start))]


SECTION = block(f"**{TITLE} (issue 1264).**", "**Not covered.**")


def line_with(words: str) -> str:
    (line,) = [text for text in CONTRACT.splitlines() if words in text]
    return line


def test_the_section_states_every_clause_the_limits_the_reach_and_the_line():
    assert re.findall(r"^- \*\*(P\d) ", SECTION, re.M) == [
        f"P{n}" for n in range(1, 10)
    ]
    for words in (
        f"at least {proof.RUN_MIN_AGE_S} s old",
        f"at most {proof.NEWEST_REQUEST_MAX_AGE_S} s old",
        f"less than {act.HELPER_OPEN_CALL_MAX_AGE_S} s ago",
        "At most 2 Escapes, 1 clearing of the input box and 1 resume line per incident",
        "A send with an unknown result is spent.",
        "One attempt per session until it has had a reply.",
        "exactly one recorded terminal, whatever its kind",
        "is reported and never typed into",
        "A `helper_hung` row is never touched.",
        "only from the project's main checkout",
        "`SUPERCLAUDE_UNSTICK_SEND`",
        'verbatim: "B1 - yes.  For all sessions, engine job"',
    ):
        assert words in SECTION, words
    assert f"```text\n{RESUME_LINE}\n```" in SECTION


@pytest.mark.parametrize(
    "rule",
    [
        "A person-started session is never messaged (WC-16)",
        "- Input veto: never interrupt; never type into a busy",
        "The read-only observer and model-free sweep never type",
        "- **Protected sessions and waits.**",
    ],
)
def test_each_rule_that_forbids_it_points_at_the_section(rule):
    assert f"**{TITLE}** below" in line_with(rule)


# Sentences as they read before this change (commit 2e8e3d343e).
BEFORE = (
    "| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 "
    "idle-at-prompt condition, with retry/failover completion positively established | L1, then "
    "**API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart "
    "on this error |",
    "**API-error continuation.** This is the single contract-owned errored-state response for the "
    "in-session coordinator; a playbook points here rather than copying its rule. The read-only "
    "observer and model-free sweep never type, detect this state themselves or acquire a send "
    "verb.",
    "Never send this message to a busy, unknown or person/permission-prompt session, a worker "
    "with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt "
    "or a blocked/frozen plan.",
    "A timer never proves failover completion.",
)


@pytest.mark.parametrize(
    "sentence", BEFORE, ids=["s12", "intro", "protected", "timing"]
)
def test_the_api_error_rules_keep_their_sentences(sentence):
    assert sentence in CONTRACT


def test_the_two_cases_are_kept_apart():
    assert "neither widens the other" in line_with("**API-error continuation.**")


@pytest.mark.parametrize(
    "path",
    ["commands/coordinator.md", "skills/sc-coordinator-protocol/SKILL.md"],
)
def test_the_coordinator_itself_still_never_interrupts(path):
    text = (SRC / path).read_text(encoding="utf-8")
    (line,) = [t for t in text.splitlines() if "Interrupt a worker" in t]
    assert "The coordinator session itself never interrupts" in line
    assert "`unstick` job" in line and "`~/.claude/WORKER-CONTRACT.md`" in line
    assert "does not repeat the attempt" in line


@pytest.fixture
def lab(tmp_path, monkeypatch):
    built = Lab(tmp_path, monkeypatch)
    built.switch()
    built.tick()  # the first scan only marks
    return built


def test_a_busy_session_that_meets_every_clause_is_acted_on(lab):
    assert outcome(lab.tick()) == "resumed"
    assert lab.term.sent == KEYS


def test_a_session_idle_at_a_prompt_after_an_api_error_is_left_alone(lab):
    """P5 fails: the screen shows no busy status line. That case stays with S12."""
    lab.term.screen = IDLE
    got = lab.tick()
    assert (outcome(got), got.payload["clause"]) == ("not_sent", "screen_not_busy")
    assert lab.term.sent == []

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t8-contract-tests.md ---
# Task 8: the test files that read the worker contract

Found on 2026-12-27 by searching `tests/**/*.py` for the file name `WORKER-CONTRACT` (27 files, the new one included below is the 28th).

Loaded through helpers: `tests/skills/api_error_coordinator_sim.py` and `tests/paid/harness.py` / `tests/paid/overlay.py` read it for their callers.

| Folder | Files | Run for this task |
|---|---|---|
| `tests/core` | `test_how_we_work_routing_table.py`, `test_how_we_work_worktree_policy.py`, `test_request_loop_recovery_contract.py` (new) | yes |
| `tests/skills` | `test_worker_contract.py`, `test_worker_contract_decide.py`, `test_spec_panel_stoprule.py`, `test_spec_panel_stoprule_unattended.py`, `test_launch_prompt_handoff.py`, `test_issue_protocol.py`, `test_issue_handoff_agreement.py`, `test_run_use_procedure.py`, `test_implement_unattended.py`, `test_implement_commit_rules.py`, `test_coordinator_startup_contract.py`, `test_closeout_protocol.py`, `test_confirmation_channels.py`, `test_api_error_detection_run.py`, `api_error_coordinator_sim.py` | yes |
| `tests/sweep` | `test_report.py`, `test_cli_contract.py`, `test_asks.py` | yes |
| `tests/docs` | `test_post_release_docs.py` | yes |
| `tests/commands` | `test_worktrees_command.py` | yes |
| `tests/issue_pipeline` | `test_brief.py`, `test_start_fault.py` | no: the launch guard refused the combined command that listed this folder; left to the hosted checks |
| `tests/paid` | `test_harness.py`, `test_terminal_asks_real.py`, `harness.py`, `overlay.py` | no: paid folder, not run from this session |

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
