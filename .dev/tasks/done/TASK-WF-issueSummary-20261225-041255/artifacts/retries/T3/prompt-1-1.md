63f22622654e19d345a1c38ce927387baee60d0b
Review one task for spec compliance.

Task brief: ## Task 3: Add the doubtful-reply cases for the overlapping order

Depends on: Task 2

In `tests/sweep/test_asks.py`, next to the test of Task 1, add one parametrized test named `test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open`. It uses the same record order as Task 1 up to the job notice, then one of these late results: a whole read whose finished text holds only the receipt (`_finished(RECEIPT)`), a whole read of a job that exited with code 1 (`_finished(REPLY, code=1)`), and a read of output that has not finished (`'{"_keepalive":true}\n' + REPLY`). Assert that `_open(tmp_path, records)` lists both `toolu_1` and `toolu_2`, in that order.

Acceptance criteria:
- The new test exists with the three cases named above and passes: in each case both the older and the newer question stay open.
- `uv run pytest tests/sweep/test_asks.py` passes in full.

AC ids in source order: T3.AC1, T3.AC2, the two bullets. The package folder for ./artifacts/ paths is .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/. The test output of this task is saved in ./artifacts/t3-green.log.
Global constraints: ## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.
Start sha: 63f22622654e19d345a1c38ce927387baee60d0b
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t3-green.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t3-green.log
new file mode 100644
index 000000000..c5c19dda6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t3-green.log
@@ -0,0 +1,17 @@
+$ uv run pytest tests/sweep/test_asks.py
+........................................................................ [ 29%]
+........................................................................ [ 58%]
+........................................................................ [ 88%]
+.............................                                            [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1758
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+245 passed, 1 warning in 2.75s
+$ uv run pytest tests/sweep/test_asks.py -v -k doubtful_late_result
+tests/sweep/test_asks.py::test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open[receipt-only] PASSED [ 33%]
+tests/sweep/test_asks.py::test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open[exit-1] PASSED [ 66%]
+tests/sweep/test_asks.py::test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open[still-running] PASSED [100%]
+================= 3 passed, 242 deselected, 1 warning in 1.63s =================
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 83713bc42..c458363e9 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2927,6 +2927,20 @@ def test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_backgroun
     assert _open(tmp_path, records) == ["toolu_2"]
 
 
+@pytest.mark.parametrize(
+    "late",
+    [_finished(RECEIPT), _finished(REPLY, code=1), '{"_keepalive":true}\n' + REPLY],
+    ids=["receipt-only", "exit-1", "still-running"],
+)
+def test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open(
+    tmp_path, late
+):
+    records = [*_sent("toolu_1"), _bash("toolu_C", CHECK), *_sent("toolu_2")]
+    records += [_says("toolu_C", BACKGROUND), _notice_of("toolu_C")]
+    records += _reads("toolu_R", late)
+    assert _open(tmp_path, records) == ["toolu_1", "toolu_2"]
+
+
 def test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open(tmp_path):
     records = [*_job("toolu_X", f"{CHECK} && {ORCA_ASK}"), _notice_of("toolu_X")]
     records += _reads("toolu_R", _finished(REPLY, RECEIPT))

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
