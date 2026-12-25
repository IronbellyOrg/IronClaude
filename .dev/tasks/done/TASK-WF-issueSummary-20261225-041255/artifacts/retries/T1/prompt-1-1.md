35960bd226367591ed78d0c7fa44d40a418d7e77
Review one task for spec compliance.

Task brief: ## Task 1: Add the regression test for a newer question sent between the check's start and its background result

Covers: REQ-1758001

In `tests/sweep/test_asks.py`, directly after `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` (the section "a late result read from a job's output (issue 1700)"), add one test named `test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background`. Build its records from the helpers already in that file, in this order: the older question and its receipt (`_sent("toolu_1")`); the check's invocation alone (`_bash("toolu_C", CHECK)`); the newer question and its receipt (`_sent("toolu_2")`); the check's background result (`_says("toolu_C", BACKGROUND)`); the job notice (`_notice_of("toolu_C")`); a whole read of the finished reply (`_reads("toolu_R", _finished(REPLY))`). Assert `_open(tmp_path, records) == ["toolu_2"]`. Parametrize it over the two background results `BACKGROUND` and `MOVED`, as the neighbouring tests do. Add no new helper. Run the test before any product change and save the output.

Acceptance criteria:
- The new test exists in `tests/sweep/test_asks.py` and uses the event order: older question, check invocation, newer question's send receipt, the check's background result, then a whole read of the finished reply.
- Run against the unchanged `src/superclaude/cli/sweep/asks.py`, the new test fails for both parameters because the newer question is settled and the older one stays open; the failing output is saved in `./artifacts/t1-red.log`.
- Every other test of `tests/sweep/test_asks.py` still passes in that run.

AC ids in source order: T1.AC1 (first bullet), T1.AC2 (second bullet), T1.AC3 (third bullet). The package folder for ./artifacts/ paths is .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/.
Global constraints: ## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.
Start sha: 35960bd226367591ed78d0c7fa44d40a418d7e77
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t1-red.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t1-red.log
new file mode 100644
index 000000000..9f59fc3df
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t1-red.log
@@ -0,0 +1,29 @@
+........................................................................ [ 29%]
+........................................................................ [ 59%]
+...................................................................FF... [ 89%]
+..........................                                               [100%]
+=================================== FAILURES ===================================
+_ test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[background] _
+tests/sweep/test_asks.py:2927: in test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background
+    assert _open(tmp_path, records) == ["toolu_2"]
+E   AssertionError: assert ['toolu_1'] == ['toolu_2']
+E     
+E     At index 0 diff: 'toolu_1' != 'toolu_2'
+E     Use -v to get more diff
+_ test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[moved] _
+tests/sweep/test_asks.py:2927: in test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background
+    assert _open(tmp_path, records) == ["toolu_2"]
+E   AssertionError: assert ['toolu_1'] == ['toolu_2']
+E     
+E     At index 0 diff: 'toolu_1' != 'toolu_2'
+E     Use -v to get more diff
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1758
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[background]
+FAILED tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[moved]
+2 failed, 240 passed, 1 warning in 8.28s
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 56023505a..83713bc42 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -2916,6 +2916,17 @@ def test_a_late_reply_never_closes_an_ask_sent_after_the_job_started(tmp_path, n
     assert _open(tmp_path, records) == ["toolu_2"]
 
 
+@pytest.mark.parametrize("result", [BACKGROUND, MOVED], ids=["background", "moved"])
+def test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background(
+    tmp_path, result
+):
+    # issue 1758: the newer ask goes out after the check started, before its background result
+    records = [*_sent("toolu_1"), _bash("toolu_C", CHECK), *_sent("toolu_2")]
+    records += [_says("toolu_C", result), _notice_of("toolu_C")]
+    records += _reads("toolu_R", _finished(REPLY))
+    assert _open(tmp_path, records) == ["toolu_2"]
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
Dependents not in the diff: none (the task adds one test function; no definition, signature or behaviour of an existing symbol changed).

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
