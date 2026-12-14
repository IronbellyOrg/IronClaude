38739ce5fc64d40b172007a360b288e690dc2970
Review one task for spec compliance.

Task brief: 
## Task 1: Count a sweep payload without scope.root as unknown ask coverage (item c)

Covers: REQ-1324001

In `src/superclaude/cli/asks/relay.py` add a private helper `_scope_root(payload)` that returns `payload["scope"]["root"]` only when `scope` is a dict and the root is a non-empty string, else None. Make `coverage_unknown` return True first (before its `ask_coverage` branch) when the helper gives None, and make `own_project_asks` read the root through the same helper. Also make `single_run` read `runs` only when `scope` is a dict, so a non-dict `scope` gives no Run (F-1: today a `scope` that is not a dict raises AttributeError in `own_project_asks` and in `single_run`, which `_scan` and `send` call; the handler of `relay.check` does not name it and `relay.send` has no handler). Update the `coverage_unknown` docstring. Effect: `relay._scan` then passes `coverage_complete=False` to `store.observe`, so nothing is closed, `relay.check` exits 0 and records no scan time, and `relay.send` reports the scan as `coverage-unknown` and lists any pending ask as failed with "no single Run to send to" (F-1). A real sweep always writes the root (`to_json` in `src/superclaude/cli/sweep/report.py`), so a real payload is unaffected.

Update the dependents that pin the old behaviour. In `tests/sweep/test_relay_contract.py` the row `"scope.root"` of `MUTATION_CLASS` is "must-fail" (a missing root made `check` return 1), and `test_every_consumed_field_has_a_mutation_class` asserts that must-fail set contains `scope.root`: change the row to "fail-open", reduce that assertion to `scope.runs`, and fix the comment block above the table and the `TYPES` comment for `scope.root`. In `tests/asks/test_asks.py` the payload helper `payload_of` already carries a root, and `test_only_the_destination_projects_asks_are_kept` still expects `own_project_asks` to keep only the `orca:` rows when the root is missing.

