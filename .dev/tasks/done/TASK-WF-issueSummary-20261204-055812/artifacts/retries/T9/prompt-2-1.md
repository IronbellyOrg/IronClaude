5b72742cb3f29b42663037792b504bce7f844c18
Review one task for spec compliance.

Task brief: T9 (Task 9: Rework the worker agent template)

`src/superclaude/templates/documents/agent_template_worker.md` names rf-assembler at lines 4 (`COVERS` comment), 102, 189, 235, 295, 312 and 375 (the hybrid case that also names rf-qa coordination). Apply the mention rewording rule: update the `COVERS` comment and the example lines, and in the hybrid case keep the point (an agent can both receive work and spawn sub-agents) with a generic example.

Acceptance criteria: (AC ids below are T9.AC1, T9.AC2, ... in order)
- [T9.AC1] `git grep -n -w rf-assembler -- src/superclaude/templates/documents/agent_template_worker.md` prints nothing.
- [T9.AC2] `uv run pytest tests/skills/test_review_severity_rule.py -q` passes.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 5b72742cb3f29b42663037792b504bce7f844c18
Diff against the start snapshot: 
diff --git a/src/superclaude/templates/documents/agent_template_worker.md b/src/superclaude/templates/documents/agent_template_worker.md
index 1df1daa9d..2ac28d072 100644
--- a/src/superclaude/templates/documents/agent_template_worker.md
+++ b/src/superclaude/templates/documents/agent_template_worker.md
@@ -1,7 +1,7 @@
 # Agent Template: Worker Family
 
 <!-- CLASSIFICATION: TEMPLATE — Worker Agent Family -->
-<!-- COVERS: rf-assembler -->
+<!-- COVERS: none (no agent in src/superclaude/agents/ follows this template today) -->
 <!-- SOURCE: 04-worker-family-extraction.md research findings -->
 
 ---
@@ -99,7 +99,7 @@ tools:
 <!-- ======================== OPTION A ========================== -->
 <!-- Team-Protocol: Standard worker with teammates                -->
 <!-- Use when: Agent receives work from and reports to teammates   -->
-<!-- Examples: rf-assembler                                        -->
+<!-- Examples: none in the current agent set                       -->
 <!-- ============================================================ -->
 
 ## Your Teammates
@@ -185,8 +185,8 @@ tools:
 <!-- SPECIALIZATION: DOMAIN_PREREQUISITE_SECTIONS — Add any sections that must appear
      BEFORE the workflow. These are entirely GENERATE content — unique per agent.
 
-     Every Worker agent has different prerequisite sections. Examples from existing agents:
-     - rf-assembler: "What You Receive" — describes spawn prompt contents and expected inputs
+     Every Worker agent has different prerequisite sections. Example:
+     - an assembly agent: "What You Receive" — describes spawn prompt contents and expected inputs
 
      Author these sections based on what THIS agent needs to know before starting its workflow.
      There is no shared structure here — each agent's prerequisites are completely different.
@@ -231,8 +231,8 @@ tools:
      teammates, and what outputs to produce.
      For orchestrators: use "### Phase N:" instead of "### Step N:".
 
-     Workflow patterns observed across existing Worker agents:
-     - rf-assembler (6 steps): Read inputs → Write header → Assemble sections → Cross-reference → Cross-check → Final review
+     Example workflow pattern:
+     - an assembly agent (6 steps): Read inputs → Write header → Assemble sections → Cross-reference → Cross-check → Final review
 
      Each step should include:
      - What action to perform
@@ -291,8 +291,8 @@ tools:
      have NO shared rules across the family. Each agent's rules reflect its unique
      domain constraints.
 
-     Common PATTERNS observed (but content differs per agent):
-     - rf-assembler: incremental writing, preserve fidelity, no fabrication, follow template
+     Example PATTERNS (content differs per agent):
+     - an assembly agent: incremental writing, preserve fidelity, no fabrication, follow template
 
      Author rules that enforce the critical constraints for THIS agent's domain.
      Number each rule. Use **BOLD** for rule names. -->
@@ -308,8 +308,8 @@ tools:
      The 4-bullet pattern is identical across all Worker agents — only the domain
      verbs, actions, and examples change. Replace all [placeholders] below.
 
-     Examples of domain terms from existing agents:
-     - rf-assembler: DOMAIN_VERB="assemble documents", DOMAIN_ACTION="assembling",
+     Example of domain terms for an assembly agent:
+     - DOMAIN_VERB="assemble documents", DOMAIN_ACTION="assembling",
        DOMAIN_MEMORY_ITEMS="assembly patterns, template quirks, prior output structures",
        DOMAIN_SAVE_ITEMS="effective assembly sequences, cross-reference techniques, contradiction resolution patterns",
        DOMAIN_RECORD_INSTRUCTION="Record template interpretation notes — how you resolved structural ambiguities in assembly templates",
@@ -372,4 +372,4 @@ Update your agent memory as you [domain-verb]. This builds institutional knowled
 | Spawns and manages other agents | **B: Orchestrator** |
 | Operates independently (subagent, no team comms) | **C: Standalone** |
 
-**Hybrid case:** If an agent both receives work AND spawns sub-agents (e.g., rf-assembler can be spawned as a subagent but also coordinates with rf-qa), use Option A as the base and add spawning sections from Option B as needed in the DOMAIN_DETAIL_SECTIONS zone.
+**Hybrid case:** If an agent both receives work AND spawns sub-agents (e.g., an assembly agent that can be spawned as a subagent but also coordinates with a QA agent), use Option A as the base and add spawning sections from Option B as needed in the DOMAIN_DETAIL_SECTIONS zone.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log
new file mode 100644
index 000000000..dfce18496
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log
@@ -0,0 +1,7 @@
+== T9.AC1: git grep -n -w rf-assembler -- src/superclaude/templates/documents/agent_template_worker.md
+grep exit code 1 (1 = no match, so AC1 is met)
+== all three removed names: git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/documents/agent_template_worker.md
+grep exit code 1
+== T9.AC2: uv run pytest tests/skills/test_review_severity_rule.py -q
+
+============================== 59 passed in 3.12s ==============================

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log
deleted file mode 100644
index ff2c918ff..000000000
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t9-test.log
+++ /dev/null
@@ -1,7 +0,0 @@
-== git grep -w rf-assembler
-grep exit code 1 (1 = no match)
-== all removed names
-grep exit code 1
-== pytest
-
-============================== 59 passed in 3.10s ==============================

Earlier blocking findings of this start (empty on the first review): F9.1 sev=blocking trigger=ac-outcome-missing ac=T9.AC2 at=/tmp/sc-review-prompts-1188/T9-prompt-1-1.md:9 anchor="- [T9.AC2] `uv run pytest tests/skills/test_review_severity_rule.py -q` passes." chk=y,n,n,n family=missing-test-evidence fix=Put the passing run result of the exact required test command where the reviewer can read it (the review package) first=A1 origin=new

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
