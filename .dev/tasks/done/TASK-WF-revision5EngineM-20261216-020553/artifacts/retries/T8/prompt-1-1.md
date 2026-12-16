e94ba9b4f7d110d93938c73cbb8b08c4cc7eea76
Review one task for spec compliance.

Task brief: ## Task 8: Rewrite the ask safety net rule of the worker contract and its contract test

Depends on: Task 3

Files: `src/superclaude/core/WORKER-CONTRACT.md` (the paragraph "Ask safety net (issue 980, decision 4)" and its bullets, about lines 154 to 167, including the sentence at line 165 that tells the coordinator to report a lapse and run `install-net`, and any other sentence a search for `ask-net`, `install-net`, `reuse-session` or `session_model` finds there), `tests/skills/test_worker_contract.py` (the `RULE_PHRASES` entries `ask-net-reuse-session` and `ask-net-no-model-loud`, the tuple `_RESTART_RULES` (about lines 7153 to 7162) that indexes those two entries at collection, the three `ask-safety-net` phrases (about lines 372 to 387) that pin the old wording, the `net-status-reads` entry (about lines 389 to 398), and the test `test_contract_names_the_safety_net_job_as_the_installer_defines_it` (about lines 2080 to 2091)).

The contract says: polling of every open worker session for asks is the `asks` module of the Sweep Engine tick, with no Claude session and no model; it is due every 5 minutes with the sweep (cadence 300 s), reads the tick's own scan, finds the coordinator Run named `COORD-<RepoName>`, relays each unrelayed ask once with `orchestration send` named `--from ask-relay`, and records the time of a complete scan in the Run ledger; the delivery limit of 10 minutes stays. The old automation `ironclaude-ask-net` is no longer created by anything. The lapse rule is rewritten to the net-status statement of the Constraints: the coordinator reports a lapse when `superclaude asks net-status` exits 1, and answers each case: an old job that is enabled or of unknown state is listed, so the coordinator reports it to the person and `superclaude asks retire-net` removes it (safe to run again) after the engine build that holds this branch is installed and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan (the order-of-removal rule of the Constraints); a scan older than 10 minutes or no scan recorded means the coordinator checks `superclaude engine status` and the host tick, and `retire-net` is not the remedy; an unreadable Orca list is reported and nothing is removed. A missing old job is the normal state and is never a lapse. The tick itself is started by the host cron line, which this branch does not install; `asks relay --check` and `--send` remain commands a person can run. The wording of `--reuse-session`, `--migrate`, `session_model`, the model note and "recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes" is gone. The test edits keep the ident `**Ask safety net (issue 980, decision 4).**` on the line that carries the first phrase of the rewritten entry, edit the `_RESTART_RULES` tuple together with the deleted entries (so collection does not raise `KeyError`), rewrite the `net-status-reads` phrase to the new lapse meaning instead of deleting its key, and pin the module's real values (`asks.module.SPEC.trigger`, `cadence_s`, `needs`, `net.NET_NAME`, `net.STALE_AFTER_S`) and that the contract names no `src/superclaude/` path.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and the file holds a test that fails if the contract names `--reuse-session`, `--migrate` or `session_model` again, and a test that fails if the contract calls a missing old job a lapse (the rewritten `net-status-reads` phrase pins the new meaning).
- The contract text names `retire-net`, the engine tick, `--from ask-relay`, the 5-minute due interval, the 10-minute delivery limit and the order of removal, and its restart, closure and watcher paragraphs are unchanged (the test of those paragraphs still passes).
- A search of `src/superclaude/core/WORKER-CONTRACT.md` finds no `install-net`, and the sentence at the former line 165 no longer says the job is "missing, disabled".
- `uv run pytest tests/skills tests/recommend tests/engine/test_runbook.py -q` passes (the installed copy of the contract, the routing tests that read the core documents, and the runbook test, which imports from the contract test).

AC ids (source order): T8.AC1, T8.AC2, T8.AC3, T8.AC4
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: e94ba9b4f7d110d93938c73cbb8b08c4cc7eea76
Diff against the start snapshot: --- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -157,12 +157,12 @@
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes. An ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply.
 - **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
 
