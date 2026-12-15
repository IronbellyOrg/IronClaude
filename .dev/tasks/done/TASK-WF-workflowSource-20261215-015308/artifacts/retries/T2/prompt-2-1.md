306a5ef20d39d35b9e21371bbad4c033511fd5f8
Review one task for spec compliance.

Task brief: ## Task 2: Add the regression test that rejects size and file-count ceilings

Covers: REQ-1379004

Depends on: Task 1

Add one test, `test_release_and_prep_tests_assert_no_size_ceiling`, to `tests/skills/test_release_testing_protocol.py`. It reads these five files by repo-relative path, parses each with Python's `ast` module, and reports every offender as `file:line`:
- `tests/skills/test_release_prep_protocol.py`
- `tests/skills/test_release_testing_protocol.py`
- `tests/skills/test_release_testing_templates.py`
- `tests/commands/test_release_prep_command.py`
- `tests/commands/test_release_testing_command.py`

An offender is any of these three shapes: a comparison with `<` or `<=` whose left side is `len(...)` of a call to `.splitlines()` (a line ceiling); a module-level assignment of an integer to a name ending in `_CAP`; a comparison with `==` whose left side is a `sorted(...)` call that contains an `rglob` call and whose right side is a list (a file-count check). The test body must not itself contain any of those shapes in source form, so it does not flag itself; build the shapes from `ast` node types, not from text matching. Numeric checks that are not these shapes, such as a count of heading lines or an output line shorter than a number of characters, are not offenders.

