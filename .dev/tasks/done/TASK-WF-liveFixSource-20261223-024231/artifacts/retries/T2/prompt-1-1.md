d0445383b400887aeac7ab2728c46a14ccdffa6e
Review one task for spec compliance.

Task brief:
## Task 2: Ask Orca for the full show reply and update the tests that pin the old argv

Depends on: Task 1

In `src/superclaude/cli/sweep/probes.py` replace the show template of `ALLOWED_ORCA` (line 85) with `("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full")` and add `"--full"` to the argv that `_show_call` builds (line 1946); the old template is removed, so the tuple keeps 12 entries. Change nothing in `parse_worker_show`. Update every place that pins the old show argv: `tests/sweep/test_probes_allowlist.py` (the expected template at line 72, the `ws` helper at line 160 and the fake-Orca matches at lines 437 and 1410), `tests/sweep/test_cli_contract.py` (line 71), `tests/sweep/test_readonly.py` (line 41), `tests/lifecycle/fake_orca.py` (the template at line 43) and `tests/lifecycle/conftest.py` (the reply key at line 553). Leave `tests/paid/harness.py` and the `captured-worker-show-*.json` fixtures as they are (they are the nested shape that `--full` returns).

Acceptance criteria:
- T2.AC1: Test A of Task 1 passes now, and Test B still passes.
- T2.AC2: `probes.ALLOWED_ORCA` holds the `--full` show template once and no show template without `--full`; `len(probes.ALLOWED_ORCA) == 12`; `check_orca_argv` accepts the `--full` show argv and refuses the old one; `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_allowlist_inbox.py` and `tests/lifecycle/test_fake_orca.py` (it requires the fake's templates to cover `probes.ALLOWED_ORCA`) pass.
- T2.AC3: `uv run pytest tests/sweep tests/engine tests/lifecycle tests/coord_watch tests/run_ledger tests/observe tests/asks -q` passes; `cli/coord_watch` needs no edit because it reads only the source names `orca worker-show <dispatch>`, which do not change.
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:375

Global constraints:

- The sweep stays read-only and keeps the one binary `orca-ide`; no allowlist template is added (the show template is replaced, so `probes.ALLOWED_ORCA` keeps its 12 entries).
- The worker session cannot call Orca (the launch-level guard refuses it): every Orca fact comes from the captures in `.dev/issues/1599/live/` and the existing fixtures; nothing in a test calls a real Orca.
- Out of scope: `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/harness.py`, `parse_worker_show`, the progress rules of issue 1599, any retry of the show call without `--full`.
- Nothing under `.claude/` is touched.

Start sha: d0445383b400887aeac7ab2728c46a14ccdffa6e
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index f66f7828d..5001159f6 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -82,7 +82,9 @@ ALLOWED_ORCA: tuple[tuple[str, ...], ...] = (
         "--cursor",
         "<cursor>",
     ),
-    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json"),
+    # ``--full``: since Orca 1.4.295 a plain show answers a concise record the sweep cannot read
+    # (issue 1599, live check of 2026-12-23); only the full reply has the nested fields.
+    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
     ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
     ("orchestration", "task-list", "--run", "<run>", "--json"),
     ("worktree", "ps", "--json"),
@@ -1943,7 +1945,13 @@ def _show_call(dispatch: str, budget: Budget, state: _OrcaState) -> ShowRead:
     if not state.available:  # an outage seen by an earlier show stops the later ones
         return None, SourceCoverage(name, "unscanned", None, "orca unavailable")
     result = _call(
-        budget, "orchestration", "worker-show", "--dispatch", dispatch, "--json"
+        budget,
+        "orchestration",
+        "worker-show",
+        "--dispatch",
+        dispatch,
+        "--json",
+        "--full",
     )
     if result.kind == "ok":
         return result.data, SourceCoverage(name, "read", None, None)
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index b60b5b335..e05d195bf 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -69,7 +69,7 @@ EXPECTED_TEMPLATES = (
         "--cursor",
         "<cursor>",
     ),
-    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json"),
+    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
     ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
     ("orchestration", "task-list", "--run", "<run>", "--json"),
     ("worktree", "ps", "--json"),
@@ -157,7 +157,7 @@ def tl_all(run: str) -> tuple[str, ...]:
 
 
 def ws(dispatch: str) -> tuple[str, ...]:
-    return ("orchestration", "worker-show", "--dispatch", dispatch, "--json")
+    return ("orchestration", "worker-show", "--dispatch", dispatch, "--json", "--full")
 
 
 PS = ("worktree", "ps", "--json")
@@ -1139,10 +1139,8 @@ def test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295(
     _stock_live(
         patch_orca,
         {
-            ws(LIVE_DISPATCH): _live("live-worker-show-concise.json")["result"],
-            (*ws(LIVE_DISPATCH), "--full"): _live("live-worker-show-full.json")[
-                "result"
-            ],
+            ws(LIVE_DISPATCH)[:-1]: _live("live-worker-show-concise.json")["result"],
+            ws(LIVE_DISPATCH): _live("live-worker-show-full.json")["result"],
         },
     )
 
@@ -1164,7 +1162,7 @@ def test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going(
     sweep_root, patch_orca, patch_git, clock
 ):
     # An Orca that refuses --full: the show reply is a failed call and nothing else answers it.
-    _stock_live(patch_orca, {(*ws(LIVE_DISPATCH), "--full"): None})
+    _stock_live(patch_orca, {ws(LIVE_DISPATCH): None})
 
     inp = _collect(sweep_root, clock)
 
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index d76dd76f8..f0a69cbb2 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -68,7 +68,7 @@ def _task_list(run: str) -> tuple[str, ...]:
 
 
 def _worker_show(dispatch: str) -> tuple[str, ...]:
-    return ("orchestration", "worker-show", "--dispatch", dispatch, "--json")
+    return ("orchestration", "worker-show", "--dispatch", dispatch, "--json", "--full")
 
 
 def _captured(name: str) -> dict:
diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index 02bf1c7f5..637eb2d57 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -38,7 +38,14 @@ TASKS_ALL = ("orchestration", "task-list", "--run", RUN, "--json")
 WORKTREE_PS = ("worktree", "ps", "--json")
 RUN_CURRENT = ("orchestration", "run-current")
 DISPATCH = "ctx_000000000001"
-WORKER_SHOW = ("orchestration", "worker-show", "--dispatch", DISPATCH, "--json")
+WORKER_SHOW = (
+    "orchestration",
+    "worker-show",
+    "--dispatch",
+    DISPATCH,
+    "--json",
+    "--full",
+)
 
 _FIXED_IDENTITY = {
     "GIT_CONFIG_GLOBAL": "/dev/null",
diff --git a/tests/lifecycle/fake_orca.py b/tests/lifecycle/fake_orca.py
index 4c85de357..3f26da478 100644
--- a/tests/lifecycle/fake_orca.py
+++ b/tests/lifecycle/fake_orca.py
@@ -40,7 +40,7 @@ TEMPLATES = (
         "--cursor",
         "<cursor>",
     ),
-    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json"),
+    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
     ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
     ("orchestration", "task-list", "--run", "<run>", "--json"),
     ("worktree", "ps", "--json"),
diff --git a/tests/lifecycle/conftest.py b/tests/lifecycle/conftest.py
index f88819f4e..1aa2c5202 100644
--- a/tests/lifecycle/conftest.py
+++ b/tests/lifecycle/conftest.py
@@ -550,7 +550,7 @@ def worker_shows(row: Row, ledger_runs: list[LedgerRun]) -> dict[str, dict]:
         body = text
         for before, after in zip(old, new):
             body = body.replace(before, after)
-        replies[f"orchestration worker-show --dispatch {new[0]} --json"] = {
+        replies[f"orchestration worker-show --dispatch {new[0]} --json --full"] = {
             "stdout": json.dumps(json.loads(body))
         }
     return replies
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 394cfac86..174013bc9 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1663,12 +1663,15 @@ def test_the_title_capture_uses_only_read_only_verbs_on_the_sweep_allow_list(tmp
     ]
     allowed = set(probes.ALLOWED_ORCA)
     assert ("orchestration", "worker-list", "--run", "<run>", "--json") in allowed
+    # The sweep now asks for the full reply (issue 1599): its one show template ends in --full.
+    # The harness keeps its plain show for the evidence files, so only the read-only verb is pinned.
     assert (
         "orchestration",
         "worker-show",
         "--dispatch",
         "<dispatch>",
         "--json",
+        "--full",
     ) in allowed
 
 
diff --git a/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t2-checks.log b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t2-checks.log
new file mode 100644
index 000000000..98cd179c2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t2-checks.log
@@ -0,0 +1,10 @@
+$ uv run python /tmp/sc-impl-1599/t2-allow-check.py
+show templates: [('orchestration', 'worker-show', '--dispatch', '<dispatch>', '--json', '--full')]
+with --full: 1 without: 0
+len(ALLOWED_ORCA): 12
+check_orca_argv(full): None
+check_orca_argv(plain): refused: orca arguments are not allowed: ('orchestration', 'worker-show', '--dispatch', 'ctx_ba5b603a7377', '--json')
+$ uv run pytest tests/sweep tests/engine tests/lifecycle tests/coord_watch tests/run_ledger tests/observe tests/asks -q
+6115 passed, 1 warning in 248.49s (0:04:08)
+$ uv run pytest tests/paid -q (a dependent of ALLOWED_ORCA found by the Q2b search; its pinned assertion on the show template was updated)
+================== 164 passed, 8 skipped, 1 warning in 2.46s ===================
Codegraph context: index_state: fresh; checked_at: 2026-12-23T03:12:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599.
Call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: `_show_call` has one caller, `_read_shows` (src/superclaude/cli/sweep/probes.py:1983), in the same file. Readers of `probes.ALLOWED_ORCA` outside the diff: src/superclaude/cli/engine/allowlist.py, src/superclaude/cli/asks/policy.py, src/superclaude/cli/sweep/module.py (the show template reaches them through the tuple; tests/engine, tests/asks and tests/sweep/test_module_stages.py pass unchanged). One reader was found by a Grep for ALLOWED_ORCA that the plan does not name: tests/paid/test_harness.py:1664-1675 pinned the plain show template; it is in the diff and the harness itself (tests/paid/harness.py) is unchanged.
Evidence logs: ./artifacts/t2-checks.log (the allowlist check and the test runs).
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
