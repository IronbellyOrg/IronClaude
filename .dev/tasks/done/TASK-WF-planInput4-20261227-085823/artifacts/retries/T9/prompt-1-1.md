3edfefb06351ccdd8abfe7f83a99531347e32bf5
Review one task for spec compliance.

Task brief: ## Task 9: Document the job, the proof rule, the switch and the supervised live run as text for a person

Covers: REQ-1264007

Depends on: Task 7, Task 8

Edit `docs/developer-guide/sweep-engine.md`: a section on the `unstick` job (what it reads, the proof rule P1 to P9, the sequence with its checks, the limits, the record and the report, the switch `SUPERCLAUDE_UNSTICK_SEND`, which names the one main checkout that sends (M-15), the main-checkout rule, the seconds of Task 6, that the sweep and the watcher stay read-only). It names every limit: one run on one client version on a scripted gateway stands behind the key behaviour (Task 2); the busy check and `idle_prompt` read screen text that a client update can change, in which case a check fails and nothing is sent; a session the sweep did not read completely is not helped; a session with no single recorded terminal is reported only; helpers are never acted on, and a parent whose helper wrote since the run began, or whose helper log ends in a tool call without a result and was last written less than 7200 s before the check, is not touched, a safe-side rule whose need was not observed (M-13); a helper silent for more than 2 hours inside one tool call can be interrupted along with its parent (F5 of coord-review2); a session can end interrupted and not resumed, which is reported; one attempt per session until it has had a reply.

Edit `docs/developer-guide/sweep-engine-runbook.md`: a new entry "Supervised live run of the request-loop sender", written as steps for a person after the owner's go, with its pass condition (a real hung session shows outcome `resumed` and returns to accepting instructions), its fail action, the rollback (remove the variable from the cron line), and a results-table row that reads "Not run". The entry is text; nothing in it is run by this plan. Keep `tests/engine/test_runbook.py` passing.

Write `./artifacts/t9-not-built.md`: the sender is built and off; switching it on and the supervised live run on a real hang are not done and need the owner's go in chat; the pull request therefore refers to issue 1264 and does not close it. It also lists, for the coordinator, the reach limit of the Constraints in one sentence.

Acceptance criteria:
- `docs/developer-guide/sweep-engine.md` states each of P1 to P9 and the limits in the same terms as the contract section of Task 8, and names every limit listed above.
- The runbook entry exists with pass condition, fail action and rollback, its results row reads "Not run", and `tests/engine/test_runbook.py` passes.
- `./artifacts/t9-not-built.md` names the two open items and why, and the reach limit; no document of this task says the sender is enabled, live or verified on a real hang.
- `make lint` and `make verify-sync` pass.


AC ids, in order of the bullets: T9.AC1, T9.AC2, T9.AC3, T9.AC4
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


