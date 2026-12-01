590b6585b10a67f8899072bc4267688ef6c4702f
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, after the existing `permissionMode: bypassPermissions` and `tools:` lines, which stay unchanged: `rf-analyst.md`, `rf-assembler.md`, `rf-qa-qualitative.md`, `rf-qa.md`, `rf-task-builder.md`, `rf-task-executor.md`, `rf-task-researcher.md`, `rf-team-lead.md`.

Acceptance criteria:
- T6.AC1: Each of the 8 files has exactly one `model:` line with the value `inherit`, and its `tools:` and `permissionMode:` lines are byte-identical to before.
- T6.AC2: `grep -L '^model:' src/superclaude/agents/*.md` lists only `src/superclaude/agents/README.md`.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 590b6585b10a67f8899072bc4267688ef6c4702f
Diff against the start snapshot: diff --git a/src/superclaude/agents/rf-analyst.md b/src/superclaude/agents/rf-analyst.md
index b29917f0b..5c16f858b 100644
--- a/src/superclaude/agents/rf-analyst.md
+++ b/src/superclaude/agents/rf-analyst.md
@@ -25,6 +25,7 @@ tools:
   - TaskUpdate
   - TaskList
   - AskUserQuestion
+model: inherit
 ---
 
 # RF Analyst
diff --git a/src/superclaude/agents/rf-assembler.md b/src/superclaude/agents/rf-assembler.md
index d05e45a06..39495749d 100644
--- a/src/superclaude/agents/rf-assembler.md
+++ b/src/superclaude/agents/rf-assembler.md
@@ -31,6 +31,7 @@ tools:
   - AskUserQuestion
   - EnterPlanMode
   - ExitPlanMode
+model: inherit
 ---
 
 # RF Assembler
diff --git a/src/superclaude/agents/rf-qa-qualitative.md b/src/superclaude/agents/rf-qa-qualitative.md
index 4bca925dc..ec75ec48f 100644
--- a/src/superclaude/agents/rf-qa-qualitative.md
+++ b/src/superclaude/agents/rf-qa-qualitative.md
@@ -30,6 +30,7 @@ tools:
   - AskUserQuestion
   - EnterPlanMode
   - ExitPlanMode
+model: inherit
 ---
 
 # RF Qualitative QA Agent
diff --git a/src/superclaude/agents/rf-qa.md b/src/superclaude/agents/rf-qa.md
index 24ea65779..4e8942827 100644
--- a/src/superclaude/agents/rf-qa.md
+++ b/src/superclaude/agents/rf-qa.md
@@ -30,6 +30,7 @@ tools:
   - AskUserQuestion
   - EnterPlanMode
   - ExitPlanMode
+model: inherit
 ---
 
 # RF QA Agent
diff --git a/src/superclaude/agents/rf-task-builder.md b/src/superclaude/agents/rf-task-builder.md
index 5fabd5302..f2dae61cd 100644
--- a/src/superclaude/agents/rf-task-builder.md
+++ b/src/superclaude/agents/rf-task-builder.md
@@ -27,6 +27,7 @@ tools:
   - TaskList
   - Skill
   - AskUserQuestion
+model: inherit
 ---
 
 # RF Task Builder
diff --git a/src/superclaude/agents/rf-task-executor.md b/src/superclaude/agents/rf-task-executor.md
index 54aa94914..db0c79684 100644
--- a/src/superclaude/agents/rf-task-executor.md
+++ b/src/superclaude/agents/rf-task-executor.md
@@ -28,6 +28,7 @@ tools:
   - TaskList
   - Skill
   - AskUserQuestion
+model: inherit
 ---
 
 # RF Task Executor
diff --git a/src/superclaude/agents/rf-task-researcher.md b/src/superclaude/agents/rf-task-researcher.md
index 623c98455..2f72533b7 100644
--- a/src/superclaude/agents/rf-task-researcher.md
+++ b/src/superclaude/agents/rf-task-researcher.md
@@ -27,6 +27,7 @@ tools:
   - TaskList
   - Skill
   - AskUserQuestion
+model: inherit
 ---
 
 # RF Task Researcher
diff --git a/src/superclaude/agents/rf-team-lead.md b/src/superclaude/agents/rf-team-lead.md
index 7c286d8ad..f93b9355f 100644
--- a/src/superclaude/agents/rf-team-lead.md
+++ b/src/superclaude/agents/rf-team-lead.md
@@ -30,6 +30,7 @@ tools:
   - AskUserQuestion
   - EnterPlanMode
   - ExitPlanMode
+model: inherit
 ---
 
 # RF Team Lead
diff --git a./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t6-check.log b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t6-check.log
new file mode 100644
index 000000000..a9c5276e7
--- /dev/null
+++ b./.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t6-check.log
@@ -0,0 +1,12 @@
+$ grep -L "^model:" src/superclaude/agents/*.md
+src/superclaude/agents/README.md
+rc=0
+$ git diff --stat (agents)
+1	0	src/superclaude/agents/rf-analyst.md
+1	0	src/superclaude/agents/rf-assembler.md
+1	0	src/superclaude/agents/rf-qa-qualitative.md
+1	0	src/superclaude/agents/rf-qa.md
+1	0	src/superclaude/agents/rf-task-builder.md
+1	0	src/superclaude/agents/rf-task-executor.md
+1	0	src/superclaude/agents/rf-task-researcher.md
+1	0	src/superclaude/agents/rf-team-lead.md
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
