896fba27e02afea61e66862290d7bcddae9e1834
Review one task for spec compliance.

Task brief: ## Task 2: Add the regression test that reads the documented call from the brief and sends it through the guard

Depends on: Task 1

Covers: REQ-1446001, REQ-1446003

In `tests/hooks/test_launch_level_guard_worker.py` add a test, parametrized over the levels worktree, full and full-submit (bind with `_bind` and `LEVEL_FILES` from `tests/hooks/test_launch_level_guard.py`), that builds a governed brief with `brief.build(9, "plan", None, NONCE, level)` (the `NONCE` constant of that file), finds exactly one inline code span that starts with `orca orchestration send --from` on the line that starts with `Report:`, replaces each placeholder (`<handle>`, `<task_id>`, `<dispatch_id>`, `<subject>`, `<body>`) with a sample id or plain words, and asserts the guard allows the result. The test also asserts the span is one line, names `--type worker_done`, `--task-id`, `--dispatch-id` and `--report-path .dev/issues/9/result.md`, and holds none of `--to`, `--run`, `--environment` or `--pairing-code`. Run it before Task 3: it must fail because the brief shows no such span yet.

Acceptance criteria:
- T2.AC1: Run against the current `worker-brief.txt`, the new test fails with a message that says the brief holds no documented completion call (not with an unrelated error); that failing output is kept in `./artifacts/t2-fail.log`.
- T2.AC2: The test names the task and dispatch identifiers and the result path `.dev/issues/9/result.md` as required parts of the call, so a later edit that drops one fails it.
Global constraints: - Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.
Start sha: 896fba27e02afea61e66862290d7bcddae9e1834
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 725fd7a20..f3caef4bf 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -8,17 +8,20 @@ coordinator-side ``release`` helper, which creates the session's ``.ok`` file.
 
 from __future__ import annotations
 
+import re
 import time
 
 import pytest
 
-from superclaude.cli.issue_pipeline import approval_record, release
+from superclaude.cli.issue_pipeline import approval_record, brief, release
 from tests.hooks.test_launch_level_guard import (
+    LEVEL_FILES,
     NONCE,
     SID,
     _assert_bound,
     _assert_decision,
     _bash,
+    _bind,
     _marker,
     _pending,
     _prompt,
@@ -234,6 +237,49 @@ def test_worker_done_with_an_address_is_still_refused(tmp_path):
     _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)
 
 