Start sha: 3edfefb06351ccdd8abfe7f83a99531347e32bf5
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t9-not-built.md b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t9-not-built.md
new file mode 100644
index 0000000000..56e6d7f648
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t9-not-built.md
@@ -0,0 +1,12 @@
+# Task 9: what this build does not do
+
+The sender is built and off. Two things are not done, and each needs the owner's go in chat:
+
+1. **Switching it on.** No machine has `SUPERCLAUDE_UNSTICK_SEND` set by this work, and nothing was installed. Why: the plan leaves the switch to the owner.
+2. **The supervised live run on a real hung session.** The runbook entry is text and its results row reads "Not run". Why: it needs the merged job on the cron tick and the owner present.
+
+The pull request therefore refers to issue 1264 and does not close it.
+
+Reach, for the coordinator, in one sentence: the job can act only on a session with exactly one recorded terminal whose log the sweep read completely, and on the build machine no worker row carried a session log, so as the sweep joins logs today it would not act on workers there.
+
+Also open before any switch-on: a worker session resumed in another terminal pane can read as not replaced, and nothing excludes it.
diff --git a/docs/developer-guide/sweep-engine-runbook.md b/docs/developer-guide/sweep-engine-runbook.md
index aaf1ca2ec6..82f7ccddba 100644
--- a/docs/developer-guide/sweep-engine-runbook.md
+++ b/docs/developer-guide/sweep-engine-runbook.md
@@ -13,6 +13,7 @@ This runbook holds the live steps of the Sweep Engine stage 2 work, each written
 7. [Retire the in-chat prompt (LC8) and LC9](#retire-the-in-chat-prompt-lc8-and-lc9)
 8. [State recovery](#state-recovery)
 9. [Seed-input record (D-1)](#seed-input-record-d-1)
+10. [Supervised live run of the request-loop sender](#supervised-live-run-of-the-request-loop-sender)
 
 ## Results table
 
@@ -37,6 +38,7 @@ One row per owner gate. After the owner's go and a real run, the agent that ran
 | Live no-change chat check | an hour of quiet ticks leaves no line in the coordinator chat | **Not run** (recorded 2026-12-22). Source: the plan; the coordinator records it under the owner's typed go. |
 | Cutover live | [Cron cutover](#cron-cutover-fu-4) | **Read on the host, read-only, on 2026-12-23 at 04:06Z:** the crontab line that ticks this checkout (`crontab -l` line 16) is `* * * * * ORCA_CLI_COMMAND=/home/coder/.config/orca/linux-orca-cli-shim/orca /home/coder/workspaces/worktrees/IronClaude/Coordinator/.venv/bin/superclaude engine tick --root /home/coder/workspaces/IronClaude >> /home/coder/.aidev/logs/engine-tick-ironclaude.log 2>&1`, with no `--module` flag. `engine status`, run with that binary, showed `sweep`, `asks` and `coord_watch` each `healthy status=success` (last attempts 04:05:53Z to 04:05:55Z), and the watcher's `watch.json` held `seeded: true`, run `run_194a4f5c4a71`, with the sources `pr` and `workers`. Today (2026-12-23) that line runs the Coordinator checkout's build. The saved previous crontab (`.dev/handoffs/crontab-before-decide-20261223.txt` line 16 in the Coordinator checkout, file time 03:35:59Z) ran `/usr/local/bin/superclaude` (6.5.0). **Reported by the coordinator, not observed by the agent that wrote this row:** the cron line has run since 2026-12-21 (run notes line 65). The binary it names changed on 2026-12-23 at about 03:32Z from the installed release to the Coordinator checkout, on the owner's go, for the Decide trial, planned until 2027-01-06 (run notes line 467 records the change). As a statement of what runs now, this row supersedes the "still running" statement of the "Cron install" row and the "not seeded" statements of the older rows, which stay as records of their dates. Sources: the readings above, and the coordinator's run notes `.dev/handoffs/run-notes-20261220.md` and its message of 2026-12-23. |
 | Inbox source | the watcher's inbox source (`orca inbox`, peek only) | **Read on the host, read-only, on 2026-12-23 at 04:06Z:** the newest scan (`observed_at` 04:05:04Z) lists `orca inbox` as `unscanned` with `orca exited 1: error: no_active_sender_terminal: Could not determine the calling terminal for this orchestration command. Pass --terminal ...`, and `watch.json` holds no inbox source. So on this host no `inbox_new` wake can be sent. That includes the refused-report notice of the worker contract (WC-22), which arrives as an inbox message: the watcher does not announce it, and the coordinator sees it only when it reads its inbox itself. Not fixed by this change. Source: that reading of the scan and of `watch.json`. **Added on 2026-12-23, with the change that reads the listing instead.** Cause, read on the host, read-only, on 2026-12-23 under a cron-like environment: `orchestration check` needs a calling terminal, and `orchestration inbox` works without one. Reported by the coordinator on 2026-12-23, not observed by the agent that added this: `msg_71f98dd21b95` was listed `handled=false` twice and `handled=true` after `check` read it. The code now reads `orchestration inbox --terminal run:<run> --limit 200 --json` and keeps unread rows. A `read` result for this source from the engine tick on the host is not recorded yet. |
+| Request-loop sender live run | [Supervised live run](#supervised-live-run-of-the-request-loop-sender) | **Not run.** The job is built and off. Source: the plan of issue 1264. |
 
 ## X-006 live send check
 
@@ -154,3 +156,18 @@ comm -13 <(jq -r '.rows[].row_id' <absolute path of the checkout>/.dev/sweeps/la
 ```
 
 **Record.** When the host files exist, the agent that runs it writes into the "D-1" row of the results table: the date, the three commands, the state folder read, and the output quoted. Ids the last command prints are baseline rows missing from the scan; a non-empty list is reported to the owner, and "none" is recorded as "none". When a file is missing, the row stays "Not run" and says which file was missing.
+
+## Supervised live run of the request-loop sender
+
+Steps for a person, after the owner's go in chat. Nothing here has been run. The job is described in [sweep-engine.md](sweep-engine.md#the-unstick-job).
+
+1. Pick a moment when a session is really hung: the sweep report lists it under "Sessions in a request loop" with `hung`, and the session is one you can watch.
+2. Read the report's "Recent recovery outcomes": a `would_act` entry for that session shows the first check passes. A `not_sent` entry names the check that failed; stop there.
+3. Copy the crontab (`crontab -l > crontab.before`), then add `SUPERCLAUDE_UNSTICK_SEND=/absolute/path/of/the/main/checkout` before the command on the engine line, in the same place as `ORCA_CLI_COMMAND`.
+4. Watch the session for two ticks of the sweep (up to 10 minutes).
+
+**Pass condition:** the real hung session shows outcome `resumed` and returns to accepting instructions.
+
+**Fail action:** any other outcome, or a session that does not accept instructions, is a failure. Remove the variable, type into the session by hand if it is left interrupted, keep `outcomes.jsonl` from the job's state folder and report it on issue 1264.
+
+**Rollback:** remove the variable from the cron line (or restore `crontab.before`). The job then sends nothing.
diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 8b4191a6d7..b932e29958 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -22,6 +22,7 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 8. [Follow-ups FU-1 to FU-9](#follow-ups-fu-1-to-fu-9)
 9. [Open items for the owner](#open-items-for-the-owner)
 10. [The decision ledger](#the-decision-ledger)
+11. [The unstick job](#the-unstick-job)
 
 ## The four answers
 
@@ -196,3 +197,63 @@ Design details still to confirm: the exit codes of `engine tick`, the names `Tic
 ## The decision ledger
 
 The outstanding-decision ledger (issue 989) keeps the owner's unresolved questions and the owner's own answers in append-only files under `.dev/decisions/`. The record format, the flag reasons, the event ids, the exit tokens of the ledger commands and worked examples are in `docs/reference/decision-ledger.md`; this guide lists only the files the ledger adds to the engine's state. The ledger commands (`outstanding`, `answer`, `decided`, `repair` and `retire-copy`) are on the existing `superclaude asks` group.
+
+## The unstick job
+
+Issue 1264. A session can stay busy for hours on a model request that is never answered. `unstick` is the fourth tick module (`src/superclaude/cli/unstick/`): it presses Escape and types one fixed line into a session that is proven hung. It is built and it is off. It has not been run on a real hung session.
+
+**What it reads.** The sweep's scan of the same tick (the object `detail.request_loop` of each row), then, for one candidate, that session's log and helper logs, the terminal records, the terminal's details and its screen. The sweep and the change watcher stay read-only: they gain no send or key command and never import the job.
+
+**The switch.** `SUPERCLAUDE_UNSTICK_SEND` in the engine's process must hold the absolute path of the project's main checkout. That names the one checkout that sends. A worktree checkout, another project and an unknown project never send, also with the variable set. Without it the job runs the first check on a candidate, records what it would do and sends no key and no message.
+
+### The proof rule
+
+A session is **proven hung** only when every clause holds. A clause that is false, unknown, unreadable or missing before the first key means the session is not touched and nothing is typed. A check that fails after the first Escape stops every further key; the session can then be left interrupted and not resumed, with the fixed line typed but not sent, and it is reported as such. Two words are exact here. The log was **read completely** when it was read without an error and the part read starts at the first byte or holds an `assistant` or `user` record before the run's first request. A **real reply** is an `assistant` record whose model is not `<synthetic>`, so an API-error notice is not one.
+
+- **P1 Mark.** The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
+- **P2 Age.** The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
+- **P3 Confirmed.** The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans.
+- **P4 Fresh log.** Read again immediately before every key, the session log holds no `assistant` or `user` record of the session itself (helper records are P7's) after the run's first request and no message is queued. Before the first Escape the run must also still be the current one. After the job's own Escape the client's one interrupt notice is excepted.
+- **P5 Fresh screen and same conversation.** Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw, no other session log in the same log folder was written after the run's first request, the program in the terminal is the client, the screen shows the client's busy status line and the input box holds no unsent text.
+- **P6 Protected states.** The row does not wait on a person or a permission prompt, has no open ask and is not a replaced attempt; a worker row's attempt is also running, not settled (a row built from a session log alone has no attempt to check). A wait or sleep started by a tool call ends the request run, so it is never marked; a silence window declared in a heartbeat (`expect_silence_min`) or a retry-after time is not read and does not stop the job.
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
+### The sequence
+
+At most one candidate per tick: first those whose fresh check did not fail on the last tick, then the oldest first request.
+
+1. Check, before any key: the log, the helper logs, the terminal records, the other logs of the folder, the program in the terminal and the screen.
+2. Escape. Then the log and the screen again. If the screen still says busy, one second Escape.
+3. The box must hold nothing or the old request. Clear it, then check it is empty.
+4. Type the fixed line without Enter. Press Enter only when the box holds exactly that line.
+5. The outcome is `resumed` only when the log holds the line as a new `user` record.
+
+Every terminal call is limited to 4 s and is never retried. A send with no clear answer ends the incident as `uncertain`. Other final outcomes are `interrupted_not_resumed`, `still_busy` and `refused`.
+
+**The seconds.** 11 terminal calls of at most 4 s, 5 waits of 2 s and 5 s for reading the logs make 59 s; with 6 s for what runs before, the job's time limit is 65 s. The tick limit is 300 s: 100 (sweep), 45 (asks), 60 (watcher), 65 (unstick) and 30 of overhead.
+
+**Record and report.** One line per entry in `outcomes.jsonl` of the job's state folder, the list "Recent recovery outcomes" in the sweep report (24 hours; up to 1800 s old, because a quiet tick reuses the last report) and one `[UNSTICK]` status message to the coordinator Run. No entry or message holds log or screen text.
+
+### Limits
+
+- One run on one client version against a scripted gateway stands behind the key behaviour.
+- The busy check and the empty-prompt check read screen text that a client update can change. A check then fails and nothing is sent.
+- A session the sweep did not read completely is not helped.
+- A session with no single recorded terminal is reported only. A person's session that has a terminal record can be typed into.
+- Helpers are never acted on. A parent whose helper wrote since the run began, or whose helper log holds a tool call without a result and was last written less than 7200 s before the check, is not touched. This is a safe-side rule whose need was not observed.
+- A helper silent for more than 2 hours inside one tool call can be interrupted along with its parent.
+- A session can end interrupted and not resumed. That is reported.
+- One attempt per session until it has had a reply.
+- A box that shows a large paste or a slash command does not match the old request: the job stops after the Escape.
+- A message the person queued is submitted by Escape, so a session with a queued message is not touched.
+- The program check uses the terminal program's name for the running client; it was not observed to change when another program takes over.
+- A worker session resumed in another terminal can read as not replaced, and nothing excludes it.
+- As the sweep joins logs to workers today, worker rows on the build machine carried no session log, so the job could not act on them there.

--- new file .dev/tasks/to-do/TASK-WF-planInput4-20261227-085823/artifacts/t9-not-built.md ---
# Task 9: what this build does not do

The sender is built and off. Two things are not done, and each needs the owner's go in chat:

1. **Switching it on.** No machine has `SUPERCLAUDE_UNSTICK_SEND` set by this work, and nothing was installed. Why: the plan leaves the switch to the owner.
2. **The supervised live run on a real hung session.** The runbook entry is text and its results row reads "Not run". Why: it needs the merged job on the cron tick and the owner present.

The pull request therefore refers to issue 1264 and does not close it.

Reach, for the coordinator, in one sentence: the job can act only on a session with exactly one recorded terminal whose log the sweep read completely, and on the build machine no worker row carried a session log, so as the sweep joins logs today it would not act on workers there.

Also open before any switch-on: a worker session resumed in another terminal pane can read as not replaced, and nothing excludes it.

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
