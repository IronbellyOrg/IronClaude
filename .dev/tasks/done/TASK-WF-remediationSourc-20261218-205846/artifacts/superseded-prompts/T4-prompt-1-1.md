<!-- trimmed 2026-12-22 from 491 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-remediationSourc-20261218-205846/artifacts/superseded-prompts/T4-prompt-1-1.md -->
379203806c7558caa452738c47b438af488e8b1a
Review one task for spec compliance.

Task brief: ## Task 4: Skip expired asks in the relay and close their recorded rows as coverage excluded
[trimmed: 20 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261218-205846/TASK-WF-remediationSourc-20261218-205846.md lines 90-109]
- T4.AC1: A question in a session idle more than 72 hours is not relayed by `relay.send`, writes no decision-ledger `asked` event through `record_scan`, and an already recorded pending row for it ends as `coverage_excluded`, never `reply_observed` (src/superclaude/cli/asks/relay.py, src/superclaude/cli/asks/store.py, tests/asks/test_asks.py).
- T4.AC2: The skipped ask ids are listed in `summary["expired"]`, a reactivated session returns to pending without a second message for a delivered ask, and five equal copies in one transcript relay exactly one message.
- T4.AC3: Run uv run pytest tests/asks/test_asks.py -v and confirm that each of the ten tests named above is listed as passed; then run uv run pytest tests/asks tests/sweep -q with every earlier test still passing.
- T4.AC4: Run make test, make lint and make verify-sync, and confirm that the changed files outside .dev/tasks are all named in this plan.
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.
Start sha: 379203806c7558caa452738c47b438af488e8b1a
Diff against the start snapshot (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452):
```diff
[trimmed: 162 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261218-205846/artifacts/retries/T4/prompt-1-2.md lines 23-184]
index 3b1c75a57..952a3bbd3 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -815,6 +815,197 @@ def test_send_skips_an_ask_and_leaves_it_open_when_ready_says_no(tmp_path, files
[trimmed: 194 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261218-205846/artifacts/retries/T4/prompt-1-2.md lines 207-400]
 def test_a_failed_scan_sends_nothing(files):
     ledger_file, run_file = files
     out = relay.send(
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index c9373c6a9..99f0e7ec8 100644
--- a/tests/sweep/test_relay_contract.py
+++ b/tests/sweep/test_relay_contract.py
@@ -46,6 +46,15 @@ QUESTION = "Merge pull request 12 into integration?"
 @pytest.fixture
 def sweep_payload(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now) -> dict:
     """The JSON of ``sweep run --run RUN`` on a person session whose last words are an ask."""
+    return _run_sweep(
+        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(minutes=10)
+    )
+
+
+def _run_sweep(
+    sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, idle: timedelta
+) -> dict:
+    """The sweep JSON when the session's last record, the ask, is ``idle`` old."""
     monkeypatch.setattr(probes, "read_orca_version", lambda: None)
     monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
     patch_git.default = "## main\0"
@@ -68,7 +77,7 @@ def sweep_payload(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now) ->
     )
     patch_orca.respond(("worktree", "ps", "--json"), {"worktrees": []})
 
-    stamp = (fixed_now - timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
+    stamp = (fixed_now - idle).strftime("%Y-%m-%dT%H:%M:%S.000Z")
     record = {
         "type": "assistant",
         "uuid": "uuid-0001",
@@ -218,6 +227,31 @@ def test_check_returns_0_with_one_pending_ask(tmp_path, sweep_payload, fixed_now
     assert run_check(tmp_path, sweep_payload, fixed_now) == (0, 1)
 
 
+def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
+    tmp_path, sweep_root, patch_orca, patch_git, monkeypatch, fixed_now
+):
+    """Issue 1452: the transcript's last activity is 73 hours before ``now``; the relay sends
+    nothing and ``summary["expired"]`` names the ask. (Lives here, not in tests/asks/test_asks.py:
+    the ``sweep_root``, ``patch_orca`` and ``patch_git`` fixtures exist only under tests/sweep.)"""
+    payload = _run_sweep(
+        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(hours=73)
+    )
+    (ask,) = payload["asks"]
+    assert ask["expired"] is True
+    sent: list = []
+    summary = relay.send(
+        fixed_now,
+        tmp_path / "asks-state" / "asks.json",
+        tmp_path / "run-state" / "run-ledger.json",
+        lambda: (copy.deepcopy(payload), ""),
+        lambda *a: sent.append(a) or (True, "m"),
+    )
+    assert sent == [] and summary["relayed"] == []
+    assert summary["expired"] == [ask["ask_id"]]
+    assert relay.own_project_asks(payload) == []
+    assert relay.expired_rows(payload) >= {ask["row_id"]}
+
+
 # --- the source prefixes --------------------------------------------------------------------
 
 
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the callers of `pending_relays` not in the diff are tests/sweep/test_relay_contract.py `run_check` (three positional arguments, unchanged), `check` and `send` in relay.py (in the diff); `own_project_asks` is called by `_scan` and by `record_scan` in src/superclaude/cli/asks/decision_ingest.py; the engine module src/superclaude/cli/asks/module.py reads fixed keys of the relay summary and ignores `expired`.
Orchestrator facts for the diff (context, not an AC): (1) the plan names its tenth test, test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed, under tests/asks/test_asks.py, but its text says the payload is built with the helpers of tests/sweep/test_relay_contract.py (lines 46 to 97), and the fixtures those helpers need (`sweep_root`, `patch_orca`, `patch_git`) exist only in tests/sweep/conftest.py; the test is therefore in tests/sweep/test_relay_contract.py, using the same helper factored into `_run_sweep`. (2) The full gate of this task ran in the working tree before this review; its logs are in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t4-make-lint.log (make lint exit 0), t4-make-test.log (line 323: 7 failed, 42918 passed), t4-make-verify-sync.log (exit 2). Six of the seven failures are the environment failures the coordinator accepted (two tests need ruff as a python module, three expect script mode 755 and this checkout has 700, one builds a temporary repo that adds an ignored local file), named in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/issues/1452/worker-debug/regression/gate-notes.md. The seventh, tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, and the verify-sync exit 2 both come from one local ignored file, .claude/hooks/scripts/iterplan-worker-guard.sh, which exists only in the gitignored .claude copy and has no source in src; it is not caused by this diff, and the launch guard blocks the worker from removing it.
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
