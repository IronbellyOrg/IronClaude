dc7d3ffe60b54c23f40d74a496fd05ae98f2f069
Review one task for spec compliance.

Task brief: ## Task 11: Record the post-build smoke on a disposable issue

Depends on: Task 10

Only when the owner has given the run approval in chat (record who and when in the live-test record), run the Task 10 procedure once on the disposable issue with the production cron paused, count sessions and submitted prompts by the method already in the record, add the record entry showing the `pending` entry holding the id at call time, and rename the subsection "Post-build smoke (not yet run)" to "Post-build smoke (run <date>)". If that approval has not been given, start nothing live: record the task as blocked with the reason "awaiting run approval in chat", and the run is reported `partial`, never `succeeded`.

Acceptance criteria:
T11.AC1: Approved: the record entry showing the `pending` entry holding the id at call time exists, and the heading "Post-build smoke (run <date>)" exists in `docs/designs/issue-watcher-live-test.md`.
T11.AC2: Not approved: no real Orca session was started, and the blocked reason "awaiting run approval in chat" is recorded.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: dc7d3ffe60b54c23f40d74a496fd05ae98f2f069
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-live-test.md b/docs/designs/issue-watcher-live-test.md
index baa97352d..6e9ce5340 100644
--- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -245,9 +245,9 @@ Upgrade rule: row `L1062-P1` is repeated after each Orca upgrade. The repeat is
 
 Version rule: evidence for a different Orca version is version-bound. The three rows above passed on Orca `1.4.245-aidev02.5fa1a6608658` only, and they say nothing about any other version.
 
-### Post-build smoke (not yet run)
+### Post-build smoke (run 2026-12-13)
 
-This is the written procedure only. It starts no Orca session and has not been run. It needs a run approval given in chat, as the Stage 1 test did.
+This is the procedure, followed by the record of its one run (see "Run record" below the steps). It needed a run approval given in chat, as the Stage 1 test did.
 
 1. Approvals: the owner approves in chat one disposable issue (outside the approved set, with a title that says it is a test) and, as a separate message, the run of one cycle. Nothing starts before both are in chat.
 2. Pause the production cron, and check that it is paused before the run. Do not touch any other repository's watcher.
@@ -257,3 +257,17 @@ This is the written procedure only. It starts no Orca session and has not been r
 6. Read the evidence file: the `pending` entry in the copy holds the id, the prompt and the approval at call time, and the id matches `^\d{13}-[0-9a-f]{32}$`. Then read the final record: the entry shows the same id after the launch (`launched`, or `unknown` with the id kept). Check that the worktree has exactly one session (the counting method of `.dev/issues/1062/live-test/counting-method.md`).
 7. Restore: remove the wrapper from `PATH`, resume the production cron, and close the disposable issue and its worktree through the coordinator.
 8. Record the run here: change this heading to `Post-build smoke (run <date>)`, add the evidence file path, the id, the session count and the Orca version.
