b255e2dc935ebde56e8bbd3f502bef60dadc8ac0
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `debate-orchestrator.md`, `merge-executor.md`, `pm-agent.md`, `repo-index.md`. `merge-executor.md` is dispatched by `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` with its own per-call model text (recorded in Task 1); that skill is not edited.

Acceptance criteria:
- T4.AC1: Each of the 4 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.
- T4.AC2: `uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py -q` passes, which covers the `pm-agent.md` text checks.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: b255e2dc935ebde56e8bbd3f502bef60dadc8ac0
Diff against the start snapshot: diff --git a/src/superclaude/agents/debate-orchestrator.md b/src/superclaude/agents/debate-orchestrator.md
index e39328c18..4eb4bef87 100644
--- a/src/superclaude/agents/debate-orchestrator.md
+++ b/src/superclaude/agents/debate-orchestrator.md
@@ -3,6 +3,7 @@ name: debate-orchestrator
 description: Coordinate adversarial debate pipeline without participating in debates — process manager for sc:adversarial
 category: analysis
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Debate Orchestrator
diff --git a/src/superclaude/agents/merge-executor.md b/src/superclaude/agents/merge-executor.md
index 37e0793cb..9196801a1 100644
--- a/src/superclaude/agents/merge-executor.md
+++ b/src/superclaude/agents/merge-executor.md
@@ -3,6 +3,7 @@ name: merge-executor
 description: Execute refactoring plans to produce unified merged artifacts with provenance annotations
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Merge Executor
diff --git a/src/superclaude/agents/pm-agent.md b/src/superclaude/agents/pm-agent.md
index 75cc4a23d..2454a7b78 100644
--- a/src/superclaude/agents/pm-agent.md
+++ b/src/superclaude/agents/pm-agent.md
@@ -3,6 +3,7 @@ name: pm-agent
 description: Self-improvement workflow executor that documents implementations, analyzes mistakes, and maintains knowledge base continuously
 category: meta
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # PM Agent (Project Management Agent)
diff --git a/src/superclaude/agents/repo-index.md b/src/superclaude/agents/repo-index.md
index 7cad24993..bdcae7411 100644
--- a/src/superclaude/agents/repo-index.md
+++ b/src/superclaude/agents/repo-index.md
@@ -3,6 +3,7 @@ name: repo-index
 description: Repository indexing and codebase briefing assistant
 category: discovery
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Repository Index Agent
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t4-test.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t4-test.log
new file mode 100644
index 000000000..692177524
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t4-test.log
@@ -0,0 +1,16 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-916
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 243 items
+
+tests/commands/test_help_text_fixes.py .................                 [  6%]
+tests/skills/test_review_severity_rule.py .............................. [ 19%]
+.............................                                            [ 31%]
+tests/skills/test_model_alias_policy.py ................................ [ 44%]
+........................................................................ [ 74%]
+...............................................................          [100%]
+
+============================= 243 passed in 5.91s ==============================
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
