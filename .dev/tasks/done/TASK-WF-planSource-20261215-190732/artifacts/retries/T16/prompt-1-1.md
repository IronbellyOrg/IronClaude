b5b9dfd7490bf402cc0d0c21082f487c421d9e30
Review one task for spec compliance.

Task brief: ## Task 16: Add the restart, ownership and restart-the-agents rules to the worker contract and its test

Depends on: Task 10, Task 12, Task 13, Task 14, Task 15

In `src/superclaude/core/WORKER-CONTRACT.md`, in `### Run rule` (:97) add bullets for the restart rule: after a restart or resume the coordinator is the standing session that `superclaude coordinator-standing decide` reports as `keep`; a coordinator session never starts another coordinator session, another Run or an automatic second session; a session that finds itself among `extras` or not matched to the record reports to the person and does nothing else. Add the ownership and restart-the-agents rule: after `run-current` and `run-use` the coordinator runs `superclaude coordinator-standing owned --repo <RepoName>`, records the result in its run note and reports the worktrees not under the Run to the person; for each worktree under `not_under_run` it decides whether it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); only for those worktrees it restarts an agent, as a new agent inside its Run through `worker-start --worktree path:<exact path> --agent claude --spec <brief>`; an inactive worktree, or one it has no reason to interact with, gets no agent and is named in the run note. Before the start it finds the prior work: the saved logs of that worktree are found from the ccsession tab records whose line 2 is the worktree path (line 1 is the session id) and looked up by session id in the Claude project folders (`~/.claude/projects/*/<session id>.jsonl`), not by building the folder name; with one prior work agent that log is the input, with several the coordinator picks the most relevant (the issue or branch of the worktree, the most recent activity) from file metadata and the first and last user messages and not by reading whole logs, and says why in its run note; when it cannot pick one it reports to the person and starts nothing. It then runs `/sc:handoff <log> --output <absolute path>` and the brief it sends follows the brief duties of this contract (the `Command:` line, the report directory, the blocked-gate policy line, the commit authorization quoted word for word, the statement that no other outward action can be authorized, the worktree placement) and names the handoff document to Read by its absolute path as its first content line. Still-running old agent: before the start it counts the live agents of the worktree as the handoff duty's count step does. For a worktree with a still-running old agent the order is fixed: first the coordinator generates the handoff document from that old agent's own session log, then it closes the old agent itself under the restart close clause (Task 15), then it starts the new agent inside its Run with `worker-start`; the brief names that handoff document by its absolute path. When the log cannot be found, the document is not written, several old agents are live, an unsettled handoff records the handle (a claim session) or has a missing or unknown claim handle, or the close is not confirmed by a second read of the terminal list, it closes nothing further, starts nothing for that worktree and reports to the person; when the start itself fails or its reply is lost it reports once, names the kept handoff document and never starts again for an uncertain start. Before the close it re-reads the old agent's log size and modified time and regenerates the document once if the log grew (Task 15). At each later wake it re-counts the live agents of the worktrees it restarted and reports a second agent with its terminal handle, closing nothing (the restart close clause covers only the old agent found before the start). State plainly that the coordinator never attaches an existing agent or terminal to a Run. In the ask-net bullets (:154-159) mention that `install-net` creates the job with `--reuse-session` and that `install-net --migrate`, after the owner's go, replaces an old job that still starts fresh sessions. In `tests/skills/test_worker_contract.py` add `RULE_PHRASES` entries (:25) for the restart rule, the ownership rule and the restart-the-agents rule (only needed worktrees, inactive ones left alone, a handoff document from one log, a still-running old agent handled in the order handoff document, close under the restart close clause, start inside the Run, re-count at each wake without closing, no attach) so removing a phrase fails the test, and keep every existing test passing: they parametrize over all `RULE_PHRASES` (:1514, :1812), so use the rule wording the other checks accept (for example, use MUST where a sibling rule does). Do not add a path of the form `src/superclaude/...` inside the contract text (the contract is installed to `~/.claude/`).