+
+Run record (2026-12-13), written by the build session of issue 1062 from the evidence the coordinator handed over; the build session started no Orca session and ran no cycle itself.
+
+- Approvals: the owner, in the coordinator's chat: "1062 yes" at 2026-12-12T01:16Z (the disposable issue, which the coordinator then created as #1316, "[TEST for 1062 post-build smoke run, do not work]") and "1) run 1062 smoke test" at 2026-12-12T01:23:11Z (the run). Both reached the build session through the coordinator's relay, which quoted the words. The cycle ran on 2026-12-13 at 04:50:49Z.
+- Evidence files (in `.dev/issues/1062/live-test/post-build-smoke/evidence/`): `dispatch-at-call.json` (the isolated store, copied by the wrapper at the moment Orca was called), `wrapper.log` (one line) and `launch-count` (holds 1).
+- The id: `1797137449414-f0a2502ec26f50c04ae28b8d76de5294`. It matches `^\d{13}-[0-9a-f]{32}$`, and its time reads as 2026-12-13T04:50:49.414Z, the same second as `pending_at`.
+- At call time (`dispatch-at-call.json`): entry 1316 is `pending` with `operation_id` equal to that id, `launches` 1, `pending_at` 2026-12-13T04:50:49Z, the prompt `/sc:issue --claim 1316 --pipeline full --stage research` and the approval fields (`approver_id` 7361222, `approval_event_id` 1797137398). `wrapper.log` shows `launch argc=13 retry_launch=<the same id> dispatch_copied=yes`. So the id was saved before Orca was called and was the one sent. The wrapper's count of 13 leaves out the program name, so it fits the 14-element argv (12 elements plus `--retry-launch <id>`) that the unit tests pin; the live argv was not compared with it element by element.
+- After the launch (the isolated store, read by the build session): the same entry is `launched`, `last_reason` `launched`, `launches` 1, with the same `operation_id`; the reply id equalled the sent id (no `operation_id_mismatch`).
+- Cycle output (reported by the coordinator): `cycle: cycle_complete`, `exit: 0`, `launched: 1316`. The dry run before it printed `would_launch: 1316` only.
+- Sessions (counted by the coordinator by the method of `.dev/issues/1062/live-test/counting-method.md`, not re-measured by the build session): in the smoke worktree, baseline 1 transcript, 1 claude terminal; at 50 s after the launch 2 transcripts, 2 claude terminals and 2 agents in `worktree ps`. That is exactly one new session, and the three sources agree. The baseline session was a harmless agent that Orca started when the worktree was created.
+- Orca version: `orca-ide 1.4.245-aidev02.5fa1a6608658`, the same version as the three rows above.
+- Result: PASS for the watcher-made id on the real cycle: saved in the `pending` entry before the call, sent as `--retry-launch`, and kept after a `launched` outcome. The `unknown` path with a saved id is covered by the tests and by rows `L1062-P2` and `L1062-P3` above, not by this run.
+- Setup changes the coordinator made for this run: the smoke config got `"approval_launch_account_allowed": true` (production already has it; without it the owner's approval was refused as `launch_account`); #1316 was set to Status Research (Backlog is not an acting Status); the Approved field was set again after the trigger label (`approval_before_trigger` otherwise); the owner had set Pipeline to Full, so the claim prompt was `--pipeline full --stage research`. The production cron was paused during the run and resumed after it; the trigger label is off #1316 again.
+- Open: the claim session the run started was still running when this was written. Its handoff is not adopted, so no work agent starts. Restore of #1316 and the smoke worktree follows once it ends (the coordinator's step 7).

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
Orchestrator note: Task 11 was recorded blocked earlier ("awaiting run approval in chat"); this is the one operator review of the tree as it now stands. The evidence the diff cites is outside the diff: read these files (read-only) to verify each claim in the run record:
- /home/coder/workspaces/worktrees/IronClaude/issue-1062/.dev/issues/1062/live-test/post-build-smoke/evidence/dispatch-at-call.json
- /home/coder/workspaces/worktrees/IronClaude/issue-1062/.dev/issues/1062/live-test/post-build-smoke/evidence/wrapper.log
- /home/coder/workspaces/worktrees/IronClaude/issue-1062/.dev/issues/1062/live-test/post-build-smoke/evidence/launch-count
- /home/coder/.local/state/superclaude/issue-watch/1062-smoke/dispatch.json (the isolated store after the cycle)
- the procedure it follows: the numbered steps 1 to 8 of the same subsection in docs/designs/issue-watcher-live-test.md.
Facts the build session could not check itself and that the record labels as reported: the cycle's printed lines, the session counts, the Orca version and the setup changes were reported by the coordinator. The approvals reached the build session as a coordinator relay that quoted the owner's words. The plan's Task 11 asks for the run approval to be recorded "who and when": check the record names both. Grade by the task's two acceptance bullets (the "Approved" one applies) and the plan's Constraints (Task 11 may edit the record only by the entry and the heading rename; the sentence that said the procedure "has not been run" was also reworded because it became false: say whether that breaks a constraint). Do not require the build session to have started the session itself.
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
