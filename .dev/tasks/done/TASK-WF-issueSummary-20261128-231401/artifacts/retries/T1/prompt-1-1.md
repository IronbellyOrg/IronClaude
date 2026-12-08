95f3ddff0c5a659f61b84074025d6d7f4cde7bb3
Review one task for spec compliance.

Task brief:  Add the API-error continuation rule to the worker contract

Read the Decided block in ./source.md and existing WC-6 and Liveness supervision in src/superclaude/core/WORKER-CONTRACT.md. Add a single coordinator-owned API-error continuation subsection and an errored-state table row referencing it. Update the existing S3/L2/L3 routing only as needed to avoid a second generic nudge or ask. Clarify that continuing an interrupted API request in the same live brief is not a replacement Task. Record the same continuation message and evidence limit as the source.

Acceptance criteria:
T1.AC1: The contract permits input only when a fresh probe establishes both a terminal API error in the latest completed worker turn and all existing S3 idle-at-prompt conditions. A historical error, retry event, proxy count, empty input line or silence alone is insufficient. Recheck immediately before sending.
T1.AC2: Explicit vetoes cover busy/thinking/streaming/in-flight request, automatic retry/backoff/failover, unknown or stale evidence, person/permission prompt, pending ask, sleeping worker, person-started session, settled attempt, frozen/blocked plan and a declared silence or future cooldown/retry-after window. Unknown failover completion means S11, no typing, and L5 with missing evidence. S8 does not turn sleep into permission to restart.
T1.AC3: Timing uses the existing sweep and W/S3 transcript-age conditions without lowering any deadline: check at the next existing sweep after eligibility, normally 10-15 minutes from last progress at the minimum W, longer for declared waits. No timer proves failover completion. Keep costly-probe and declared-window rules.
T1.AC4: The existing L2 table remains the sole numeric cap authority, and API continuation consumes that same allowance. Before input, record incident identity, Task/Dispatch and lineage, evidence times, send intent and the spent allowance in run notes; after the attempt, append the receipt or unknown. Retain the allowance across sweeps/resumes; interruption never refunds it (M1). No turn-start or ambiguous receipt still spends the allowance. A new incident requires substantive resumed work followed by a distinct terminal error, not time or another sweep. Repeated error/no progress or exhausted allowance goes to L5, never a second L3 text or retry loop.
T1.AC5: The prescribed retry message matches ./source.md: retry only the interrupted request within the existing brief; verify uncertain tool effects, do not repeat completed work, and report worker_done when finished. Observe semantic progress at subsequent sweeps; count a real change rather than input acceptance as recovery. Report no progress by the existing 15-minute post-progress reporting deadline or at the next sweep if that deadline already passed; active resumed work is observed, never interrupted.
T1.AC6: WC-6 replacement/restart permissions and budgets, approval/uncertain-launch protections, and observer/sweep read-only behavior remain unchanged. The new rule explicitly distinguishes same-brief continuation from a new Task. The source's screen/recovery limitation is stated honestly, not replaced with a claim of live proof.
Global constraints: 
- Delivery is contract text and tests only: src/superclaude/core/WORKER-CONTRACT.md and tests/skills/test_worker_contract.py. No runtime detector, proxy, observer, sweep classification, scheduler, approval or restart-budget change. Preserve other stories' contract changes, including WC-9 from PR 912.
- The Decided block in ./source.md controls this work. No new owner approval is inferred; this session selects the conservative answers authorized by the iteration story. Follow the existing L2 allowance instead of copying a proxy retry count or a WC-6 failed-start count. Stage .dev/tasks; never stage .dev/issues or generated .claude mirrors.
- Evidence found before planning: historical worker transcripts have synthetic assistant records with isApiErrorMessage true and terminal API Error text; retained #392 evidence has system/api_retry events followed by a backup OK answer and proxy switch logs. Proxy source defaults to three ordinary failures before a switch, with a 300-second first-byte wait and no body timeout after reply start. Silent production failover is normal and these transport counts are not coordinator allowances.
- Screen limit: this session's read-only screen showed an empty input line while busy. The three isolated PTY observations in .dev/issues/901/evidence failed before any request, on argument parsing or theme onboarding. No paired active-failover/error-halt screen or actual resumed-worker recovery was verified. Do not derive a screen-only detector or claim real recovery. If the coordinator cannot positively distinguish a halted turn from automatic retries/failover, the rule must send nothing, classify unknown and report the missing evidence. This limitation is part of the deliverable, not a placeholder.
- Preserve WC-6 settlement, frozen-plan and uncertain-launch protections. No API-error text, expired timer or repeated read authorizes a restart. Issues 774 and 793 retain their separate restart clarification and playbook work. Future playbook text must reference this one rule.


