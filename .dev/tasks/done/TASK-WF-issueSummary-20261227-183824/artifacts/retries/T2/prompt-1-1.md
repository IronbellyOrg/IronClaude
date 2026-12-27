4103c752eb3d998fec71e6a4b56ee5f9e3e593ed
Review one task for spec compliance.

Task brief: task T2; AC ids T2.AC1.. number the Acceptance criteria bullets in order
## Task 2: Skip dependents of a failed task and guard the speedup division

In `src/superclaude/execution/parallel.py`, change `ParallelExecutor.plan`, `ParallelExecutor.execute` and `_execute_group`. Before planning, `plan` validates ids, because today both faults are reported as "Circular dependency detected": a duplicate task id raises ValueError naming the ids, a dependency on an unknown id raises ValueError naming the task and the dependency, and a real cycle keeps the circular message (K2). Statement C-0743: today a task that raises gets result None and the tasks that depend on it still run. A task whose `depends_on` names a task that failed or was skipped in this run must not be called; it gets status `FAILED`, an `error` naming the dependency, and result None, so the skip carries through a chain. Tasks without a failed dependency still run, and every task id stays a key of the returned dict. Track failures per `execute` call, so running a plan again does not inherit old status. A success also clears an old `error`, and a failure or skip sets the task's `result` to None (R2:F3). Statement C-0742: `actual_speedup` divides by the measured run time, which can be zero; use 1.0 in that case. Add both regression tests to the new file `tests/unit/test_execution_parallel.py` (K1). The only caller outside this package, `src/superclaude/cli/swarm/dispatch.py`, passes `depends_on=[]` and is unchanged.

Covers: REQ-1776002

Acceptance criteria:
- With a plan where A raises, B depends on A, C depends on B and D depends on nothing: B and C are never called, both have status `FAILED` with an error naming the dependency and result None, and D runs and returns its value.
- With `time.time` in the module patched to a constant, `execute` returns the results without raising.
- A test runs one plan twice: a task that failed or was skipped the first time and succeeds the second ends with `error` None, and one that succeeded the first time and fails or is skipped the second ends with result None (R2:F3).
- The speedup and failed-dependency tests fail on the code before the change and pass after it (K2).
- One test covers a duplicate id, an unknown dependency and a real cycle, and fails before the change for the first two (K2).
- `uv run pytest tests/unit/test_execution_parallel.py tests/swarm -q` passes.
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 2 only. Part 1 merged as pull request 2035.
- Part 2: statements C-1221, C-1222, C-0744, C-0745, C-0746, C-0740, C-0741, C-0742, C-0743, C-0870. C-1221, C-1222 and C-0870 stay open: removal waits for the owner's decision that the old execution engine is retired (K1). Part 3: the remaining `pm_agent/` faults and the string arguments in `tests/unit/test_reflexion.py` (C-0756, C-0757, C-0758, C-0871, C-0873). Part 4: `contracts/` and `tools/arch_lint.py` (C-0738, C-0739, C-0846, C-0847).
- The pull request names issue 1776 with `Refs`, not `Fixes`, because parts 3 and 4 are still open after it merges.
- `superclaude.execution.parallel` keeps its module path and the names `ParallelExecutor`, `Task`, `ExecutionPlan` and `should_parallelize`: `src/superclaude/cli/swarm/dispatch.py` and tests under `tests/swarm/` use them.
- No file is deleted, no public name is removed, no document is edited and `CHANGELOG.md` is not touched (K1).
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.
Start sha: 4103c752eb3d998fec71e6a4b56ee5f9e3e593ed
Diff against the start snapshot: 
diff --git a/src/superclaude/execution/parallel.py b/src/superclaude/execution/parallel.py
index 7d8876131d..27778a2203 100644
--- a/src/superclaude/execution/parallel.py
+++ b/src/superclaude/execution/parallel.py
@@ -113,6 +113,15 @@ class ParallelExecutor:
             print(f"⚡ Parallel Executor: Planning {len(tasks)} tasks")
             print("=" * 60)
 
+        ids = [task.id for task in tasks]
+        duplicates = sorted({task_id for task_id in ids if ids.count(task_id) > 1})
+        if duplicates:
+            raise ValueError(f"Duplicate task ids: {duplicates}")
+        for task in tasks:
+            unknown = [dep for dep in task.depends_on if dep not in ids]
+            if unknown:
+                raise ValueError(f"Task {task.id!r} depends on unknown ids: {unknown}")
+
         # Find parallel groups using topological sort
         groups = []
         completed = set()
@@ -127,7 +136,7 @@ class ParallelExecutor:
             ]
 
             if not ready:
-                # Circular dependency or logic error
+                # Ids are valid, so only a cycle is left
                 remaining = [t.id for t in tasks if t.id not in completed]
                 raise ValueError(f"Circular dependency detected: {remaining}")
 
@@ -184,6 +193,7 @@ class ParallelExecutor:
             print("=" * 60)
 
         results = {}
+        failed: Set[str] = set()  # failed or skipped in this run only
         start_time = time.time()
 
         for group in plan.groups:
@@ -192,15 +202,18 @@ class ParallelExecutor:
             group_start = time.time()
 
             # Execute group in parallel
-            group_results = self._execute_group(group)
+            group_results = self._execute_group(group, failed)
             results.update(group_results)