+COMPLETION_SPAN = re.compile(r"`(orca orchestration send --from [^`\n]*)`")
+PLACEHOLDERS = {
+    "<handle>": "term_1d62",
+    "<task_id>": "task_b5dfd99e2619",
+    "<dispatch_id>": "ctx_edef53ea30df",
+    "<subject>": "plan done",
+    "<body>": PLAIN_BODY,
+}
+GOVERNED = {"W": "worktree", "F": "full", "FS": "full-submit"}
+
+
+def completion_span(text: str) -> str:
+    """The one documented completion call on the ``Report:`` line of a brief."""
+    lines = [line for line in text.splitlines() if line.startswith("Report:")]
+    assert len(lines) == 1, "the brief has no single Report: line"
+    spans = COMPLETION_SPAN.findall(lines[0])
+    assert len(spans) == 1, (
+        "the brief holds no documented completion call: expected one inline code "
+        "span that starts with 'orca orchestration send --from' on the Report: line"
+    )
+    return spans[0]
+
+
+@pytest.mark.parametrize("level", list(GOVERNED))
+def test_the_brief_documents_a_worker_done_call_the_guard_accepts(tmp_path, level):
+    span = completion_span(brief.build(9, "plan", None, NONCE, GOVERNED[level]))
+    for part in (
+        "--type worker_done",
+        "--task-id",
+        "--dispatch-id",
+        "--report-path .dev/issues/9/result.md",
+    ):
+        assert part in span, part
+    for option in ("--to", "--run", "--environment", "--pairing-code"):
+        assert option not in span.split(), option
+    call = span
+    for placeholder, value in PLACEHOLDERS.items():
+        call = call.replace(placeholder, value)
+    assert "<" not in call and "\n" not in call
+    _bind(tmp_path, *LEVEL_FILES[level])
+    assert _allowed(_run(_bash(call), tmp_path))
+
+
 @pytest.mark.parametrize(
     "command",
     [

Untracked file created by this task: .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/artifacts/t2-fail.log (cited as ./artifacts/t2-fail.log), full contents:
     1	============================= test session starts ==============================
     2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
     3	SuperClaude: 6.4.1
     4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1446
     5	configfile: pyproject.toml
     6	plugins: anyio-4.16.0, superclaude-6.4.1
     7	collected 164 items / 161 deselected / 3 selected
     8	
     9	tests/hooks/test_launch_level_guard_worker.py FFF                        [100%]
    10	
    11	=================================== FAILURES ===================================
    12	_______ test_the_brief_documents_a_worker_done_call_the_guard_accepts[W] _______
    13	tests/hooks/test_launch_level_guard_worker.py:265: in test_the_brief_documents_a_worker_done_call_the_guard_accepts
    14	    span = completion_span(brief.build(9, "plan", None, NONCE, GOVERNED[level]))
    15	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    16	tests/hooks/test_launch_level_guard_worker.py:256: in completion_span
    17	    assert len(spans) == 1, (
    18	E   AssertionError: the brief holds no documented completion call: expected one inline code span that starts with 'orca orchestration send --from' on the Report: line
    19	E   assert 0 == 1
    20	E    +  where 0 = len([])
    21	_______ test_the_brief_documents_a_worker_done_call_the_guard_accepts[F] _______
    22	tests/hooks/test_launch_level_guard_worker.py:265: in test_the_brief_documents_a_worker_done_call_the_guard_accepts
    23	    span = completion_span(brief.build(9, "plan", None, NONCE, GOVERNED[level]))
    24	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    25	tests/hooks/test_launch_level_guard_worker.py:256: in completion_span
    26	    assert len(spans) == 1, (
    27	E   AssertionError: the brief holds no documented completion call: expected one inline code span that starts with 'orca orchestration send --from' on the Report: line
    28	E   assert 0 == 1
    29	E    +  where 0 = len([])
    30	______ test_the_brief_documents_a_worker_done_call_the_guard_accepts[FS] _______
    31	tests/hooks/test_launch_level_guard_worker.py:265: in test_the_brief_documents_a_worker_done_call_the_guard_accepts
    32	    span = completion_span(brief.build(9, "plan", None, NONCE, GOVERNED[level]))
    33	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    34	tests/hooks/test_launch_level_guard_worker.py:256: in completion_span
    35	    assert len(spans) == 1, (
    36	E   AssertionError: the brief holds no documented completion call: expected one inline code span that starts with 'orca orchestration send --from' on the Report: line
    37	E   assert 0 == 1
    38	E    +  where 0 = len([])
    39	=========================== short test summary info ============================
    40	FAILED tests/hooks/test_launch_level_guard_worker.py::test_the_brief_documents_a_worker_done_call_the_guard_accepts[W]
    41	FAILED tests/hooks/test_launch_level_guard_worker.py::test_the_brief_documents_a_worker_done_call_the_guard_accepts[F]
    42	FAILED tests/hooks/test_launch_level_guard_worker.py::test_the_brief_documents_a_worker_done_call_the_guard_accepts[FS]
    43	====================== 3 failed, 161 deselected in 0.72s =======================

Codegraph context
index_state: fresh
checked_at: 2026-12-18T03:54:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: the added names COMPLETION_SPAN, PLACEHOLDERS, GOVERNED, completion_span are used only inside tests/hooks/test_launch_level_guard_worker.py; the new imports (re, brief, LEVEL_FILES, _bind) resolve in tests/hooks/test_launch_level_guard.py:781 and :150 and in src/superclaude/cli/issue_pipeline/brief.py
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
