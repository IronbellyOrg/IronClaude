b4350c681cf8913d3cd1fc939157d1d4f5836e69
Review one task for spec compliance.

Task brief: ## Task 12: Write the WC-16 and "Liveness supervision" contract text

Depends on: Task 10

Make the edits of DA-8 in src/superclaude/core/WORKER-CONTRACT.md (`### WC-16. Coordinator loop`, and `### Liveness supervision` under "The wait.", "Per type", "The sweep." and a new "Change watcher (issue 1347)" block after "Ask safety net (issue 980, decision 4)") and in docs/designs/orchestrator-mode.md (`### WC-16. Coordinator loop`), using the replacement texts of .dev/brainstorms/20261204-issue-757-sweep-outside-session/merged-requirements.md section 8 with the engine wording of DA-8. In WORKER-CONTRACT.md the wait command keeps `--timeout-ms 300000`. In tests/skills/test_worker_contract.py remove the pin 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"' (it quotes text Edit 2 removes), replace the pin "Every coordinator start and wake runs `superclaude asks net-status`" (Edit 9 changes it to "start, wake and wait timeout" and adds `superclaude engine status`) with pins for start, wake, timeout and both status commands (P1), add pins for the new sentences derived from the file after the edit, and add the sentence-level parity test: each sentence that Edit 2 puts into `### WC-16. Coordinator loop` appears verbatim in both files, and "keeps that pass scheduled" and "Phase 1 adds this duty, not a scheduler." appear in neither. Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- T12.AC1: `uv run pytest tests/skills/test_worker_contract.py -q` passes, and a test fails when one of the new sentences is removed from either file.
- T12.AC2: Both files hold the `[SWEEP-CHANGE]` receiver rule (Edit 3 and 4) and the `superclaude engine status` start, wake and timeout rule (Edit 9); neither file contains `coord-watch set-run`, and `--timeout-ms 300000` is still in the wait command.
- T12.AC3: The old "Every coordinator start and wake runs `superclaude asks net-status`" pin is gone and pins for start, wake, timeout, `superclaude asks net-status` and `superclaude engine status` pass (P1).
- T12.AC4: `make verify-sync` passes, and `git status` shows nothing staged under `.claude/`.
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: b4350c681cf8913d3cd1fc939157d1d4f5836e69
Diff against the start snapshot: diff --git a/docs/designs/orchestrator-mode.md b/docs/designs/orchestrator-mode.md
index 5e594d909..81710144b 100644
--- a/docs/designs/orchestrator-mode.md
+++ b/docs/designs/orchestrator-mode.md
@@ -683,7 +683,7 @@ Two new primitives, edited in `src/superclaude/` and copied by `make sync-dev`.
 ```markdown
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in its run notes is due or a pass skipped by the 5-minute bound is waiting, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, reads the sweep report `latest.json` when it is fresh and scoped to its Run, else runs `/sc:sweep` and reads its report, before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. No session schedules this pass, and the coordinator keeps no recurring prompt, `/loop`, Monitor or scheduled task for it in its session. Two jobs run outside every session and without a model: the ask safety net and the change watcher, both described under `### Liveness supervision`. Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding. Both re-create nothing by memory and depend neither on this pass, nor on a wait that expired, nor on one coordinator session staying open. Neither job decides anything: the classes stay those of WC-10, and the coordinator decides and acts. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
 ```
 
 The appended sentence closes a gap the panel found (SP-27): the end condition names "admission or rejection recorded", but `/sc:sweep` has no source for that record, so the text says where it lives and that `/sc:sweep` cannot see it. It adds no pin. The text holds no lock sentence (SPEC line 410).
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a07695ca5..cf14678c1 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -131,12 +131,13 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 
 - `--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`, and shared by every wait on one Run inbox.
 - The coordinator handles every message in the batch and writes one run-notes line per message ID before it sends `--ack`. If the notes write fails, the batch is not acked.
+- A `[SWEEP-CHANGE]` event id is recorded as `received` in the run notes before `--ack` and as `handled` only after current-state processing succeeds. On every start, resume and later turn the coordinator resumes every event that is `received` but not `handled`; unavailable evidence leaves it unhandled. A repeated event id that is already `handled` is logged and acked. A `supersedes` chain covers earlier work only when every retained obligation is processed. Outward actions use stable semantic action keys and durable completion evidence; an action whose destination cannot dedupe is reported as uncertain, never promised exactly once.
 - An unknown type puts its sender in S11 and is shown to the person, never silently acked.
 - `worker_done`, `question`, `escalation`, `handoff` and `merge_ready` are checked against the sender's current Task ID and Dispatch ID; a mismatch is quarantined: logged and shown to the person, never applied.
 - After three empty waits in a row, the coordinator enumerates its workers with `worker-list`.
-- Per type: `heartbeat` updates the worker's heartbeat record and is never a stall proof; a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it; a `status` carrying an ack line goes to the ack rules below, one naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line and is otherwise logged, any other is logged; `worker_done` opens the contract, and a second one for the same dispatch is logged and ignored; a `question` is answered with `reply --id` or forwarded to the person, and starts the ack clock; an `escalation` gets L1, then L5; a `decision_gate` goes to the person; a `handoff` leaves any new work to the coordinator's decision (WC-13); a `merge_ready` merges only on the person's instruction, or under standing order O5 for the owner's own pull requests; a `dispatch` is logged as unexpected. The coordinator never sends or synthesizes `worker_done` for a worker.
+- Per type: `heartbeat` updates the worker's heartbeat record and is never a stall proof; a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it; a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the change watcher, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, and never judged by its sender; it is never S9, never an ack line and never a stall proof; the coordinator records its event id as `received` before `--ack`, reads the sweep report at once when it is fresh and scoped to this Run (else runs `/sc:sweep`), whatever the 5-minute bound on "The sweep.", acts under the state table, and records the event id as `handled` only after that processing succeeds; a payload that fails these checks is logged and shown to the person; a `status` carrying an ack line goes to the ack rules below, one naming a report path or saying the work is complete sets S9 when the brief has no later `Command:` line and is otherwise logged, any other is logged; `worker_done` opens the contract, and a second one for the same dispatch is logged and ignored; a `question` is answered with `reply --id` or forwarded to the person, and starts the ack clock; an `escalation` gets L1, then L5; a `decision_gate` goes to the person; a `handoff` leaves any new work to the coordinator's decision (WC-13); a `merge_ready` merges only on the person's instruction, or under standing order O5 for the owner's own pull requests; a `dispatch` is logged as unexpected. The coordinator never sends or synthesizes `worker_done` for a worker.
 
-**The sweep.** After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep: one `worker-list`, one prompt-wait listing (`worktree ps --agent-wait`) and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record (arrival time, progress token, declared window). Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep. Each of those listings is first filtered to the coordinator's own project (WC-19).
+**The sweep.** After every wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in the run notes is due or a pass skipped by this bound is waiting, at most once every 5 minutes, the coordinator runs one sweep: one `worker-list`, one prompt-wait listing (`worktree ps --agent-wait`) and one `stat` per worker contract path (WC-11), updating each worker's heartbeat record (arrival time, progress token, declared window). Costly probes (transcript tail, screen read) run only for workers a trigger fired for in this sweep. Each of those listings is first filtered to the coordinator's own project (WC-19). A pass skipped by the 5-minute bound re-arms the wait with the time left in the window. Reading the sweep report for a validated `[SWEEP-CHANGE]` wake is not bound by this limit.
 
 - Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`, or the worker's declared `expect_silence_min`, capped at 45 minutes.
 - A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
