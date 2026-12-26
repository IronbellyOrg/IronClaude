2a6f2b9b8bb5c2a71bcd5d92f7bd2715098b29f8
Review one task for spec compliance.

Task brief: ## Task 1: Add the failing-first regression test for a repeated build

Add one test function, `test_a_second_build_before_route_returns_the_first_run_folder`, to `tests/asks/test_decision_decide_commands.py`, placed after `test_build_never_follows_an_existing_run_folder` (line 440). It uses the module's helpers (`seeded`, `dispatch_ask`, `classified`, `build`) and overrides the pinned clock with `monkeypatch.setattr(dcm, "utc_now", ...)`.

The test seeds one ask and builds it once. It then moves the pinned clock forward by two seconds and builds again with the same out-root. It asserts that the second call exits 0, that its `run_dir` and `request` equal the first call's, that `request.json` holds the same bytes as before, and that the out-root holds exactly one entry whose name ends in `-q-000001-standard`. It then sets the pinned clock back to the first build's time (the same-second case, review finding M1) and builds a third time, asserting the same folder and exit 0 again. After the folder assertions, the second and third calls also assert `reused` true and `result_present` false (review finding M1). The test does not count all entries of the out-root.

Change no product code in this task. Run only this test and save the output to `./artifacts/t1-red.log`.

Covers: REQ-1646001

Acceptance criteria:
- `tests/asks/test_decision_decide_commands.py` holds the new test and no other test of the file is changed.
- `./artifacts/t1-red.log` shows the new test failing on unchanged product code because the second build printed a different run folder.
- The test makes no Decide run and no model call.
Global constraints: - Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.
Start sha: 2a6f2b9b8bb5c2a71bcd5d92f7bd2715098b29f8
Diff against the start snapshot: diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index b6c61fd2f..ba3c334d8 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -8,7 +8,7 @@ from __future__ import annotations
 import json
 import os
 import subprocess
-from datetime import datetime, timezone
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
@@ -448,6 +448,36 @@ def test_build_never_follows_an_existing_run_folder(world, tmp_path):
     assert list((tmp_path / "elsewhere").iterdir()) == []
 
 
+def question_folders(out_root: Path) -> list[str]:
+    """The run folders of question 1 at the standard depth under ``out_root`` (issue 1646)."""
+    return sorted(
+        p.name for p in out_root.iterdir() if p.name.endswith("-q-000001-standard")
+    )
+
+
+def test_a_second_build_before_route_returns_the_first_run_folder(
+    world, tmp_path, monkeypatch
+):
+    # issue 1646: a build in a later second made a second run folder for the same question
+    seeded(world, dispatch_ask(1), classified(1))
+    code, first = build(world, tmp_path)
+    assert code == 0
+    request_file = Path(first["run_dir"]) / "request.json"
+    request_bytes = request_file.read_bytes()
+
+    # a later second, then the same second as the first build again
+    for now in (NOW + timedelta(seconds=2), NOW):
+        monkeypatch.setattr(dcm, "utc_now", lambda now=now: now)
+        code, again = build(world, tmp_path)
+        assert code == 0
+        assert again["run_dir"] == first["run_dir"]
+        assert again["request"] == first["request"]
+        assert request_file.read_bytes() == request_bytes
+        assert len(question_folders(tmp_path / "runs")) == 1
+        assert again["reused"] is True
+        assert again["result_present"] is False
+
+
 # ------------------------------------------------------------- the worker's checkout
 
 
diff --git a/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t1-red.log b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t1-red.log
new file mode 100644
index 000000000..94c4a3579
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t1-red.log
@@ -0,0 +1,21 @@
+F                                                                        [100%]
+=================================== FAILURES ===================================
+________ test_a_second_build_before_route_returns_the_first_run_folder _________
+/home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/asks/test_decision_decide_commands.py:473: in test_a_second_build_before_route_returns_the_first_run_folder
+    assert again["run_dir"] == first["run_dir"]
+E   AssertionError: assert '/tmp/pytest-...0001-standard' == '/tmp/pytest-...0001-standard'
+E     
+E     Skipping 73 identical leading characters in diff, use -v to show
+E     - 1218T100000Z-q-000001-standard
+E     ?           ^
+E     + 1218T100002Z-q-000001-standard
+E     ?           ^
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1646
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/asks/test_decision_decide_commands.py::test_a_second_build_before_route_returns_the_first_run_folder
+1 failed, 99 deselected, 1 warning in 2.21s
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