+            failed.update(t.id for t in group.tasks if t.status is TaskStatus.FAILED)
 
             group_time = time.time() - group_start
             if not self.quiet:
                 print(f"   Completed in {group_time:.2f}s")
 
         total_time = time.time() - start_time
-        actual_speedup = plan.sequential_time_estimate / total_time
+        actual_speedup = (
+            plan.sequential_time_estimate / total_time if total_time > 0 else 1.0
+        )
 
         if not self.quiet:
             print("\n" + "=" * 60)
@@ -211,16 +224,29 @@ class ParallelExecutor:
 
         return results
 
-    def _execute_group(self, group: ParallelGroup) -> Dict[str, Any]:
-        """Execute single parallel group"""
+    def _execute_group(self, group: ParallelGroup, failed: Set[str]) -> Dict[str, Any]:
+        """Execute single parallel group, skipping dependents of failed tasks"""
 
         results = {}
+        runnable = []
+
+        for task in group.tasks:
+            blocked = [dep for dep in task.depends_on if dep in failed]
+            if not blocked:
+                runnable.append(task)
+                continue
+
+            task.status = TaskStatus.FAILED
+            task.error = RuntimeError(f"Skipped: dependency {blocked[0]!r} failed")
+            task.result = None
+            results[task.id] = None
+
+            if not self.quiet:
+                print(f"   ⏭️ {task.description}: {task.error}")
 
         with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
             # Submit all tasks in group
-            future_to_task = {
-                executor.submit(task.execute): task for task in group.tasks
-            }
+            future_to_task = {executor.submit(task.execute): task for task in runnable}
 
             # Collect results as they complete
             for future in as_completed(future_to_task):
@@ -230,6 +256,7 @@ class ParallelExecutor:
                     result = future.result()
                     task.status = TaskStatus.COMPLETED
                     task.result = result
+                    task.error = None
                     results[task.id] = result
 
                     if not self.quiet:
@@ -238,6 +265,7 @@ class ParallelExecutor:
                 except Exception as e:
                     task.status = TaskStatus.FAILED
                     task.error = e
+                    task.result = None
                     results[task.id] = None
 
                     if not self.quiet:
diff --git a/tests/unit/test_execution_parallel.py b/tests/unit/test_execution_parallel.py
new file mode 100644
index 0000000000..a044fd1504
--- /dev/null
+++ b/tests/unit/test_execution_parallel.py
@@ -0,0 +1,94 @@
+"""Failed dependencies, task ids and timing in the parallel executor (issue 1776)."""
+
+import pytest
+
+from superclaude.execution import parallel
+from superclaude.execution.parallel import ParallelExecutor, Task, TaskStatus
+
+
+def _executor():
+    executor = ParallelExecutor()
+    executor.quiet = True
+    return executor
+
+
+def _fail():
+    raise ValueError("boom")
+
+
+def test_dependents_of_a_failed_task_are_skipped():
+    called = []
+    tasks = [
+        Task("a", "a", _fail, []),
+        Task("b", "b", lambda: called.append("b"), ["a"]),
+        Task("c", "c", lambda: called.append("c"), ["b"]),
+        Task("d", "d", lambda: "ran", []),
+    ]
+    executor = _executor()
+
+    results = executor.execute(executor.plan(tasks))
+
+    assert called == []
+    assert results == {"a": None, "b": None, "c": None, "d": "ran"}
+    for task, dependency in ((tasks[1], "a"), (tasks[2], "b")):
+        assert task.status is TaskStatus.FAILED
+        assert repr(dependency) in str(task.error)
+        assert task.result is None
+
+
+def test_second_run_does_not_inherit_the_first():
+    fails = {"first"}
+
+    def step(name):
+        def run():
+            if name in fails:
+                raise ValueError(name)
+            return name
+
+        return run
+
+    tasks = [
+        Task("first", "first", step("first"), []),
+        Task("first_child", "first_child", step("first_child"), ["first"]),
+        Task("second", "second", step("second"), []),
+        Task("second_child", "second_child", step("second_child"), ["second"]),
+    ]
+    executor = _executor()
+    plan = executor.plan(tasks)
+    executor.execute(plan)
+
+    fails.clear()
+    fails.add("second")
+    executor.execute(plan)
+
+    first, first_child, second, second_child = tasks
+    for task in (first, first_child):
+        assert task.status is TaskStatus.COMPLETED
+        assert task.error is None
+    for task in (second, second_child):
+        assert task.status is TaskStatus.FAILED
+        assert task.result is None
+
+
+def test_zero_run_time_does_not_divide_by_zero(monkeypatch):
+    monkeypatch.setattr(parallel.time, "time", lambda: 1.0)
+    executor = _executor()
+
+    results = executor.execute(executor.plan([Task("a", "a", lambda: 1, [])]))
+
+    assert results == {"a": 1}
+
+
+@pytest.mark.parametrize(
+    "tasks, message",
+    [
+        ([("a", []), ("a", [])], r"Duplicate task ids: \['a'\]"),
+        ([("a", ["gone"])], r"Task 'a' depends on unknown ids: \['gone'\]"),
+        ([("a", ["b"]), ("b", ["a"])], "Circular dependency detected"),
+    ],
+)
+def test_plan_names_what_is_wrong_with_the_ids(tasks, message):
+    built = [Task(task_id, task_id, lambda: None, deps) for task_id, deps in tasks]
+
+    with pytest.raises(ValueError, match=message):
+        _executor().plan(built)

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: fresh; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1776; call codegraph only when index_state: fresh, never to widen scope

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
