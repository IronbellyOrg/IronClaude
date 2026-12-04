285e72908d2ae0e282e1aa8e4d582eec48f431f9
Review one task for spec compliance.

Task brief: T14 (Task 14: Update the user guide agents page)

`docs/user-guide/agents.md` documents business personas as current agents. Delete the `### frontend-architect` section (line 302 onward) and the `### learning-guide` section (line 630 onward), remove the `@agent-frontend-architect` example at line 51 and only the keyword rows at lines 826 and 835, edit (do not delete) the command rows at lines 846, 849 and 850: drop learning-guide from the supporting cells of 846 and 850, and give 849 (/sc:explain) a replacement primary agent, socratic-mentor or technical-writer (M2); and remove or replace the two names in every "Works Best With" line and in the combination lists (lines 20, 104, 127, 207, 326, 402, 514, 598, 626, 654, 664, 672, 676, 677, 686, 752, 856, 868, 869, 899, 909, 933) with kept agents that fit (for example technical-writer for documentation, system-architect or quality-engineer for UI testing); delete a combination line when no kept agent fits. If line 42 or the page's intro states a count or list that includes the removed agents, correct it. The page does not name business-panel-experts today; leave the `/sc:business-panel` command wording alone.

Acceptance criteria: (AC ids below are T14.AC1, T14.AC2, ... in order)
- [T14.AC1] `git grep -n -w -e frontend-architect -e learning-guide -- docs/user-guide` prints nothing, and no heading, table or code fence in `docs/user-guide/agents.md` is left unbalanced.
- [T14.AC2] Every agent name still used in the page's "Works Best With" and combination lines exists as a file in `src/superclaude/agents/`.
- [T14.AC3] Every `/sc:` command row present in `docs/user-guide/agents.md` before Task 14 is still present after it (M2).
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 285e72908d2ae0e282e1aa8e4d582eec48f431f9
Diff against the start snapshot: 
diff --git a/docs/user-guide/agents.md b/docs/user-guide/agents.md
index 8d501fc67..11a2a303b 100644
--- a/docs/user-guide/agents.md
+++ b/docs/user-guide/agents.md
@@ -1,6 +1,6 @@
 # SuperClaude Agents Guide 🤖
 
-SuperClaude provides 16 domain specialist agents that Claude Code can invoke for specialized expertise.
+SuperClaude provides 14 domain specialist agents that Claude Code can invoke for specialized expertise.
 
 ## 🧪 Testing Agent Activation
 
@@ -15,9 +15,9 @@ Before using this guide, verify agent selection works:
 /sc:implement "JWT authentication"
 # Example behavior: Security engineer should activate automatically
 
-# Test frontend agent auto-activation
-/sc:implement "responsive navigation component"  
-# Example behavior: Claude may choose frontend-architect
+# Test backend agent auto-activation
+/sc:implement "REST endpoint with pagination"  
+# Example behavior: Claude may choose backend-architect
 
 # Test systematic analysis
 /sc:troubleshoot "slow API performance"
