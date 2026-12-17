ccf9005db9f543da981ffa84150399b6156fd1eb
Review one task for spec compliance.

Task brief: ## Task 6: Replace the installer tests of the asks package with removal and status tests

Depends on: Task 1, Task 2, Task 4

Files: `tests/asks/test_asks.py`, `tests/asks/test_sentinel_pins.py`, `tests/asks/test_run_discovery.py` (docstring wording only).

In `test_asks.py` the installer, migrate and model sections are replaced by tests of `retire_net`, `net_status`, the `retire-net` and `net-status` commands and the command set; the `orca_send` test also asserts `--from ask-relay`. In `test_sentinel_pins.py` the pins of `net.TRIGGER`, `net.PRECHECK` and the `net.PROMPT` hash are replaced by pins of what stays (`NET_NAME`, `PRECHECK_TIMEOUT_S == 120`, `STALE_AFTER_S == 600`), a test that `net` no longer holds the job definition, and a test that `asks.module.SPEC` is an engine-tick module due every 300 s with `needs` of `sweep`; `create_argv_shape()` reads `LEGACY_NET_CREATE` from `tests/paid/harness.py`. In `tests/asks/test_asks.py` add a static test that reads every `*.py` under `src/superclaude/` and finds no list literal that starts `"automations", "create"` (the product builds no create argv). The docstring of `test_run_discovery.py` is reworded to say the fresh unbound session is a manual `asks relay` run, not the retired automation.

Acceptance criteria:
- `uv run pytest tests/asks -q` passes and contains tests that: run `retire_net` twice (second run `absent`, no removal call), a dry run (`would-remove`, no write call), two jobs of the name (both removed, a job of another name untouched), an unreadable list and a row without an id (`failed`, no write call), a removal that leaves the job listed (`failed` naming the ids); run the `retire-net` command through `commands.orca_runner` so the control policy checks it (exit 0 for `removed`, `absent` and a dry run, exit 1 for `failed`); parametrize the `net-status` exit codes by the net-status statement of the Constraints, one row each for: no old job and a recent scan (0), an enabled old job (1), a disabled old job (0), a disabled job listed before an enabled one (1), a scan 20 minutes old (1), no scan ever recorded (1), and an unreadable Orca list with a recent scan (1, with `problem` in the output).
- The static test fails if a create argv is added under `src/superclaude/`, and the sentinel pins fail if `net.PROMPT`, `net.TRIGGER` or `net.create_args` come back.
- The dependents `tests/engine/test_callsite_inventory.py` and `tests/lifecycle` still collect (they import `tests.asks.test_sentinel_pins.harness_orca_argvs`).

AC ids (source order): T6.AC1, T6.AC2, T6.AC3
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
Start sha: ccf9005db9f543da981ffa84150399b6156fd1eb
Diff against the start snapshot: --- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -639,7 +639,14 @@
 
 
 def test_a_failed_list_or_a_row_without_an_id_removes_nothing():
-    assert net.retire_net(lambda a: (1, "not json"))["status"] == "failed"
+    seen = []
+
+    def unreadable(argv):
+        seen.append(argv)
+        return 1, "not json"
+
+    assert net.retire_net(unreadable)["status"] == "failed"
+    assert [c for c in seen if c[:2] != ["automations", "list"]] == []
     orca = FakeOrca([{"name": net.NET_NAME, "enabled": True}])
     out = net.retire_net(orca)
     assert out["status"] == "failed" and "no usable id" in out["reason"]
@@ -662,6 +669,41 @@
     assert not [c for c in orca.calls if c[:2] == ["automations", "create"]]
 
 
+def _create_literals(source: str) -> list[int]:
+    """Line numbers of list or tuple literals that start "automations", "create"."""
+    import ast
+
+    hits = []
+    for node in ast.walk(ast.parse(source)):
+        if isinstance(node, (ast.List, ast.Tuple)) and len(node.elts) >= 2:
+            head = [
+                e.value if isinstance(e, ast.Constant) else None for e in node.elts[:2]
+            ]
+            if head == ["automations", "create"]:
+                hits.append(node.lineno)
+    return hits
+
+
+def test_no_source_file_builds_an_automations_create_argv():
+    """Issue 1399: the product builds no ``orca automations create`` argv (the paid harness keeps its
+    own copy under tests/). A list or tuple literal that starts "automations", "create" fails here."""
+    import superclaude
+
+    root = Path(superclaude.__file__).parent
+    hits = [
+        f"{path.relative_to(root)}:{line}"
+        for path in sorted(root.rglob("*.py"))
+        for line in _create_literals(path.read_text(encoding="utf-8"))
+    ]
+    assert hits == []
+
+
+def test_the_static_scan_sees_a_create_literal():
+    assert _create_literals("argv = ['automations', 'create', '--name', x]") == [1]
+    assert _create_literals("argv = ('automations', 'create')") == [1]
+    assert _create_literals("argv = ['automations', 'list']") == []
+
+
 def test_the_retire_command_runs_through_the_control_policy(monkeypatch):
     orca = FakeOrca([job()])
     monkeypatch.setattr(commands, "orca_runner", orca)
@@ -737,6 +779,8 @@
     monkeypatch.setattr(commands, "_now", lambda: NOW)
     result = CliRunner().invoke(commands.asks_group, ["net-status"])
     assert result.exit_code == exit_code, result.output
+    # `problem` is printed only when the Orca list could not be read
+    assert ("problem" in json.loads(result.output)) == (rows == "unreadable")
 
 
 # --- the run ledger holds the time of the last complete scan -------------------------------


--- a/tests/asks/test_run_discovery.py
+++ b/tests/asks/test_run_discovery.py
@@ -1,6 +1,7 @@
 """Project Run discovery for ``superclaude asks relay`` (issue 1263).
 
-A fresh, unbound session (the ``ironclaude-ask-net`` automation) passes no ``--run``. These tests
+A fresh, unbound session (a manual ``asks relay`` run; the ``ironclaude-ask-net`` automation that used
+to be one is retired, issue 1399) passes no ``--run``. These tests
 drive the real command with fakes for Orca, git, the terminal binding and the sweep, so no process
 starts and no real Orca is touched.
 """

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T6.AC1 at=tests/asks/test_asks.py:740-770 anchor="an unreadable Orca list with a recent scan (1, with `problem` in the output)" chk=amiss:y,false:n,harm:n,constraint:n family=netstatus-problem-output fix=in `test_net_status_exit_code`, add `assert ("problem" in json.loads(result.output)) == (rows == "unreadable")` after the exit-code assert covered-by=`covers="parametrize the `net-status` exit codes ... one row each for"`: The `unreadable` row checks only the exit code; `problem` was asserted only on the `net.net_status` return value, not on the printed output of the `net-status` command.

F1.2 ac=T6.AC1 at=tests/asks/test_asks.py:642 anchor="an unreadable list and a row without an id (`failed`, no write call)" chk=amiss:y,false:n,harm:n,constraint:n family=unreadable-list-no-write fix=use a recording fake whose `automations list` call returns `(1, "not json")`, and assert `writes() == []` for the unreadable-list case covers="no write call": The unreadable-list case used a bare lambda that cannot record calls, so "no write call" was asserted only for the row-without-id case.

Notes (not findings): the self-test of the static scan re-implemented the head check inline; the two-jobs case and other-name-untouched case are in separate tests.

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