Acceptance criteria:
- T1.AC1: New tests in `tests/asks/test_asks.py` fail before the change: `relay.coverage_unknown` is True for a payload with `ask_coverage.complete` True and no `scope.root`, with an empty-string root, with a non-string root, and with a `scope` that is not a dict (no exception raised).
- T1.AC2: `relay.check` on such a payload exits 0, `run_ledger.last_scan(...)` stays None, and a pending row in the ask ledger is not closed. This holds for a `scope` of `["x"]` too, and `relay.send` on that payload returns `scan` `coverage-unknown` and raises nothing (F-1).
- T1.AC3: In `tests/sweep/test_relay_contract.py` deleting or renaming `scope.root` now gives exit 0 from `relay.check` (class "fail-open"), and `scope.runs` stays "must-fail".
- T1.AC4: `uv run pytest tests/asks tests/sweep/test_relay_contract.py tests/sweep/test_report.py -q` passes.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: 38739ce5fc64d40b172007a360b288e690dc2970
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 0a7bdfcb7..0fb4a3d66 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -74,13 +74,24 @@ def run_sweep(
     return payload, ""
 
 
+def _scope_root(payload: dict) -> str | None:
+    """``scope.root`` when ``scope`` is a dict and the root is a non-empty string, else None."""
+    scope = payload.get("scope")
+    root = scope.get("root") if isinstance(scope, dict) else None
+    return root if isinstance(root, str) and root else None
+
+
 def coverage_unknown(payload: dict) -> bool:
     """True when an ask may sit outside a cut transcript tail or an unread source, or this cannot be told.
 
+    A payload with no usable ``scope.root`` is unknown coverage (issue 1324 item c): without the
+    root ``own_project_asks`` keeps no transcript ask, so a "complete" scan would look empty.
     The sweep's own ``ask_coverage`` key decides when it is there (issue 757); a malformed value
     counts as unknown. A payload from an older sweep has no such key, so the report text and the
     sources list are read as before.
     """
+    if _scope_root(payload) is None:
+        return True
     if "ask_coverage" in payload:
         coverage = payload["ask_coverage"]
         complete = coverage.get("complete") if isinstance(coverage, dict) else None
@@ -129,9 +140,9 @@ def own_project_asks(payload: dict) -> list[dict]:
     is kept too. With no known root nothing from a transcript is kept. A dropped ask stays in the
     sweep report; it is only never recorded or relayed here.
     """
-    root = (payload.get("scope") or {}).get("root")
+    root = _scope_root(payload)
     own: set[str] | None = None
-    if isinstance(root, str) and root:
+    if root:
         # The folder encoding is lossy (`/` and `-` both become `-`), so a prefix test would let
         # `IronClaude-tools/issue-5` pass: compare against the real sibling folders instead.
         own = {_project_key(root)}
@@ -153,8 +164,9 @@ def own_project_asks(payload: dict) -> list[dict]:
 
 
 def single_run(payload: dict) -> str | None:
-    """The one Run id the sweep read, or None when it read none or several."""
-    runs = (payload.get("scope") or {}).get("runs")
+    """The one Run id the sweep read, or None when it read none or several (or ``scope`` is not a dict)."""
+    scope = payload.get("scope")
+    runs = scope.get("runs") if isinstance(scope, dict) else None
     ok = isinstance(runs, list) and len(runs) == 1 and isinstance(runs[0], str)
     return runs[0] if ok and re.fullmatch(run_ledger.RUN_ID_RE, runs[0]) else None
 
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 6e2305e9a..21ba733c7 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -817,3 +817,46 @@ def test_another_runs_backlog_is_neither_sent_nor_a_reason_to_run(tmp_path, file
     )
     assert sent == [] and summary["relayed"] == []
     assert relay.check(NOW, ledger_file, run_ledger_file, lambda: (payload, "")) == 1
+
+
+# --- issue 1324 item (c): a payload without a usable scope.root is unknown coverage -------------
+
+
+@pytest.mark.parametrize(
+    "scope",
+    [
+        {"runs": [RUN]},  # no root
+        {"runs": [RUN], "root": ""},  # empty root
+        {"runs": [RUN], "root": 5},  # root that is not a string
+        ["x"],  # scope that is not a dict
+        "x",
+    ],
+    ids=["no-root", "empty-root", "non-str-root", "list-scope", "str-scope"],
+)
+def test_a_payload_without_a_usable_scope_root_is_unknown_coverage(
+    tmp_path, files, scope
+):
+    ledger_file, run_file = files
+    payload = payload_of(tmp_path, [])
+    payload["ask_coverage"] = {
+        "complete": True,
+        "unknown_rows": [],
+        "excluded_rows": [],
+        "unscanned_sources": [],
+    }
+    payload["scope"] = scope
+    assert relay.coverage_unknown(payload) is True
+    relay.single_run(payload)  # a scope that is not a dict never raises here
+    store.observe(ledger_file, [an_ask()], NOW, True, run_id=RUN)
+    # check fails open, records no scan time and closes nothing
+    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
+    assert run_ledger.last_scan(run_file) is None
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
+    assert row["resolution"] == "pending"
+    # send on the same payload reports unknown coverage and raises nothing
+    summary = relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
+    )
+    assert summary["scan"] == "coverage-unknown"
+    assert "last_scan_recorded" not in summary
+    assert run_ledger.last_scan(run_file) is None
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index dda1a5e6d..1e8f3027b 100644
--- a/tests/sweep/test_relay_contract.py
+++ b/tests/sweep/test_relay_contract.py
@@ -163,7 +163,9 @@ TYPES = {
     "report_path": lambda v: isinstance(v, str) and Path(v).is_file(),  # fallback path
     "sources[].name": lambda v: isinstance(v, str),  # fallback path
     "sources[].unscanned": lambda v: v is None or isinstance(v, str),  # fallback path
-    "scope.root": lambda v: isinstance(v, str) and v,  # own_project_asks
+    "scope.root": lambda v: (
+        isinstance(v, str) and v
+    ),  # coverage_unknown, own_project_asks
     "scope.runs": lambda v: (
         isinstance(v, list)
         and len(v) == 1
@@ -234,7 +236,9 @@ def test_the_prefixes_are_one_object_and_cover_every_transcript_source(sweep_pay
 #   the presence check of this file reports the path, which is the failure the contract test
 #   exists to raise. Deviation from the plan table: ``asks[].project_key`` belongs here too
 #   (``own_project_asks`` drops a transcript ask whose key is missing), and ``scope.runs`` returns 0
-#   in a single scan but 1 on a second scan (see the test after the table).
+#   in a single scan but 1 on a second scan (see the test after the table). ``scope.root`` used to
+#   be must-fail too; since issue 1324 (item c) ``coverage_unknown`` counts a payload without a
+#   usable root as unknown coverage, so a missing root is fail-open.
 MUTATION_CLASS = {
     "asks[].ask_id": "fail-open",  # store.observe raises KeyError, check catches it
     "asks[].kind": "fail-open",  # recorded as None; the ask is still pending
@@ -248,7 +252,7 @@ MUTATION_CLASS = {
     "report_path": "tolerated",
     "sources[].name": "tolerated",
     "sources[].unscanned": "tolerated",
-    "scope.root": "must-fail",
+    "scope.root": "fail-open",  # coverage_unknown: no root is unknown coverage (issue 1324 item c)
     "scope.runs": "must-fail",
 }
 
@@ -256,10 +260,8 @@ MUTATION_CLASS = {
 def test_every_consumed_field_has_a_mutation_class():
     assert set(MUTATION_CLASS) == set(contract.CONSUMED_FIELDS)
     assert set(MUTATION_CLASS.values()) <= {"fail-open", "tolerated", "must-fail"}
-    assert {p for p, c in MUTATION_CLASS.items() if c == "must-fail"} >= {
-        "scope.root",
-        "scope.runs",
-    }
+    assert {p for p, c in MUTATION_CLASS.items() if c == "must-fail"} >= {"scope.runs"}
+    assert MUTATION_CLASS["scope.root"] == "fail-open"
 
 
 @pytest.mark.parametrize("how", ["delete", "rename"])


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Callers of the changed functions, all inside the task's touched set or run in its test run: `relay._scan` (calls `coverage_unknown`, `own_project_asks`, `single_run`), `relay.check` and `relay.send` (call `single_run`); tests/sweep/test_report.py calls `coverage_unknown` (ran, passes); src/superclaude/cli/asks/module.py `AsksModule.process` calls `relay.check` (unchanged signature). No dependent was found outside the touched files whose behaviour the change breaks.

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
