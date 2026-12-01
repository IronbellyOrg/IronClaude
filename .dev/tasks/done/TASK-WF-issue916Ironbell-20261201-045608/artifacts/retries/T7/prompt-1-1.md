904ca57aeeaae3de752545549518cd68645f66d0
Review one task for spec compliance.

Task brief: 
Depends on: Task 5

`tests/skills/test_task_workspace_lifecycle.py` (`test_adviser_is_bundled_with_the_plugin_and_selected_by_available_type`, line 919) requires `plugins/superclaude/agents/implement-retry-adviser.md` to be byte-identical to `src/superclaude/agents/implement-retry-adviser.md`. Make the plugin copy equal to the edited source file. The other plugin agent copies stay unchanged (open question 2 of the issue is undecided); `plugins/superclaude/agents/workflow-reviser.md` stays equal to its source, which is not edited.

Acceptance criteria:
- T7.AC1: `cmp src/superclaude/agents/implement-retry-adviser.md plugins/superclaude/agents/implement-retry-adviser.md` prints nothing.
- T7.AC2: `uv run pytest tests/skills/test_task_workspace_lifecycle.py tests/agents/test_workflow_reviser_readonly.py -q` passes.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 904ca57aeeaae3de752545549518cd68645f66d0
Diff against the start snapshot: diff --git a/plugins/superclaude/agents/implement-retry-adviser.md b/plugins/superclaude/agents/implement-retry-adviser.md
index 9fed74c94..891b95420 100644
--- a/plugins/superclaude/agents/implement-retry-adviser.md
+++ b/plugins/superclaude/agents/implement-retry-adviser.md
@@ -3,6 +3,7 @@ name: implement-retry-adviser
 description: Read-only adviser for /sc:implement QA escalation. Given a task's original AC and its failed attempts, proposes ONE different approach, or disputes the AC/review. Invoked only by sc-implement-protocol refs/retry.md.
 tools: Read, Grep, Glob
 effort: high
+model: inherit
 ---
 
 Earlier attempts at this task failed spec-compliance review. Find why, then propose ONE approach that differs from every earlier one.
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-check.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-check.log
new file mode 100644
index 000000000..2a7791631
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-check.log
@@ -0,0 +1,2 @@
+$ cmp src/superclaude/agents/implement-retry-adviser.md plugins/superclaude/agents/implement-retry-adviser.md
+rc=0
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-test.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-test.log
new file mode 100644
index 000000000..59ce4db14
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t7-test.log
@@ -0,0 +1,13 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-916
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 78 items
+
+tests/skills/test_task_workspace_lifecycle.py .......................... [ 33%]
+...............................................                          [ 93%]
+tests/agents/test_workflow_reviser_readonly.py .....                     [100%]
+
+============================== 78 passed in 0.32s ==============================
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
