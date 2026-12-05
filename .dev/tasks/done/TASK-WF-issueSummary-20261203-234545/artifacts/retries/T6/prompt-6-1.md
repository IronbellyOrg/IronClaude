7b3cb4ee91c0595e62e4cfd85ee56340a8d747d2
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-823/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/TASK-WF-issueSummary-20261203-234545.md (lines 97 to 107; read them there). Task 6: "Check the live-test gate, then update the runbook with the captured results and the permission-mode rows". Body, verbatim: Begin by writing `./artifacts/gate.md` with one entry each for U5, U9 and U11: the result line read from `docs/designs/issue-watcher-live-test.md` (near lines 112 to 114) when its result is PASS, FAIL or NOT OBSERVED, or the owner's go to proceed with that step still NOT RUN, in the owner's own words with its date and where it was given in this session. If any of the three has neither, end blocked, say the run is partial and that Tasks 6 to 9 did not start. Then update, in `docs/designs/issue-watcher-setup.md`: the "State of the feature" paragraph of section 11.4 (line 655), row FU-8 of section 15.3 (line 886), row FU-1 of section 15.3, the permission-mode paragraphs of sections 14.1.2 and 14.2 (the claim row, the worker row of 2026-11-17, the coordinator row), and the captured steps of section 14.1.1 that the record confirms. Copy each result as the record states it (PASS, FAIL, NOT OBSERVED or NOT RUN). When a step has both a NOT RUN line and a later result line, copy the later line and say in the task notes that the summary line near line 134 of the record may be stale; never edit the record's lines. A switch-on or switch-off step that the record does not capture is marked "not captured in the live-test record" in the runbook, never invented. Do not change `AUTO_RETRY_ALLOWED` and do not state that the retry gate is open unless `src/superclaude/cli/issue_watch/launch.py` says so (it is `False` at line 107). (The line numbers in that text are from before the runbook and `launch.py` grew; today the retry gate is `False` at `launch.py` line 124, section 11.4's paragraph is at runbook line 708, row FU-8 and FU-1 are in section 15.3 at lines 932 and 939.)
AC ids, in source order (verbatim):
- T6.AC1: `./artifacts/gate.md` exists with three entries, each a non-NOT-RUN line from the record or the owner's go with words and date.
- T6.AC2: Each U-step result named in sections 11.4 and 15.3 of the runbook equals the latest result line of the same step in the record; U2 is described as PASS (normal launch, issue 1098).
- T6.AC3: No statement in the runbook claims a step passed that the record marks NOT RUN or NOT OBSERVED, and each step the record does not capture is marked as not captured.
- T6.AC4: `uv run pytest tests/issue_watch/test_auto_retry_gate.py` passes, which shows `AUTO_RETRY_ALLOWED` and the record agree.
Facts for the reviewer. (1) The three steps U5, U9 and U11 are NOT RUN in the record (`docs/designs/issue-watcher-live-test.md` lines 112, 113, 114; line 134 "Still NOT RUN: U5, U9 and U11"), and have no later result line. The owner's go to proceed with them still NOT RUN was relayed word for word by the coordinator in this session's `/sc:implement` invocation: "823 U5 u9 u11 go", dated 2026-12-04 23:07 UTC; the gate file records it for each of the three steps and keeps each step marked NOT RUN. T6.AC1 reads "each a non-NOT-RUN line from the record or the owner's go with words and date": the owner's go is the second alternative. (2) Steps with two lines in the record: U2 has a FAIL line (line 105, marked "superseded by the PASS line below") and a later PASS line (line 132, normal launch, issue 1098); the runbook copies the later PASS. U1 has two PASS lines (106 by hand, 124 watcher). No step has both a NOT RUN line and a later result line, so the "summary line near line 134 may be stale" case does not arise; line 134's content agrees with lines 112 to 114. (3) The record's permission-mode table is at lines 40 to 45: rows `worker` (`hand`, 2026-11-17, `bypass (at launch)`, acceptance "none recorded"), `claim` `hand` (2026-12-02T06:07:57Z, `unobserved`), `claim` `poll` (`unobserved`), `coordinator` `hand` (2026-12-02T06:08:25Z, `unobserved`). The record's "Not observed" section is lines 163 to 177. (4) The record captures no switch-on or switch-off step: a search of the record for first-run, run-all, DISABLED and enabled finds nothing. (5) `uv run pytest tests/issue_watch/test_auto_retry_gate.py tests/docs/test_watcher_docs_wording.py` printed "16 passed"; `git diff --stat` shows no change to `docs/designs/issue-watcher-live-test.md`, `src/` or `tests/`; `AUTO_RETRY_ALLOWED = False` at `src/superclaude/cli/issue_watch/launch.py` line 124. (6) `tests/issue_watch/fixtures/captured/` holds `orca_launch_success.json`, `orca_retry_conflict.json`, `orca_retry_success.json`. (7) Judge only the Task 6 diff below; sections 0 to 1.4 and 8 to 17 text written by earlier tasks was already reviewed, except where this diff touches it.
Global constraints: the plan's `## Constraints` section, lines 17 to 26 of the plan file named in the task brief (read them there, and the runbook-file rule of its scope bullet; a quote you cite as a breach must be byte-present in that section or in the task text above).
Start sha: 7b3cb4ee91c0595e62e4cfd85ee56340a8d747d2
Diff against the start snapshot: Touched files of this task: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/gate.md` (rewritten as Task 6's first step) and `docs/designs/issue-watcher-setup.md` (sections 0.1, 11.4, 14.1.1, 14.1.2, 14.2 and 15.3; read the real files from disk). The diff, verbatim from `git diff 7b3cb4ee91c0595e62e4cfd85ee56340a8d747d2 -- <the two paths>`:

diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/gate.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/gate.md
index 32d060f73..bec87e08d 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/gate.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/gate.md
@@ -1,35 +1,41 @@
-# Live-test gate for Tasks 6 to 9 (Task 6 gate check): CLOSED
+# Live-test gate for Tasks 6 to 9 (Task 6 gate check): OPEN by the owner's go, U5, U9 and U11 still NOT RUN
 
-Checked 2026-12-04 by the implement run, read only, before Task 6 started. Source: `docs/designs/issue-watcher-live-test.md` as on this branch (last changed 2026-12-03, commit cc0b2115e). Task 6 re-reads the record and rewrites this file when it starts; nothing here opens the gate.
+Re-checked 2026-12-04T23:09Z by the implement run (resume of Tasks 6 to 9), read only, before any edit of Task 6. Source: `docs/designs/issue-watcher-live-test.md` as on this branch at `integration` commit cd3a2cadc (the three step lines and the "Still NOT RUN" line are unchanged since the first check of 2026-12-04). The earlier version of this file, written when Task 6 had not started, said CLOSED; this version replaces it.
 
 The plan's rule: Tasks 6 to 9 start only when each of U5, U9 and U11 shows a result line other than NOT RUN copied from the record, or the owner's go, in the owner's own words with its date, to proceed with that step still NOT RUN. A `NOT RUN` line alone never opens the gate.
 
+## The owner's go
+
+Owner's own words, relayed word for word by the coordinator in the `/sc:implement` invocation of this session (channel: coordinator relay in chat), dated 2026-12-04 23:07 UTC:
+
+> "823 U5 u9 u11 go"
+
+The coordinator states that this is the owner's go to proceed with Tasks 6 to 9 while live-test steps U5, U9 and U11 are still NOT RUN. It names each of the three steps, so it covers each of them. It is a go to proceed, not a result: it changes no result line, and every report of this run keeps U5, U9 and U11 as NOT RUN.
+
 ## U5
 
 Record line 112: "U5: NOT RUN (needs the Orca restart, approved by the owner on 2026-12-02; not done while other runs are in progress)."
-Owner's go to proceed with it still NOT RUN: none given in this session.
-Entry: NEITHER a result line nor an owner go.
+Later result line for U5: none (line 134 "Still NOT RUN: U5, U9 and U11 ..." agrees).
+Entry: the owner's go of 2026-12-04 23:07 UTC, "823 U5 u9 u11 go", to proceed with U5 still NOT RUN. Status of the step: NOT RUN.
 
 ## U9
 
 Record line 113: "U9: NOT RUN (needs the Orca restart)."
-Owner's go to proceed with it still NOT RUN: none given in this session.
-Entry: NEITHER a result line nor an owner go.
+Later result line for U9: none.
+Entry: the owner's go of 2026-12-04 23:07 UTC, "823 U5 u9 u11 go", to proceed with U9 still NOT RUN. Status of the step: NOT RUN.
 
 ## U11
 
 Record line 114: "U11: NOT RUN (needs the Orca restart)."
-Owner's go to proceed with it still NOT RUN: none given in this session.
-Entry: NEITHER a result line nor an owner go.
-
-## Later result lines
-
-Record line 134 ("Still NOT RUN: U5, U9 and U11 ...") is the latest line about these three steps and agrees: no later PASS, FAIL or NOT OBSERVED line exists for any of them.
+Later result line for U11: none.
+Entry: the owner's go of 2026-12-04 23:07 UTC, "823 U5 u9 u11 go", to proceed with U11 still NOT RUN. Status of the step: NOT RUN.
 
-## Not an owner go
+## What the go does not do
 
-The coordinator's instruction of 2026-12-04 in the `/sc:implement` invocation ("Tasks 6 to 9 stay gated on live-test steps U5, U9 and U11; stop there and report") keeps the gate closed. It is not the owner's go to proceed with a step still NOT RUN.
+- It does not turn any NOT RUN line into a result, and no runbook sentence may say U5, U9 or U11 passed or ran.
+- It does not open the retry gate: `AUTO_RETRY_ALLOWED` is `False` at `src/superclaude/cli/issue_watch/launch.py` line 124, the record says it needs a recorded PASS for U1, U2 and U9, and U9 is NOT RUN. This work does not change it (plan Scope).
+- It is not an acceptance of the permission-mode gap for any session kind: the permission-mode rows keep the verdicts the record gives them.
 
 ## Result
 
-Gate closed: the run ends partial at Task 6. Tasks 6 to 9 did not start. Tasks 1 to 5 (decisions, option (a) skip, runbook sections 0, 0.1, 1.4, 8, 14, 16 and 17) are done and form the unfinished draft the plan describes. `AUTO_RETRY_ALLOWED` is `False` at `src/superclaude/cli/issue_watch/launch.py` line 107 and is not changed.
+Gate open for Tasks 6 to 9 by the owner's go. The run proceeds with Task 6.
diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 9d50938fb..6cb1aff8d 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -27,6 +27,8 @@ Check a host without changing anything: `superclaude issue-watch run-all --dry-r
 - Create a file named `DISABLED` in that repository's state directory (the `DISABLED` file of section 9; section 9 shows the default state directory of a hand-written config, and a generated config names its own). The `once` child checks for the file right after it takes its lock, so it ends with exit 0 and the reason `disabled` and starts nothing. `run-all` does not read the file itself: the sweep still runs and the other repositories are not affected. Remove the file to switch the repository on again.
 - Set `"enabled": false` in the repository's config. The sweep then skips that repository with the reason `not_enabled`. This holds only while no failed first-run report exists: `run-all` retries a disabled config whose `first-run.txt` starts with `first-run: failed` (a failure at the `config` step on every sweep, a failure at a later step once 3600 seconds have passed since the report was written), and a retry that passes sets `enabled` to `true` again. A report that starts with `first-run: passed` is not retried.
 
