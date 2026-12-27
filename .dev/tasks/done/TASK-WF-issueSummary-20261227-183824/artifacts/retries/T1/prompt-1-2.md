5595ba18225f71a6bb20df10ccb35a9b21a6808a
Review one task for spec compliance.

Task brief: task T1; AC ids T1.AC1.. number the Acceptance criteria bullets in order
## Task 1: Fix failure reporting, engine paths and the memory file (K1)

Fix these statements in `src/superclaude/execution/`, each with a test in the new file `tests/unit/test_execution_engines.py` that fails before the fix (K1). C-0741, `__init__.py`: `intelligent_execute` treats a returned None as failure and drops the real exception. Decide failures from each task's status and pass `str(task.error)` to the correction engine as the failure's `error`; a returned None is success (K1). C-0744, `reflection.py`: `_reflect_mistakes` reads a `mistake` field the writer never stores; read `error_message` (K1). C-0745: `get_reflection_engine` and `get_self_correction_engine` ignore `repo_path` after the first call; a call with a different `repo_path` returns an engine for that path (K1). C-0746, `self_correction.py`: the memory file is rewritten in place and a damaged file crashes the error handler. Write a temporary file in the same folder and `os.replace` it; on a damaged file, rename it aside without deleting it, to a name that does not exist yet (S1), and start a new memory, without raising (K1). C-0740 is not a defect (pull request 1993); its example stays in `__init__.py` (K1).

Covers: REQ-1776002

Acceptance criteria:
- An operation that returns None gives status `success` with no failures; one that raises gives `partial_failure`, and the stored `error_message` is the exception's message (K1).
- A reflection on a task similar to a stored failure lists that failure's `error_message` in its mistake concerns (K1).
- After a first call, each of the two getters called with a different `repo_path` returns an engine for that path (K1).
- The memory file is written through a temporary file and `os.replace`; with a `reflexion.json` holding invalid JSON, `learn_and_prevent` does not raise, the damaged content is kept under another name, and the new memory holds the new failure; after two damaged files in a row, both damaged contents are still on disk (S1) (K1).
- The tests for these fail on the code before the change and pass after it (K1).
- `uv run pytest tests/unit/test_execution_engines.py tests/unit/test_reflection_context.py -q` passes (K1).
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 2 only. Part 1 merged as pull request 2035.
- Part 2: statements C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870. C-1221, C-1222 and C-0870 stay open: removal waits for the owner's decision that the old execution engine is retired (K1). Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 3 and 4 are still open after it merges.
- `superclaude.execution.parallel` keeps its module path and the names `ParallelExecutor`, `Task`, `ExecutionPlan` and `should_parallelize`: `src/superclaude/cli/swarm/dispatch.py` and tests under `tests/swarm/` use them.
- No file is deleted, no public name is removed, no document is edited and `CHANGELOG.md` is not touched (K1).
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.
Start sha: 5595ba18225f71a6bb20df10ccb35a9b21a6808a
Diff against the start snapshot: 
diff --git a/src/superclaude/execution/__init__.py b/src/superclaude/execution/__init__.py
index db0dff7a12..9986663f3a 100644
--- a/src/superclaude/execution/__init__.py
+++ b/src/superclaude/execution/__init__.py
@@ -19,7 +19,13 @@ Usage:
 from pathlib import Path
 from typing import Any, Callable, Dict, List, Optional
 
-from .parallel import ExecutionPlan, ParallelExecutor, Task, should_parallelize
+from .parallel import (
+    ExecutionPlan,
+    ParallelExecutor,
+    Task,
+    TaskStatus,
+    should_parallelize,
+)
 from .reflection import ConfidenceScore, ReflectionEngine, reflect_before_execution
 from .self_correction import RootCause, SelfCorrectionEngine, learn_from_failure
 
