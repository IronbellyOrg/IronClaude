a6617a88f8eb2286c1c8988338a24567b9f1f3a7
Review one task for spec compliance.

Task brief: ## Task 4: Add the overlapping-order case to the decision ledger reader tests

Depends on: Task 2

In `tests/asks/test_decision_cursor.py`, after `test_a_dispatch_ask_answered_by_a_later_check_is_settled_by_that_reply`, add one test named `test_a_background_check_reply_settles_the_ask_that_was_out_when_it_started`, marked `stand_in` like its neighbour. With `tape_path`, `put`, `tick`, `tm.uses` and `tm.returns`, write this tape: an older question and its send receipt; the check's invocation; a newer question (another tool use id and another message id) and its send receipt; the check's result saying it runs in the background and naming its output file; a whole `Read` of that output file whose numbered text holds the reply and ends with the exit-code-0 line. Assert that the older question's `settled_by` is the uuid of the read's result record and that the newer question's `settled_by` is `None`.

Acceptance criteria:
- The new test exists and passes; the decision ledger reader (`_settled_by` in `src/superclaude/cli/asks/decision_ingest.py`) reports the older question as settled by the read's result and the newer one as not settled.
- `uv run pytest tests/asks/test_decision_cursor.py` passes in full.
- No file under `src/` is changed by this task.

AC ids in source order: T4.AC1, T4.AC2, T4.AC3, the three bullets. The package folder for ./artifacts/ paths is .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/. The test output of this task is saved in ./artifacts/t4-green.log.
Global constraints: ## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.
Start sha: a6617a88f8eb2286c1c8988338a24567b9f1f3a7
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t4-green.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t4-green.log
new file mode 100644
index 000000000..f1744f4ce
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t4-green.log
@@ -0,0 +1,15 @@
+$ uv run pytest tests/asks/test_decision_cursor.py
+.......................................................................  [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1758
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+71 passed, 1 warning in 3.52s
+$ uv run pytest tests/asks/test_decision_cursor.py -v -k that_was_out_when_it_started
+tests/asks/test_decision_cursor.py::test_a_background_check_reply_settles_the_ask_that_was_out_when_it_started PASSED [100%]
+================= 1 passed, 70 deselected, 1 warning in 1.04s ==================
+$ git diff --stat -- src
+ src/superclaude/cli/sweep/asks.py | 5 ++++-
+ 1 file changed, 4 insertions(+), 1 deletion(-)
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index a5c79f717..81dd1443e 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1260,6 +1260,46 @@ def test_a_dispatch_ask_answered_by_a_later_check_is_settled_by_that_reply(
     assert found.settled_by == "u2"
 
 
+@pytest.mark.stand_in
+def test_a_background_check_reply_settles_the_ask_that_was_out_when_it_started(
+    world, tmp_path
+):
+    # issue 1758: the newer ask goes out between the check's start and its background result
+    ask = "orca orchestration ask --question "
+    finished = '{"_keepalive":true}\nmsg_9 status from run:r\n  Re: Question\n  Use A.\n[exited with code 0]'
+    numbered = "".join(
+        f"{n}\t{line}\n" for n, line in enumerate(finished.split("\n"), 1)
+    )
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        tm.uses("d1", "toolu_old", "Bash", {"command": ask + "'Use A or B?'"}, 1),
+        tm.returns("u1", "toolu_old", "Question msg_1 sent.", 2),
+        tm.uses(
+            "d2", "toolu_chk", "Bash", {"command": "orca orchestration check --wait"}, 3
+        ),
+        tm.uses("d3", "toolu_new", "Bash", {"command": ask + "'Use C or D?'"}, 4),
+        tm.returns("u3", "toolu_new", "Question msg_2 sent.", 5),
+        tm.returns(
+            "u2",
+            "toolu_chk",
+            "Command running in background with ID: b1. "
+            "Output is being written to: /tmp/x.output.",
+            6,
+        ),
+        tm.uses("d4", "toolu_read", "Read", {"file_path": "/tmp/x.output"}, 7),
+        tm.returns("u4", "toolu_read", numbered + "6\t", 8),
+    )
+
+    out = tick(world, tmp_path, tape)
+
+    settled = {found.asked["ask_id"]: found.settled_by for found in out.asks}
+    assert settled == {
+        f"ask1:{SESSION}:tu:toolu_old": "u4",
+        f"ask1:{SESSION}:tu:toolu_new": None,
+    }
+
+
 # ------------------------------------------------ where asks go, and the relay's own scan
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:29:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1758
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1758
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none. The task adds one test function and changes no existing symbol.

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
