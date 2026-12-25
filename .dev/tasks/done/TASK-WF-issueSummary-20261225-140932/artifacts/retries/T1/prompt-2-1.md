74431bbe772f2685c161db46c004ddf6d72743cb
Review one task for spec compliance.

Task brief: ## Task 1: Add a guard test that expects a Read of the run's output file to be allowed

Covers: REQ-1796002

In `tests/hooks/test_estimate_agent_guard.py`, add one test next to `test_write_to_the_run_output_is_allowed` (line 254), using the existing fixture `box` (class `Box`, lines 34-99) and the helpers `_allowed` and `_refused` (lines 107-116). The test writes text to `box.output` and expects `box.run_hook("Read", {"file_path": str(box.output)})` to be allowed, also when the path is spelled through `sub/..` as in the test at line 258. In the same test, or one beside it, keep the limits visible: a Read of another file in the run folder (`box.run / "other.md"`), of `.dev/policy.json` and of the pointer file stays refused with rule `outside-allowlist`; a Grep and a Glob whose `path` is `box.output` stay refused with `outside-allowlist`; a Grep over the run folder stays refused. Do not change the guard script in this task.

Acceptance criteria:
- The new test exists in `tests/hooks/test_estimate_agent_guard.py` and asserts that reading the output path of the active run pointer is allowed while other restricted files under `.dev/` (other than the already permitted inputs) and Grep or Glob on the output path remain refused.
- Running `uv run pytest tests/hooks/test_estimate_agent_guard.py -q` before the guard is changed shows the new allowed-read assertion failing with the stderr rule `outside-allowlist`, and every test that existed before still passing; the output is saved as `./artifacts/t1-red.log`.
T1.AC1 = first acceptance bullet, T1.AC2 = second acceptance bullet.
Global constraints: ## Constraints

