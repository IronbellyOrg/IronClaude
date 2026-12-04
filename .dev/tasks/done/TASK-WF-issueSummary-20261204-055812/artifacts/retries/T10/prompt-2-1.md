a1e0051e66dfedbb9f0a749eb0d85147e7087b0a
Review one task for spec compliance.

Task brief: T10 (Task 10: Rework the skill template)

`src/superclaude/templates/documents/skill_template.md` names the agents at lines 34, 177, 287 to 289, 348, 378, 421 to 429, 520, 551, 737 (the "Research Analyst Agent Prompt (rf-analyst)" heading), 997, 1003 (the "Assembly Agent Prompt (rf-assembler)" heading), 1178 to 1196, 1308 and 1314. Apply the mention rewording rule. Where a gate pairs "rf-analyst + rf-qa", name rf-qa and rf-qa-qualitative (the kept pair); where a step spawns rf-task-researcher or rf-assembler, describe the step with a generic role ("a research subagent", "the assembly step"). Rename the two agent-prompt headings so they no longer carry a removed name but keep the prompt bodies, which other sections of the template refer to by heading.

Acceptance criteria: (AC ids below are T10.AC1, T10.AC2, ... in order)
- [T10.AC1] `git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/documents/skill_template.md` prints nothing, and any in-file reference to a renamed heading still resolves.
- [T10.AC2] `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q` passes.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: a1e0051e66dfedbb9f0a749eb0d85147e7087b0a
Diff against the start snapshot: 
diff --git a/src/superclaude/templates/documents/skill_template.md b/src/superclaude/templates/documents/skill_template.md
index ff6d387f3..73f2d89da 100644
--- a/src/superclaude/templates/documents/skill_template.md
+++ b/src/superclaude/templates/documents/skill_template.md
@@ -31,7 +31,7 @@ The multi-phase structure ([phase list — e.g., "scope discovery → deep inves
 - **Context rot** — By isolating each investigation topic in its own subagent with its own output file, no single agent needs to hold the entire investigation in context. Findings are written to disk incrementally, not accumulated in memory.
 - **Shallow coverage** — By spawning many parallel agents (each focused on one slice), the investigation goes deep on every aspect simultaneously rather than skimming across everything sequentially.
 - **Hallucinated [domain noun — e.g., "recommendations", "content", "requirements", "design details", "procedures"]** — By separating research (what exists) from synthesis (what it means) from assembly (the final report), each phase can be verified independently. Synthesis agents only work from verified research files, not from memory or inference.
-- **Uncaught quality drift** — Dedicated [agent names — e.g., "`rf-analyst`, `rf-qa`, and `rf-qa-qualitative`"] agents provide independent verification at [number] critical gates: [gate descriptions — e.g., "after research (completeness + evidence quality), after synthesis (accuracy + structure), and after assembly (structural report validation + qualitative content review)"]. This follows the same analyst→QA pattern used in the recipe pipeline, adapted for [domain] outputs. The QA agents assume everything is wrong until independently verified — zero-trust verification prevents rubber-stamping.
+- **Uncaught quality drift** — Dedicated [agent names — e.g., "`rf-qa` and `rf-qa-qualitative`"] agents provide independent verification at [number] critical gates: [gate descriptions — e.g., "after research (completeness + evidence quality), after synthesis (accuracy + structure), and after assembly (structural report validation + qualitative content review)"]. This follows the same analyst→QA pattern used in the recipe pipeline, adapted for [domain] outputs. The QA agents assume everything is wrong until independently verified — zero-trust verification prevents rubber-stamping.
 
 The [artifact type — e.g., "research artifacts"] persist in the task folder under `.dev/tasks/to-do/` so findings survive context compression, can be re-verified later, and feed directly into [downstream target — e.g., "downstream skills like `tech-reference`" or "the assembled [doc type]"].
 
@@ -174,7 +174,7 @@ The skill operates in two stages:
 <!-- TEMPLATE GUIDANCE: Include a "Phase names within the task file:" list mapping task file phases to skill workflow steps. This is GENERATE content — each skill defines its own phase names. Example:
 Phase 1: Preparation
 Phase 2: Deep Investigation
-Phase 3: Quality Gate (rf-analyst + rf-qa)
+Phase 3: Quality Gate (rf-qa + rf-qa-qualitative)
 Phase 4: [Web Research — if applicable]
 Phase 5: Synthesis
 Phase 6: Synthesis Quality Gate
@@ -284,9 +284,9 @@ Based on the discovery:
 
 Create the task folder: `.dev/tasks/to-do/[TASK-PREFIX]-<subject>-YYYYMMDD-HHMMSS/` with subfolders `research/`, `synthesis/`, `qa/`, `reviews/`
 
-**Optional — spawn rf-task-researcher for complex scope discovery:**
+**Optional — spawn a research subagent for complex scope discovery:**
 
-If scope discovery needs deeper context (e.g., Scenario B with a large unknown codebase area, or Scenario A where the specified directories contain deep nested structures), spawn an `rf-task-researcher` subagent. Pass it a RESEARCH_REQUEST describing what to explore. It will write research notes to a file. You then use those notes as input for A.4.
+If scope discovery needs deeper context (e.g., Scenario B with a large unknown codebase area, or Scenario A where the specified directories contain deep nested structures), spawn a research subagent. Pass it a RESEARCH_REQUEST describing what to explore. It will write research notes to a file. You then use those notes as input for A.4.
 
 <!-- CLASSIFICATION: SUBSTITUTE structure + GENERATE category names -->
 ### A.4: Write Research Notes File (MANDATORY)
@@ -345,7 +345,7 @@ Read `${TASK_DIR}research/research-notes.md` and evaluate:
 
 **If insufficient** -> either:
 - Do additional scope discovery yourself and update the research notes file, OR
-- Spawn an rf-task-researcher subagent with specific feedback about what's missing, then re-review
+- Spawn a research subagent with specific feedback about what's missing, then re-review
 
 **Maximum 2 gap-fill rounds.** After 2 rounds, proceed with what's available and note remaining gaps in the research notes AMBIGUITIES_FOR_USER section.
 
@@ -375,7 +375,7 @@ Determine which MDTM template the task builder should use:
 <!-- CLASSIFICATION: SUBSTITUTE wrapper + GENERATE content -->
 ### A.7: Build the Task File
 
-Write the BUILD_REQUEST to a file at `${TASK_DIR}BUILD-REQUEST.md`, then invoke the `/task-builder` skill. The task-builder reads the BUILD_REQUEST file, performs quality gates (rf-analyst + rf-qa), creates the MDTM task file, and runs structural validation and qualitative validation internally. No manual verification step is needed — task-builder handles all validation and mediation.
+Write the BUILD_REQUEST to a file at `${TASK_DIR}BUILD-REQUEST.md`, then invoke the `/task-builder` skill. The task-builder reads the BUILD_REQUEST file, performs quality gates (rf-qa + rf-qa-qualitative), creates the MDTM task file, and runs structural validation and qualitative validation internally. No manual verification step is needed — task-builder handles all validation and mediation.
 
 **Step 1: Write `${TASK_DIR}BUILD-REQUEST.md`** using the Write tool with the following content:
 
@@ -418,15 +418,15 @@ building on obviously stale foundations.
 TEMPLATE 02 PATTERN MAPPING FOR THIS SKILL (if Template 02):
 [GENERATE per skill — each phase maps to a section of the skill's workflow. Example from tech-research:
 - Phase 2 (Deep Investigation): L1 Discovery — agents explore codebase and write findings files to ${TASK_DIR}research/
-- Phase 3 (Completeness Verification): L4 Review/QA — spawn rf-analyst + rf-qa as sequential quality gate
+- Phase 3 (Completeness Verification): L4 Review/QA — spawn rf-qa + rf-qa-qualitative as sequential quality gate
 - Phase 4 (Web Research): L1 Discovery — agents explore external sources and write findings files
 - Phase 5 (Synthesis + QA Gate): L2 Build-from-Discovery — agents read research files and produce report sections, then QA gate
-- Phase 6 (Assembly & Validation): L6 Aggregation — rf-assembler consolidates, then structural + qualitative QA
+- Phase 6 (Assembly & Validation): L6 Aggregation — the assembly step consolidates, then structural + qualitative QA
 Customize phase names, L-level mappings, and descriptions for the skill's specific workflow.]
 
 QA_GATE_REQUIREMENTS: PER_PHASE
-  Gate 1: Research Completeness (Phase 3) — rf-analyst (completeness-verification) + rf-qa (research-gate) in parallel, max 2 fix cycles, partitioning >6 files.
-  Gate 2: Synthesis Quality (Phase 5) — rf-analyst (synthesis-review) + rf-qa (synthesis-gate, fix_authorization: true) in parallel, max 2 fix cycles, partitioning >4 files.
+  Gate 1: Research Completeness (Phase 3) — rf-qa (research-gate) + rf-qa-qualitative (research-depth) in parallel, max 2 fix cycles, partitioning >6 files.
+  Gate 2: Synthesis Quality (Phase 5) — rf-qa (synthesis-gate, fix_authorization: true) + rf-qa-qualitative (synthesis-coherence) in parallel, max 2 fix cycles, partitioning >4 files.
   Gate 3: Report Validation (Phase 6) — rf-qa (report-validation, fix_authorization: true) + rf-qa-qualitative ([skill-qualitative-phase — e.g., report-qualitative, prd-qualitative, tdd-qualitative], fix_authorization: true) sequential. HALT after max fix cycles exceeded.
 
 VALIDATION_REQUIREMENTS: TEMPLATE_COMPLIANCE + EVIDENCE_TRAIL + CROSS_VALIDATION
@@ -484,7 +484,7 @@ Phase 2: Deep Investigation with PARALLEL SPAWNING MANDATORY,
 Phase 3: Research Completeness Verification with ANALYST + QA GATE,
 Phase 4: Web Research with PARALLEL SPAWNING MANDATORY,
 Phase 5: Synthesis + QA Gate,
-Phase 6: Assembly & Validation with RF-ASSEMBLER + Structural QA + Qualitative QA,
+Phase 6: Assembly & Validation with the assembly step + Structural QA + Qualitative QA,
 Phase 7: Present to User & Complete Task).
 Customize phase names, agent prompts, partitioning thresholds, fix cycle limits,
 and downstream suggestions for the skill's specific workflow.
@@ -517,7 +517,7 @@ Skill(skill: "task-builder", args: "${TASK_DIR}BUILD-REQUEST.md")
 
 The task-builder skill reads the BUILD_REQUEST file, detects `Source: skill-delegated` and `SKIP_RESEARCHERS: true`, skips its own research phase, builds the task file, and runs structural and qualitative validation. It returns the task file path.
 
-**Note:** Task-builder handles all verification internally — structural validation checks frontmatter, phases, B2 pattern, embedded prompts, parallel spawning instructions, partitioning guidance, rf-assembler usage, and anti-orphaning. Qualitative validation checks operational correctness. No separate verification step is needed in this skill. Proceed directly to Stage B with the returned task file path.
+**Note:** Task-builder handles all verification internally — structural validation checks frontmatter, phases, B2 pattern, embedded prompts, parallel spawning instructions, partitioning guidance, assembly-step usage, and anti-orphaning. Qualitative validation checks operational correctness. No separate verification step is needed in this skill. Proceed directly to Stage B with the returned task file path.
 
 <!-- TEMPLATE GUIDANCE for A.7:
 This is the LARGEST section in the template. Key classification summary:
@@ -548,7 +548,7 @@ Stage B delegates execution to the `/task` skill, which provides the canonical F
 1. **Invoke /task** using the Skill tool with `skill: "task"` and `args` set to the task file path from Stage A (e.g., `.dev/tasks/to-do/[TASK-PREFIX]-<subject>-YYYYMMDD-HHMMSS/[TASK-PREFIX]-<subject>-YYYYMMDD-HHMMSS.md`).
 2. **Execution transfers to /task**, which reads the task file and processes each checklist item via the F1 loop (READ → IDENTIFY → EXECUTE → UPDATE → REPEAT).
 3. **No additional execution logic is needed** in this skill since all execution rules — sequential item processing, parallel subagent spawning for independent items, session resumption, and progress tracking — are provided by /task.
-4. **QA coverage:** The task file already contains skill-specific QA items (rf-analyst completeness verification, rf-qa research gate, rf-qa synthesis gate, rf-assembler assembly, rf-qa report validation, rf-qa qualitative review) as checklist items. The /task skill processes them the same as any other item.
+4. **QA coverage:** The task file already contains skill-specific QA items (completeness verification, rf-qa research gate, rf-qa synthesis gate, assembly, rf-qa report validation, rf-qa qualitative review) as checklist items. The /task skill processes them the same as any other item.
 
 <!-- TEMPLATE GUIDANCE: Points 1-4 are BOILERPLATE with only the example path in point 1 and QA item names in point 4 varying per skill. The example path uses the skill's TASK-PREFIX. -->
 
@@ -734,7 +734,7 @@ You MUST write to your output file incrementally as you synthesize each section.
 - Synthesis rules 9-11 (documentation staleness via synthesis) encode the staleness protocol at the synthesis layer. These are SHARED in structure but domain nouns vary.
 - The rest of the synthesis rules are fully GENERATE per skill. -->
 
-### Research Analyst Agent Prompt (rf-analyst — Completeness Verification)
+### Research Analyst Agent Prompt (Completeness Verification)
 
 ```
 Perform a completeness verification of all research files for [topic].
@@ -994,13 +994,13 @@ or TaskList. Return your verdict and report file path as your final output.
 ```
 
 <!-- TEMPLATE GUIDANCE for Qualitative QA Agent Prompt:
-- This agent is spawned at intermediate gates (research-gate, synthesis-gate) alongside rf-analyst and rf-qa agents. It is the 5th agent meeting the I19 intermediate gate floor of 5.
+- This agent is spawned at intermediate gates (research-gate, synthesis-gate) alongside the analysis and rf-qa agents. It is the 5th agent meeting the I19 intermediate gate floor of 5.
 - The ADVERSARIAL STANCE block is VERBATIM across all skills.
 - The depth/coherence checklist is GENERATE per skill — each skill defines what "deep enough" means for its domain.
 - Research-depth lens: used at research gates (Phase 3 in most skills).
 - Synthesis-coherence lens: used at synthesis gates (Phase 5 in most skills).
 - The ESCALATION block is VERBATIM across all skills. -->
-### Assembly Agent Prompt (rf-assembler — Report Assembly)
+### Assembly Agent Prompt (Report Assembly)
 
 ```
 Assemble the final [document type — e.g., research report, PRD, TDD, technical reference] for [topic] from synthesis files.
@@ -1175,9 +1175,9 @@ Optional BOILERPLATE closing note (include when the mapping varies by feature ty
 <!-- CLASSIFICATION: SUBSTITUTE -->
 ## Synthesis Quality Review Checklist
 
-**This checklist is enforced by the rf-analyst and rf-qa agents** (see Phase 5 in the task phases). The rf-analyst applies these [COUNT] criteria as its Synthesis Quality Review analysis type, and the rf-qa agent independently verifies the analyst's findings with its expanded 12-item Synthesis Gate checklist. The QA agent can fix issues in-place when authorized.
+**This checklist is enforced by the analysis and rf-qa agents** (see Phase 5 in the task phases). The analysis agent applies these [COUNT] criteria as its Synthesis Quality Review analysis type, and the rf-qa agent independently verifies the analyst's findings with its expanded 12-item Synthesis Gate checklist. The QA agent can fix issues in-place when authorized.
 
-The [COUNT] criteria (used by rf-analyst):
+The [COUNT] criteria (used by the analysis agent):
 
 1. Section headers match the expected Output Structure section layout exactly
 2. Tables use the correct column structure [SUBSTITUTE: describe expected column formats for this skill's tables]
@@ -1193,7 +1193,7 @@ The [COUNT] criteria (used by rf-analyst):
 The rf-qa agent's Synthesis Gate adds 3 additional checks ([N]-[M]): content rules compliance, section completeness, and hallucinated file path detection. If synthesis QA fails, the QA agent fixes issues in-place (when authorized) and issues remaining unfixed trigger re-synthesis of the affected files.
 
 <!-- TEMPLATE GUIDANCE for Synthesis Quality Review Checklist:
-- The opening paragraph about rf-analyst/rf-qa enforcement is BOILERPLATE — keep verbatim, only fill in [count — total criteria].
+- The opening paragraph about analysis/rf-qa enforcement is BOILERPLATE — keep verbatim, only fill in [count — total criteria].
 - Items 3, 4, 6, and 9 are BOILERPLATE across all skills — keep verbatim.
 - Items 1, 2, 5, 7, 8 are SUBSTITUTE — same structure but domain nouns/section references change per skill.
 - Items 10+ are GENERATE — fully domain-specific, count varies (tech-research has 10 total, tech-reference has 9).
@@ -1305,13 +1305,13 @@ Three execution-discipline rules (task-file-source-of-truth, maximize-parallelis
 
 7. **Report all uncertainty** — If something is unclear, ambiguous, or requires a judgment call, document it explicitly in [TARGET_SECTION — e.g., "Open Questions", "Tech Debt / Unresolved", "Known Gaps"]. Do not silently pick one interpretation and present it as fact.
 
-8. **Quality gates mandatory** — [GATE_DETAILS — e.g., "rf-analyst + rf-qa MUST be spawned at gate points: after research (completeness + evidence quality), after synthesis (accuracy + structure), and after assembly (structural validation + qualitative review). Do not skip quality verification to save time. Uncaught errors compound through phases — a bad research file becomes a bad synthesis becomes a bad document."]
+8. **Quality gates mandatory** — [GATE_DETAILS — e.g., "rf-qa + rf-qa-qualitative MUST be spawned at gate points: after research (completeness + evidence quality), after synthesis (accuracy + structure), and after assembly (structural validation + qualitative review). Do not skip quality verification to save time. Uncaught errors compound through phases — a bad research file becomes a bad synthesis becomes a bad document."]
 
 9. **No one-shotting documents** — NEVER accumulate content in context and attempt a single large Write. This hits max token output limits and freezes the process, losing all work. Mandatory procedure for ANY file >50 lines: (1) Create the file on disk with header/frontmatter only, (2) Append sections one at a time using Edit, (3) Never rewrite the entire file from memory. This applies to research files, synthesis files, task files, reports, documents — everything. No exceptions.
 
 [GENERATE — Domain-specific rules 10+. Add rules that are specific to this skill's workflow, output format, and quality requirements. Common rules that appear in 5+ existing skills and should be considered for inclusion:
 - **Anti-orphaning rule** — Task completion items (frontmatter update, task log entry, user presentation) MUST be inside the final phase, never in a separate Post-Completion section. Orphaned completion items get skipped when the /task skill finishes the last phase.
-- **Partitioning thresholds** — When >N research files exist (typically 6), spawn multiple rf-analyst/rf-qa instances with assigned_files subsets to prevent context rot. Each instance reviews a partition independently.
+- **Partitioning thresholds** — When >N research files exist (typically 6), spawn multiple rf-qa instances with assigned_files subsets to prevent context rot. Each instance reviews a partition independently.
 - **Default tier is [TIER_NAME]** — If the user does not specify a depth tier, default to [TIER_NAME] (typically "Standard" for document skills, "Deep" for research skills).
 - **Docs-vs-code trust hierarchy** — Code-verified claims > doc-sourced claims with [CODE-VERIFIED] tags > doc-only claims tagged [UNVERIFIED]. Never promote doc-only claims to verified status without code evidence.
 - **QA gates are checklist items, not prose** — Every QA gate (research gate, synthesis gate, report validation, qualitative review) must be encoded as a checklist item in the task file with full agent prompts embedded. QA gates described only in prose (in this SKILL.md) are not executed by /task.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log
new file mode 100644
index 000000000..e8561b799
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log
@@ -0,0 +1,12 @@
+== T10.AC1: git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/documents/skill_template.md
+grep exit code 1 (1 = no match)
+== case-insensitive probe: git grep -n -i -e rf-analyst -e rf-assembler -e rf-task-researcher -e rf_analyst -e rf_assembler -- src/superclaude/templates/documents/skill_template.md
+grep exit code 1 (1 = no match)
+== heading references in the file (renamed headings: Research Analyst Agent Prompt, Assembly Agent Prompt)
+737:### Research Analyst Agent Prompt (Completeness Verification)
+777:<!-- TEMPLATE GUIDANCE for Research Analyst Agent Prompt:
+1003:### Assembly Agent Prompt (Report Assembly)
+1074:<!-- TEMPLATE GUIDANCE for Assembly Agent Prompt:
+== T10.AC2: uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q
+
+============================== 89 passed in 4.56s ==============================

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log
deleted file mode 100644
index c766f4ce4..000000000
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t10-test.log
+++ /dev/null
@@ -1,10 +0,0 @@
-== T10.AC1: git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/documents/skill_template.md
-grep exit code 1 (1 = no match)
-== heading references in the file (renamed headings: Research Analyst Agent Prompt, Assembly Agent Prompt)
-737:### Research Analyst Agent Prompt (Completeness Verification)
-777:<!-- TEMPLATE GUIDANCE for Research Analyst Agent Prompt:
-1003:### Assembly Agent Prompt (Report Assembly)
-1074:<!-- TEMPLATE GUIDANCE for Assembly Agent Prompt:
-== T10.AC2: uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q
-
-============================== 89 passed in 3.66s ==============================
diff --git a/src/superclaude/templates/documents/skill_template.md b/src/superclaude/templates/documents/skill_template.md
index d6a7c3d1e..73f2d89da 100644
--- a/src/superclaude/templates/documents/skill_template.md
+++ b/src/superclaude/templates/documents/skill_template.md
@@ -484,7 +484,7 @@ Phase 2: Deep Investigation with PARALLEL SPAWNING MANDATORY,
 Phase 3: Research Completeness Verification with ANALYST + QA GATE,
 Phase 4: Web Research with PARALLEL SPAWNING MANDATORY,
 Phase 5: Synthesis + QA Gate,
-Phase 6: Assembly & Validation with RF-ASSEMBLER + Structural QA + Qualitative QA,
+Phase 6: Assembly & Validation with the assembly step + Structural QA + Qualitative QA,
 Phase 7: Present to User & Complete Task).
 Customize phase names, agent prompts, partitioning thresholds, fix cycle limits,
 and downstream suggestions for the skill's specific workflow.

Earlier blocking findings of this start (empty on the first review): F10.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/templates/documents/skill_template.md:487 anchor="where a step spawns rf-task-researcher or rf-assembler, describe the step with a generic role (\"a research subagent\", \"the assembly step\")." chk=n,n,n,y family=removed-agent-reference-case-variant fix=Replace the uppercase RF-ASSEMBLER reference in the Phase 6 construction instructions with a generic assembly role first=A1 origin=new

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