-**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`, which is more often than the 10 minute delivery limit needs), and never a Monitor or a wait held in one session's memory.
+**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is the `asks` module of the Sweep Engine tick (`superclaude engine tick`), with no Claude session and no model, and never a Monitor or a wait held in one session's memory. It is due every 5 minutes with the sweep (cadence 300 seconds, which is more often than the 10 minute delivery limit needs) and needs the sweep module of the same tick.
 
-- **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run. It creates the job with `--reuse-session`, so each later run goes to the job's own live session and no new session is started in the coordinator worktree per run. The owner wants that session off sonnet (a tier-3 or tier-4 model, else haiku), but Orca's own CLI spec says extra agent arguments, the only per-automation model option, "cannot be combined with --reuse-session", and `automations create` has no model flag, so the job carries no model: its session runs on the agent's default model, and `install-net` prints a `session_model` line that says so on every created, described or migrated result, so the default model is never reached silently; a job that still starts a fresh session per run is reported as `needs-migration`, and `superclaude asks install-net --workspace <selector> --migrate`, after the owner's go in chat, replaces it (the new job is created and checked first, and the old one is removed by its id; a disabled job stays disabled).
-- **It re-arms itself.** Orca runs the job on its own schedule, so no session re-arms it after an expiry. What can lapse is the job itself (deleted, disabled, or Orca closed), and that is made visible, not hidden.
-- **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The agent the job starts runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch) whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger. Ask coverage leaves out a transcript idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered); such a session's unseen ask is closed as `coverage_excluded`.
-- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`; when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
+- **Started by the host tick, created by no command.** The tick is started by the host cron line, which no `superclaude` command installs, and no command creates the module. The module reads the scan the sweep module of the same tick just made, finds the coordinator Run named `COORD-<RepoName>`, relays each unrelayed ask once, and records the time of a complete scan in the Run ledger. The old Orca automation named `ironclaude-ask-net` is no longer created by anything; `superclaude asks relay --check` and `--send` remain commands a person can run.
+- **It re-arms itself.** The host tick runs on its own schedule, so no session re-arms it after an expiry. What can lapse is the tick itself (its cron line stopped, or the host is down), and that is made visible, not hidden.
+- **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The module does the same work as `superclaude asks relay --send`: it relays each ask once to the Run's inbox, sent with `--from ask-relay` (the tick has no terminal, and Orca refuses a send that names no sender), as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch) whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger. Ask coverage leaves out a transcript idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered); such a session's unseen ask is closed as `coverage_excluded`.
+- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`. `superclaude asks net-status` prints one JSON object with the keys `engine_module` (`asks`), `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled` (true when any listed old job is enabled, false when every listed one is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 10 minutes old or less; otherwise it exits 1, and the coordinator reports the lapse to the person and answers each case. An old job that is enabled or of unknown state is listed: the coordinator reports it, and with the owner's go `superclaude asks retire-net` removes it (it is safe to run again, and `--dry-run` only lists what it would remove), but only after the engine build that holds the `asks` tick module is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay. A scan older than 10 minutes or no scan recorded: the coordinator checks `superclaude engine status` and the host tick, and `retire-net` is not the remedy. An unreadable Orca list: the coordinator reports it and nothing is removed. A missing old job is the normal state and is never a lapse.
 
 **Change watcher (issue 1347).** A model-free job, the `coord_watch` module of `superclaude engine tick`, reads in process the sweep report that the sweep module of the same tick publishes, compares it with the last state it delivered and sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>` when a row changed, appeared or is gone from the sweep, or a decision first became outstanding. It takes the Run from that report, so no command binds it, and it never runs a sweep of its own and never decides anything. Its health is shown by `superclaude engine status`, which the coordinator reads beside `superclaude asks net-status` on every start, wake and wait timeout; a lapse is reported to the person, and reinstalling it needs the owner's go. It runs from one owner-approved crontab line.
 

--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -84,22 +84,6 @@
             "Any other second agent is reported with its terminal handle and nothing is closed",
         ],
     ),