Start sha: 95f3ddff0c5a659f61b84074025d6d7f4cde7bb3
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index e0e09d35d..b32f1ca61 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -80,6 +80,8 @@ A Task's brief cannot change after creation (Orca's `task-update` changes only `
 - A follow-up `send --to dispatch:<id>` is not used to carry a retry's new brief: the Dispatch ID is known only after `worker-start` returns ready, by which time a Claude worker has already received its task on the command line, so the message could arrive after the command started.
 - A live attempt (its terminal still open) settles only when the person directs its cancellation and the coordinator has confirmed quiescence: no tool running, no input accepted, and two reads 5 minutes apart that agree. Context exhaustion, heartbeats and the coordinator's own nudges are not stall proofs. A message from a settled or replaced attempt is logged and shown to the person, never applied.
 
+Continuing an interrupted API request within the same live, unchanged brief under **API-error continuation** below is not a replacement retry Task. It never changes the brief, reopens a settled attempt or relaxes WC-6 settlement, failed-start or restart protections.
+
 ### What the coordinator owes each worker
 
 The contract only works if the brief carries what the command would otherwise ask a person. For each Task the coordinator's brief states:
@@ -119,7 +121,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 | S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "begin your brief", then L5 by 15 minutes |
 | S1 progressing | Token changed within W and a semantic change within 10 minutes | L0 |
 | S2 long step | A declared window, or transcript activity under 5 minutes old | L1 at 10 minutes even inside the window (the window defers only nudges and typed text); past the window, L1, L3, then L5 by 15 minutes |
-| S3 idle at prompt | No token change for W, and all of: the last transcript entry is 5 minutes old or older with no `worker_done` in the final turn; the screen shows an empty prompt with no tool running; no pending ask | L1, L2, L3; L4 only with a stall proof; a third idle episode goes to L5 |
+| S3 idle at prompt | No token change for W, and all of: the last transcript entry is 5 minutes old or older with no `worker_done` in the final turn; the screen shows an empty prompt with no tool running; no pending ask | L1, L2, L3; L4 only with a stall proof; a third idle episode goes to L5. API-error evidence goes through S12 first, never the generic nudge or ask |
 | S4 blocked on a person prompt | `agentWait` is non-null | Capture the screen; L5 at 5 minutes plus Orca's own delay, re-reported every 15 minutes; never answer the prompt |
 | S5 blocked in ask | An open `question` | Answer it, then the ack timeline |
 | S6 context exhausted | Token unchanged for W while heartbeats arrive, or the S3 trigger fires; in both cases screen text such as `Autocompact is thrashing` confirmed by a second read 5 minutes later | Interrupt with "write your handoff file now, then end your turn" (the WC-14 exception); if the turn ends without `worker_done`, L4 within the budget, otherwise L5 and ask the person for a recorded stop |
@@ -128,6 +130,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 | S9 finished but unreported | Contract present, the brief has no `Command:` line after the step that wrote it, and no `worker_done` within one sweep | L1 (read the contract), then L2 "send `worker_done` per WC-5 with `--report-path <path>`", then L5 by 10 minutes after the nudge |
 | S10 settled | `worker_done` received | None |
 | S11 unknown | The deciding evidence is stale or unknown | L1, then as the resulting state; no typed input while S11 |
+| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, with retry/failover completion positively established | L1, then **API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart on this error |
 
 **Answers and acks.** The coordinator never resends a mailbox copy of an answer; the worker confirms each answer with an ack line (WC-12). The ack timeline, from the moment the answer is sent:
 
@@ -151,7 +154,7 @@ The typed copy is one line:
 | L0 observe | Watch only | Always | None |
 | L1 probe | Read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat` | A trigger fired | Every sweep; at most 2 costly probes per triggered worker per sweep |
 | L2 nudge | Typed with `--wait-submit`; the S6 variant is an interrupt plus a handoff request | L1 confirms S3, S9 or S6 at an identified prompt | 1 per incident, 2 per lineage; a nudge with no turn start still counts |
-| L3 ask | Typed: "Reply with `status`: current step, what you are waiting for" | L2 failed once and the state is still ambiguous | 1 per incident |
+| L3 ask | Typed: "Reply with `status`: current step, what you are waiting for" | L2 failed once and the state is still ambiguous, except an API-error incident (S12 goes to L5, not a second typed message) | 1 per incident |
 | L4 restart with resume note | Reconcile, stop the worker, settle it, set the old Task `failed --result cancelled`, create a new Task | Only with an Orca stall proof, or a person-directed cancellation with confirmed quiescence (WC-6), and only within the restart budget | 1 per rolling 60 minutes, 2 per lineage; WC-6's three-failed-starts rule also applies, whichever is stricter |
 | L5 report to the person | Report the state, its evidence and what was tried | Any person-only state, or any cap reached | S4 is re-reported every 15 minutes |
 