+The live-test record captures none of these switch steps: each is not captured in the live-test record, and the text above comes from the code (section 14.1.1).
+
 The manual commands of sections 2 to 5 remain valid as a fallback: write the config and approvers file by hand, run `superclaude issue-watch check-config` and `init-state`, create the trigger label with `gh label create`, and approve with the `Approved` field (not a label). Leave `labels.approval` out of the config: the loader rejects it. A hand-written config is left alone by the generator.
 
 > **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
@@ -705,7 +707,7 @@ It prints `rate limit cleared` and clears only `next_permitted_at`. Use it when
 
 ### 11.4 The retry command for an unknown entry
 
-**State of the feature.** The live test of the retry (steps U1 to U12, follow-up FU-1 and FU-8) has been run only in part: the hand steps of 2026-12-02 are recorded in `issue-watcher-live-test.md` (U1 passed by hand and in the watcher run of Part B, U2 passed in a normal watcher launch; U5, U9 and U11, which need the Orca restart, are not done, so the gate still lacks its U9 PASS), and the gate `AUTO_RETRY_ALLOWED` in the package's `launch.py` is False. So the watcher does not replay an `unknown` launch yet: today only the hand command below exists. Nothing but a reviewed commit, made after the live test, opens the gate; no setting or environment variable does.
+**State of the feature.** The live test of the retry (steps U1 to U12, follow-up FU-1 and FU-8) has been run only in part. The results are copied from `issue-watcher-live-test.md` (Parts A and B of 2026-12-02 and the U2 line at the end of Part B) as it states them: U1 PASS (by hand, and in the watcher run of Part B); U2 PASS (normal launch, issue 1098; the first hand run of U2 was a FAIL on the path of the operation id, which is fixed); U3 NOT OBSERVED; U4 ADMITTED-AS-NEW; U5 NOT RUN; U6 NOT RUN; U7 PASS; U8 PASS; U9 NOT RUN; U10 NOT OBSERVED; U11 NOT RUN; U12 PASS. U5, U9 and U11 need the Orca restart and are not done, so the gate, which needs a recorded PASS for U1, U2 and U9, still lacks its U9 PASS, and the gate `AUTO_RETRY_ALLOWED` in the package's `launch.py` is False. So the watcher does not replay an `unknown` launch yet: today only the hand command below exists. Nothing but a reviewed commit, made after the live test, opens the gate; no setting or environment variable does.
 
 **The automatic replay (only when the gate is on).** The watcher tries the replay once by itself, in the next cycle, for an `unknown` entry that meets all of these: it carries an operation id in Orca's format, the prompt of the first launch, and the directory it was launched from, which is the configured `worktree`; and its launch began less than 24 hours ago. The cycle reads the claim marker first: a marker means `claimed` and no replay. Otherwise it re-reads the issue like a launch does, and it re-reads the issue's edits and comments against the approval before it calls Orca. An edit after the approval, a changed stage prompt, or an issue that no longer passes the re-read (closed, a label or the approval gone, another or no assignee, a wrong Project) closes the retry with no replay (`edited_after_approval`, `retry_stage_changed`, then the entry's last reason `retry_not_attempted`). A transient read failure, an exhausted budget or a closed ship gate defers it to a later cycle and spends nothing. The retry is saved as closed (`retry_started`) before Orca is called, so a crash can never lead to a second replay. A replay that succeeds with the same operation id makes the entry `launched` (`retry_launched`) with a new 60-minute lease; any other result leaves it `unknown` and exits 7 (section 10.2). The cycle starts no fresh launch after a replay.
 
@@ -847,6 +849,8 @@ These are commands for the agent that runs the live test, not commands run by th
 - Before handing a file over, replace real logins, numeric ids, node ids, issue titles, bodies and any token with placeholder values of the same type, keeping JSON numbers numeric and nulls unchanged.
 - List every fixture that was not captured in the live-test record, explicitly saying it stayed assumed; never manufacture an error reply or repeat a launch to fill the sheet.
 
+**State of the capture.** The record `docs/designs/issue-watcher-live-test.md` says that the sanitized replies of its Part A (the retry live test of 2026-12-02) are in `tests/issue_watch/fixtures/captured/`: `orca_launch_success.json`, `orca_retry_conflict.json` and `orca_retry_success.json`. Of the rows of the sheet above only `orca_launch_success.json` shares a name with one of those files. The record does not say that it fills the row, and it lists the captured fixtures of section 14.1 among the items it does not cover, so every row of the sheet is not captured in the live-test record. The record also captures no switch-on and no switch-off step of the watcher: the switch-on by the first-run check, the `DISABLED` file and `"enabled": false` (section 0.1) are each not captured in the live-test record, and this runbook describes them from the code (`first_run.py`, `dispatch.py`, `record.py` and `cycle.py`), not from a live observation.
+
 The agent that runs the test writes the record as `docs/designs/issue-watcher-live-test.md` from what it observed, and you give your go in chat; you write no file (the precedent is section 6 of `docs/designs/issue-pipeline-fu1.md`). The design and the implementation do not write it. The design says only "one owner-run launch on a test issue" and does not say how to run it while `enabled` is `false`. Launch it by hand with the Orca CLI while `enabled` is still `false`, and say in the record exactly how you did it. On a Coder-template host that means before a build that contains `run-all` is deployed (the template installs the cron entry at every boot), because a passing first-run check turns `enabled` on and the same sweep starts a real cycle (section 0.1). Do not run a real `once` with `enabled` set to `true` for the test: such a cycle examines up to 10 candidates and launches the first eligible one, which need not be the test issue, and the safeguards of section 8.6 (list the issues that carry both labels first, keep the kill switch of section 9 at hand) apply whenever you switch a repository on, by hand or through `run-all`. `enabled` becomes `true` in one of two places: on the automatic path when the first-run check passes (section 0.1), and on the hand path in section 8.6. Either way you read the live-test record yourself once, before the first real cycle.
 
 #### 14.1.2 Permission-mode record
@@ -877,11 +881,11 @@ Never take a verdict from a missing flag, a missing `mode=` item in the session-
 
 A `hand` row answers only the hand launch. The watcher's own launch is a `poll` launch, which this test must not run (section 14.1). The record therefore keeps a `claim` row with launch method `poll` and verdict `unobserved` until the first real cycle after `enabled` is `true`, and says so.
 
-The worker already has a row from 2026-11-17: kind `worker`, launch method `hand`, verdict `bypass (at launch)`, cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (Orca 1.4.245, throwaway issue 452). The claim row starts as `unobserved`.
+The record holds these rows today, as it states them: `worker`, launch method `hand`, 2026-11-17 (date only), verdict `bypass (at launch)`, cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (Orca 1.4.245, throwaway issue 452), with the acceptance reference "none recorded"; `claim`, `hand`, 2026-12-02T06:07:57Z, verdict `unobserved` (no test launch was made); `claim`, `poll`, verdict `unobserved` (the row cannot exist before the watcher's first real poll launch); `coordinator`, `hand`, 2026-12-02T06:08:25Z, verdict `unobserved` (nothing ties a process to a `COORD-<RepoName>` terminal). The record also lists as not observed: a recorded owner acceptance for the worker, the in-session indicator of any session kind, and whether Orca applies default arguments to a launched agent.
 
 ### 14.2 Permissions of the launched session
 
-The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10), and the retry command to 14. That pins the argv, not the mode. The mode comes from Orca's Claude command and its environment (when that command is `ccsession-orca`, ccsession adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set), from `CC_CLAUDE_FLAGS`, and from Claude Code settings. The worker the coordinator starts was observed with `--dangerously-skip-permissions` on 2026-11-17 (`docs/designs/issue-pipeline-fu1.md`, section 6, line a). The mode of the claim session that the watcher launches has not been read. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:
+The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10), and the retry command to 14. That pins the argv, not the mode. The mode comes from Orca's Claude command and its environment (when that command is `ccsession-orca`, ccsession adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set), from `CC_CLAUDE_FLAGS`, and from Claude Code settings. The worker the coordinator starts was observed with `--dangerously-skip-permissions` on 2026-11-17 (`docs/designs/issue-pipeline-fu1.md`, section 6, line a); the record gives that worker row no mode pass, because no acceptance for the worker is recorded there (acceptance reference "none recorded"). The `coordinator` row and both `claim` rows (hand and poll) are `unobserved` in the record. The mode of the claim session that the watcher launches has not been read. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:
 
 - **Default: no override.** Do not add a permission flag or a default argument to the launch.
 - **A bypass mode needs your acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk, in chat. The agent records the acceptance in `docs/designs/issue-pipeline-fu1.md`, which is the one home for acceptances.
