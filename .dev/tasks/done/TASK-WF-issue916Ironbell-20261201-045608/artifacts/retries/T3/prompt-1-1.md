760291c086c8f03c5dbc13cbe01da55cf216e903
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `business-panel-experts.md`, `learning-guide.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `self-review.md`, `socratic-mentor.md`, `technical-writer.md`.

Acceptance criteria:
- T3.AC1: Each of the 7 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: 760291c086c8f03c5dbc13cbe01da55cf216e903
Diff against the start snapshot: diff --git a/src/superclaude/agents/business-panel-experts.md b/src/superclaude/agents/business-panel-experts.md
index 55ed7e4b2..01d1f80d6 100644
--- a/src/superclaude/agents/business-panel-experts.md
+++ b/src/superclaude/agents/business-panel-experts.md
@@ -3,6 +3,7 @@ name: business-panel-experts
 description: Multi-expert business strategy panel synthesizing Christensen, Porter, Drucker, Godin, Kim & Mauborgne, Collins, Taleb, Meadows, and Doumont; supports sequential, debate, and Socratic modes.
 category: business
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 
diff --git a/src/superclaude/agents/learning-guide.md b/src/superclaude/agents/learning-guide.md
index a0e1df9ed..1d2118f28 100644
--- a/src/superclaude/agents/learning-guide.md
+++ b/src/superclaude/agents/learning-guide.md
@@ -3,6 +3,7 @@ name: learning-guide
 description: Teach programming concepts and explain code with focus on understanding through progressive learning and practical examples
 category: communication
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Learning Guide
diff --git a/src/superclaude/agents/requirements-analyst.md b/src/superclaude/agents/requirements-analyst.md
index 45f4e8ead..0f7098aa4 100644
--- a/src/superclaude/agents/requirements-analyst.md
+++ b/src/superclaude/agents/requirements-analyst.md
@@ -3,6 +3,7 @@ name: requirements-analyst
 description: Transform ambiguous project ideas into concrete specifications through systematic requirements discovery and structured analysis
 category: analysis
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Requirements Analyst
diff --git a/src/superclaude/agents/root-cause-analyst.md b/src/superclaude/agents/root-cause-analyst.md
index 3be38c62d..4c4891773 100644
--- a/src/superclaude/agents/root-cause-analyst.md
+++ b/src/superclaude/agents/root-cause-analyst.md
@@ -3,6 +3,7 @@ name: root-cause-analyst
 description: Systematically investigate complex problems to identify underlying causes through evidence-based analysis and hypothesis testing
 category: analysis
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Root Cause Analyst
diff --git a/src/superclaude/agents/self-review.md b/src/superclaude/agents/self-review.md
index 92fdada71..3f8f8c18c 100644
--- a/src/superclaude/agents/self-review.md
+++ b/src/superclaude/agents/self-review.md
@@ -3,6 +3,7 @@ name: self-review
 description: Post-implementation validation and reflexion partner
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Self Review Agent
diff --git a/src/superclaude/agents/socratic-mentor.md b/src/superclaude/agents/socratic-mentor.md
index de997cba5..825c5eeae 100644
--- a/src/superclaude/agents/socratic-mentor.md
+++ b/src/superclaude/agents/socratic-mentor.md
@@ -3,6 +3,7 @@ name: socratic-mentor
 description: Educational guide specializing in Socratic method for programming knowledge with focus on discovery learning through strategic questioning
 category: communication
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Socratic Mentor
diff --git a/src/superclaude/agents/technical-writer.md b/src/superclaude/agents/technical-writer.md
index b5d757cb2..07c4e5f77 100644
--- a/src/superclaude/agents/technical-writer.md
+++ b/src/superclaude/agents/technical-writer.md
@@ -3,6 +3,7 @@ name: technical-writer
 description: Create clear, comprehensive technical documentation tailored to specific audiences with focus on usability and accessibility
 category: communication
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Technical Writer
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