@@ -129,9 +135,9 @@ def intelligent_execute(
 
         # Check for failures
         failures = [
-            (task_id, None)  # Placeholder - need actual error
-            for task_id, result in results.items()
-            if result is None
+            (t.id, str(t.error) or repr(t.error))
+            for t in tasks
+            if t.status is TaskStatus.FAILED
         ]
 
         if failures and auto_correct:
@@ -144,7 +150,7 @@ def intelligent_execute(
             for task_id, error in failures:
                 failure_info = {
                     "type": "execution_error",
-                    "error": "Operation returned None",
+                    "error": error,
                     "task_id": task_id,
                 }
 
diff --git a/src/superclaude/execution/reflection.py b/src/superclaude/execution/reflection.py
index 208e45c712..16b0c521c8 100644
--- a/src/superclaude/execution/reflection.py
+++ b/src/superclaude/execution/reflection.py
@@ -263,7 +263,7 @@ class ReflectionEngine:
                 concerns.append(f"Found {len(similar_mistakes)} similar past mistakes")
 
                 for mistake in similar_mistakes[:3]:  # Show max 3
-                    concerns.append(f"  ⚠️ {mistake.get('mistake', 'Unknown')}")
+                    concerns.append(f"  ⚠️ {mistake.get('error_message', 'Unknown')}")
             else:
                 evidence.append(
                     f"Checked {len(past_mistakes)} past mistakes - none similar"
@@ -363,7 +363,9 @@ def get_reflection_engine(repo_path: Optional[Path] = None) -> ReflectionEngine:
     """Get or create reflection engine singleton"""
     global _reflection_engine
 
-    if _reflection_engine is None:
+    if _reflection_engine is None or (
+        repo_path is not None and _reflection_engine.repo_path != repo_path
+    ):
         if repo_path is None:
             repo_path = Path.cwd()
         _reflection_engine = ReflectionEngine(repo_path)
diff --git a/src/superclaude/execution/self_correction.py b/src/superclaude/execution/self_correction.py
index 8f792d4f2c..1846143ba4 100644
--- a/src/superclaude/execution/self_correction.py
+++ b/src/superclaude/execution/self_correction.py
@@ -14,6 +14,9 @@ Key features:
 
 import hashlib
 import json
+import os
+import stat
+import tempfile
 from dataclasses import asdict, dataclass
 from datetime import datetime
 from pathlib import Path
@@ -90,7 +93,7 @@ class SelfCorrectionEngine:
         if not self.reflexion_file.exists():
             self._init_reflexion_memory()
 
-    def _init_reflexion_memory(self):
+    def _init_reflexion_memory(self, mode: Optional[int] = None):
         """Initialize empty reflexion memory"""
         initial_data = {
             "version": "1.0",
@@ -100,8 +103,55 @@ class SelfCorrectionEngine:
             "prevention_rules": [],
         }
 
-        with open(self.reflexion_file, "w") as f:
-            json.dump(initial_data, f, indent=2)
+        self._write_memory(initial_data, mode)
+
+    def _write_memory(self, data: dict, mode: Optional[int] = None):
+        """Replace the memory file in one step, keeping its permissions"""
+        if self.reflexion_file.exists():
+            mode = stat.S_IMODE(self.reflexion_file.stat().st_mode)
+        elif mode is None:
+            umask = os.umask(0)
+            os.umask(umask)
+            mode = 0o666 & ~umask
+
+        fd, tmp = tempfile.mkstemp(dir=self.memory_path, suffix=".tmp")
+        try:
+            with os.fdopen(fd, "w") as f:
+                json.dump(data, f, indent=2)
+            os.chmod(tmp, mode)  # mkstemp creates owner-only files
+            os.replace(tmp, self.reflexion_file)
+        finally:
+            Path(tmp).unlink(missing_ok=True)
+
+    def _load_memory(self) -> dict:
+        """Read the memory file; keep a damaged one aside and start a new one"""
+        try:
+            with open(self.reflexion_file) as f:
+                data = json.load(f)
+            mistakes = data["mistakes"]
+            if (
+                isinstance(mistakes, list)
+                and all(isinstance(m, dict) for m in mistakes)
+                and isinstance(data.get("prevention_rules", []), list)
+            ):
+                return data
+        except (FileNotFoundError, ValueError, KeyError, TypeError, AttributeError):
+            pass
+
+        mode = None
+        if self.reflexion_file.exists():
+            mode = stat.S_IMODE(self.reflexion_file.stat().st_mode)
+            # mkstemp reserves an unused name, so no earlier copy is overwritten
+            fd, aside = tempfile.mkstemp(
+                dir=self.memory_path, prefix=f"{self.reflexion_file.name}.damaged-"
+            )
+            os.close(fd)
+            os.replace(self.reflexion_file, aside)
+            print(f"⚠️ Damaged reflexion memory kept as {aside}")
+
+        self._init_reflexion_memory(mode)
+        with open(self.reflexion_file) as f:
+            return json.load(f)
 
     def detect_failure(self, execution_result: Dict[str, Any]) -> bool:
         """
@@ -307,8 +357,7 @@ class SelfCorrectionEngine:
         )
 
         # Load current reflexion memory
-        with open(self.reflexion_file) as f:
-            data = json.load(f)
+        data = self._load_memory()
 
         # Check if similar failure exists (increment recurrence)
         existing_failures = data.get("mistakes", [])
@@ -335,8 +384,7 @@ class SelfCorrectionEngine:
             print("📝 Prevention rule added")
 
         # Save updated memory
-        with open(self.reflexion_file, "w") as f:
-            json.dump(data, f, indent=2)
+        self._write_memory(data)
 
         print("💾 Reflexion memory updated")
 
@@ -394,7 +442,9 @@ def get_self_correction_engine(
     """Get or create self-correction engine singleton"""
     global _self_correction_engine
 
-    if _self_correction_engine is None:
+    if _self_correction_engine is None or (
+        repo_path is not None and _self_correction_engine.repo_path != repo_path
+    ):
         if repo_path is None:
             repo_path = Path.cwd()
         _self_correction_engine = SelfCorrectionEngine(repo_path)
diff --git a/tests/unit/test_execution_engines.py b/tests/unit/test_execution_engines.py
new file mode 100644
index 0000000000..2134b80ae6
--- /dev/null
+++ b/tests/unit/test_execution_engines.py
@@ -0,0 +1,129 @@
+"""Failure reporting, engine paths and the reflexion memory file (issue 1776)."""
+
+import json
+import stat
+
+import pytest
+
+from superclaude.execution import intelligent_execute, reflection, self_correction
+from superclaude.execution.reflection import ReflectionEngine
+from superclaude.execution.self_correction import RootCause, SelfCorrectionEngine
+
+CONTEXT = {"current_branch": "b", "git_status": "clean"}
+TASK = "Create the parser function in parser.py"
+
+
+def _memory(repo):
+    return repo / "docs" / "memory" / "reflexion.json"
+
+
+def _learn(engine, error="boom happened", task=TASK):
+    cause = RootCause("logic", error, [error], "rule", [])
+    engine.learn_and_prevent(task, {"error": error}, cause)
+
+
+def test_returned_none_is_success(tmp_path):
+    result = intelligent_execute(TASK, [lambda: None], CONTEXT, repo_path=tmp_path)
+
+    assert result["status"] == "success"
+    assert result["failures"] == 0
+
+
+def test_raised_error_reaches_the_memory_file(tmp_path):
+    def fail():
+        raise ValueError("disk is full")
+
+    result = intelligent_execute(TASK, [fail], CONTEXT, repo_path=tmp_path)
+
+    assert result["status"] == "partial_failure"
+    [mistake] = json.loads(_memory(tmp_path).read_text())["mistakes"]
+    assert mistake["error_message"] == "disk is full"
+
+
+def test_reflection_lists_the_stored_error(tmp_path):
+    _learn(SelfCorrectionEngine(tmp_path))
+
+    found = ReflectionEngine(tmp_path)._reflect_mistakes(TASK)
+
+    assert any("boom happened" in concern for concern in found.concerns)
+
+
+@pytest.mark.parametrize(
+    "module, getter, cached",
+    [
+        (reflection, "get_reflection_engine", "_reflection_engine"),
+        (self_correction, "get_self_correction_engine", "_self_correction_engine"),
+    ],
+)
+def test_getter_follows_the_repository_path(
+    tmp_path, monkeypatch, module, getter, cached
+):
+    monkeypatch.setattr(module, cached, None)
+    get = getattr(module, getter)
+    get(tmp_path / "a")
+
+    second = get(tmp_path / "b")
+
+    assert second.repo_path == tmp_path / "b"
+    assert get() is second
+
+
+@pytest.mark.parametrize("damaged", ["{not json", "[]", "{}", '{"mistakes": [1]}'])
+def test_damaged_memory_is_kept_and_replaced(tmp_path, damaged):
+    engine = SelfCorrectionEngine(tmp_path)
+    _memory(tmp_path).write_text(damaged)
+
+    _learn(engine)
+
+    kept = list(_memory(tmp_path).parent.glob("reflexion.json.damaged-*"))
+    assert [path.read_text() for path in kept] == [damaged]
+    assert len(json.loads(_memory(tmp_path).read_text())["mistakes"]) == 1
+
+
+def test_memory_that_replaces_a_damaged_one_keeps_its_permissions(tmp_path):
+    engine = SelfCorrectionEngine(tmp_path)
+    _memory(tmp_path).write_text("{not json")
+    _memory(tmp_path).chmod(0o600)
+
+    _learn(engine)
+
+    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o600
+
+
+def test_two_damaged_files_are_both_kept(tmp_path):
+    engine = SelfCorrectionEngine(tmp_path)
+    for damaged in ("first {", "second {"):
+        _memory(tmp_path).write_text(damaged)
+        _learn(engine)
+
+    kept = _memory(tmp_path).parent.glob("reflexion.json.damaged-*")
+    assert sorted(path.read_text() for path in kept) == ["first {", "second {"]
+
+
+def test_memory_without_prevention_rules_is_not_damaged(tmp_path):
+    engine = SelfCorrectionEngine(tmp_path)
+    _memory(tmp_path).write_text('{"mistakes": []}')
+
+    _learn(engine)
+
+    assert not list(_memory(tmp_path).parent.glob("*.damaged-*"))
+    assert json.loads(_memory(tmp_path).read_text())["prevention_rules"] == ["rule"]
+
+
+def test_write_is_atomic_and_keeps_permissions(tmp_path, monkeypatch):
+    engine = SelfCorrectionEngine(tmp_path)
+    _memory(tmp_path).chmod(0o640)
+    before = _memory(tmp_path).read_text()
+
+    def interrupted(*args):
+        raise OSError("interrupted")
+
+    with monkeypatch.context() as patched:
+        patched.setattr(self_correction.os, "replace", interrupted)
+        with pytest.raises(OSError):
+            _learn(engine)
+    assert _memory(tmp_path).read_text() == before
+    assert [p.name for p in _memory(tmp_path).parent.iterdir()] == ["reflexion.json"]
+
+    _learn(engine)
+    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o640

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: fresh; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776; call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/execution/self_correction.py b/src/superclaude/execution/self_correction.py
index 63516e5d2e..1846143ba4 100644
--- a/src/superclaude/execution/self_correction.py
+++ b/src/superclaude/execution/self_correction.py
@@ -93,7 +93,7 @@ class SelfCorrectionEngine:
         if not self.reflexion_file.exists():
             self._init_reflexion_memory()
 
-    def _init_reflexion_memory(self):
+    def _init_reflexion_memory(self, mode: Optional[int] = None):
         """Initialize empty reflexion memory"""
         initial_data = {
             "version": "1.0",
@@ -103,13 +103,13 @@ class SelfCorrectionEngine:
             "prevention_rules": [],
         }
 
-        self._write_memory(initial_data)
+        self._write_memory(initial_data, mode)
 
-    def _write_memory(self, data: dict):
+    def _write_memory(self, data: dict, mode: Optional[int] = None):
         """Replace the memory file in one step, keeping its permissions"""
         if self.reflexion_file.exists():
             mode = stat.S_IMODE(self.reflexion_file.stat().st_mode)
-        else:
+        elif mode is None:
             umask = os.umask(0)
             os.umask(umask)
             mode = 0o666 & ~umask
@@ -138,7 +138,9 @@ class SelfCorrectionEngine:
         except (FileNotFoundError, ValueError, KeyError, TypeError, AttributeError):
             pass
 
+        mode = None
         if self.reflexion_file.exists():
+            mode = stat.S_IMODE(self.reflexion_file.stat().st_mode)
             # mkstemp reserves an unused name, so no earlier copy is overwritten
             fd, aside = tempfile.mkstemp(
                 dir=self.memory_path, prefix=f"{self.reflexion_file.name}.damaged-"
@@ -147,7 +149,7 @@ class SelfCorrectionEngine:
             os.replace(self.reflexion_file, aside)
             print(f"⚠️ Damaged reflexion memory kept as {aside}")
 
-        self._init_reflexion_memory()
+        self._init_reflexion_memory(mode)
         with open(self.reflexion_file) as f:
             return json.load(f)
 
diff --git a/tests/unit/test_execution_engines.py b/tests/unit/test_execution_engines.py
index 2f8ae86e3e..2134b80ae6 100644
--- a/tests/unit/test_execution_engines.py
+++ b/tests/unit/test_execution_engines.py
@@ -80,6 +80,16 @@ def test_damaged_memory_is_kept_and_replaced(tmp_path, damaged):
     assert len(json.loads(_memory(tmp_path).read_text())["mistakes"]) == 1
 
 
+def test_memory_that_replaces_a_damaged_one_keeps_its_permissions(tmp_path):
+    engine = SelfCorrectionEngine(tmp_path)
+    _memory(tmp_path).write_text("{not json")
+    _memory(tmp_path).chmod(0o600)
+
+    _learn(engine)
+
+    assert stat.S_IMODE(_memory(tmp_path).stat().st_mode) == 0o600
+
+
 def test_two_damaged_files_are_both_kept(tmp_path):
     engine = SelfCorrectionEngine(tmp_path)
     for damaged in ("first {", "second {"):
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
