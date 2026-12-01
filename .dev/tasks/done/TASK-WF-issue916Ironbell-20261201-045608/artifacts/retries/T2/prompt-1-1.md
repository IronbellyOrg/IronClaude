f836813eab6773068798b6e7a6a90a1bb9ad3484
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `backend-architect.md`, `devops-architect.md`, `frontend-architect.md`, `performance-engineer.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `security-engineer.md`, `system-architect.md`.

Acceptance criteria:
- T2.AC1: Each of the 9 files has exactly one `model:` line in its frontmatter and its value is `inherit`; no other line of any of them changed (`git diff --stat` shows one added line per file).
- T2.AC2: `uv run pytest tests/skills/test_model_alias_policy.py -q` still passes, because `inherit` is an allowed value.
Global constraints: 
- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.
Start sha: f836813eab6773068798b6e7a6a90a1bb9ad3484
Diff against the start snapshot: diff --git a/src/superclaude/agents/backend-architect.md b/src/superclaude/agents/backend-architect.md
index be9b83472..b63daa81d 100644
--- a/src/superclaude/agents/backend-architect.md
+++ b/src/superclaude/agents/backend-architect.md
@@ -3,6 +3,7 @@ name: backend-architect
 description: Design reliable backend systems with focus on data integrity, security, and fault tolerance
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Backend Architect
diff --git a/src/superclaude/agents/devops-architect.md b/src/superclaude/agents/devops-architect.md
index ff4cb89f0..691d05a2c 100644
--- a/src/superclaude/agents/devops-architect.md
+++ b/src/superclaude/agents/devops-architect.md
@@ -3,6 +3,7 @@ name: devops-architect
 description: Automate infrastructure and deployment processes with focus on reliability and observability
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # DevOps Architect
diff --git a/src/superclaude/agents/frontend-architect.md b/src/superclaude/agents/frontend-architect.md
index 45e25ce9b..2e40a31e2 100644
--- a/src/superclaude/agents/frontend-architect.md
+++ b/src/superclaude/agents/frontend-architect.md
@@ -3,6 +3,7 @@ name: frontend-architect
 description: Create accessible, performant user interfaces with focus on user experience and modern frameworks
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Frontend Architect
diff --git a/src/superclaude/agents/performance-engineer.md b/src/superclaude/agents/performance-engineer.md
index 99298a654..eb2f30bab 100644
--- a/src/superclaude/agents/performance-engineer.md
+++ b/src/superclaude/agents/performance-engineer.md
@@ -3,6 +3,7 @@ name: performance-engineer
 description: Optimize system performance through measurement-driven analysis and bottleneck elimination
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Performance Engineer
diff --git a/src/superclaude/agents/python-expert.md b/src/superclaude/agents/python-expert.md
index 77824cb25..dd370e5e5 100644
--- a/src/superclaude/agents/python-expert.md
+++ b/src/superclaude/agents/python-expert.md
@@ -3,6 +3,7 @@ name: python-expert
 description: Deliver production-ready, secure, high-performance Python code following SOLID principles and modern best practices
 category: specialized
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Python Expert
diff --git a/src/superclaude/agents/quality-engineer.md b/src/superclaude/agents/quality-engineer.md
index d1a92c930..228a994bb 100644
--- a/src/superclaude/agents/quality-engineer.md
+++ b/src/superclaude/agents/quality-engineer.md
@@ -3,6 +3,7 @@ name: quality-engineer
 description: Ensure software quality through comprehensive testing strategies and systematic edge case detection
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Quality Engineer
diff --git a/src/superclaude/agents/refactoring-expert.md b/src/superclaude/agents/refactoring-expert.md
index 53565f3b9..e27ee339a 100644
--- a/src/superclaude/agents/refactoring-expert.md
+++ b/src/superclaude/agents/refactoring-expert.md
@@ -3,6 +3,7 @@ name: refactoring-expert
 description: Improve code quality and reduce technical debt through systematic refactoring and clean code principles
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Refactoring Expert
diff --git a/src/superclaude/agents/security-engineer.md b/src/superclaude/agents/security-engineer.md
index a3450097f..f5f70d6a0 100644
--- a/src/superclaude/agents/security-engineer.md
+++ b/src/superclaude/agents/security-engineer.md
@@ -3,6 +3,7 @@ name: security-engineer
 description: Identify security vulnerabilities and ensure compliance with security standards and best practices
 category: quality
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # Security Engineer
diff --git a/src/superclaude/agents/system-architect.md b/src/superclaude/agents/system-architect.md
index fc1e2c3b9..ce8bf844f 100644
--- a/src/superclaude/agents/system-architect.md
+++ b/src/superclaude/agents/system-architect.md
@@ -3,6 +3,7 @@ name: system-architect
 description: Design scalable system architecture with focus on maintainability and long-term technical decisions
 category: engineering
 disallowedTools: Artifact, ArtifactComments, ArtifactData
+model: inherit
 ---
 
 # System Architect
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