@@ -48,7 +48,6 @@ IronClaude 6.0.0 ships 48 agent files (45 in 5.0.0, plus `issue-worker-t1`, `iss
 ```bash
 # Directly invoke a specific agent
 @agent-security-engineer "review authentication implementation"
-@agent-frontend-architect "design responsive navigation"
 @agent-system-architect "plan microservices migration"
 ```
 
@@ -101,7 +100,7 @@ Task Analysis →
 ├─ Multi-Domain? → Coordinate specialist agents  
 ├─ Complex System? → Add system-architect oversight
 ├─ Quality Critical? → Include security + performance + quality agents
-└─ Learning Focus? → Add learning-guide + technical-writer
+└─ Learning Focus? → Add socratic-mentor + technical-writer
 ```
 
 ## Quick Start Examples
@@ -124,7 +123,7 @@ Task Analysis →
 # → Triggers: security-engineer + backend-architect + quality-engineer
 
 /sc:design "accessible React dashboard with documentation"
-# → Triggers: frontend-architect + learning-guide + technical-writer  
+# → Triggers: system-architect + quality-engineer + technical-writer  
 
 /sc:troubleshoot "slow deployment pipeline with intermittent failures"
 # → Triggers: devops-architect + performance-engineer + root-cause-analyst
@@ -204,7 +203,7 @@ PM Agent operates as a **meta-layer** above specialist agents:
 ```text
 Task Flow:
 1. User Request → Claude, a command, or a skill picks a specialist agent (or you name one)
-2. Specialist Agent → Executes implementation (backend-architect, frontend-architect, etc.)
+2. Specialist Agent → Executes implementation (backend-architect, python-expert, etc.)
 3. PM Agent (invoked with /sc:pm or explicit delegation) → Documents learnings
 4. Knowledge Base → Updated with patterns, mistakes, improvements
 ```
@@ -299,34 +298,6 @@ Task Flow:
 
 ---
 
-### frontend-architect 🎨
-
-**Expertise**: Modern web application architecture with focus on accessibility and user experience
-
-**Auto-Activation**:
-
-- Keywords: "UI", "frontend", "React", "Vue", "Angular", "component", "accessibility", "responsive"
-- File Types: .jsx, .vue, .ts (frontend), .css, .scss
-- Context: User interface development, component design, client-side architecture
-
-**Capabilities**:
-
-- Component architecture and design system implementation
-- State management patterns (Redux, Zustand, Pinia)
-- Accessibility compliance (WCAG 2.1) and inclusive design
-- Performance optimization and bundle analysis
-- Progressive Web App and mobile-first development
-
-**Examples**:
-
-1. **Dashboard Interface**: Accessible data visualization with real-time updates and responsive grid layout
-2. **Form Systems**: Complex multi-step forms with validation, error handling, and accessibility features
-3. **Design System**: Reusable component library with consistent styling and interaction patterns
-
-**Works Best With**: learning-guide (user guidance), performance-engineer (optimization), quality-engineer (testing)
-
----
-
 ### devops-architect 🚀
 
 **Expertise**: Infrastructure automation and deployment pipeline design for reliable software delivery
@@ -399,7 +370,7 @@ Task Flow:
 
 **Output**: Reports saved to `docs/research/[topic]_[timestamp].md`
 
-**Works Best With**: system-architect (technical research), learning-guide (educational research), requirements-analyst (market research)
+**Works Best With**: system-architect (technical research), requirements-analyst (market research)
 
 ### Quality & Analysis Agents 🔍
 
@@ -511,7 +482,7 @@ Task Flow:
 2. **API Testing**: Automated contract testing, load testing, and security testing for REST/GraphQL APIs
 3. **Accessibility Validation**: WCAG 2.1 compliance testing with automated and manual accessibility audits
 
-**Works Best With**: security-engineer (security testing), performance-engineer (load testing), frontend-architect (UI testing)
+**Works Best With**: security-engineer (security testing), performance-engineer (load testing)
 
 ---
 
@@ -595,7 +566,7 @@ Task Flow:
 2. **API Specification**: Detailed requirements for payment processing API with error handling, security, and performance criteria
 3. **Migration Requirements**: Legacy system modernization requirements with data migration, user training, and rollback procedures
 
-**Works Best With**: system-architect (technical feasibility), technical-writer (documentation), learning-guide (user guidance)
+**Works Best With**: system-architect (technical feasibility), technical-writer (documentation)
 
 ### Communication & Learning Agents 📚
 
@@ -623,35 +594,7 @@ Task Flow:
 2. **User Manual**: Step-by-step installation and configuration guide with screenshots, troubleshooting, and FAQ sections
 3. **Technical Specification**: System architecture documentation with diagrams, data flows, and implementation details
 
-**Works Best With**: requirements-analyst (specification clarity), learning-guide (educational content), frontend-architect (UI documentation)
-
----
-
-### learning-guide 🎓
-
-**Expertise**: Educational content design and progressive learning with focus on skill development and mentorship
-
-**Auto-Activation**:
-
-- Keywords: "explain", "learn", "tutorial", "beginner", "teaching", "education", "training"
-- Context: Educational requests, concept explanations, skill development, learning paths
-- Complexity: Complex topics requiring step-by-step breakdown and progressive understanding
-
-**Capabilities**:
-
-- Learning path design with progressive skill development
-- Complex concept explanation through analogies and examples
-- Interactive tutorial creation with hands-on exercises
-- Skill assessment and competency evaluation frameworks
-- Mentorship strategies and personalized learning approaches
-
-**Examples**:
-
-1. **Programming Tutorial**: Interactive React tutorial with hands-on exercises, code examples, and progressive complexity
-2. **Concept Explanation**: Database normalization explained through real-world examples with visual diagrams and practice exercises
-3. **Skill Assessment**: Comprehensive evaluation framework for full-stack development with practical projects and feedback
-
-**Works Best With**: technical-writer (educational documentation), frontend-architect (interactive learning), requirements-analyst (learning objectives)
+**Works Best With**: requirements-analyst (specification clarity), socratic-mentor (educational content)
 
 ---
 
@@ -661,7 +604,7 @@ Task Flow:
 
 **Architecture Teams**:
 
-- **Full-Stack Development**: frontend-architect + backend-architect + security-engineer + quality-engineer
+- **Full-Stack Development**: backend-architect + python-expert + security-engineer + quality-engineer
 - **System Design**: system-architect + devops-architect + performance-engineer + security-engineer
 - **Legacy Modernization**: refactoring-expert + system-architect + quality-engineer + technical-writer
 
@@ -669,12 +612,12 @@ Task Flow:
 
 - **Security Audit**: security-engineer + quality-engineer + root-cause-analyst + requirements-analyst
 - **Performance Optimization**: performance-engineer + system-architect + devops-architect + root-cause-analyst
-- **Testing Strategy**: quality-engineer + security-engineer + performance-engineer + frontend-architect
+- **Testing Strategy**: quality-engineer + security-engineer + performance-engineer
 
 **Communication Teams**:
 
-- **Documentation Project**: technical-writer + requirements-analyst + learning-guide + domain experts
-- **Learning Platform**: learning-guide + frontend-architect + technical-writer + quality-engineer
+- **Documentation Project**: technical-writer + requirements-analyst + domain experts
+- **Learning Platform**: socratic-mentor + technical-writer + quality-engineer
 - **API Documentation**: backend-architect + technical-writer + security-engineer + quality-engineer
 
 ### MCP Server Integration
@@ -683,7 +626,7 @@ Task Flow:
 
 - **codegraph**: Symbol and caller lookups for `auggie-reviewer`, `reflect-reviewer`, `reuse-auditor` and `troubleshoot-analyst` (`reflect-reviewer` and `troubleshoot-analyst` can also run impact lookups). They use the codegraph tools when the index is fresh and fall back to Grep and Read when it is not
 - **Context7**: Official documentation patterns for all architects and specialists
-- **Playwright**: Browser testing for quality-engineer, accessibility validation for frontend-architect
+- **Playwright**: Browser testing and accessibility validation for quality-engineer
 - **Morphllm**: Code transformation for refactoring-expert, bulk changes for python-expert
 
 ### Troubleshooting Agent Activation
@@ -699,7 +642,7 @@ For troubleshooting help, see:
 
 > **Note**: The keywords in this section and in the "Agent Trigger Lookup" table below are hints for you. No installed file matches keywords (see "Delegation by Claude, Commands and Skills" above), and the `ORCHESTRATOR.md` and `PERSONAS.md` files these hints came from are no longer shipped. Claude may choose the listed agent for such a request; to be sure, name it with `@agent-<full-name>`.
 
-- **No agent activation**: Use domain keywords: "security", "performance", "frontend"
+- **No agent activation**: Use domain keywords: "security", "performance"
 - **Wrong agents selected**: Check trigger keywords in agent documentation
 - **Too many agents**: Focus keywords on primary domain, or name the one agent you want with `@agent-<full-name>`
 - **Agents not coordinating**: Increase task complexity or use multi-domain keywords
@@ -747,9 +690,8 @@ For troubleshooting help, see:
 **Wrong Agent Combination:**
 
 ```bash
-# Problem: Getting frontend agent for backend tasks
+# Problem: Getting an unrelated agent for backend tasks
 # Quick Fix: Use domain-specific terminology
-"create user interface"                # May trigger frontend-architect
 "create REST API endpoints"            # Specific - triggers backend-architect
 "implement server-side authentication" # Backend focus - triggers backend-architect
 ```
@@ -789,7 +731,7 @@ After applying agent fixes, test with:
 
 ## Quick Troubleshooting (Legacy)
 
-- **No agent activation** → Use domain keywords: "security", "performance", "frontend"
+- **No agent activation** → Use domain keywords: "security", "performance"
 - **Wrong agents** → Check trigger keywords in agent documentation
 - **Too many agents** → Focus keywords on primary domain
 - **Agents not coordinating** → Increase task complexity or use multi-domain keywords
@@ -823,7 +765,6 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 |-------------|-------------------|------------------|
 | **Security** | "auth", "security", "vulnerability", "encryption" | security-engineer |
 | **Performance** | "slow", "optimization", "bottleneck", "latency" | performance-engineer |
-| **Frontend** | "UI", "React", "Vue", "component", "responsive" | frontend-architect |
 | **Backend** | "API", "server", "database", "REST", "GraphQL" | backend-architect |
 | **Testing** | "test", "QA", "validation", "coverage" | quality-engineer |
 | **DevOps** | "deploy", "CI/CD", "Docker", "Kubernetes" | devops-architect |
@@ -832,7 +773,6 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 | **Problems** | "bug", "issue", "debugging", "troubleshoot" | root-cause-analyst |
 | **Code Quality** | "refactor", "clean code", "technical debt" | refactoring-expert |
 | **Documentation** | "documentation", "readme", "API docs" | technical-writer |
-| **Learning** | "explain", "tutorial", "beginner", "teaching" | learning-guide |
 | **Requirements** | "requirements", "PRD", "specification" | requirements-analyst |
 | **Research** | "research", "investigate", "latest", "current" | deep-research-agent |
 
@@ -840,20 +780,20 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 
 | Command | Primary Agents | Supporting Agents |
 |---------|----------------|-------------------|
-| `/sc:implement` | Domain architects (frontend, backend) | security-engineer, quality-engineer |
+| `/sc:implement` | Domain specialists (backend, python) | security-engineer, quality-engineer |
 | `/sc:analyze` | quality-engineer, security-engineer | performance-engineer, root-cause-analyst |
 | `/sc:troubleshoot` | root-cause-analyst | Domain specialists, performance-engineer |
-| `/sc:document` | technical-writer | Domain specialists, learning-guide |
+| `/sc:document` | technical-writer | Domain specialists |
 | `/sc:design` | system-architect | Domain architects, requirements-analyst |
 | `/sc:test` | quality-engineer | security-engineer, performance-engineer |
-| `/sc:explain` | learning-guide | technical-writer, domain specialists |
-| `/sc:research` | deep-research-agent | Technical specialists, learning-guide |
+| `/sc:explain` | socratic-mentor | technical-writer, domain specialists |
+| `/sc:research` | deep-research-agent | Technical specialists |
 
 ### Effective Agent Combinations
 
 **Development Workflows**:
 
-- Web application: frontend-architect + backend-architect + security-engineer + quality-engineer + devops-architect
+- Web application: backend-architect + security-engineer + quality-engineer + devops-architect
 - API development: backend-architect + security-engineer + technical-writer + quality-engineer  
 - Data platform: python-expert + performance-engineer + security-engineer + system-architect
 
@@ -865,8 +805,8 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 
 **Communication Workflows**:
 
-- Technical documentation: technical-writer + requirements-analyst + domain experts + learning-guide
-- Educational content: learning-guide + technical-writer + frontend-architect + quality-engineer
+- Technical documentation: technical-writer + requirements-analyst + domain experts
+- Educational content: socratic-mentor + technical-writer + quality-engineer
 
 ## Best Practices 💡
 
@@ -896,7 +836,7 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 
 # Optimized (multi-agent coordination)  
 "Implement secure JWT authentication with rate limiting and accessibility compliance"
-# → Triggers: security-engineer + backend-architect + frontend-architect + quality-engineer
+# → Triggers: security-engineer + backend-architect + quality-engineer
 ```
 
 ### Common Usage Patterns
@@ -906,7 +846,7 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 ```bash
 # Full-stack feature development
 /sc:implement "responsive user dashboard with real-time notifications"
-# → frontend-architect + backend-architect + performance-engineer
+# → system-architect + backend-architect + performance-engineer
 
 # API development with documentation
 /sc:create "REST API for payment processing with comprehensive docs"  
@@ -930,7 +870,7 @@ These keywords are hints for you; no installed file matches keywords (see "Deleg
 
 # Learning and explanation
 /sc:explain "microservices patterns with hands-on examples"
-# → system-architect + learning-guide + technical-writer
+# → system-architect + socratic-mentor + technical-writer
 ```
 
 ### Advanced Agent Coordination
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t14-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t14-test.log
new file mode 100644
index 000000000..023337619
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t14-test.log
@@ -0,0 +1,32 @@
+== T14.AC1: git grep -n -w -e frontend-architect -e learning-guide -- docs/user-guide
+grep exit code 1 (1 = no match)
+== case-insensitive probe on the page: git grep -n -i -e frontend-architect -e learning-guide -e business-panel-experts -e rf-analyst -e rf-assembler -e rf-task-researcher -- docs/user-guide/agents.md
+grep exit code 1 (1 = no match)
+== code fences balanced: lines starting with three backticks = 30 (must be even)
+== heading lines (## to ####) that differ from the start of the task
+< ### frontend-architect 🎨
+< ### learning-guide 🎓
+== table rows with a different pipe count than their header (Agent Trigger Lookup and Command-Agent Mapping)
+table rows checked: 22, rows with a different pipe count: 0
+== T14.AC2: hyphenated agent-like names on Works Best With, combination, trigger and pattern lines, checked against src/superclaude/agents/
+exists: backend-architect
+exists: deep-research-agent
+exists: devops-architect
+exists: performance-engineer
+exists: python-expert
+exists: quality-engineer
+exists: refactoring-expert
+exists: requirements-analyst
+exists: root-cause-analyst
+exists: security-engineer
+exists: socratic-mentor
+exists: system-architect
+exists: technical-writer
+== T14.AC3 (M2): every /sc: command row of the Command-Agent Mapping table before the task is still present
+rows before: 8, after: 8
+same command rows
+== changed command rows
+| `/sc:implement` | Domain specialists (backend, python) | security-engineer, quality-engineer |
+| `/sc:document` | technical-writer | Domain specialists |
+| `/sc:explain` | socratic-mentor | technical-writer, domain specialists |
+| `/sc:research` | deep-research-agent | Technical specialists |

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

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