@@ -929,14 +933,14 @@ None of these is built by this work.
 
 | Id | Item | When |
 |---|---|---|
-| FU-1 | Live test; replace every `_assumed_shape` fixture; trace whether Orca applies default agent arguments to a launched agent | Before any cron entry (section 14) |
+| FU-1 | Live test; replace every `_assumed_shape` fixture; trace whether Orca applies default agent arguments to a launched agent. State in `issue-watcher-live-test.md`: the retry live test of 2026-12-02 (Parts A and B) is recorded (see FU-8), the permission-mode table has a `bypass (at launch)` row for the 2026-11-17 worker and `unobserved` rows for the claim (hand and poll) and the coordinator, and the slash-command check, the capture-sheet fixtures and whether Orca applies default arguments are listed there as not observed | Its record is read once before the first real cycle (sections 0.1 and 8.5) |
 | FU-2 | Cron entry `"0 */5 * * * *"` (six fields, seconds first), and a persisted `state_dir` if `$HOME` is not | After FU-1 and the shadow run |
 | FU-3 | Fine-grained token scope; confirm the `read:project` scope and the Project read with a workspace token. A GitHub label relay (option D) is the first fallback if workspace Project access fails | When you move off the CLI login |
 | FU-4 | Alerting on staleness, and after three bad cycles in a row: built, with the exit code of `status` as the sink; the transport is the operator's choice | Done; add a transport when you want one |
 | FU-5 | ETag conditional reads to cut the cost of unchanged reads | When the call budget is under pressure |
 | FU-6 | Per-actor permission checks in the launched session | After #722 gives agents their own login |
 | FU-7 | Track the nine revisit conditions of section 15.2 | Ongoing |
-| FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is still open, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
+| FU-8 | Automatic retry with `--retry-launch`: built as W11 (issue 819) behind the gate `AUTO_RETRY_ALLOWED`, which is False; the live test (steps U1 to U12) is only partly done: U1, U2, U7, U8 and U12 PASS; U4 ADMITTED-AS-NEW; U3 and U10 NOT OBSERVED; U5, U6, U9 and U11 NOT RUN; the gate needs a U9 PASS, so the watcher does not replay yet (section 11.4) | After FU-1 confirms the retry command and a reviewed commit opens the gate |
 | FU-9 | The role check itself is built (issue 753, section 3). What is left: confirm that the token every watcher host uses can list collaborators (gate U-3 was confirmed once, for one host's `gh` credential on 2026-12-03; section 3.6) | Before `approver_roles` is set to `"on"` on a host (`check-config --roles` reads `readable`) |
 | FU-10 | DEFERRED: the seven-day review itself waits for the first live enable (steps U5, U9 and U11 of `issue-watcher-live-test.md` are not run yet). SLO review with `superclaude issue-watch slo` (sections 10.5 and 10.6) | After 7 days live |
 | FU-11 | A size bound or pruning rule for finished entries, which are never removed and grow by about 2,200 a year at the day cap | When the store is above 1 MiB |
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
