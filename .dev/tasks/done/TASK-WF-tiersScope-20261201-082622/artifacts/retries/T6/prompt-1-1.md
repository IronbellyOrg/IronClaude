07e97917952090108f9f85ba74c352f6354fb26a
Review one task for spec compliance.

Task brief: 
Depends on: Task 5

In each of these files under `plugins/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, directly before the closing `---`: `backend-architect.md`, `business-panel-experts.md`, `deep-research-agent.md`, `deep-research.md`, `devops-architect.md`, `frontend-architect.md`, `learning-guide.md`, `performance-engineer.md`, `pm-agent.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `repo-index.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `security-engineer.md`, `self-review.md`, `socratic-mentor.md`, `system-architect.md`, `technical-writer.md`. Read each file's frontmatter first: some end with a `tools:` list or other keys, and the new line goes after the last of them. `implement-retry-adviser.md` already says `model: inherit` and is not edited.

Acceptance criteria:
- T6.AC1: Each of the 20 files has exactly one `model:` line with the value `inherit`, the line directly before the closing `---`, and `git diff --numstat` shows `1 0` for each; no `tools:`, `effort:` or `permissionMode:` line of any of them changed.
- T6.AC2: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py tests/skills/test_task_workspace_lifecycle.py tests/agents -q` passes, which covers the plugin `pm-agent.md` text checks and the plugin `implement-retry-adviser.md` byte-equality test.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 07e97917952090108f9f85ba74c352f6354fb26a
Diff against the start snapshot: diff --git a/plugins/superclaude/agents/backend-architect.md b/plugins/superclaude/agents/backend-architect.md
index 8847b0804..057d2a3a1 100644
--- a/plugins/superclaude/agents/backend-architect.md
+++ b/plugins/superclaude/agents/backend-architect.md
@@ -3,6 +3,7 @@ name: backend-architect
 description: Design reliable backend systems with focus on data integrity, security, and fault tolerance
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Backend Architect
diff --git a/plugins/superclaude/agents/business-panel-experts.md b/plugins/superclaude/agents/business-panel-experts.md
index 55ed7e4b2..01d1f80d6 100644
--- a/plugins/superclaude/agents/business-panel-experts.md
+++ b/plugins/superclaude/agents/business-panel-experts.md
@@ -3,6 +3,7 @@ name: business-panel-experts
 description: Multi-expert business strategy panel synthesizing Christensen, Porter, Drucker, Godin, Kim & Mauborgne, Collins, Taleb, Meadows, and Doumont; supports sequential, debate, and Socratic modes.
 category: business
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 
diff --git a/plugins/superclaude/agents/deep-research-agent.md b/plugins/superclaude/agents/deep-research-agent.md
index 51ea6121c..b680355bd 100644
--- a/plugins/superclaude/agents/deep-research-agent.md
+++ b/plugins/superclaude/agents/deep-research-agent.md
@@ -2,6 +2,7 @@
 name: deep-research-agent
 description: Specialist for comprehensive research with adaptive strategies and intelligent exploration
 category: analysis
+model: inherit
 ---
 
 # Deep Research Agent
diff --git a/plugins/superclaude/agents/deep-research.md b/plugins/superclaude/agents/deep-research.md
index cd2e96779..fc303cc9b 100644
--- a/plugins/superclaude/agents/deep-research.md
+++ b/plugins/superclaude/agents/deep-research.md
@@ -2,6 +2,7 @@
 name: deep-research
 description: Adaptive research specialist for external knowledge gathering
 category: analysis
+model: inherit
 ---
 
 # Deep Research Agent