Covers: REQ-1399001, REQ-1399002, REQ-1399003

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including new tests that fail when a restart-rule, ownership-rule or restart-the-agents phrase is removed (a mutation test in the style of `test_rule_check_fails_when_rule_removed`).
- The contract text names `decide`, `keep`, `extras`, `owned`, `run-current`, `run-use`, `worker-start` and `/sc:handoff`, states that the coordinator never starts a second coordinator or Run, states that only needed worktrees are restarted and inactive ones are left alone, and states that no existing agent or terminal is attached to a Run.
- The contract text says that for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent under the restart close clause, then starts the new agent inside its Run; that it closes nothing and starts nothing for that worktree, and reports, when the log is not found, the document is not written, several old agents are live, an unsettled handoff records the handle or has a missing or unknown claim handle, or the close is not confirmed; that a failed or lost start is reported once with the kept handoff document named and is never started again for an uncertain start; and that a re-count at each wake reports a second agent without closing anything.
- `test_contract_names_the_safety_net_job_as_the_installer_defines_it` (`tests/skills/test_worker_contract.py:2010`) still passes, and `uv run pytest tests/skills -v` passes.

AC ids (source order): T16.AC1, T16.AC2, T16.AC3, T16.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: b5b9dfd7490bf402cc0d0c21082f487c421d9e30
Diff against the start snapshot: --- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -104,6 +104,12 @@
 - A second Run is made only on the owner's decision given in chat, never on the coordinator's own judgement, and not before the owner has recorded that a disposable test showed `run-use` loses no queued messages, that `/sc:closeout` and the observer handle more than one Run, and that one coordinator can hold a live wait on each Run.
 - A rollover to a new Run never happens while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox no one waits on; it is the owner's decision in chat, and two Runs are never open for new dispatches at once.
 - A fenced or stuck consumer is reported to the person at once and fixed by a `run-use` rebind, not by a new Run.
+- **Standing session after a restart (issue 1399).** After a restart or resume the coordinator is the standing session that `superclaude coordinator-standing decide` reports as `keep`. A coordinator session never starts another coordinator session, another Run or an automatic second session; a session that finds itself among the `extras` of that answer, or that is not matched to the standing record, reports to the person and does nothing else. The verb only answers: it never launches a session, never resumes one by id and never closes a tab.
+- **Ownership report (issue 1399).** After `run-current` and `run-use` the coordinator runs `superclaude coordinator-standing owned --repo <RepoName>`, records the result in its run note and reports the worktrees that are not under the Run to the person. The report is measured and read-only: it attaches nothing, restarts nothing and never gates `decide`.
+- **Restart the agents (issue 1399).** For each worktree under `not_under_run` the coordinator decides whether it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); only for those worktrees it restarts an agent, as a new agent inside its Run through `worker-start --worktree path:<exact path> --agent claude --spec <brief>`. An inactive worktree, or one it has no reason to interact with, gets no agent and is named in the run note. The coordinator never attaches an existing agent or terminal to a Run.
+- **Handoff document for a restarted agent (issue 1399).** Before the start the coordinator finds the prior work: the saved logs of that worktree are found from the ccsession tab records whose line 2 is the worktree path (line 1 is the session id) and looked up by session id in the Claude project folders (`~/.claude/projects/*/<session id>.jsonl`), never by building the folder name. With one prior work agent that log is the input; with several the coordinator picks the most relevant (the issue or branch of the worktree, the most recent activity) from file metadata and the first and last user messages, not by reading whole logs, and says why in its run note; when it cannot pick one it reports to the person and starts nothing. It then runs `/sc:handoff <log> --output <absolute path>`, and the brief it sends follows the brief duties below (the `Command:` line, the report directory, the blocked-gate policy line, the commit authorization quoted word for word, the statement that no other outward action can be authorized, the worktree placement) and names the handoff document to Read by its absolute path as its first content line.
+- **A still-running old agent (issue 1399).** Before the start the coordinator counts the live agents of the worktree as step H4 of the Handoff duty does. For a worktree with a still-running old agent the order is fixed: first the coordinator generates the handoff document from that old agent's own session log, then it closes the old agent itself under the restart close clause (Issue pipeline duties), then it starts the new agent inside its Run with `worker-start`, and the brief names that handoff document by its absolute path. Before the close it reads the old agent's log size and modified time again and regenerates the document once when the log grew. When the log cannot be found, the document is not written, several old agents are live, an unsettled handoff records the handle (a claim session) or has a missing or unknown claim handle, or the close is not confirmed by a second read of the terminal list, the coordinator closes nothing further, starts nothing for that worktree and reports to the person. When the start itself fails or its reply is lost it reports once, names the kept handoff document and never starts again for an uncertain start.
+- **Re-count after a restart (issue 1399).** At each later wake the coordinator re-counts the live agents of the worktrees it restarted and reports a second agent with its terminal handle, closing nothing: the restart close clause covers only the old agent found before the start.
 - Each open Task title is exactly `<owner>/<repo>#<N>` for its issue (for this repository `IronbellyOrg/IronClaude#755`) and is unique among open Tasks, because `/sc:closeout` matches a Task by that exact title when it has no dispatch id.
 - A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13).
 - This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact.
