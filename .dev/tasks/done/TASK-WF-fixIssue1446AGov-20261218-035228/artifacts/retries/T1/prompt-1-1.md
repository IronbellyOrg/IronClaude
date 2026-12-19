a8cf6ba2970ad869f6a8b177304e845f46f57aa5
Review one task for spec compliance.

Task brief: ## Task 1: Add tests that pin the worker_done shapes the guard accepts and refuses

Covers: REQ-1446004

In `tests/hooks/test_launch_level_guard_worker.py`, next to `test_a_bound_worker_cannot_address_another_worker_or_a_group`, add a constant `WORKER_DONE` holding the full call with sample ids (`--from term_1d62`, `--task-id task_b5dfd99e2619`, `--dispatch-id ctx_edef53ea30df`, `--outcome succeeded`, `--report-path .dev/issues/9/result.md`, subject and body in plain words), and parametrized tests that use the existing helpers `_bind_worker`, `_run`, `_bash`, `_allowed` and `_assert_decision`. Cover: the plain call is allowed; the call with a backtick in the double-quoted body, with a dollar sign in it, with a line break in it, and with a body that pushes the command over 8192 bytes is refused with the reason the guard gives today (read it by running the guard, as the neighbouring tests do); the call with `--to run:run_93bf` is refused; a body that names git together with commit and push, and a body that names `issue-pipeline complete`, are refused with the reasons the guard gives today. Run the new tests against the unchanged guard; they pass.

Acceptance criteria:
- T1.AC1: The new tests in `tests/hooks/test_launch_level_guard_worker.py` pass with `src/superclaude/hooks/scripts/launch-level-guard.sh` unchanged, and each refusal case asserts the guard's own reason code so a weakened guard fails the test.
- T1.AC2: Existing allow and refuse cases of that file (the heartbeat, ask, `--to`, `--run`, expansion, multiline, pipe, chaining and length cases) are untouched and still pass.
- T1.AC3: `git diff --stat -- src/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing.
Global constraints: - Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.
Start sha: a8cf6ba2970ad869f6a8b177304e845f46f57aa5
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index b784e4ad0..725fd7a20 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -190,6 +190,50 @@ def test_a_bound_worker_cannot_address_another_worker_or_a_group(tmp_path, comma
     )
 
 
+# --- issue 1446: the completion call a governed worker sends -----------------------
+
+WORKER_DONE = (
+    "orca orchestration send --from term_1d62 --type worker_done"
+    ' --subject "plan done" --body "{body}"'
+    " --task-id task_b5dfd99e2619 --dispatch-id ctx_edef53ea30df"
+    " --outcome succeeded --report-path .dev/issues/9/result.md"
+)
+PLAIN_BODY = "I wrote the plan. I found one blocker. Nothing else is left."
+
+
+def _done(body: str = PLAIN_BODY) -> str:
+    return WORKER_DONE.format(body=body)
+
+
+def test_a_bound_worker_may_send_worker_done_with_task_and_dispatch_ids(tmp_path):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(_done()), tmp_path))
+
+
+@pytest.mark.parametrize(
+    ("body", "msg_id"),
+    [
+        ("see `result.md` for the report", "LL-ESCAPE"),
+        ("the cost was $5", "LL-ESCAPE"),
+        ("first line\nsecond line", "LL-ESCAPE"),
+        ("word " * 1700, "LL-ESCAPE"),
+        ("I ran git commit then git push of my branch", "LL-PUSH"),
+        ("issue-pipeline complete is the coordinator job", "LL-TAMPER"),
+    ],
+    ids=["backtick", "dollar", "line-break", "over-8192-bytes", "git-push", "complete"],
+)
+def test_a_worker_done_body_the_guard_refuses_keeps_its_reason(tmp_path, body, msg_id):
+    _bind_worker(tmp_path)
+    result = _run(_bash(_done(body)), tmp_path)
+    _assert_decision(result, tmp_path, msg_id, "W", text=True)
+
+
+def test_worker_done_with_an_address_is_still_refused(tmp_path):
+    _bind_worker(tmp_path)
+    result = _run(_bash(_done() + " --to run:run_93bf"), tmp_path)
+    _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)
+
+
 @pytest.mark.parametrize(
     "command",
     [

Untracked file created by this task: .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/artifacts/t1-test.log (cited as ./artifacts/t1-test.log), full contents:
     1	============================= test session starts ==============================
     2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
     3	SuperClaude: 6.4.1
     4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1446
     5	configfile: pyproject.toml
     6	plugins: anyio-4.16.0, superclaude-6.4.1
     7	collected 161 items
     8	
     9	tests/hooks/test_launch_level_guard_worker.py .......................... [ 16%]
    10	........................................................................ [ 60%]
    11	...............................................................          [100%]
    12	
    13	============================= 161 passed in 9.80s ==============================

Command output: git diff --stat -- src/superclaude/hooks/scripts/launch-level-guard.sh printed 0 lines.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T03:54:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: the added names WORKER_DONE, PLAIN_BODY and _done are used only inside tests/hooks/test_launch_level_guard_worker.py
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