diff --git a/plugins/superclaude/agents/devops-architect.md b/plugins/superclaude/agents/devops-architect.md
index ff4cb89f0..691d05a2c 100644
--- a/plugins/superclaude/agents/devops-architect.md
+++ b/plugins/superclaude/agents/devops-architect.md
@@ -3,6 +3,7 @@ name: devops-architect
 description: Automate infrastructure and deployment processes with focus on reliability and observability
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # DevOps Architect
diff --git a/plugins/superclaude/agents/frontend-architect.md b/plugins/superclaude/agents/frontend-architect.md
index 45e25ce9b..2e40a31e2 100644
--- a/plugins/superclaude/agents/frontend-architect.md
+++ b/plugins/superclaude/agents/frontend-architect.md
@@ -3,6 +3,7 @@ name: frontend-architect
 description: Create accessible, performant user interfaces with focus on user experience and modern frameworks
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Frontend Architect
diff --git a/plugins/superclaude/agents/learning-guide.md b/plugins/superclaude/agents/learning-guide.md
index a0e1df9ed..1d2118f28 100644
--- a/plugins/superclaude/agents/learning-guide.md
+++ b/plugins/superclaude/agents/learning-guide.md
@@ -3,6 +3,7 @@ name: learning-guide
 description: Teach programming concepts and explain code with focus on understanding through progressive learning and practical examples
 category: communication
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Learning Guide
diff --git a/plugins/superclaude/agents/performance-engineer.md b/plugins/superclaude/agents/performance-engineer.md
index 7aed63321..1d8a7d7ef 100644
--- a/plugins/superclaude/agents/performance-engineer.md
+++ b/plugins/superclaude/agents/performance-engineer.md
@@ -3,6 +3,7 @@ name: performance-engineer
 description: Optimize system performance through measurement-driven analysis and bottleneck elimination
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Performance Engineer
diff --git a/plugins/superclaude/agents/pm-agent.md b/plugins/superclaude/agents/pm-agent.md
index 75cc4a23d..2454a7b78 100644
--- a/plugins/superclaude/agents/pm-agent.md
+++ b/plugins/superclaude/agents/pm-agent.md
@@ -3,6 +3,7 @@ name: pm-agent
 description: Self-improvement workflow executor that documents implementations, analyzes mistakes, and maintains knowledge base continuously
 category: meta
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # PM Agent (Project Management Agent)
diff --git a/plugins/superclaude/agents/python-expert.md b/plugins/superclaude/agents/python-expert.md
index ea9643a1d..aba07e8ff 100644
--- a/plugins/superclaude/agents/python-expert.md
+++ b/plugins/superclaude/agents/python-expert.md
@@ -3,6 +3,7 @@ name: python-expert
 description: Deliver production-ready, secure, high-performance Python code following SOLID principles and modern best practices
 category: specialized
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Python Expert
diff --git a/plugins/superclaude/agents/quality-engineer.md b/plugins/superclaude/agents/quality-engineer.md
index 6143f87fc..fe65168f0 100644
--- a/plugins/superclaude/agents/quality-engineer.md
+++ b/plugins/superclaude/agents/quality-engineer.md
@@ -3,6 +3,7 @@ name: quality-engineer
 description: Ensure software quality through comprehensive testing strategies and systematic edge case detection
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Quality Engineer
diff --git a/plugins/superclaude/agents/refactoring-expert.md b/plugins/superclaude/agents/refactoring-expert.md
index 3a2850b2d..b4875fde7 100644
--- a/plugins/superclaude/agents/refactoring-expert.md
+++ b/plugins/superclaude/agents/refactoring-expert.md
@@ -3,6 +3,7 @@ name: refactoring-expert
 description: Improve code quality and reduce technical debt through systematic refactoring and clean code principles
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Refactoring Expert
diff --git a/plugins/superclaude/agents/repo-index.md b/plugins/superclaude/agents/repo-index.md
index 7cad24993..bdcae7411 100644
--- a/plugins/superclaude/agents/repo-index.md
+++ b/plugins/superclaude/agents/repo-index.md
@@ -3,6 +3,7 @@ name: repo-index
 description: Repository indexing and codebase briefing assistant
 category: discovery
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Repository Index Agent
diff --git a/plugins/superclaude/agents/requirements-analyst.md b/plugins/superclaude/agents/requirements-analyst.md
index 45f4e8ead..0f7098aa4 100644
--- a/plugins/superclaude/agents/requirements-analyst.md
+++ b/plugins/superclaude/agents/requirements-analyst.md
@@ -3,6 +3,7 @@ name: requirements-analyst
 description: Transform ambiguous project ideas into concrete specifications through systematic requirements discovery and structured analysis
 category: analysis
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Requirements Analyst
diff --git a/plugins/superclaude/agents/root-cause-analyst.md b/plugins/superclaude/agents/root-cause-analyst.md
index 56ba2ea65..fda147e2f 100644
--- a/plugins/superclaude/agents/root-cause-analyst.md
+++ b/plugins/superclaude/agents/root-cause-analyst.md
@@ -3,6 +3,7 @@ name: root-cause-analyst
 description: Systematically investigate complex problems to identify underlying causes through evidence-based analysis and hypothesis testing
 category: analysis
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Root Cause Analyst
diff --git a/plugins/superclaude/agents/security-engineer.md b/plugins/superclaude/agents/security-engineer.md
index 12420722d..c43f46dfc 100644
--- a/plugins/superclaude/agents/security-engineer.md
+++ b/plugins/superclaude/agents/security-engineer.md
@@ -3,6 +3,7 @@ name: security-engineer
 description: Identify security vulnerabilities and ensure compliance with security standards and best practices
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Security Engineer
diff --git a/plugins/superclaude/agents/self-review.md b/plugins/superclaude/agents/self-review.md
index 81df9162e..8f0066b41 100644
--- a/plugins/superclaude/agents/self-review.md
+++ b/plugins/superclaude/agents/self-review.md
@@ -3,6 +3,7 @@ name: self-review
 description: Post-implementation validation and reflexion partner
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Self Review Agent
diff --git a/plugins/superclaude/agents/socratic-mentor.md b/plugins/superclaude/agents/socratic-mentor.md
index e94993441..97ea0b22a 100644
--- a/plugins/superclaude/agents/socratic-mentor.md
+++ b/plugins/superclaude/agents/socratic-mentor.md
@@ -3,6 +3,7 @@ name: socratic-mentor
 description: Educational guide specializing in Socratic method for programming knowledge with focus on discovery learning through strategic questioning
 category: communication
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Socratic Mentor
diff --git a/plugins/superclaude/agents/system-architect.md b/plugins/superclaude/agents/system-architect.md
index 141d49558..49d0d3f7f 100644
--- a/plugins/superclaude/agents/system-architect.md
+++ b/plugins/superclaude/agents/system-architect.md
@@ -3,6 +3,7 @@ name: system-architect
 description: Design scalable system architecture with focus on maintainability and long-term technical decisions
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # System Architect
diff --git a/plugins/superclaude/agents/technical-writer.md b/plugins/superclaude/agents/technical-writer.md
index 4074c3249..10c68b4f3 100644
--- a/plugins/superclaude/agents/technical-writer.md
+++ b/plugins/superclaude/agents/technical-writer.md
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
