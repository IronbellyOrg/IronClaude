58b2cbc61e907bcc4f816b9f607b2063f59f9310
Review one task for spec compliance.

Task brief: ## Task 7: Drop the template line budgets and keep the structure checks

Covers: REQ-1379002, REQ-1379003

Depends on: Task 2

In `tests/skills/test_release_testing_templates.py`, change each `BODIES` entry from `(path, budget, marker)` to `(path, marker)` by removing the numbers 20 and 36 and the comment that names the budget (lines 28 to 40). Update the three places that read the tuple: `path, budget, marker = BODIES[name]` (line 73) becomes `path, marker = BODIES[name]`, `path, _, marker = BODIES[name]` (line 89) becomes `path, marker = BODIES[name]`, and `BODIES["test"][0]` (line 80) keeps working. Delete the assertion `assert len(text.splitlines()) <= budget` (line 76) and nothing else in that test. Do not change the heading, marker, runner, safety or record checks.

Acceptance criteria:
- T7.AC1: The file has no `splitlines()` comparison with a budget and no unused `budget` name, and the test `test_body_template_keeps_the_create_headings_and_markers` still calls `template_problems(text, create_headings, marker)` and asserts it equals an empty list.
- T7.AC2: `test_test_body_has_runner_and_safety_above_the_first_heading`, `test_check_fails_when_a_heading_is_removed` and every other test of the file are unchanged, and `uv run pytest tests/skills/test_release_testing_templates.py -q` passes with the same number of tests as before.
- T7.AC3: `uv run pytest tests/skills/test_release_testing_protocol.py -q -k size_ceiling` now passes and its output is saved to `./artifacts/regression-after.log`.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: 58b2cbc61e907bcc4f816b9f607b2063f59f9310
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-after.log b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-after.log
new file mode 100644
index 000000000..67b32ea1c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-after.log
@@ -0,0 +1,11 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.3.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/cap-removal
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.3.0
+collected 41 items / 40 deselected / 1 selected
+
+tests/skills/test_release_testing_protocol.py .                          [100%]
+
+======================= 1 passed, 40 deselected in 0.21s =======================
diff --git a/tests/skills/test_release_testing_templates.py b/tests/skills/test_release_testing_templates.py
index 02f4c2c9b..87f608eef 100644
--- a/tests/skills/test_release_testing_templates.py
+++ b/tests/skills/test_release_testing_templates.py
@@ -25,16 +25,14 @@ TEMPLATES = SKILLS / "sc-release-testing-protocol" / "templates"
 CLOSING_MARKER = "<!-- sc:issue:create template=issue-feature-simple -->"
 SHA_40 = re.compile(r"\b[0-9a-fA-F]{40}\b")
 
-# name -> (file, line budget, regex of the line just above the closing marker)
+# name -> (file, regex of the line just above the closing marker)
 BODIES = {
     "parent": (
         TEMPLATES / "parent-body.md",
-        20,
         r"<!-- sc:release-testing candidate X=\{\{COMMIT\}\} -->",
     ),
     "test": (
         TEMPLATES / "test-body.md",
-        36,
         r"<!-- sc:release-testing row=\{\{ROW\}\} parent=\{\{PARENT\}\} -->",
     ),
 }
@@ -70,10 +68,9 @@ def create_headings() -> list[str]:
 
 @pytest.mark.parametrize("name", sorted(BODIES))
 def test_body_template_keeps_the_create_headings_and_markers(name, create_headings):
-    path, budget, marker = BODIES[name]
+    path, marker = BODIES[name]
     text = path.read_text(encoding="utf-8")
     assert template_problems(text, create_headings, marker) == []
-    assert len(text.splitlines()) <= budget
 
 
 def test_test_body_has_runner_and_safety_above_the_first_heading():
@@ -86,7 +83,7 @@ def test_test_body_has_runner_and_safety_above_the_first_heading():
 
 @pytest.mark.parametrize("name", sorted(BODIES))
 def test_check_fails_when_a_heading_is_removed(name, create_headings, tmp_path):
-    path, _, marker = BODIES[name]
+    path, marker = BODIES[name]
     copy = tmp_path / path.name
     copy.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
     assert (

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