-    "ask-net-reuse-session": (
-        None,
-        [
-            "It creates the job with `--reuse-session`",
-            "`superclaude asks install-net --workspace <selector> --migrate`, after the owner's go in chat, replaces it",
-        ],
-    ),
-    "ask-net-no-model-loud": (
-        None,
-        [
-            "The owner wants that session off sonnet (a tier-3 or tier-4 model, else haiku)",
-            'Orca\'s own CLI spec says extra agent arguments, the only per-automation model option, "cannot be combined with --reuse-session"',
-            "`automations create` has no model flag, so the job carries no model: its session runs on the agent's default model",
-            "`install-net` prints a `session_model` line that says so on every created, described or migrated result, so the default model is never reached silently",
-        ],
-    ),
     "unattended-mode": (
         None,
         [
@@ -372,11 +356,14 @@
     "ask-safety-net": (
         "**Ask safety net (issue 980, decision 4).**",
         [
-            "**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`",
+            "**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is the `asks` module of the Sweep Engine tick (`superclaude engine tick`), with no Claude session and no model",
             "and never a Monitor or a wait held in one session's memory",
-            "so running it again after the job was deleted defines a new job for the next run",
-            "Orca runs the job on its own schedule, so no session re-arms it after an expiry",
+            "It is due every 5 minutes with the sweep (cadence 300 seconds",
+            "The tick is started by the host cron line, which no `superclaude` command installs, and no command creates the module",
+            "The old Orca automation named `ironclaude-ask-net` is no longer created by anything",
+            "The host tick runs on its own schedule, so no session re-arms it after an expiry",
             "exits 1 only when a complete scan found nothing",
+            "sent with `--from ask-relay`",
             "as a `status` message with the subject `Ask relay` (an `escalation` is refused by Orca from a sender that is no active Dispatch)",
             "a `status` whose first body line starts `[ASK-RELAY]` is an S14 relay: the coordinator shows it to the person at L5 word for word and never only logs it",
             "the line `last sweep older than the delivery limit`",
@@ -394,7 +381,13 @@
             "wake and wait timeout runs",
             "`superclaude asks net-status`",
             "`superclaude engine status`",
-            "when `superclaude asks net-status` reports the job missing, disabled or the last scan older than 10 minutes",
+            # issue 1399: a lapse is the exit code of net-status, and a missing old job is the normal state
+            "otherwise it exits 1, and the coordinator reports the lapse to the person and answers each case",
+            "A missing old job is the normal state and is never a lapse.",
+            "`superclaude asks retire-net` removes it",
+            "only after the engine build that holds the `asks` tick module is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan",
+            "A scan older than 10 minutes or no scan recorded: the coordinator checks `superclaude engine status` and the host tick, and `retire-net` is not the remedy",
+            "An unreadable Orca list: the coordinator reports it and nothing is removed",
         ],
     ),
     "change-watcher": (
@@ -2077,20 +2070,59 @@
         _check_rule(_contract(), rule)
 
 
-def test_contract_names_the_safety_net_job_as_the_installer_defines_it():
-    """The job name, schedule and precheck the contract states are the installer's."""
-    from superclaude.cli.asks import net
+def test_contract_names_the_safety_net_module_as_the_code_defines_it():
+    """Issue 1399: the module, its due interval, its sender and the old job's name that the contract
+    states are the code's own values."""
+    from superclaude.cli.asks import net, policy
+    from superclaude.cli.asks.module import SPEC
 
     text = _contract()
-    assert f"`{net.NET_NAME}`" in text
-    assert f"`{net.TRIGGER}`" in text
-    assert f"`{net.PRECHECK}`" in text
-    assert "`superclaude asks install-net --workspace" in text
+    assert (SPEC.name, SPEC.trigger, SPEC.cadence_s, SPEC.needs) == (
+        "asks",
+        "engine-tick",
+        300.0,
+        ("sweep",),
+    )
+    assert "the `asks` module of the Sweep Engine tick" in text
+    assert "due every 5 minutes with the sweep (cadence 300 seconds" in text
+    assert policy.ASK_FROM == "ask-relay" and "`--from ask-relay`" in text
+    assert (
+        f"`{net.NET_NAME}`" in text
+    )  # named only as the old job that is no longer created
+    assert "`superclaude asks retire-net`" in text
     assert (
         net.STALE_AFTER_S == 10 * 60
     )  # the 10 minutes the contract states for a lapse
 
 
+@pytest.mark.parametrize(
+    "gone",
+    ["--reuse-session", "--migrate", "session_model", "install-net", "needs-migration"],
+)
+def test_contract_no_longer_names_the_removed_ask_net_installer_words(gone):
+    """Issue 1399: the installer and its session model note are gone from the contract."""
+    assert gone not in _contract()
+
+
+def test_contract_never_calls_a_missing_old_job_a_lapse(tmp_path, monkeypatch):
+    """Issue 1399: the normal state (no old job) is not a lapse. The rewritten `net-status-reads`
+    phrase pins that, and the old sentence that did call it a lapse is gone."""
+    text = _contract()
+    assert "reports the job missing, disabled" not in text
+    assert "A missing old job is the normal state and is never a lapse." in text
+    _check_rule(text, "net-status-reads")
+    _patched_copy(
+        tmp_path,
+        monkeypatch,
+        text.replace(
+            "A missing old job is the normal state and is never a lapse.",
+            "A missing old job is a lapse.",
+        ),
+    )
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), "net-status-reads")
+
+
 def test_contract_delivery_limit_equals_the_sweep_constant():
     """The 10 minutes the contract states (and the 15 degraded) are the report's limits."""
     from superclaude.cli.sweep import report
@@ -7157,8 +7189,6 @@
     "restart-agents-handoff-document",
     "restart-agents-still-running",
     "restart-agents-recount",
-    "ask-net-reuse-session",
-    "ask-net-no-model-loud",
 )
 
 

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