Run the new test once before any removal and save the failing output to `./artifacts/regression-before.log`.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/skills/test_release_testing_protocol.py -q -k size_ceiling` fails before Task 3 to Task 7, and `./artifacts/regression-before.log` names, by file and line, the offenders in the five files, including the prep skill and command ceilings, the three release-testing reference ceilings, the command ceiling, the template budget comparison and the prep one-file-folder check.
- T2.AC2: After Task 7 the same command passes, and `./artifacts/regression-after.log` holds that passing output.
- T2.AC3: Every other test in `tests/skills/test_release_testing_protocol.py` is unchanged by this task.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: 306a5ef20d39d35b9e21371bbad4c033511fd5f8
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-before.log b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-before.log
new file mode 100644
index 000000000..1a5581c2f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-before.log
@@ -0,0 +1,22 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.3.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/cap-removal
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.3.0
+collected 43 items / 41 deselected / 2 selected
+
+tests/skills/test_release_testing_protocol.py F.                         [100%]
+
+=================================== FAILURES ===================================
+______________ test_release_and_prep_tests_assert_no_size_ceiling ______________
+tests/skills/test_release_testing_protocol.py:342: in test_release_and_prep_tests_assert_no_size_ceiling
+    assert offenders == [], "size or file-count ceiling at: " + ", ".join(offenders)
+E   AssertionError: size or file-count ceiling at: tests/skills/test_release_prep_protocol.py:57 line ceiling, tests/skills/test_release_prep_protocol.py:61 file-count check, tests/skills/test_release_testing_protocol.py:270 line ceiling, tests/skills/test_release_testing_protocol.py:271 line ceiling, tests/skills/test_release_testing_protocol.py:272 line ceiling, tests/skills/test_release_testing_protocol.py:59 SKILL_CAP, tests/skills/test_release_testing_protocol.py:60 PROMOTE_CAP, tests/skills/test_release_testing_protocol.py:61 RUN_CAP, tests/skills/test_release_testing_templates.py:76 line ceiling, tests/commands/test_release_prep_command.py:67 line ceiling, tests/commands/test_release_testing_command.py:125 line ceiling, tests/commands/test_release_testing_command.py:15 COMMAND_CAP
+E   assert ['tests/skill...ILL_CAP', ...] == []
+E     
+E     Left contains 12 more items, first extra item: 'tests/skills/test_release_prep_protocol.py:57 line ceiling'
+E     Use -v to get more diff
+=========================== short test summary info ============================
+FAILED tests/skills/test_release_testing_protocol.py::test_release_and_prep_tests_assert_no_size_ceiling
+================== 1 failed, 1 passed, 41 deselected in 0.22s ==================
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 4388bfe9f..ecd3e88d8 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -28,6 +28,7 @@ word for word in ``refs/run.md``; its key words are pinned in the record test.
 
 from __future__ import annotations
 
+import ast
 import re
 from pathlib import Path
 
@@ -271,6 +272,76 @@ def test_line_caps_are_asserted() -> None:
     assert len(read(RUN_MD).splitlines()) <= RUN_CAP
 
 
+# The release-testing and release-prep tests must not hold a size or file-count ceiling
+# on a skill, a command or a reference page: the developer guide gives typical sizes as
+# guidance only, and no test checks them (issue 1379).
+SIZE_CEILING_TEST_FILES = (
+    "tests/skills/test_release_prep_protocol.py",
+    "tests/skills/test_release_testing_protocol.py",
+    "tests/skills/test_release_testing_templates.py",
+    "tests/commands/test_release_prep_command.py",
+    "tests/commands/test_release_testing_command.py",
+)
+
+
+def _calls_method(node: ast.AST, method: str) -> bool:
+    return any(
+        isinstance(n, ast.Call)
+        and isinstance(n.func, ast.Attribute)
+        and n.func.attr == method
+        for n in ast.walk(node)
+    )
+
+
+def _is_call_of(node: ast.AST, name: str) -> bool:
+    return (
+        isinstance(node, ast.Call)
+        and isinstance(node.func, ast.Name)
+        and node.func.id == name
+    )
+
+
+def size_ceiling_offenders(source: str, name: str) -> list[str]:
+    """Where the source holds a line ceiling, a file-count check or a `*_CAP` number."""
+    tree = ast.parse(source)
+    found: list[str] = []
+    for node in ast.walk(tree):
+        if not isinstance(node, ast.Compare):
+            continue
+        left, op, right = node.left, node.ops[0], node.comparators[0]
+        if (
+            _is_call_of(left, "len")
+            and left.args
+            and _calls_method(left.args[0], "splitlines")
+            and isinstance(op, (ast.Lt, ast.LtE))
+        ):
+            found.append(f"{name}:{node.lineno} line ceiling")
+        if (
+            _is_call_of(left, "sorted")
+            and _calls_method(left, "rglob")
+            and isinstance(op, ast.Eq)
+            and isinstance(right, ast.List)
+        ):
+            found.append(f"{name}:{node.lineno} file-count check")
+    for node in tree.body:
+        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
+            if isinstance(node.value.value, int):
+                found += [
+                    f"{name}:{node.lineno} {target.id}"
+                    for target in node.targets
+                    if isinstance(target, ast.Name) and target.id.endswith("_CAP")
+                ]
+    return found
+
+
+def test_release_and_prep_tests_assert_no_size_ceiling() -> None:
+    offenders: list[str] = []
+    for name in SIZE_CEILING_TEST_FILES:
+        source = (REPO_ROOT / name).read_text(encoding="utf-8")
+        offenders += size_ceiling_offenders(source, name)
+    assert offenders == [], "size or file-count ceiling at: " + ", ".join(offenders)
+
+
 def test_no_src_superclaude_path_in_any_file_of_the_skill() -> None:
     for path in skill_files():
         text = read(path)

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 8c5bc7912..ecd3e88d8 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -342,25 +342,6 @@ def test_release_and_prep_tests_assert_no_size_ceiling() -> None:
     assert offenders == [], "size or file-count ceiling at: " + ", ".join(offenders)
 
 
-def test_size_ceiling_detector_flags_each_shape_and_only_those() -> None:
-    line = "assert len(text.splitlines()) <= 80"
-    count = "assert sorted(p.name for p in FOLDER.rglob('*')) == ['SKILL.md']"
-    cap = "SKILL_CAP = 110"
-    for source, shape in ((line, "line ceiling"), (count, "file-count"), (cap, "_CAP")):
-        found = size_ceiling_offenders(source, "x")
-        assert len(found) == 1 and shape in found[0], (source, found)
-    behavior = "\n".join(
-        (
-            "assert len(headings) == 11",
-            "assert len(text.splitlines()) == 3",
-            "assert len(medium[0]) < 430",
-            "assert sorted(names) == []",
-            "PASS_LIMIT = 3",
-        )
-    )
-    assert size_ceiling_offenders(behavior, "x") == []
-
-
 def test_no_src_superclaude_path_in_any_file_of_the_skill() -> None:
     for path in skill_files():
         text = read(path)

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/skills/test_release_testing_protocol.py:345 anchor="Add one test, `test_release_and_prep_tests_assert_no_size_ceiling`, to `tests/skills/test_release_testing_protocol.py`" chk=n,n,n,y family=extra-test fix=delete test_size_ceiling_detector_flags_each_shape_and_only_those first=start origin=new: the diff adds a second test, test_size_ceiling_detector_flags_each_shape_and_only_those, but the task asks for exactly one new test.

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
