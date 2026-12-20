ca3b3dbe9cc2b7efee73a76d9c964ff869319b10
Review one task for spec compliance.

Task brief: 
## Task 1: Give an unknown project scope the reason `scope_unknown`

Edit `SweepModule.output` in `src/superclaude/cli/sweep/module.py` (reasons are defined at lines 42-43, the decision at lines 330-337): add a constant `REASON_SCOPE = "scope_unknown"` and set it as the reason when `result.ctx.scope is None or not result.ctx.scope.known`, ahead of `coverage_incomplete` and `latest_not_written`, so a blind scan is `degraded` and not `success`. Do not change `project_scope` in `src/superclaude/cli/sweep/scope.py`, the Orca worktree filtering in `src/superclaude/cli/sweep/probes.py`, or report publication: the report and `latest.json` are still written for such a root. Extend `tests/sweep/test_module_stages.py` using its `world` fixture, whose root holds an empty `.git` folder (known scope) and must keep giving no reason.

Acceptance criteria (ids Ti.ACk in source order):
T1.AC1: A new test removes the fixture root's `.git` folder and shows `(out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)` with `out.payload["report_path"]` an existing file and `latest.json` written under the root's `.dev/sweeps`.
T1.AC2: A new test with a `.git` pointer file of an unexpected shape also gives `scope_unknown`, and one with incomplete coverage on an unknown scope gives `scope_unknown`, not `coverage_incomplete`.
T1.AC3: `test_a_clean_scan_gives_no_reason`, the two coverage tests and `test_a_latest_file_that_is_not_written_gives_latest_not_written` in `tests/sweep/test_module_stages.py` and the tests in `tests/sweep/test_quiet_publication.py` pass unchanged, so a known project still reports success.
T1.AC4: The worker mapping in `src/superclaude/cli/engine/worker.py` (an `ok` result with a reason becomes `degraded`, lines 133-167) needs no edit; a new test in `tests/sweep/test_module_stages.py` or `tests/engine/test_worker.py` confirms the token `scope_unknown` passes its bounded-token check.
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: ca3b3dbe9cc2b7efee73a76d9c964ff869319b10
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/module.py b/src/superclaude/cli/sweep/module.py
index f3c1a6377..a0da20ace 100644
--- a/src/superclaude/cli/sweep/module.py
+++ b/src/superclaude/cli/sweep/module.py
@@ -39,6 +39,7 @@ from superclaude.cli.engine.contract import (
 from . import commands, contract, probes
 from .models import SweepContext
 
+REASON_SCOPE = "scope_unknown"
 REASON_COVERAGE = "coverage_incomplete"
 REASON_LATEST = "latest_not_written"
 
@@ -285,8 +286,10 @@ class SweepModule:
     def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
         """Publish through the same stages as ``run``; write nothing to stdout or stderr.
 
-        ``reason`` is ``coverage_incomplete`` when ``ask_coverage.complete`` is not the boolean
-        ``True``, else ``latest_not_written`` when the latest file was not written, else None.
+        ``reason`` is ``scope_unknown`` when the project of the root is not known (a scan of a
+        folder that is not a checkout), else ``coverage_incomplete`` when ``ask_coverage.complete``
+        is not the boolean ``True``, else ``latest_not_written`` when the latest file was not
+        written, else None.
         """
         lines: list[str] = []
         # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
@@ -330,8 +333,11 @@ class SweepModule:
         data = json.loads(payload)
         coverage = data.get("ask_coverage")
         complete = coverage.get("complete") if isinstance(coverage, dict) else None
+        scope = result.ctx.scope
         reason = None
-        if complete is not True:
+        if scope is None or not scope.known:
+            reason = REASON_SCOPE
+        elif complete is not True:
             reason = REASON_COVERAGE
         elif not latest_written:
             reason = REASON_LATEST
diff --git a/tests/sweep/test_module_stages.py b/tests/sweep/test_module_stages.py
index 1992f12ff..ca70ecbbd 100644
--- a/tests/sweep/test_module_stages.py
+++ b/tests/sweep/test_module_stages.py
@@ -248,6 +248,43 @@ def test_a_latest_file_that_is_not_written_gives_latest_not_written(world, monke
     assert out.payload["stderr_lines"] == 1  # the line was counted, not printed
 
 
+def test_a_root_with_no_git_folder_gives_scope_unknown_and_still_publishes(world):
+    (world.root / ".git").rmdir()  # the fixture's empty .git folder made the scope known
+
+    out = run_module(world)
+
+    assert (out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)
+    assert Path(out.payload["report_path"]).is_file()
+    assert (world.sweeps / "latest.json").is_file()
+
+
+def test_a_git_pointer_of_an_unexpected_shape_gives_scope_unknown(world):
+    (world.root / ".git").rmdir()
+    (world.root / ".git").write_text("not a gitdir pointer\n", encoding="utf-8")
+
+    assert run_module(world).reason == "scope_unknown"
+
+
+def test_scope_unknown_wins_over_incomplete_coverage(world, monkeypatch):
+    (world.root / ".git").rmdir()
+    real = commands.to_json
+
+    def incomplete(result, ctx, report_path):
+        data = real(result, ctx, report_path)
+        data["ask_coverage"] = {**data["ask_coverage"], "complete": False}
+        return data
+
+    monkeypatch.setattr(commands, "to_json", incomplete)
+
+    assert run_module(world).reason == "scope_unknown"
+
+
+def test_the_worker_accepts_scope_unknown_as_a_reason_token():
+    from superclaude.cli.engine import worker
+
+    assert worker._token(sweep_module.REASON_SCOPE, "degraded") == "scope_unknown"
+
+
 def test_incomplete_coverage_wins_over_a_latest_file_that_is_not_written(
     world, monkeypatch
 ):

Codegraph context
index_state: fresh
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour (SweepModule.output reason) not in the diff (Grep floor): src/superclaude/cli/engine/worker.py:164-167 (an ok result with a reason becomes degraded; the token check _token at worker.py:91-100); tests/sweep/test_quiet_publication.py (calls the same output with a known scope).

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
