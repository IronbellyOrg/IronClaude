22b6a62a2ea1e1ca95702a775096e201da5f10d8
Review one task for spec compliance.

Task brief: ## Task 4: Put the same call into the result block of the launch prompt and test that it matches the brief

Depends on: Task 3

Covers: REQ-1446001, REQ-1446002, REQ-1446003

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, edit the last paragraph of the `result` block (the one that starts `Use ` and `failed`): after the sentence about using `failed`, `blocked` or `partial`, and before its closing sentence `The coordinator reads this file and does everything on GitHub itself.`, add sentences that say: when you have a Dispatch, after the result file is written send one completion call, give the same inline code span as Task 3 with `.dev/issues/<N>/result.md`, and repeat the same rule in the short form 'plain words only; no tool or command names in the subject or body' (B1), adding that a session without a Dispatch sends nothing and ends with the result file. Keep the three-line result fence, the `Last step` sentence and the closing sentence unchanged, and add no triple backticks. In `tests/skills/test_launch_prompt_handoff.py` add a test that renders the prompt (with its `_render` helper) and the brief for the same issue number, extracts the call span from each, and asserts they are equal after the issue number is substituted; extend nothing in `tests/skills/test_issue_protocol.py` unless its pin that the prompt ends with `does everything on GitHub itself.` fails. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_issue_orca_worktree.py tests/skills/test_confirmation_channels.py tests/commands/test_issue_command.py tests/hooks/test_launch_level_observations.py -q` passes, including the existing test that the result block is still three lines and the existing test that the rendered prompt ends with `does everything on GitHub itself.`.
- T4.AC2: The call span in the rendered launch prompt for issue 302 and the call span in the brief for issue 302 are equal, and the span passes the guard test of Task 2 once placeholders are filled.
- T4.AC3: The launch prompt text added by this task contains none of the strings issue-pipeline, gh issue, gh label, gh project, gh api, gh pr, block:, wait for approval, stop and ask, git add, git commit, git push, git merge, git stash, tmux, screen, ccsession and install_hooks (the call span itself is the only place the word orca appears), and a test asserts the brief span and the prompt span carry the same placeholders (B1).
- T4.AC4: `make verify-sync` prints no drift, and no synced copy is edited by hand.
Global constraints: - Diagnosis done while planning (probe of the shipped guard through the harness of `tests/hooks/test_launch_level_guard_worker.py`, a worker bound at level worktree): the call the Orca preamble shows (`--from`, `--type worker_done`, `--subject`, `--body`, `--task-id`, `--dispatch-id`, `--outcome`, `--report-path`) is accepted when its subject and body are plain words. It is refused when a double-quoted body holds a backtick or a dollar sign, when the body has a line break, when the whole command is over 8192 bytes, when the body names git with commit and push, and when the body names `issue-pipeline complete`. Neither the brief (`Report:` line) nor the launch prompt shows a working call, so the fix is documentation plus tests; the result-file-only alternative is not needed and the Stop hook script is left unchanged.
- Allowed files only: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/hooks/test_worker_stop_guard.py`, and the launch-prompt tests `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_protocol.py`. If a change would need any other file, or would break a test that pins existing wording, stop and ask first.
- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `src/superclaude/hooks/scripts/worker-stop-guard.sh` are not edited. The guard keeps refusing every other address, another Run, another Orca server, expansion, multiline, pipeline, chaining, redirection, over-length and over-count calls.
- The documented call is one inline code span that starts with `orca orchestration send --from` and uses these placeholders: `<handle>`, `<task_id>`, `<dispatch_id>`, `"<subject>"` and `"<body>"`; the report path is `.dev/issues/{N}/result.md` in the brief template and `.dev/issues/<N>/result.md` in the launch prompt template. The brief must not contain the tokens `git commit`, `git push`, `/sc:implement`, `/task` or `/sc:pr-submit` (a test pins this).
- Edit under `src/superclaude/`, then run `make sync-dev`; the synced copies are generated output and are not edited or staged by hand.
Start sha: 22b6a62a2ea1e1ca95702a775096e201da5f10d8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index 3f419791b..84f37e0f0 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -88,4 +88,4 @@ artifacts: <repo-relative paths, comma separated, or empty>
 pull_request: <the number, or none>
 ```
 
-Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. The coordinator reads this file and does everything on GitHub itself.
+Use `failed`, `blocked` or `partial` in place of `succeeded` when that is the truth. When you have a Dispatch, after the result file is written send one completion call as a single Bash line: `orca orchestration send --from <handle> --type worker_done --subject "<subject>" --body "<body>" --task-id <task_id> --dispatch-id <dispatch_id> --outcome succeeded --report-path .dev/issues/<N>/result.md`. Take the handle, task id and dispatch id from the preamble, and use --outcome failed when the outcome in the result file is failed or blocked. Plain words only; no tool or command names in the subject or body. A session without a Dispatch sends nothing and ends with the result file. The coordinator reads this file and does everything on GitHub itself.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 14ec259c2..e7004f5ca 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2547,7 +2547,9 @@ STAGE_TEXT_PINS = {
             # text is unchanged. The previous digest was 099377a5b98978b9460e2dcfc59dc1b7a7bd0754c3ce40116441b67d9676a583.
             # The issue 1078 follow-up added the Ruling halt: paragraph to the common block; the card-moving
             # text is unchanged. The previous digest was b38f52cd0fe57c7fd0c963c0f03367eeac851b5256d91ff23c43eeef25efd93a.
-            "084214b0367274d9c1d8bc40bbfae820aa9dd541e8cb8fd72449ac40789ec1c0",
+            # Issue 1446 added the worker_done completion call to the result block; the card-moving
+            # text is unchanged. The previous digest was 084214b0367274d9c1d8bc40bbfae820aa9dd541e8cb8fd72449ac40789ec1c0.
+            "f2ae27cc88fc1103ca0adea2773a9bf9910654ec32556599280e0c45f5f615a5",
         ),
     ],
 }
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 3399f766c..cc8517bac 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -396,6 +396,66 @@ def test_c9_skill_states_no_script_checks_the_choice():
     assert SKILL_SENTENCE in SKILL.read_text(encoding="utf-8")
 
 
+# --- issue 1446: the completion call of the brief and of the prompt are one text ---
+
+COMPLETION_CALL = re.compile(r"`(orca orchestration send --from [^`\n]*)`")
+CALL_FREE = (
+    "issue-pipeline",
+    "gh issue",
+    "gh label",
+    "gh project",
+    "gh api",
+    "gh pr",
+    "block:",
+    "wait for approval",
+    "stop and ask",
+    "git add",
+    "git commit",
+    "git push",
+    "git merge",
+    "git stash",
+    "tmux",
+    "screen",
+    "ccsession",
+    "install_hooks",
+)
+
+
+def _call_in(text: str) -> str:
+    spans = COMPLETION_CALL.findall(text)
+    assert len(spans) == 1
+    return spans[0]
+
+
+def test_the_prompt_and_the_brief_document_the_same_completion_call():
+    from superclaude.cli.issue_pipeline import brief
+
+    prompt_call = _call_in(_render("full", True))
+    brief_call = _call_in(brief.build(NUMBER, "plan", None, "a" * 32, "full-submit"))
+    assert prompt_call == brief_call
+    assert prompt_call.endswith(f"--report-path .dev/issues/{NUMBER}/result.md")
+    assert set(re.findall(r"<\w+>", prompt_call)) == {
+        "<handle>",
+        "<task_id>",
+        "<dispatch_id>",
+        "<subject>",
+        "<body>",
+    }
+
+
+@pytest.mark.parametrize("level", LEVELS)
+def test_the_text_added_for_the_completion_call_holds_no_pinned_string(level):
+    text = _render(level, level == "full")
+    start = text.index("when that is the truth.")
+    added = text[start : text.index("The coordinator reads this file")]
+    call = _call_in(added)
+    rest = added.replace(f"`{call}`", "")
+    assert "orca" not in rest
+    for string in CALL_FREE:
+        assert string not in added, string
+    assert "A session without a Dispatch sends nothing" in added
+
+
 def test_c9_brief_carries_the_secrets_line_equal_to_the_contract():
     """The coordinator brief holds the one `Secrets:` line of the contract (issue 790 follow-up)."""
     from superclaude.cli.issue_pipeline import brief

Untracked files created by this task, contents:
--- .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/artifacts/t4-test.log (cited as ./artifacts/t4-test.log)
    51	ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
    52	EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
    53	ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
    54	ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
    55	ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
    56	ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
    57	ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
    58	ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
    59	ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
    60	EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
    61	EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
    62	EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
    63	EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
    64	EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
    65	ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:37: 'approve the plan'
    66	ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171: 'Reply **yes**'
    67	...........                         [100%]
    68	
    69	=================================== FAILURES ===================================
    70	________________ test_ws_tracked_settings_file_is_not_modified _________________
    71	tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
    72	    git(wt, "add", WS_FILE)
    73	tests/skills/test_issue_orca_worktree.py:204: in git
    74	    proc = subprocess.run(
    75	/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
    76	    raise CalledProcessError(retcode, process.args,
    77	E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-1138/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
    78	=========================== short test summary info ============================
    79	FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
    80	============= 1 failed, 2436 passed, 7 skipped in 73.26s (0:01:13) =============
--- .dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-035228/artifacts/t4-sync.log (cited as ./artifacts/t4-sync.log), last lines
   223	
   224	=== Installer Registration ===
   225	  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
   226	
   227	=== Hooks Cross-Consistency ===
   228	  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
   229	
   230	✅ All components in sync.

Orchestrator note: the one failing test in t4-test.log, tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified, stops at its own line 3275 (a git add of the settings.local.json file inside a temporary repository) before it runs any code of this repository; that test file is not in this task's touched set. The orchestrator asked the coordinator before changing the whole-file digest pin in tests/skills/test_issue_protocol.py (answer: yes, replace the digest, add one comment naming issue 1446 and the old digest, no other change). The mirror copies of the changed template under the project's hidden mirror folder were produced by make sync-dev and are not staged.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T03:54:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1446
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1446
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: Dependents of the changed result block, by Grep over src and tests: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py render_prompt (keeps the result block, replaces the issue number and repository slots only), and the tests test_issue_protocol.py (whole-file digest pin, ends-with pin, forbidden strings), test_launch_prompt_handoff.py, test_issue_orca_worktree.py, test_worker_contract.py, test_turn_end_marker.py; all in the log.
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
