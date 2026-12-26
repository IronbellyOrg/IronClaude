3d71b02baedc9be0e1f533334cee4f2075227ccb
Review one task for spec compliance.

Task brief: ## Task 2: Take the waiting list at the command's invocation in `_bash_answers`

Depends on: Task 1

Covers: REQ-1758001

In `_bash_answers` (`src/superclaude/cli/sweep/asks.py`), the list of questions a late reply may answer is saved in `started[tid] = set(waiting)` when the tool result matches `_BACKGROUND`. Move that save to the assistant branch that records the tool use: when a Bash command is recorded as a question, a resume or a check (the branch that fills `asked`, `resumed` and `checks`), keep a copy of `waiting` for that tool use id. When the command's result later matches `_BACKGROUND`, set `started[tid]` from that kept copy and not from the current `waiting`. Keep the rest of the function as it is: the `judge` rule `then | (waiting & {tid})`, the `outputs` and `reading` maps and the task-notification handling. If the docstring sentence "can answer only the asks that were out when the command started" needs no change, leave it.

Acceptance criteria:
- `uv run pytest tests/sweep/test_asks.py` passes in full, including the test added by Task 1 for both parameters; the output is saved in `./artifacts/t2-green.log`.
- The existing tests `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started`, `test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open`, `test_a_background_asks_own_finished_output_settles_it` and `test_a_background_resume_is_read_from_its_output` pass unchanged.
- The two dependents of `_bash_answers` keep working without an edit: `_dispatch_all` in `src/superclaude/cli/sweep/asks.py` and `_settled_by` in `src/superclaude/cli/asks/decision_ingest.py`; `uv run pytest tests/asks/test_decision_cursor.py` passes.
- The diff of `src/superclaude/cli/sweep/asks.py` touches only `_bash_answers`.

AC ids in source order: T2.AC1 to T2.AC4 (the four bullets). The package folder for ./artifacts/ paths is .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/.
Global constraints: ## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.
Start sha: 3d71b02baedc9be0e1f533334cee4f2075227ccb
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t2-green.log
new file mode 100644
index 000000000..076c9d2f1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t2-green.log
@@ -0,0 +1,28 @@
+$ uv run pytest tests/sweep/test_asks.py
+..........................                                               [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1758
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+242 passed, 1 warning in 3.01s
+$ uv run pytest tests/asks/test_decision_cursor.py
+......................................................................   [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1758/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1758
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+70 passed, 1 warning in 3.15s
+$ uv run pytest tests/sweep/test_asks.py -v -k "sent_after_the_job_started or old_reply_above_the_receipt or own_finished_output_settles or background_resume_is_read or reported_background"
+tests/sweep/test_asks.py::test_a_background_asks_own_finished_output_settles_it[plain] PASSED [ 12%]
+tests/sweep/test_asks.py::test_a_background_asks_own_finished_output_settles_it[json] PASSED [ 25%]
+tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_after_the_job_started[notice] PASSED [ 37%]
+tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_after_the_job_started[no-notice] PASSED [ 50%]
+tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[background] PASSED [ 62%]
+tests/sweep/test_asks.py::test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background[moved] PASSED [ 75%]
+tests/sweep/test_asks.py::test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open PASSED [ 87%]
+tests/sweep/test_asks.py::test_a_background_resume_is_read_from_its_output PASSED [100%]
+================= 8 passed, 234 deselected, 1 warning in 2.15s =================
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 9347ac5c5..a06942c67 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -531,6 +531,7 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
         str, set[str]
     ] = {}  # reply id -> asks waiting when it was first seen
     answered: dict[str, str] = {}
+    out_at: dict[str, set[str]] = {}  # command -> asks out when it was invoked
     started: dict[str, set[str]] = {}  # background command -> asks out when it started
     outputs: dict[str, str] = {}  # output file -> the background command writing it
     reading: dict[str, tuple[str, bool]] = {}  # whole read -> (command, numbered)
@@ -606,6 +607,8 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
                             resumed[tid] = sent_as[named.group(1)]
                 if _ORCA_CHECK.search(command):
                     checks[tid] = not _OLD_MESSAGES.search(command)
+                if tid in asked or tid in resumed or tid in checks:
+                    out_at[tid] = set(waiting)
                 continue
             tid = b.get("tool_use_id")
             if b.get("type") != "tool_result":
@@ -624,7 +627,7 @@ def _bash_answers(records: list[dict]) -> dict[str, str]:
             if (tid in asked or tid in checks or tid in resumed) and _BACKGROUND.match(
                 text
             ):
-                started[tid] = set(waiting)
+                started[tid] = out_at[tid]  # not ``waiting``: asks sent since are newer
                 output = _OUTPUT_PATH.search(text)
                 if output:
                     outputs[output.group(1)] = tid

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:29:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1758
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1758
call codegraph only when index_state: fresh, never to widen scope
Dependents of _bash_answers not in the diff: _dispatch_all (src/superclaude/cli/sweep/asks.py, same file, not edited) and _settled_by (src/superclaude/cli/asks/decision_ingest.py:942, not edited). The signature and return type of _bash_answers are unchanged.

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
