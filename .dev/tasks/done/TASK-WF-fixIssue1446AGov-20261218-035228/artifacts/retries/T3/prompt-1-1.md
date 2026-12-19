69242d8e9fd98fb6be2a7907e15c4a4144d2c44d
Review one task for spec compliance.

Task brief: ## Task 3: Put the complete completion call into the brief template and update the brief tests

Depends on: Task 2

Covers: REQ-1446001, REQ-1446002, REQ-1446003

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, replace the single `Report:` line of the `[launch]` section (it stays the last line of a governed brief, after the `Launch prompt:` line) with one line that says: when the result step is done, send one completion call as a single Bash line, shows the call as one inline code span `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/{N}/result.md`, and then states the plain rules: take the handle, task id and dispatch id from the preamble; write subject and body as plain words (the body three short sentences) with no backtick, dollar sign, backslash, double quote or line break and none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands; use `--outcome failed` when the result outcome is failed or blocked; add no `--to`, `--run`, `--environment` or `--pairing-code`, no pipe, chain, redirection or expansion; keep the line under 8000 bytes; the full report stays in `.dev/issues/{N}/result.md`. Update `tests/issue_pipeline/test_brief.py`: keep the head text pin and the line-sequence pin (`Launch prompt:` then `Report:` last), and add a test that every governed level and stage carries exactly one such span on the `Report:` line.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/issue_pipeline/test_brief.py tests/hooks/test_launch_level_guard_worker.py -q` passes, including the Task 2 test that failed before and the existing test that refuses the tokens `git commit`, `git push`, `/sc:implement`, `/task` and `/sc:pr-submit` in a governed brief.
- T3.AC2: The rendered brief for issue 452 shows the result path `.dev/issues/452/result.md` inside the span, with `{N}` replaced and no `{` or `}` left.
- T3.AC3: The six fixed head lines and the `Launch marker:` line of the brief are byte-identical to before, so the test that compares them with the section-five copy of the worker contract still passes.
Global constraints: - Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.
Start sha: 69242d8e9fd98fb6be2a7907e15c4a4144d2c44d
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index 133163e5c..e71bbb98b 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -50,4 +50,4 @@ Command: /sc:workflow .dev/issues/{N}/issue-summary.md --depth standard --handof
 Command: /sc:troubleshoot "issue {N} @.dev/issues/{N}/issue-summary.md" --unattended --report-dir .dev/issues/{N}/worker-debug
 [launch]
 Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.
-Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.
+Report: when its result step is done, send one completion call as a single Bash line: `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/{N}/result.md`. Take the handle, task id and dispatch id from the preamble. Write the subject and the body as plain words, the body as three short sentences, with no backtick, dollar sign, backslash, double quote or line break, and none of the words orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline spelled out as names of tools or commands. Use --outcome failed when the result outcome is failed or blocked. Add no --to, --run, --environment or --pairing-code, no pipe, chain, redirection or expansion, and keep the line under 8000 bytes. The full report stays in .dev/issues/{N}/result.md.
diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index ab38815f5..52c809c06 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -559,6 +559,27 @@ def test_the_full_submit_line_sequence_is_pinned() -> None:
     assert order[7] == order[6] + 1 and order[8] == order[7] + 1
 
 
+# --- issue 1446: the one completion call the Report: line documents -------------
+
+COMPLETION_CALL = re.compile(r"`(orca orchestration send --from [^`\n]*)`")
+
+
+@pytest.mark.parametrize("level", GOVERNED_LEVELS)
+@pytest.mark.parametrize("stage", brief.GOVERNED_STAGES)
+def test_the_report_line_documents_one_completion_call(level: str, stage: str) -> None:
+    lines = brief.build(452, stage, None, NONCE, level).splitlines()
+    report = [line for line in lines if line.startswith("Report:")]
+    assert len(report) == 1 and report[0] == lines[-1]
+    spans = COMPLETION_CALL.findall(report[0])
+    assert len(spans) == 1
+    span = spans[0]
+    assert "--type worker_done" in span and "--task-id <task_id>" in span
+    assert "--dispatch-id <dispatch_id>" in span
+    assert span.endswith("--report-path .dev/issues/452/result.md")
+    assert "{" not in report[0] and "}" not in report[0]
+    assert "--to" not in span.split() and "--run" not in span.split()
+
+
 # --- issue 790 follow-up: the hand-back round block ---------------------------
 
 ROUND_LINE = (

Untracked file created by this task: .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/artifacts/t3-test.log (cited as ./artifacts/t3-test.log), full contents:
     1	============================= test session starts ==============================
     2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
     3	SuperClaude: 6.4.1
     4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1446
     5	configfile: pyproject.toml
     6	plugins: anyio-4.16.0, superclaude-6.4.1
     7	collected 362 items
     8	
     9	tests/issue_pipeline/test_brief.py ..................................... [ 10%]
    10	........................................................................ [ 30%]
    11	........................................................................ [ 50%]
    12	.................                                                        [ 54%]
    13	tests/hooks/test_launch_level_guard_worker.py .......................... [ 61%]
    14	........................................................................ [ 81%]
    15	..................................................................       [100%]
    16	
    17	============================= 362 passed in 9.62s ==============================

Command output: git diff --stat for the two guard scripts printed 0 lines:
0

Codegraph context
index_state: fresh
checked_at: 2026-12-18T03:54:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: Dependents of the changed Report: line, found by Grep over src and tests: the template is read only by brief._sections in src/superclaude/cli/issue_pipeline/brief.py (a line that starts with [ and ends with ] opens a section; the new Report: line does neither) and pinned by tests/issue_pipeline/test_brief.py (position test at the full-submit sequence, character-set test _template_characters, golden head tests), all in the 362 passing tests of the log. The six fixed head lines are compared with the contract at tests/issue_pipeline/test_brief.py:390-415 (passes).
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