@@ -155,7 +156,9 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run.
 - **It re-arms itself.** Orca runs the job on its own schedule, so no session re-arms it after an expiry. What can lapse is the job itself (deleted, disabled, or Orca closed), and that is made visible, not hidden.
 - **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The agent the job starts runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch) whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger. Ask coverage leaves out a transcript idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered); such a session's unseen ask is closed as `coverage_excluded`.
-- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start and wake runs `superclaude asks net-status`; when it reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
+- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`; when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
+
+**Change watcher (issue 1347).** A model-free job, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>` when a row changed, appeared or is gone from the sweep, or a decision first became outstanding. It takes the Run from that report, so no command binds it, and it never runs a sweep of its own and never decides anything. Its health is shown by `superclaude engine status`, which the coordinator reads beside `superclaude asks net-status` on every start, wake and wait timeout; a lapse is reported to the person, and reinstalling it needs the owner's go. It runs from one owner-approved crontab line.
 
 | State | Trigger | Response |
 |---|---|---|
@@ -370,7 +373,7 @@ For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` worke
 
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep": polling of every open worker session for asks is a recurring Orca automation that re-creates nothing by memory, and it does not depend on this pass, on a wait that expired, or on one coordinator session staying open. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them. The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in its run notes is due or a pass skipped by the 5-minute bound is waiting, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, reads the sweep report `latest.json` when it is fresh and scoped to its Run, else runs `/sc:sweep` and reads its report, before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. No session schedules this pass, and the coordinator keeps no recurring prompt, `/loop`, Monitor or scheduled task for it in its session. Two jobs run outside every session and without a model: the ask safety net and the change watcher, both described under `### Liveness supervision`. Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding. Both re-create nothing by memory and depend neither on this pass, nor on a wait that expired, nor on one coordinator session staying open. Neither job decides anything: the classes stay those of WC-10, and the coordinator decides and acts. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them. The `/sc:sweep` report holds only the coordinator's own project, because the sweep command reads only the project of its checkout root; a row that still looks foreign is ignored under WC-19.
 
 ### WC-19. Project scope of every listing
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 2c3a75ebd..7c44c475e 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -310,8 +310,64 @@ RULE_PHRASES = {
             "as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch)",
             "a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it",
             "the line `last sweep older than the delivery limit`",
-            "Every coordinator start and wake runs `superclaude asks net-status`",
-            'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"',
+            # issue 1347 (P1): the one status check of start and wake became start, wake and wait
+            # timeout and gained the engine's status; each part is pinned on its own below
+            "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`",
+        ],
+    ),
+    # Issue 1347: the change watcher, its receiver rule and the status reads (Edits 3, 4, 6, 8, 9)
+    "net-status-reads": (
+        None,
+        [
+            "Every coordinator start,",
+            "start, wake and wait timeout runs",
+            "wake and wait timeout runs",
+            "`superclaude asks net-status`",
+            "`superclaude engine status`",
+            "when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes",
+        ],
+    ),
+    "change-watcher": (
+        "**Change watcher (issue 1347).**",
+        [
+            "**Change watcher (issue 1347).** A model-free job, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes",
+            "sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>`",
+            "It takes the Run from that report, so no command binds it, and it never runs a sweep of its own and never decides anything.",
+            "Its health is shown by `superclaude engine status`, which the coordinator reads beside `superclaude asks net-status` on every start, wake and wait timeout",
+            "reinstalling it needs the owner's go",
+            "It runs from one owner-approved crontab line.",
+        ],
+    ),
+    "sweep-change-receiver": (
+        None,
+        [
+            "a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the change watcher, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, and never judged by its sender",
+            "it is never S9, never an ack line and never a stall proof",
+            "the coordinator records its event id as `received` before `--ack`",
+            "records the event id as `handled` only after that processing succeeds",
+            "a payload that fails these checks is logged and shown to the person",
+            "A `[SWEEP-CHANGE]` event id is recorded as `received` in the run notes before `--ack` and as `handled` only after current-state processing succeeds.",
+            "resumes every event that is `received` but not `handled`",
+            "A repeated event id that is already `handled` is logged and acked.",
+            "A `supersedes` chain covers earlier work only when every retained obligation is processed.",
+            "never promised exactly once",
+        ],
+    ),
+    "sweep-timing": (
+        None,
+        [
+            "After every wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in the run notes is due or a pass skipped by this bound is waiting, at most once every 5 minutes, the coordinator runs one sweep:",
+            "A pass skipped by the 5-minute bound re-arms the wait with the time left in the window.",
+            "Reading the sweep report for a validated `[SWEEP-CHANGE]` wake is not bound by this limit.",
+        ],
+    ),
+    "wc16-no-scheduler": (
+        "WC-16",
+        [
+            "WC-16. Coordinator loop",
+            "On every coordinator wake, and on a wait timeout only while a worker runs",
+            "reads the sweep report `latest.json` when it is fresh and scoped to its Run, else runs `/sc:sweep` and reads its report, before it acts.",
+            "No session schedules this pass, and the coordinator keeps no recurring prompt, `/loop`, Monitor or scheduled task for it in its session.",
         ],
     ),
     "ask-claimed-session": (
@@ -1971,6 +2027,98 @@ def test_cap_sentence_in_wc16_rejects_bad_copies(tmp_path, monkeypatch):
             _check_cap_sentence_in_wc16(_contract())
 
 
+# --- issue 1347: the scheduling sentences of WC-16 are the same in the contract and the design --------
+# Edits 1 and 2 of the change watcher plan put these sentences into ``### WC-16. Coordinator loop`` of
+# both files. The whole paragraphs differ on purpose (the design has no peer-question sentence), so the
+# sentences are compared one by one, and two phrases that Edit 2 removed must be in neither file.
+
+_DESIGN_ORCH = _REPO / "docs" / "designs" / "orchestrator-mode.md"
+_WC16_HEAD = "### WC-16. Coordinator loop"
+_WC16_SENTENCES = (
+    'On every coordinator wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in its run notes is due or a pass skipped by the 5-minute bound is waiting, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, reads the sweep report `latest.json` when it is fresh and scoped to its Run, else runs `/sc:sweep` and reads its report, before it acts.',
+    "No session schedules this pass, and the coordinator keeps no recurring prompt, `/loop`, Monitor or scheduled task for it in its session.",
+    "Two jobs run outside every session and without a model: the ask safety net and the change watcher, both described under `### Liveness supervision`.",
+    'Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14), and the change watcher, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding.',
+    "Both re-create nothing by memory and depend neither on this pass, nor on a wait that expired, nor on one coordinator session staying open.",
+    "Neither job decides anything: the classes stay those of WC-10, and the coordinator decides and acts.",
+)
+_WC16_GONE = ("keeps that pass scheduled", "Phase 1 adds this duty, not a scheduler.")
+
+
+def _wc16_section(text: str) -> str:
+    assert text.count(_WC16_HEAD) == 1, "one WC-16 heading"
+    return re.split(r"\n#{2,3} ", text.split(_WC16_HEAD, 1)[1], maxsplit=1)[0]
+
+
+def _check_wc16_parity(contract: str, design: str) -> None:
+    for name, text in (("contract", contract), ("design", design)):
+        section = _wc16_section(text)
+        for sentence in _WC16_SENTENCES:
+            assert section.count(sentence) == 1, f"{name}: missing {sentence[:50]!r}"
+        for gone in _WC16_GONE:
+            assert gone not in text, f"{name}: still holds {gone!r}"
+
+
+def test_the_wc16_scheduling_sentences_are_word_for_word_in_both_files():
+    _check_wc16_parity(_contract(), _DESIGN_ORCH.read_text(encoding="utf-8"))
+
+
+@pytest.mark.parametrize("index", range(len(_WC16_SENTENCES)))
+@pytest.mark.parametrize("which", ["contract", "design"])
+def test_the_parity_check_fails_when_a_sentence_is_removed_from_either_file(
+    index, which
+):
+    contract, design = _contract(), _DESIGN_ORCH.read_text(encoding="utf-8")
+    sentence = _WC16_SENTENCES[index]
+    if which == "contract":
+        contract = contract.replace(sentence, "", 1)
+    else:
+        design = design.replace(sentence, "", 1)
+
+    with pytest.raises(AssertionError):
+        _check_wc16_parity(contract, design)
+
+
+@pytest.mark.parametrize("gone", _WC16_GONE)
+@pytest.mark.parametrize("which", ["contract", "design"])
+def test_the_parity_check_fails_when_a_removed_phrase_comes_back(gone, which):
+    contract, design = _contract(), _DESIGN_ORCH.read_text(encoding="utf-8")
+    if which == "contract":
+        contract += f"\n{gone}\n"
+    else:
+        design += f"\n{gone}\n"
+
+    with pytest.raises(AssertionError):
+        _check_wc16_parity(contract, design)
+
+
+def test_no_file_names_the_set_run_command_and_the_wait_keeps_its_timeout():
+    for text in (_contract(), _DESIGN_ORCH.read_text(encoding="utf-8")):
+        assert "coord-watch set-run" not in text
+        assert "superclaude coord-watch" not in text
+    wait = "--types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000"
+    assert wait in _contract()
+
+
+def test_the_change_watcher_is_named_in_both_files_by_its_wake_line():
+    for text in (_contract(), _DESIGN_ORCH.read_text(encoding="utf-8")):
+        assert "`[SWEEP-CHANGE]`" in text
+        assert "`coord_watch` module of `superclaude engine tick`" in text
+
+
+def test_the_old_exception_and_status_pins_are_gone_and_the_receiver_rule_is_pinned():
+    source = Path(__file__).read_text(encoding="utf-8")
+    old_pin = 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"'
+    old_status = "Every coordinator start and wake runs `superclaude asks net-status`"
+    assert (
+        source.count(old_pin) == 1 and source.count(old_status) == 1
+    )  # only this test names them
+    assert old_pin not in _contract() and old_status not in _contract()
+    assert (
+        "sweep-change-receiver" in RULE_PHRASES and "net-status-reads" in RULE_PHRASES
+    )
+
+
 _S13_FORBIDDEN = (
     "orca orchestration",
     "--wait-submit",


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the diff is text and one test file. The contract's `### WC-16. Coordinator loop` paragraph is one long line, so the diff shows it as one changed line. Dependents of the changed text: tests/skills/test_worker_contract.py (pins; updated in the diff), and the docs tests under tests/docs, which pass (tests/skills plus tests/docs: 5509 passed). `make sync-dev` and `make verify-sync` ran (All components in sync); the .claude/ copies are gitignored and nothing under .claude/ is staged.
Notes for the reviewer: (1) The design doc docs/designs/orchestrator-mode.md has only the `### WC-16. Coordinator loop` paragraph of these edits (it has no "Liveness supervision" section), so Edits 1 and 2 are made there and Edits 3, 4, 6, 8, 9 only in the contract; the task's acceptance line "Both files hold the [SWEEP-CHANGE] receiver rule (Edit 3 and 4) and the engine status rule (Edit 9)" is read as: the receiver and status rules are in the contract, and both files name the change watcher and `[SWEEP-CHANGE]` through Edit 2 (a test pins that). (2) Edit 5 is held (gate G7), Edit 7 (`set-run`) is not made because the plan dropped it (DA-5), Edit 8 is worded with the engine module and the host sentence "It runs from one owner-approved crontab line." (3) Edit 2 and 8 say the sweep module of the engine publishes the report that coord_watch reads in process (P5). (4) The wait command keeps --timeout-ms 300000.
Test log: .dev/tasks/to-do/TASK-WF-sweepEngineStage-20261214-131253/artifacts/t12-test.log.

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