- The guard may be widened by exactly one thing: the Read tool on the resolved output path of the active run pointer (`R_OUTPUT`). Any other new read, any change for Grep or Glob, and any change to what the guard lets the agent write is out of scope: stop and ask.
- The new exception is not added to the function `in_allowlist`, because `check_tree_for_secrets` uses that function to judge link targets of a Grep, and that would widen Grep.
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` and `src/superclaude/hooks/scripts/freshness-post-read.sh` are not changed.
- The running guard is the installed copy under `~/.claude/hooks/`. It is never edited and `superclaude install` is never run. The fix is proven by tests that run the source scripts. A real claim on a machine changes only after that machine is reinstalled, so the source criterion about a real claim run that starts with a placeholder is shown here by a test of the same sequence against the source scripts, and the real claim run is left to the coordinator after a reinstall.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local gitignored copies.
- Run only the named test files while building.
- (R2:M5) After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files.
Start sha: 74431bbe772f2685c161db46c004ddf6d72743cb
Diff against the start snapshot: diff --git a/tests/hooks/test_estimate_agent_guard.py b/tests/hooks/test_estimate_agent_guard.py
index b495c0a67..a4fd1e5a9 100644
--- a/tests/hooks/test_estimate_agent_guard.py
+++ b/tests/hooks/test_estimate_agent_guard.py
@@ -261,6 +261,42 @@ def test_write_to_the_output_through_dotdot_is_allowed(box):
     _allowed(box.run_hook("Write", {"file_path": spelled, "content": "x"}))
 
 
+def test_read_of_the_run_output_is_allowed(box):
+    # issue 1796: the read-before-overwrite check refuses a second Write of output.md
+    # until the agent has Read it, so the guard must let the Read tool open that file
+    box.output.write_text("placeholder\n")
+    _allowed(box.run_hook("Read", {"file_path": str(box.output)}))
+    (box.run / "sub").mkdir()
+    spelled = str(box.run / "sub" / ".." / "output.md")
+    _allowed(box.run_hook("Read", {"file_path": spelled}))
+    lines = (box.run / "guard.log").read_text().splitlines()
+    assert lines[0].split(" ")[1:] == ["Read", "allow", str(box.output), "ok"]
+
+
+def test_read_of_the_run_output_opens_nothing_else(box):
+    # the exception is the Read tool on the output path only
+    box.output.write_text("placeholder\n")
+    other = box.run / "other.md"
+    other.write_text("another file of the run\n")
+    for path in (
+        other,
+        box.repo / ".dev" / "policy.json",
+        box.repo / ".dev" / "estimate-active-run.json",
+    ):
+        _refused(box.run_hook("Read", {"file_path": str(path)}), "outside-allowlist")
+    output = str(box.output)
+    _refused(
+        box.run_hook("Grep", {"pattern": "x", "path": output}), "outside-allowlist"
+    )
+    _refused(
+        box.run_hook("Glob", {"pattern": "*", "path": output}), "outside-allowlist"
+    )
+    _refused(
+        box.run_hook("Grep", {"pattern": "x", "path": str(box.run)}),
+        "outside-allowlist",
+    )
+
+
 @pytest.mark.parametrize("tool", ["Bash", "Edit", "WebFetch", "mcp__x__y"])
 def test_other_tools_are_allowed(box, tool):
     _allowed(box.run_hook(tool, {"file_path": "/etc/passwd", "command": "ls"}))
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t1-red.log (lines cut at 200 characters, line-numbered):
     1	..............F......................................................... [ 38%]
     2	........................................................................ [ 76%]
     3	............................................                             [100%]
     4	=================================== FAILURES ===================================
     5	____________________ test_read_of_the_run_output_is_allowed ____________________
     6	tests/hooks/test_estimate_agent_guard.py:268: in test_read_of_the_run_output_is_allowed
     7	    _allowed(box.run_hook("Read", {"file_path": str(box.output)}))
     8	tests/hooks/test_estimate_agent_guard.py:108: in _allowed
     9	    assert result.returncode == 0, result.stderr.decode()
    10	E   AssertionError: ESTIMATE GUARD BLOCK (outside-allowlist): /tmp/pytest-of-coder/pytest-1179/test_read_of_the_run_output_is0/repo/.dev/issues/721/estimate/20261201T010203Z-a1b2c3/output.md re
    11	E     
    12	E   assert 2 == 0
    13	E    +  where 2 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1796/src/superclaude/hooks/...'s input file, the definitions file and the code roots
    14	=============================== warnings summary ===============================
    15	tests/ci_support/lanes.py:134
    16	  /home/coder/workspaces/worktrees/IronClaude/issue-1796/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1796/tests/ci_support/lanes.yaml: exclusio
    17	    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
    18	
    19	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    20	=========================== short test summary info ============================
    21	FAILED tests/hooks/test_estimate_agent_guard.py::test_read_of_the_run_output_is_allowed
    22	1 failed, 187 passed, 1 warning in 40.22s
New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-140932/artifacts/t1-format.log (line-numbered):
     1	$ scripts/ruff.sh format --check tests/hooks/test_estimate_agent_guard.py
     2	1 file already formatted
     3	rc=0
     4	$ scripts/ruff.sh check tests/hooks/test_estimate_agent_guard.py
     5	All checks passed!
     6	rc=0
Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:20:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1796
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1796
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff changes no existing symbol (two new test functions); no dependents outside the diff.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/hooks/test_estimate_agent_guard.py b/tests/hooks/test_estimate_agent_guard.py
index f145a6d90..a4fd1e5a9 100644
--- a/tests/hooks/test_estimate_agent_guard.py
+++ b/tests/hooks/test_estimate_agent_guard.py
@@ -263,7 +263,7 @@ def test_write_to_the_output_through_dotdot_is_allowed(box):
 
 def test_read_of_the_run_output_is_allowed(box):
     # issue 1796: the read-before-overwrite check refuses a second Write of output.md
-    # until the agent has Read it, so the guard must let the Read tool open that one file
+    # until the agent has Read it, so the guard must let the Read tool open that file
     box.output.write_text("placeholder\n")
     _allowed(box.run_hook("Read", {"file_path": str(box.output)}))
     (box.run / "sub").mkdir()
@@ -285,8 +285,12 @@ def test_read_of_the_run_output_opens_nothing_else(box):
     ):
         _refused(box.run_hook("Read", {"file_path": str(path)}), "outside-allowlist")
     output = str(box.output)
-    _refused(box.run_hook("Grep", {"pattern": "x", "path": output}), "outside-allowlist")
-    _refused(box.run_hook("Glob", {"pattern": "*", "path": output}), "outside-allowlist")
+    _refused(
+        box.run_hook("Grep", {"pattern": "x", "path": output}), "outside-allowlist"
+    )
+    _refused(
+        box.run_hook("Glob", {"pattern": "*", "path": output}), "outside-allowlist"
+    )
     _refused(
         box.run_hook("Grep", {"pattern": "x", "path": str(box.run)}),
         "outside-allowlist",
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/hooks/test_estimate_agent_guard.py:288 anchor="After adding test code, run `make lint` and `uv run ruff format --check` on the changed test files." chk=amiss:n,false:n,harm:n,constraint:y family=format-check fix=Run `uv run ruff format tests/hooks/test_estimate_agent_guard.py`, which wraps the two calls on lines 288-289 covers="run `make lint` and `uv run ruff format --check` on the changed test files" first=A1 origin=new: `uv run ruff format --check tests/hooks/test_estimate_agent_guard.py` exits 1 with "1 file would be reformatted". The only lines it wants to change are the two new ones at 288-289, so the task's added code is what breaks the check. `uv run ruff check` on the file passes.
Saved-probe re-check hit locations (may be empty): tests/hooks/test_estimate_agent_guard.py:141 tests/hooks/test_estimate_agent_guard.py:175 tests/hooks/test_estimate_agent_guard.py:840 tests/hooks/test_estimate_agent_guard.py:892 (lines longer than 88 characters)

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