@@ -153,7 +159,7 @@
 
 **Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`, which is more often than the 10 minute delivery limit needs), and never a Monitor or a wait held in one session's memory.
 
-- **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run.
+- **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run. It creates the job with `--reuse-session`, so each later run goes to the job's own live session and no new session is started in the coordinator worktree per run; a job that still starts a fresh session per run is reported as `needs-migration`, and `superclaude asks install-net --workspace <selector> --migrate`, after the owner's go in chat, replaces it (the new job is created and checked first, and the old one is removed by its id; a disabled job stays disabled).
 - **It re-arms itself.** Orca runs the job on its own schedule, so no session re-arms it after an expiry. What can lapse is the job itself (deleted, disabled, or Orca closed), and that is made visible, not hidden.
 - **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The agent the job starts runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch) whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger. Ask coverage leaves out a transcript idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered); such a session's unseen ask is closed as `coverage_excluded`.
 - **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`; when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
@@ -461,7 +467,7 @@
   A handoff whose `outcome` is `failed` or `blocked` is reported and starts nothing. When the coordinator is down the records wait. A coordinator that returns cannot start twice: the start-intent file is an exclusive create and the adoption row refuses a second start.
 - **Asks from a claimed session (issue 980).** The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike. The marker line is WC-20. The claim session is launched by `orca agent launch` and retired in H5, so it never has a Dispatch and its asks go by the marker line; the coordinator's start in H8 is the Run binding, and no handoff step, record or state changes. A handoff whose Dispatch H9 could not read back (`uncertain`) is reported to the person, and its asks reach the person through the marker line only.
 - **Closure clause.** The coordinator may close another session's terminal only when all four hold: its handle is recorded in the handoff; the handle differs from the coordinator's own handle; the handoff is `handed-off`; and the terminal shows an idle empty prompt on two reads 5 minutes apart. Then it runs `orca terminal close --terminal <handle> --tab --json`, and nowhere else. It never closes a terminal whose handle is unrecorded, and it never takes a handle from a list filter. The one other case is the restart close clause, the next bullet: it is the exception to the two sentences just above ("It never closes a terminal whose handle is unrecorded" and "it never takes a handle from a list filter"), because it takes its handle from the exact worktree's terminal list read in the same wake and needs no handoff record.
