bf85391e29f90b59d099b597eb8fd89d26d957a0
Review one task for spec compliance.

Task brief: ## Task 5: Tie the Stop hook text to the documented completion call and bound its repeats

Depends on: Task 3

Covers: REQ-1446004, REQ-1446005

In `tests/hooks/test_worker_stop_guard.py` add a test that reads `WSG_BLOCK_TEXT` from `src/superclaude/hooks/scripts/worker-stop-guard.sh` and the documented call span from `brief.build(9, "plan", None, NONCE, "full-submit")`, and asserts both name `worker_done` (the Stop text asks for `worker_done`, the brief shows the call that sends it) and that the Stop text still tells a worker that already sent `worker_done` to answer with one line and stop. Do not edit `worker-stop-guard.sh`: with the documented call the report form is no longer refused, the hook only blocks in enforce mode and at most twice per dispatch, and the existing tests in `tests/hooks/test_worker_stop_guard_cap.py` and `tests/hooks/test_worker_stop_guard_identity.py` already pin that bound and the block text. If this test finds a real gap that only a text change in the script can close, stop and ask first, because `tests/hooks/test_worker_stop_guard_identity.py` pins the text and is not an allowed file.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/hooks/test_worker_stop_guard.py tests/hooks/test_worker_stop_guard_cap.py tests/hooks/test_worker_stop_guard_identity.py tests/hooks/test_worker_stop_guard_block.py tests/hooks/test_worker_stop_guard_registration.py -q` passes, and `git diff --stat -- src/superclaude/hooks/scripts/worker-stop-guard.sh src/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing.
- T5.AC2: `make lint` passes on the changed files, and `git status --short` lists only the allowed files plus the plan package.
Global constraints: - Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.
Start sha: bf85391e29f90b59d099b597eb8fd89d26d957a0
Diff against the start snapshot: diff --git a/tests/hooks/test_worker_stop_guard.py b/tests/hooks/test_worker_stop_guard.py
index 3b0bba7ce..b6d3794c8 100644
--- a/tests/hooks/test_worker_stop_guard.py
+++ b/tests/hooks/test_worker_stop_guard.py
@@ -123,6 +123,26 @@ def test_script_text_names_only_the_worker_list_verb_and_no_transcript():
         assert f"orca orchestration {verb}" not in text
 
 
+NONCE = "0123456789abcdef0123456789abcdef"
+
+
+def test_the_stop_text_asks_for_worker_done_and_the_brief_shows_the_call():
+    """Issue 1446: the report the Stop text asks for is a call the launch brief documents."""
+    from superclaude.cli.issue_pipeline import brief
+
+    block = re.search(r"^WSG_BLOCK_TEXT='(.*)'$", HOOK.read_text(), re.M)
+    assert block is not None
+    assert "send worker_done when you are finished." in block.group(1)
+    assert "If worker_done was already sent, answer with one line and stop." in (
+        block.group(1)
+    )
+    text = brief.build(9, "plan", None, NONCE, "full-submit")
+    report = [line for line in text.splitlines() if line.startswith("Report:")]
+    assert len(report) == 1
+    spans = re.findall(r"`(orca orchestration send --from [^`\n]*)`", report[0])
+    assert len(spans) == 1 and "--type worker_done" in spans[0]
+
+
 # --- filters: nothing is written ---------------------------------------------
 
 

Untracked files created by this task, contents (cited as ./artifacts/<name>):
--- t5-test.log (tail)
     1	.............                                                            [ 42%]
     2	tests/hooks/test_worker_stop_guard_cap.py ...........                    [ 52%]
     3	tests/hooks/test_worker_stop_guard_identity.py ......................... [ 74%]
     4	........                                                                 [ 81%]
     5	tests/hooks/test_worker_stop_guard_block.py ................             [ 96%]
     6	tests/hooks/test_worker_stop_guard_registration.py ....                  [100%]
     7	
     8	============================= 111 passed in 15.46s =============================
--- t5-lint.log (tail)
     1	  Errors:   0
     2	  Warnings: 5
     3	  ✅ PASS — architecture policy compliant (5 warning(s))
     4	Running linter...
     5	uv run ruff check .
     6	All checks passed!
--- t5-status.log (the full output of the status command, run after the edits)
     1	 M src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
     2	 M src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
     3	 M tests/hooks/test_launch_level_guard_worker.py
     4	 M tests/hooks/test_worker_stop_guard.py
     5	 M tests/issue_pipeline/test_brief.py
     6	 M tests/skills/test_issue_protocol.py
     7	 M tests/skills/test_launch_prompt_handoff.py
     8	?? .dev/issues/1446/
     9	?? .dev/tasks/archive/TASK-WF-fixIssue1446AGov-20261218-031325/
    10	?? .dev/tasks/archive/TASK-WF-fixIssue1446AGov-20261218-034308/
    11	?? .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/

Command output: git diff --stat of the two hook scripts printed 0 lines. Orchestrator note: the untracked folders in t5-status.log are the plan package of this run, its two archived predecessors made by the workflow repair step, and the run's own notes folder for issue 1446; the plan itself lists these artifacts as part of the package or the run.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T03:54:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: the added test and NONCE are used only inside tests/hooks/test_worker_stop_guard.py; it reads WSG_BLOCK_TEXT from worker-stop-guard.sh (unchanged) and brief.build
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
