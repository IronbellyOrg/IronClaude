09138fe078bd5798408dd1aaa4ee783059423811
Review one task for spec compliance.

Task brief: ## Task 3: Register the expired key in the sweep contract and its pinning tests

Depends on: Task 2

In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS` (line 24) after the existing asks entries. In tests/sweep/test_relay_contract.py add the path to `TYPES` (line 149) as a boolean check and to `MUTATION_CLASS` (line 254) as `tolerated` (an older sweep omits the key and nothing expires). In tests/sweep/test_cli_contract.py add `"expired": bool` to the ask schema (lines 1033 to 1054).

Acceptance criteria:
- T3.AC1: `"asks[].expired"` is in `CONSUMED_FIELDS` and both pin tables of tests/sweep/test_relay_contract.py name it, so `test_every_consumed_field_has_a_reader_type` and the mutation-class completeness check pass.
- T3.AC2: The CLI contract test accepts the new boolean key in each ask of the sweep JSON.
- T3.AC3: Run uv run pytest tests/sweep/test_relay_contract.py tests/sweep/test_cli_contract.py -q.
Global constraints: - Owner rulings of 2026-12-18 bind this plan: repeats of one unanswered question count as one outstanding question; a question from a session idle more than 72 hours expires (listed as unanswered, not re-asked, never settled or closed); no rule for questions settled elsewhere is built.
- Only marker asks are merged. Dispatch, selection and file asks are left alone: a dispatch or selection ask settles only by its own tool result and the decision-ledger reader strips results, so merging them would drop an answered event.
- The sweep and the decision-ledger reader differ on a person's reply between two equal copies. The sweep keeps open asks only, so marker, reply, marker gives one ask, the later copy. The ledger reader cuts the transcript at each reply and gives two. The source text that says the reply "still leaves two asks" is true at ledger level only; every test in this plan asserts each result at its own level.
- The change touches only the files named in the tasks. Seven of them lie outside the allowed file list of the issue: src/superclaude/cli/sweep/report.py, src/superclaude/cli/sweep/contract.py, src/superclaude/cli/asks/decision_ingest.py, tests/asks/test_decision_cursor.py, tests/sweep/test_report.py, tests/sweep/test_relay_contract.py and tests/sweep/test_cli_contract.py. The coordinator acknowledges them before work starts.
- Size rule: the diff stays under 400 changed lines, deleted lines included, not counting files under .dev/tasks. The expected size is 460 to 530 lines, so Phase 4 (Task 5 and its tests) is expected to go to a second pull request. The closing acceptance of Task 5 counts the whole diff of all five tasks once and writes the count to ./artifacts/diff-count.md; the delivery rule below acts on that count after the executor has finished. Source line 41 overrides the earlier review's M4 (source line 71), which put the count before Task 5. (M1) The optional skip in the `check` precheck is not built, because it changes no exit code.
- Delivery rule (run by the worker after the executor has finished and archived the package; it is not a task and sits in no acceptance check): read the count in `./artifacts/diff-count.md`. Under 400: open one pull request. At 400 or more: split by file. The first pull request holds every changed file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py. The second holds those two files and is based on the first branch, not on integration, because Task 5 imports `_marker_key` of Task 1. Each pull request is counted against its own base with the count rule above; if the first pull request alone reaches 400, the worker stops and reports the count to the coordinator instead of opening it. The executor commits nothing unless asked, so all five tasks end in one uncommitted tree: the worker builds the first branch from it without the two Task 5 files, reruns make test, make lint and make verify-sync there, and only then opens the first pull request. Both descriptions carry the split notice and the phase numbering above. (M2)
- Phase numbering: the source calls the decision-ledger guard its phase 3; this plan calls it Phase 4 because the standard depth needs four phases. The pull request description says "decision-ledger guard (source phase 3, plan Phase 4)".
- New tests are named by test id in the tasks and run by those ids. A run with `-k stale` proves nothing, because three older tests in tests/asks already contain that word.
- The pull request description carries these duties. First, the proposed rule for questions settled elsewhere, which is not built: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay. Second, the seven outside files above. Third, the split notice when Phase 4 goes to a second pull request, with the numbering above. Fourth, the known limits: the merge keeps the earliest copy's id only while that copy is inside the 4 MiB transcript tail window; `last_activity` counts machine records, so a session woken every day never expires; after deploy, rows already stored for repeated copies close as `reply_observed` on a complete scan; `record_scan` and the forward reader write rows from different earliest copies, so two rows remain possible; the forward reader guard sees a person's reply only inside the current batch.
Start sha: 09138fe078bd5798408dd1aaa4ee783059423811
Diff against the start snapshot: (the files are live in the working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1452; this is `git diff 09138fe078bd5798408dd1aaa4ee783059423811 -- src/superclaude/cli/sweep/contract.py tests/sweep/test_relay_contract.py tests/sweep/test_cli_contract.py`)
```diff
diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index d7117e67b..af9fa02ed 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -32,6 +32,7 @@ CONSUMED_FIELDS = (
     "asks[].quality",
     "asks[].repairs",
     "asks[].fields",
+    "asks[].expired",  # issue 1452: the session was idle over 72 hours; the relay skips the ask
     "ask_coverage.complete",
     "ask_coverage.unknown_rows",
     "ask_coverage.excluded_rows",  # issue 1285: row ids left out of ask coverage
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index c7a16e300..0eb2d9aa8 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -1051,6 +1051,8 @@ GOLDEN_V1 = {
             "quality": [str],
             "repairs": (str, type(None)),
             "fields": (dict, type(None)),
+            # Issue 1452, additive: the session was idle over 72 hours; the relay skips the ask.
+            "expired": bool,
         }
     ],
     # Issue 980, additive: the ask safety net's last complete scan, for the dashboard.
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index a8a1e0d2a..175e1f9f0 100644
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
@@ -167,6 +176,7 @@ TYPES = {
     "asks[].fields": lambda v: (
         v is None or isinstance(v, dict)
     ),  # the dashboard, not the relay
+    "asks[].expired": lambda v: isinstance(v, bool),  # relay._is_expired, expired_rows
     "ask_coverage.complete": lambda v: isinstance(v, bool),  # coverage_unknown
     "ask_coverage.unknown_rows": lambda v: isinstance(v, list),  # relay.send summary
     "ask_coverage.excluded_rows": lambda v: (
@@ -262,6 +272,7 @@ MUTATION_CLASS = {
     "asks[].quality": "tolerated",
     "asks[].repairs": "tolerated",
     "asks[].fields": "tolerated",  # the store and the relay never read it
+    "asks[].expired": "tolerated",  # issue 1452: an older sweep omits it and nothing expires
     "ask_coverage.complete": "fail-open",  # None is not True: coverage counts as unknown
     "ask_coverage.unknown_rows": "tolerated",
     "ask_coverage.excluded_rows": "tolerated",  # an older sweep excludes nothing
```
Codegraph context: index_state: stale, checked_at: 2026-12-20T00:25:30Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: `CONSUMED_FIELDS` is read by src/superclaude/cli/asks/relay.py and by tests/sweep/test_relay_contract.py, tests/sweep/test_watch_contract.py (read-only consumers).
Orchestrator facts for the diff (context, not an AC): this is a re-review of the task after the archive FINAL flagged the saved prompt of its first review as differing from the template (the parenthesis before the colon of the diff line). The reviewed diff is `git diff 09138fe078bd5798408dd1aaa4ee783059423811 -- src/superclaude/cli/sweep/contract.py tests/sweep/test_relay_contract.py tests/sweep/test_cli_contract.py` against the working tree, so edits by later tasks to the same paths are in it; judge only this task's acceptance criteria, against the files as they are now. End-state gate, logs in /home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/: t5c-gate-summary.txt (lint exit 0, verify-sync exit 0, uv run pytest tests/asks exit 0, make test exit 2), t5c-make-test.log (line 43170: 6 failed, 42923 passed). The six failures are the environment failures the coordinator accepted in writing: tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module (ruff is not a python module in the venv), tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755, tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755 and tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n (files are mode 700 here), and tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified (also fails on the base commit); none of those files is in any task's diff. Where an acceptance criterion says the gate must pass, an end state whose only failures are those six counts as the accepted outcome; cite t5c-gate-summary.txt and t5c-make-test.log. Earlier gate logs (t4-*, t5-*, t5b-*) were taken before the stale ignored dev copies were removed and are history.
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