-- **Restart close clause.** The owner's order (2026-12-15), quoted: "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run". This is the one other case in which the coordinator closes a terminal, and it covers only an old work agent that is still running in a worktree for which the restart-the-agents rule (the Run rule below) restarts an agent. The order is fixed: the handoff document first, then the close, then the start. The coordinator may close that agent's terminal only when all of (a) to (f) hold, in this order. (a) The worktree is one that the restart rule says the coordinator needs to interface with, and the handle comes from the `orca terminal list --worktree path:<exact path> --json` read made in this wake: a connected `claude` terminal of that exact worktree, different from the coordinator's own handle. (b) Exactly one old agent is live there (with several the coordinator closes nothing and reports to the person), and no handoff of that worktree that is not yet `settled` records that handle as its claim session, because a claim session is retired only by H5 under the Closure clause; a not-yet-`settled` handoff of that worktree whose claim handle is missing or recorded as unknown (`claim-handle-unknown`, H5) might be this very session, so with such a handoff nothing is closed and the coordinator reports to the person, who can record the handle, settle the handoff, or match the live agent to the handoff's own Dispatch through `worker-list`. (c) The handoff document was written by `/sc:handoff` from that agent's own session log (found through the ccsession tab record whose line 3 is that handle, line 1 its session id, then `~/.claude/projects/*/<session id>.jsonl`) and is a non-empty file at the absolute path recorded in the run note, before anything is closed; when the log cannot be found, the command fails or the document is empty, nothing is closed and the coordinator reports. (d) The run note records whether the terminal showed an idle empty prompt at that read, any open question or permission prompt waiting on a person that the terminal shows (it is also in the log, so the handoff document carries it), and the size and modified time of the session log at the moment the document was written; no idle check is required, because the owner's order closes a still-running agent. Just before the close the coordinator reads the log's size and modified time again; when they changed it regenerates the document once from the longer log, checks it as in (c), records the size and modified time of that second read in the run note, and closes even if the log grew again after the regeneration, because the agent keeps writing its log while it runs (the session log stays on disk and the run note says the document may miss its tail). (e) It then runs `orca terminal close --terminal <handle> --tab --json` and nowhere else, reads the worktree's terminal list again, and goes on only when that handle is gone; otherwise it starts nothing and reports. (f) In the same wake it starts the new agent with `worker-start --worktree path:<exact path> --agent claude --spec <brief>` inside its Run, so the worktree is left without an agent only for the time of that one start; when `worker-start` fails or its reply is lost, the coordinator reports it once, names the handoff document that stays on disk, settles the uncertain start by reading `worker-list` as H9 does, and never starts again for an uncertain start. The clause does not cover an old tab that Orca restores after the new agent started (the re-count of the restart rule reports it and closes nothing), the claim session of a handoff (H5 and the Closure clause keep governing it), the terminal of a finished worker after a closeout (the O9 order and the Terminal settlement keep governing it), or any terminal that is not in the exact worktree's list.
+- **Restart close clause.** The owner's order (2026-12-15), quoted: "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run". This is the one other case in which the coordinator closes a terminal, and it covers only an old work agent that is still running in a worktree for which the restart-the-agents rule (the Run rule section above) restarts an agent. The order is fixed: the handoff document first, then the close, then the start. The coordinator may close that agent's terminal only when all of (a) to (f) hold, in this order. (a) The worktree is one that the restart rule says the coordinator needs to interface with, and the handle comes from the `orca terminal list --worktree path:<exact path> --json` read made in this wake: a connected `claude` terminal of that exact worktree, different from the coordinator's own handle. (b) Exactly one old agent is live there (with several the coordinator closes nothing and reports to the person), and no handoff of that worktree that is not yet `settled` records that handle as its claim session, because a claim session is retired only by H5 under the Closure clause; a not-yet-`settled` handoff of that worktree whose claim handle is missing or recorded as unknown (`claim-handle-unknown`, H5) might be this very session, so with such a handoff nothing is closed and the coordinator reports to the person, who can record the handle, settle the handoff, or match the live agent to the handoff's own Dispatch through `worker-list`. (c) The handoff document was written by `/sc:handoff` from that agent's own session log (found through the ccsession tab record whose line 3 is that handle, line 1 its session id, then `~/.claude/projects/*/<session id>.jsonl`) and is a non-empty file at the absolute path recorded in the run note, before anything is closed; when the log cannot be found, the command fails or the document is empty, nothing is closed and the coordinator reports. (d) The run note records whether the terminal showed an idle empty prompt at that read, any open question or permission prompt waiting on a person that the terminal shows (it is also in the log, so the handoff document carries it), and the size and modified time of the session log at the moment the document was written; no idle check is required, because the owner's order closes a still-running agent. Just before the close the coordinator reads the log's size and modified time again; when they changed it regenerates the document once from the longer log, checks it as in (c), records the size and modified time of that second read in the run note, and closes even if the log grew again after the regeneration, because the agent keeps writing its log while it runs (the session log stays on disk and the run note says the document may miss its tail). (e) It then runs `orca terminal close --terminal <handle> --tab --json` and nowhere else, reads the worktree's terminal list again, and goes on only when that handle is gone; otherwise it starts nothing and reports. (f) In the same wake it starts the new agent with `worker-start --worktree path:<exact path> --agent claude --spec <brief>` inside its Run, so the worktree is left without an agent only for the time of that one start; when `worker-start` fails or its reply is lost, the coordinator reports it once, names the handoff document that stays on disk, settles the uncertain start by reading `worker-list` as H9 does, and never starts again for an uncertain start. The clause does not cover an old tab that Orca restores after the new agent started (the re-count of the restart rule reports it and closes nothing), the claim session of a handoff (H5 and the Closure clause keep governing it), the terminal of a finished worker after a closeout (the O9 order and the Terminal settlement keep governing it), or any terminal that is not in the exact worktree's list.
 - **Run rule.** The coordinator holds exactly one Run for the work it starts. After a restart it rebinds with `run-use` to the `run_id` of the last open handoff's `execution`; it never runs `run-create` because of a claim wake. For a Dispatch in another Run it reads `worker-list --run <id>` and `task-list --run <id>` (read-only, no bind) at each wake, so a finished worker in an unbound Run is seen and routed to a person. The Run id always comes from Orca, never from the handoff or the brief. Issues 755 and 786 own the Run lifecycle; this rule is the minimum until they settle it.
 - **Closeout.** The Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`. It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask. A handoff no coordinator ever acted on has no Task; closeout then ends the task item as `not_reached`, which is stated and is not a fault.
 - **Identity.** The JSON handoff record is the identity of a handoff. `handoff.md` and `new-session-prompt.md` are bodies only. When sources disagree the order of authority is Orca, then the adoption row, then `handoff.execution`, then a legacy `launch` entry.

--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -30,6 +30,64 @@
             "a session that received an Orca preamble carrying a Task ID and a Dispatch ID"
         ],
     ),
+    # Issue 1399: the standing coordinator session and the restart of the agents of needed worktrees.
+    "restart-standing-session": (
+        None,
+        [
+            "After a restart or resume the coordinator is the standing session that `superclaude coordinator-standing decide` reports as `keep`",
+            "A coordinator session never starts another coordinator session, another Run or an automatic second session",
+            "a session that finds itself among the `extras` of that answer, or that is not matched to the standing record, reports to the person and does nothing else",
+            "it never launches a session, never resumes one by id and never closes a tab",
+        ],
+    ),
+    "restart-ownership-report": (
+        None,
+        [
+            "After `run-current` and `run-use` the coordinator runs `superclaude coordinator-standing owned --repo <RepoName>`, records the result in its run note and reports the worktrees that are not under the Run to the person",
+            "it attaches nothing, restarts nothing and never gates `decide`",
+        ],
+    ),
+    "restart-agents-needed-only": (
+        None,
+        [
+            "only for those worktrees it restarts an agent, as a new agent inside its Run through `worker-start --worktree path:<exact path> --agent claude --spec <brief>`",
+            "An inactive worktree, or one it has no reason to interact with, gets no agent and is named in the run note",
+            "The coordinator never attaches an existing agent or terminal to a Run",
+        ],
+    ),
+    "restart-agents-handoff-document": (
+        None,
+        [
+            "never by building the folder name",
+            "with several the coordinator picks the most relevant",
+            "when it cannot pick one it reports to the person and starts nothing",
+            "It then runs `/sc:handoff <log> --output <absolute path>`",
+            "names the handoff document to Read by its absolute path as its first content line",
+        ],
+    ),
+    "restart-agents-still-running": (
+        None,
+        [
+            "first the coordinator generates the handoff document from that old agent's own session log, then it closes the old agent itself under the restart close clause (Issue pipeline duties), then it starts the new agent inside its Run with `worker-start`",
+            "regenerates the document once when the log grew",
+            "an unsettled handoff records the handle (a claim session) or has a missing or unknown claim handle",
+            "or the close is not confirmed by a second read of the terminal list, the coordinator closes nothing further, starts nothing for that worktree and reports to the person",
+            "never starts again for an uncertain start",
+        ],
+    ),
+    "restart-agents-recount": (
+        None,
+        [
+            "re-counts the live agents of the worktrees it restarted and reports a second agent with its terminal handle, closing nothing",
+        ],
+    ),
+    "ask-net-reuse-session": (
+        None,
+        [
+            "It creates the job with `--reuse-session`",
+            "`superclaude asks install-net --workspace <selector> --migrate`, after the owner's go in chat, replaces it",
+        ],
+    ),
     "unattended-mode": (
         None,
         [
@@ -7036,6 +7094,82 @@
     assert holders == ["- **Closure clause", "- **Restart close clause"]
 
 
+_RESTART_RULES = (
+    "restart-standing-session",
+    "restart-ownership-report",
+    "restart-agents-needed-only",
+    "restart-agents-handoff-document",
+    "restart-agents-still-running",
+    "restart-agents-recount",
+    "ask-net-reuse-session",
+)
+
+
+@pytest.mark.parametrize(
+    ("rule", "phrase"),
+    [(r, p) for r in _RESTART_RULES for p in RULE_PHRASES[r][1]],
+)
+def test_each_restart_phrase_removed_alone_fails_its_rule(
+    rule, phrase, tmp_path, monkeypatch
+):
+    text = _contract()
+    _check_rule(text, rule)
+    assert phrase in text
+    _patched_copy(tmp_path, monkeypatch, text.replace(phrase, ""))
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
+def _run_rule_section(text: str) -> str:
+    start = text.index("\n### Run rule\n")
+    return text[
+        start : text.index("\n### What the coordinator owes each worker", start)
+    ]
+
+
+def test_the_restart_rules_sit_in_the_run_rule_section_and_name_the_verb_vocabulary():
+    section = _run_rule_section(_contract())
+    for token in (
+        "coordinator-standing decide`",
+        "`keep`",
+        "`extras`",
+        "coordinator-standing owned --repo",
+        "`run-current`",
+        "`run-use`",
+        "`worker-start",
+        "`/sc:handoff",
+        "never attaches an existing agent or terminal to a Run",
+        "never starts another coordinator session, another Run or an automatic second session",
+        "inactive worktree",
+    ):
+        assert token in section, token
+    # the restart close clause points back to this section by name
+    assert "(the Run rule section above)" in _bullet(_RESTART_START)
+
+
+def _old_agent_order_is_right(rule: str) -> bool:
+    document = rule.find("first the coordinator generates the handoff document")
+    close = rule.find(
+        "then it closes the old agent itself under the restart close clause"
+    )
+    start = rule.find("then it starts the new agent inside its Run with `worker-start`")
+    return -1 < document < close < start
+
+
+def test_the_still_running_old_agent_order_is_document_then_close_then_start():
+    section = _run_rule_section(_contract())
+    rule = next(
+        ln
+        for ln in section.splitlines()
+        if ln.startswith("- **A still-running old agent")
+    )
+    assert _old_agent_order_is_right(rule)
+    swapped = rule.replace("then it closes the old agent", "then it STARTS").replace(
+        "then it starts the new agent", "then it closes the old agent"
+    )
+    assert not _old_agent_order_is_right(swapped)
+
+
 def _design_records_settlement(lines: list) -> bool:
     return "except row F12" in lines[2] and any(
         re.match(r"## 9\. Terminal settlement\b", ln) for ln in lines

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