@@ -165,6 +168,20 @@ The nudge, typed with `--wait-submit` and its receipt logged:
 [coordinator liveness check <UTC time>] If a step is running, ignore this and continue. If your turn ended before worker_done, continue with your next Command: line now. If all Command: lines are done, send worker_done per WC-5. Do not restart finished steps.
 ```
 
+**API-error continuation.** This is the single contract-owned errored-state response for the in-session coordinator; a playbook points here rather than copying its rule. The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb.
+
+- **Presentation and evidence limits.** An isolated interactive CLI/fake-gateway comparison showed silent within-request failover staying busy with an interrupt indicator, then answering without another user message. A terminal API halt showed an `API Error` and a retry-ready prompt; its transcript carried a synthetic assistant `isApiErrorMessage: true` with a terminal stop reason. Ordinary automatic retries can instead produce `system/api_retry` events before a backup answer. These observations are not a screen-text classifier or proof of real worker recovery; CLI wording may vary. Empty input, an old error, a proxy failure count, a retry event or elapsed silence alone is never permission to type.
+- **Eligibility is a conjunction.** L1 must establish a terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition, including W, transcript age, no `worker_done`, an empty prompt, no running tool and no pending ask. Positive current screen/transcript evidence must also establish that the turn has ended and automatic retry/backoff and silent failover have ended: no busy/thinking/streaming/in-flight request or interrupt indicator. Refresh the evidence immediately before sending. If any condition, including failover completion, is stale or unknown, use S11, send nothing and report the missing evidence through L5; never fall back to the generic S3 nudge or L3 ask on API-error text.
+- **Protected sessions and waits.** Never send this message to a busy, unknown or person/permission-prompt session, a worker with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt or a blocked/frozen plan. Preserve declared silence and future retry-after/cooldown windows; probe-only observation inside a declared window never authorizes input. Exited or unknown liveness while sleeping is not permission to poke or restart.
+- **Timing stays unchanged.** Inspect eligibility at the next existing sweep after the W/S3 conditions are met, normally 10-15 minutes from last semantic progress at the minimum W, longer for declared waits. Preserve the costly-probe limit and every existing deadline. A timer never proves failover completion.
+- **One shared allowance.** This message consumes the existing L2 nudge allowance; the L2 table is the sole numeric cap authority, shared with ordinary nudges rather than an extra retry budget. Identify the incident by its terminal error event and the current Task ID, Dispatch ID and lineage. Before input, durably record that identity, evidence times, send intent and the spent allowance in run notes; if recording fails, send nothing. Recheck eligibility immediately before the actual send and veto input if it changed. After the attempt, append the receipt or an explicit unknown outcome. Interruption, uncertain receipt or no proven turn start never refunds the allowance; retain it across sweeps and coordinator resumes. If accounting cannot be recovered, send nothing and report. A new incident requires substantive resumed work followed by a distinct terminal API-error halt; a timer, another sweep, repeated error text or an uncertain receipt cannot reset it. Proxy failure counts and the CLI's automatic retry count neither spend nor reset this coordinator allowance.
+- **Send, observe, report.** Send the message below through the existing L2 typed-send path with `--wait-submit`, once for the incident and only while eligible. Input acceptance is not recovery: observe substantive semantic progress at subsequent sweeps without interrupting resumed work. On repeated error, no progress or exhausted allowance, use L5, never a second L3 text, retry loop or L4 restart based on the API error. Report no progress by the existing 15-minute deadline after last semantic progress, or at the next sweep if it already passed; sending or receiving a receipt does not reset that clock. Report identity, evidence, allowance, send outcome and progress or uncertainty.
+- **Continuation only.** Retry only the interrupted request within the same live brief; verify uncertain tool effects before repeating them and do not repeat completed work. This is not a new WC-6 retry Task, does not settle an attempt and grants no restart permission. WC-6, approval/uncertain-launch protections and restart budgets remain unchanged. Actual coordinator-to-worker recovery and its waiting-period timing remain unverified by static contract tests or the isolated presentation comparison.
+
+```text
+[coordinator API-error recovery <incident>] Your last turn ended on an API error. Retry the interrupted request and continue your existing brief from the first unfinished step. Verify any uncertain tool effect before repeating it; do not restart finished steps. If all Command: lines are done, send worker_done per WC-5.
+```
+
 **The resume note.** An L4 restart puts this note in the new Task's brief, after the guard line and before the `Command:` lines. The new Task gets its own report directory; the old one is read-only input. For `/sc:implement`, its own `E-RESUME-NEEDED` re-run takes priority.
 
 ```text

Codegraph context
index_state: fresh
checked_at: 2026-11-28T23:21:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-901
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-901
call codegraph only when index_state: fresh, never to widen scope
Q2b used Grep/Read floor for Markdown. Dependents outside diff: tests/skills/test_worker_contract.py (actual contract reader), src/superclaude/cli/install_core.py (installs core Markdown unchanged), src/superclaude/commands/sweep.md (read-only sweep references contract).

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
