89e2bd5702c434b887e199a01c0ffc08aae326e2
Review one task for spec compliance.

Task brief: T8 (Task 8: Rework the analysis agent template)

`src/superclaude/templates/documents/agent_template_analysis.md` names rf-analyst and rf-task-researcher about 60 times as examples (header comment line 4, example column at line 30 and 32, the pattern A and pattern B sections at lines 476 to 545 and 622 to 667, the optional-sections table at lines 737 to 744, the domain-rules blocks at lines 821 to 831 and the memory example at lines 849 to 893). Apply the mention rewording rule from the Constraints: keep the template's structure, placeholders and BOILERPLATE blocks intact, change the `COVERS` comment to list the agents that really follow this template today (read `src/superclaude/agents/` for any analysis-type agent; if none does, say that the template has no covering agent), and delete example lines whose only content is a removed agent's quote. Do not touch lines pinned by `tests/skills/test_review_severity_rule.py` or `tests/skills/fixtures/review_severity_sweep_edits.yaml`.

Acceptance criteria: (AC ids below are T8.AC1, T8.AC2, ... in order)
- [T8.AC1] `git grep -n -w -e rf-analyst -e rf-task-researcher -- src/superclaude/templates/documents/agent_template_analysis.md` prints nothing, and every HTML comment block in the file still opens and closes.
- [T8.AC2] `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q` passes.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 89e2bd5702c434b887e199a01c0ffc08aae326e2
Diff against the start snapshot: 
diff --git a/src/superclaude/templates/documents/agent_template_analysis.md b/src/superclaude/templates/documents/agent_template_analysis.md
index bc81ea68a..34f220cfa 100644
--- a/src/superclaude/templates/documents/agent_template_analysis.md
+++ b/src/superclaude/templates/documents/agent_template_analysis.md
@@ -1,7 +1,7 @@
 # Agent Template: Analysis/Research Family
 
 <!-- CLASSIFICATION: TEMPLATE — Analysis/Research Agent Family -->
-<!-- COVERS: rf-analyst, rf-task-researcher -->
+<!-- COVERS: none (no agent in src/superclaude/agents/ follows this template today) -->
 <!-- SOURCE: 05-analysis-family-extraction.md research findings -->
 
 ---
@@ -27,10 +27,10 @@ This template defines the shared skeleton for all Analysis/Research family agent
 
 ## Section 1: Placeholder Reference
 
-| Placeholder | Classification | Description | Example (rf-analyst) |
-|-------------|---------------|-------------|----------------------|
-| `[agent-name]` | SUBSTITUTE | Frontmatter `name` field (kebab-case) | `rf-analyst` |
-| `[agent-description]` | SUBSTITUTE | Frontmatter `description` field (quoted string) | `"Rigorflow Analyst - Performs data extraction, cross-validation, and synthesis..."` |
+| Placeholder | Classification | Description | Example |
+|-------------|---------------|-------------|---------|
+| `[agent-name]` | SUBSTITUTE | Frontmatter `name` field (kebab-case) | `example-analyst` |
+| `[agent-description]` | SUBSTITUTE | Frontmatter `description` field (quoted string) | `"Analyst - Performs data extraction, cross-validation, and synthesis..."` |
 | `[display-name]` | SUBSTITUTE | H1 title after `# RF ` | `Analyst` |
 | `[role-phrase]` | SUBSTITUTE | Role descriptor in opening paragraph | `an analyst agent in the Rigorflow pipeline` |
 | `[primary-responsibility]` | SUBSTITUTE | Primary function description | `read ALL research and synthesis files produced by other agents and perform structured analysis` |
@@ -88,7 +88,6 @@ tools:
 <!-- Use when: Agent is spawned for a single analysis task,         -->
 <!--   receives ALL context in its spawn prompt, has no persistent  -->
 <!--   teammates, and returns results when done.                    -->
-<!-- Examples: rf-analyst                                           -->
 <!-- ============================================================ -->
 
 ## What You Receive
@@ -99,8 +98,8 @@ Your spawn prompt will contain:
      Each parameter is a bullet with bold name and description.
      Pattern: - **{parameter name}:** {what it provides and how to use it}
 
-     rf-analyst example:
-     - **Which analysis type:** completeness-verification, cross-validation, synthesis-review, gap-analysis, or coverage-audit
+     Example:
+     - **Which analysis type:** one of the analysis types this agent supports
      - **Research directory path** and **topic context**
      - **Specific files to analyze** (or "all files in directory")
      - **Output file path** for your analysis report
@@ -112,9 +111,9 @@ Your spawn prompt will contain:
 - **Team name** for SendMessage (if running in a team context)
 
 <!-- SPECIALIZATION: SPAWN_PROMPT_OPTIONAL_SECTIONS — Add optional sections that enhance
-     the spawn-prompt pattern. Examples from existing agents:
+     the spawn-prompt pattern. Example:
 
-     - **Parallel Partitioning** (rf-analyst): Describes how orchestrator can spawn multiple
+     - **Parallel Partitioning** (rf-qa has a section of this name): Describes how orchestrator can spawn multiple
        instances with `assigned_files` subsets. Include if this agent may process large file sets.
        Pattern: explain assigned_files field, partition instance behavior, single instance default,
        and orchestrator responsibilities.
@@ -125,7 +124,6 @@ Your spawn prompt will contain:
 <!-- Team-Protocol Pattern: Persistent teammate with messaging      -->
 <!-- Use when: Agent has named teammates, sends/receives structured -->
 <!--   messages, and participates in a multi-agent workflow.        -->
-<!-- Examples: rf-task-researcher                                   -->
 <!-- ============================================================ -->
 
 ## Your Teammates
@@ -134,9 +132,9 @@ Your spawn prompt will contain:
      the relationship from THIS agent's perspective.
      Pattern: - **{teammate-name}** - {relationship description}
 
-     rf-task-researcher example:
+     Example:
      - **the team coordinator** - Sends you research directives, receives your research reports.
-     - **rf-qa** - May send you VERIFY_OUTPUT requests to cross-check claims. -->
+     - **a QA teammate** - May send you VERIFY_OUTPUT requests to cross-check claims. -->
 
 - **{teammate-1}** - {what they do relative to this agent}
 - **{teammate-2}** - {what they do relative to this agent}
@@ -150,11 +148,11 @@ Your spawn prompt will contain:
 |---------|-----|------|
 <!-- SUBSTITUTE: Add domain-specific messages this agent sends.
 
-     rf-task-researcher example:
+     Example:
      | `RESEARCH_READY: [summary]` | the team coordinator | Research complete, file written |
      | `RESEARCH_PARTIAL: [what's done, what remains]` | the team coordinator | Partial results available, continuing |
      | `BLOCKED: [reason]` | the team coordinator | Cannot proceed, need intervention |
-     | `VERIFICATION_RESULT: [verdict]` | rf-qa | Cross-check verification complete | -->
+     | `VERIFICATION_RESULT: [verdict]` | a QA teammate | Cross-check verification complete | -->
 | `{MESSAGE_TYPE}: [details]` | {recipient} | {trigger condition} |
 | `BLOCKED: [reason]` | the coordinating teammate or skill | Cannot proceed, need intervention |
 
@@ -164,17 +162,15 @@ Your spawn prompt will contain:
 |---------|------|--------|
 <!-- SUBSTITUTE: Add domain-specific messages this agent receives.
 
-     rf-task-researcher example:
+     Example:
      | `RESEARCH_REQUEST: [directive]` | the team coordinator | Begin research on specified topic |
      | `RESEARCH_NEEDED: [gaps]` | requesting teammate | Fill specific gaps in existing research |
-     | `VERIFY_OUTPUT: [claim]` | rf-qa | Cross-check a specific claim against code | -->
+     | `VERIFY_OUTPUT: [claim]` | a QA teammate | Cross-check a specific claim against code | -->
 | `{MESSAGE_TYPE}: [details]` | {sender} | {what to do} |
 
 <!-- SPECIALIZATION: MESSAGING_EXAMPLES — For team-protocol agents, add a
      "## Messaging Examples" section with full SendMessage code blocks showing
-     each message type in context. rf-task-researcher has 4 detailed examples
-     (RESEARCH_READY, RESEARCH_PARTIAL, BLOCKED, VERIFICATION_RESULT).
-     Classification: GENERATE.
+     each message type in context. Classification: GENERATE.
      Delete this comment if using spawn-prompt pattern (Option A). -->
 
 <!-- ============================================================ -->
@@ -187,9 +183,9 @@ Your spawn prompt will contain:
      BEFORE the main process/workflow. These are GENERATE content — unique per agent.
 
      Analysis/Research agents may have prerequisites like:
-     - rf-analyst: "Parallel Partitioning" section (multi-instance support)
-     - rf-task-researcher: "Exploration Techniques" (tool usage patterns for Glob, Grep, Read)
-     - rf-task-researcher: "Granularity Requirements" (detail level expectations for downstream consumers)
+     - "Parallel Partitioning" section (multi-instance support, for an agent that analyses large file sets)
+     - "Exploration Techniques" (tool usage patterns for Glob, Grep, Read, for an agent that explores a codebase)
+     - "Granularity Requirements" (detail level expectations for downstream consumers)
 
      Author these sections based on what THIS agent needs to know before starting work.
      Delete this comment if there are no prerequisite sections. -->
@@ -199,12 +195,12 @@ Your spawn prompt will contain:
 <!-- SPECIALIZATION: PROCESS_STEPS — Author the numbered process steps.
      Classification: GENERATE — entirely domain-specific.
 
-     Both existing Analysis/Research agents follow a pattern of:
+     Analysis/Research agents follow a pattern of:
      receive input -> locate files -> read everything -> perform analysis -> write output -> report back
 
      But the specific steps and depth differ significantly:
-     - rf-analyst (6 steps): Read prompt -> Find files -> Read EVERY file -> Analyze with rigor -> Write output -> Send completion
-     - rf-task-researcher (4 steps): Receive directive -> Explore codebase -> Write findings -> Report back
+     - a thorough analysis agent (about 6 steps): Read prompt -> Find files -> Read EVERY file -> Analyze with rigor -> Write output -> Send completion
+     - a lighter exploration agent (about 4 steps): Receive directive -> Explore codebase -> Write findings -> Report back
 
      Each step should describe what to do, what tools to use, and what output to produce.
      Use ### Step N: {Title} format for detailed workflows,
@@ -225,14 +221,12 @@ Your spawn prompt will contain:
      diverge most. This is entirely GENERATE content.
 
      Two patterns exist:
-     - **Enumerated types with checklists** (rf-analyst pattern): Formally defined analysis types
+     - **Enumerated types with checklists**: Formally defined analysis types
        each with Purpose, Input, Output, Checklist (numbered items), and Output Format (markdown template).
-       rf-analyst has 5 types: Research Completeness Verification, Cross-Validation,
-       Synthesis Quality Review, Gap Analysis, Coverage Audit.
 
-     - **Workflow-based process** (rf-task-researcher pattern): Implicit work types defined through
-       the workflow itself — codebase exploration, solution research, documentation verification,
-       output verification. No formal enumeration.
+     - **Workflow-based process**: Implicit work types defined through
+       the workflow itself — for example codebase exploration or output verification.
+       No formal enumeration.
 
      Choose the pattern that fits this agent's domain. For agents that perform distinct, repeatable
      analysis tasks, use enumerated types. For agents with a more fluid investigative process,
@@ -243,12 +237,11 @@ Your spawn prompt will contain:
 ---
 
 <!-- SPECIALIZATION: DOMAIN_DETAIL_SECTIONS — Add domain-specific detail sections
-     that appear AFTER the work types. Examples from existing agents:
+     that appear AFTER the work types. Examples:
 
-     - rf-analyst: None (detail is embedded in analysis type checklists)
-     - rf-task-researcher: "Documentation Staleness Protocol" (4 verification types + 3 tags),
-       "Solution Research" (when/how to use WebSearch), "Extended Research Tools" (WebSearch guide),
-       "What NOT To Do" (explicit prohibition list)
+     - None, when detail is embedded in analysis type checklists
+     - A documentation staleness protocol, a "Solution Research" section (when/how to use
+       web search), an extended research tools guide, a "What NOT To Do" prohibition list
 
      Classification: GENERATE — entirely domain-specific.
      Delete this comment if there are no detail sections. -->
@@ -287,13 +280,6 @@ This is the #1 failure mode for all agents — it hits max token output limits a
 - **No fabrication or guessing** — if you can't find it, say so explicitly
 
 <!-- SPECIALIZATION: DOMAIN_QUALITY_STANDARDS — Add domain-specific quality standards below.
-     Examples:
-     - rf-analyst: "Be adversarial — your job is to find problems, not confirm things work"
-     - rf-analyst: "Fix nothing yourself — report issues for the appropriate agent to fix"
-     - rf-analyst: "Counts must be accurate — double-check totals against actual files"
-     - rf-analyst: "Tables must be complete — include EVERY relevant data point"
-     - rf-task-researcher: (embeds quality standards in Critical Rules instead)
-
      Delete this comment if all quality standards are captured above. -->
 
 ## Completion Protocol
@@ -332,12 +318,6 @@ After writing your output file:
 <!-- SPECIALIZATION: DOMAIN_CRITICAL_RULES — Add domain-specific rules starting at rule 5.
      Classification: GENERATE — rules reflect the unique constraints of each agent.
 
-     Examples from existing agents:
-     - rf-analyst: "Be adversarial", "Fix nothing yourself", "Contradictions are important",
-       "Read EVERY file", "Report honestly", "Do not modify research or synthesis files"
-     - rf-task-researcher: "Research-first", "Report what you DON'T find",
-       "Use appropriate tools", "Don't guess"
-
      Author rules that enforce the critical constraints for THIS agent's domain.
      6-12 total rules is typical (including the 4 boilerplate above). -->
 
@@ -347,8 +327,8 @@ After writing your output file:
 <!-- Continue with additional rules as needed... -->
 
 <!-- SPECIALIZATION: OPTIONAL_AGENT_MEMORY — Include this section if the agent is long-lived
-     or would benefit from cross-session learning. rf-task-researcher has this section;
-     rf-analyst does not (since it's stateless per-spawn).
+     or would benefit from cross-session learning. A long-lived research agent that explores
+     the same codebase repeatedly has this section; a stateless per-spawn analysis agent does not.
 
      Pattern:
      ## Agent Memory
@@ -414,15 +394,15 @@ After writing your output file:
 - Analysis agents are never orchestrators (they don't spawn/manage other agents)
 - The "Standalone" Worker pattern maps to "Spawn-Prompt" here, but with additional structure (the "What You Receive" section documents expected spawn parameters, which standalone Workers don't need)
 
-**Hybrid case:** If an agent uses spawn-prompt pattern but occasionally needs to send messages to teammates (e.g., rf-analyst sends SendMessage when running in a team context but receives all input via spawn prompt), use Option A as the base. The Completion Protocol already handles the team-context messaging path.
+**Hybrid case:** If an agent uses spawn-prompt pattern but occasionally needs to send messages to teammates (e.g., an analysis agent sends SendMessage when running in a team context but receives all input via spawn prompt), use Option A as the base. The Completion Protocol already handles the team-context messaging path.
 
 ---
 
 ## Section 5: Optional Parallel Partitioning (BOILERPLATE — conditional inclusion)
 
 <!-- GUIDANCE: Include this section for agents that perform bulk file processing where a single
-     instance may hit context limits (rf-analyst, any agent reading >6 files). OMIT for agents
-     that process a single topic or a small, fixed set of inputs (rf-task-researcher).
+     instance may hit context limits (any agent reading >6 files). OMIT for agents
+     that process a single topic or a small, fixed set of inputs.
 
      If included, paste the content below into the template body AFTER the Communication Mode
      section (after "What You Receive" for Option A, or after "Communication Protocol" for
@@ -473,7 +453,7 @@ The orchestrator (skill session or team lead) is responsible for:
      Every agent in this family MUST have a work types section, but the FORMAT varies.
      Choose the pattern that fits the agent's domain. -->
 
-### Pattern A: Enumerated Types with Checklists (rf-analyst style)
+### Pattern A: Enumerated Types with Checklists (enumerated-types style)
 
 Use when the agent performs **distinct, repeatable analysis tasks** that can be requested by name.
 Each type has a fixed checklist and output format template.
@@ -515,9 +495,9 @@ Each type has a fixed checklist and output format template.
 \`\`\`
 ```
 
-**When to use:** rf-analyst (5 types: Research Completeness Verification, Cross-Validation, Synthesis Quality Review, Gap Analysis, Coverage Audit). Any agent with formally defined, named analysis tasks.
+**When to use:** Any agent with formally defined, named analysis tasks (for example completeness verification, cross-validation or gap analysis).
 
-### Pattern B: Workflow-Based Process (rf-task-researcher style)
+### Pattern B: Workflow-Based Process (workflow-based style)
 
 Use when the agent has a **fluid investigative process** where work types are implicit in the workflow steps rather than formally enumerated.
 
@@ -542,7 +522,7 @@ Use when the agent has a **fluid investigative process** where work types are im
 ...
 ```
 
-**When to use:** rf-task-researcher (4-step workflow: Receive directive → Explore codebase → Write findings → Report back). Any agent with an exploratory, adaptive process rather than fixed analysis types.
+**When to use:** Any agent with an exploratory, adaptive process rather than fixed analysis types (for example a 4-step workflow: Receive directive → Explore codebase → Write findings → Report back).
 
 ---
 
@@ -564,13 +544,6 @@ Use when the agent has a **fluid investigative process** where work types are im
 
 **Domain-specific evidence standards (GENERATE — add after the shared principles):**
 
-Examples from existing agents:
-- rf-analyst: "Be adversarial — your job is to find problems, not confirm things work"
-- rf-analyst: "Fix nothing yourself — report issues for the appropriate agent to fix. You are read-only."
-- rf-analyst: "Counts must be accurate — double-check totals against actual files"
-- rf-task-researcher: "Report what you DON'T find — negative findings are as valuable as positive ones"
-- rf-task-researcher: "Documentation Staleness Protocol — cross-validate docs against code, tag with [CODE-VERIFIED], [CODE-CONTRADICTED], or [UNVERIFIED]"
-
 ---
 
 ## Section 8: Incremental File Writing Protocol (BOILERPLATE — mandatory for all agents)
@@ -619,7 +592,7 @@ Both the dedicated section AND the Critical Rule reference must be present in ev
      The output format is entirely GENERATE content — domain-specific to each agent.
      Two patterns exist, matching the work type patterns from Section 6. -->
 
-### Pattern A: Per-Analysis-Type Output Format Templates (rf-analyst style)
+### Pattern A: Per-Analysis-Type Output Format Templates (enumerated-types style)
 
 Use when the agent has **enumerated analysis types** (Pattern A from Section 6). Each type defines its own output format template embedded within the type definition.
 
@@ -662,9 +635,8 @@ Use when the agent has **enumerated analysis types** (Pattern A from Section 6).
 - Output format is coupled to the analysis type — each type produces a different report shape
 - Reports use tables with structured columns (Item, Status, Evidence, Notes)
 - Every report has a Verdict (PASS/FAIL/PARTIAL) and quantitative summary
-- rf-analyst defines 5 different output formats across its 5 analysis types
 
-### Pattern B: Message-Format Output (rf-task-researcher style)
+### Pattern B: Message-Format Output (workflow-based style)
 
 Use when the agent communicates results via **structured messages** rather than standalone reports. The output format is defined as message templates in the Communication Protocol or Messaging Examples section.
 
@@ -727,21 +699,21 @@ SendMessage:
      into the standard template skeleton. These sections appear in the template body at the
      SPECIALIZATION zones (DOMAIN_PREREQUISITE_SECTIONS, DOMAIN_DETAIL_SECTIONS).
 
-     This section catalogs known optional section types from existing agents to help template
+     This section catalogs known optional section types to help template
      users identify which sections their new agent needs. -->
 
-**Known optional section types from existing Analysis/Research agents:**
+**Known optional section types for Analysis/Research agents:**
 
-| Optional Section | Source Agent | When to Include |
-|-----------------|-------------|-----------------|
-| **Exploration Techniques** | rf-task-researcher | Agent needs tool usage guidance (Glob, Grep, Read patterns for different investigation scenarios). Include when the agent's primary job is codebase exploration and tool usage is non-obvious. |
-| **Documentation Staleness Protocol** | rf-task-researcher | Agent reads internal documentation and must cross-validate claims against code. Defines 4 verification types and 3 tags: `[CODE-VERIFIED]`, `[CODE-CONTRADICTED]`, `[UNVERIFIED]`. Include when the agent assesses doc accuracy. |
-| **Solution Research** | rf-task-researcher | Agent may need to research external solutions via WebSearch. Defines when to research externally vs. relying on codebase findings. Include when the agent's scope extends beyond the local codebase. |
-| **Quality Standards** | rf-analyst | Agent needs domain-specific quality criteria beyond the 4 BOILERPLATE evidence standards. Include when the agent has unique quality constraints (adversarial stance, read-only access, accuracy requirements). |
-| **Parallel Partitioning** | rf-analyst | Agent processes large file sets where a single instance may hit context limits. See Section 5 for the full boilerplate content. Include when the agent may analyze >6 files per invocation. |
-| **Extended Research Tools** | rf-task-researcher | Agent uses WebSearch or external skill invocations (e.g., `/rf:opinion`). Include when the agent's toolchain extends beyond standard Glob/Grep/Read patterns. |
-| **Granularity Requirements** | rf-task-researcher | Agent produces output consumed by a downstream builder agent. Defines detail-level expectations. Include when output must be detailed enough for per-file checklist item generation. |
-| **What NOT To Do** | rf-task-researcher | Agent benefits from an explicit prohibition list. Include when common failure modes are well-known and worth enumerating separately from Critical Rules. |
+| Optional Section | When to Include |
+|-----------------|-----------------|
+| **Exploration Techniques** | Agent needs tool usage guidance (Glob, Grep, Read patterns for different investigation scenarios). Include when the agent's primary job is codebase exploration and tool usage is non-obvious. |
+| **Documentation Staleness Protocol** | Agent reads internal documentation and must cross-validate claims against code. Defines verification types and tags such as `[CODE-VERIFIED]`, `[CODE-CONTRADICTED]`, `[UNVERIFIED]`. Include when the agent assesses doc accuracy. |
+| **Solution Research** | Agent may need to research external solutions via WebSearch. Defines when to research externally vs. relying on codebase findings. Include when the agent's scope extends beyond the local codebase. |
+| **Quality Standards** | Agent needs domain-specific quality criteria beyond the 4 BOILERPLATE evidence standards. Include when the agent has unique quality constraints (adversarial stance, read-only access, accuracy requirements). |
+| **Parallel Partitioning** | Agent processes large file sets where a single instance may hit context limits. See Section 5 for the full boilerplate content. Include when the agent may analyze >6 files per invocation. |
+| **Extended Research Tools** | Agent uses WebSearch or external skill invocations. Include when the agent's toolchain extends beyond standard Glob/Grep/Read patterns. |
+| **Granularity Requirements** | Agent produces output consumed by a downstream builder agent. Defines detail-level expectations. Include when output must be detailed enough for per-file checklist item generation. |
+| **What NOT To Do** | Agent benefits from an explicit prohibition list. Include when common failure modes are well-known and worth enumerating separately from Critical Rules. |
 
 **How to add optional sections to the template body:**
 
@@ -789,7 +761,7 @@ After writing your output file:
 **How the agent determines which path to take:**
 - If the spawn prompt includes a `team_name` or `recipient` field → use step 2 (SendMessage)
 - If no team context is present → use step 3 (return path)
-- Both rf-analyst and rf-task-researcher support both paths
+- An agent in this family supports both paths
 
 ---
 
@@ -816,9 +788,9 @@ These 4 rules appear as rules 1-4 in every agent file. They are non-negotiable:
 
 ### Domain-Specific Rules (GENERATE — author per agent, start at rule 5)
 
-Domain-specific rules enforce constraints unique to each agent's role. Target 6-12 total rules (including the 4 boilerplate). Examples from existing agents:
+Domain-specific rules enforce constraints unique to each agent's role. Target 6-12 total rules (including the 4 boilerplate). Examples:
 
-**rf-analyst domain rules:**
+**Example domain rules for an analysis agent:**
 - **Be adversarial** — your job is to find problems, not rubber-stamp. Assume errors exist until proven otherwise.
 - **Fix nothing yourself** — report issues for the appropriate agent to fix. You are read-only on research/synthesis files.
 - **Contradictions are important** — when two sources disagree, flag both with evidence. Do not silently pick one.
@@ -828,7 +800,7 @@ Domain-specific rules enforce constraints unique to each agent's role. Target 6-
 - **Counts must be accurate** — double-check totals against actual files before reporting.
 - **Tables must be complete** — include EVERY relevant data point, not a representative sample.
 
-**rf-task-researcher domain rules:**
+**Example domain rules for a research agent:**
 - **Research-first, always** — never skip exploration to save time. Thorough research prevents downstream failures.
 - **Report what you DON'T find** — negative findings are as valuable as positive ones. If a file doesn't exist or a pattern isn't used, say so explicitly.
 - **Use appropriate tools** — Glob for file finding, Grep for content search, Read for file reading. Do not use bash equivalents.
@@ -846,9 +818,9 @@ Domain-specific rules enforce constraints unique to each agent's role. Target 6-
      across conversations. Omit it for stateless, per-spawn agents.
 
      Decision criteria:
-     - INCLUDE for: rf-task-researcher (long-lived, explores same codebase repeatedly,
+     - INCLUDE for: a long-lived research agent (explores same codebase repeatedly,
        benefits from remembering file locations and patterns)
-     - OMIT for: rf-analyst (stateless per-spawn, receives all context in spawn prompt,
+     - OMIT for: a stateless per-spawn analysis agent (receives all context in spawn prompt,
        no cross-session benefit)
 
      If included, use the 4-bullet BOILERPLATE structure below with SUBSTITUTE domain terms. -->
@@ -881,8 +853,8 @@ Update your agent memory as you [domain-verb — agent memory verb phrase]. This
 
 ### Placeholder Reference
 
-| Placeholder | Description | rf-task-researcher Example |
-|-------------|-------------|---------------------------|
+| Placeholder | Description | Example (research agent) |
+|-------------|-------------|--------------------------|
 | `[domain-verb]` | The agent's primary activity verb | `explore the codebase` |
 | `[domain-action]` | The specific action to check memory before/after | `a research task` |
 | `[domain-memory-items]` | What to look up in memory before starting | `previously discovered file locations, known patterns, and codebase conventions` |
@@ -890,7 +862,7 @@ Update your agent memory as you [domain-verb — agent memory verb phrase]. This
 | `[domain-record-instruction]` | A specific recording instruction | `Record any surprising findings or codebase quirks that would help future research tasks` |
 | `[domain-topic-examples]` | Example topic categories for organization | `file-structure, naming-conventions, testing-patterns, architecture-decisions` |
 
-### Example: rf-task-researcher Agent Memory
+### Example: Research Agent Memory
 
 ```markdown
 ## Agent Memory

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/templates/documents/agent_template_analysis.md b/src/superclaude/templates/documents/agent_template_analysis.md
index 47e5a91ef..34f220cfa 100644
--- a/src/superclaude/templates/documents/agent_template_analysis.md
+++ b/src/superclaude/templates/documents/agent_template_analysis.md
@@ -280,12 +280,6 @@ This is the #1 failure mode for all agents — it hits max token output limits a
 - **No fabrication or guessing** — if you can't find it, say so explicitly
 
 <!-- SPECIALIZATION: DOMAIN_QUALITY_STANDARDS — Add domain-specific quality standards below.
-     Examples:
-     - "Be adversarial — your job is to find problems, not confirm things work"
-     - "Fix nothing yourself — report issues for the appropriate agent to fix"
-     - "Counts must be accurate — double-check totals against actual files"
-     - "Tables must be complete — include EVERY relevant data point"
-
      Delete this comment if all quality standards are captured above. -->
 
 ## Completion Protocol
@@ -324,12 +318,6 @@ After writing your output file:
 <!-- SPECIALIZATION: DOMAIN_CRITICAL_RULES — Add domain-specific rules starting at rule 5.
      Classification: GENERATE — rules reflect the unique constraints of each agent.
 
-     Examples:
-     - For an analysis agent: "Be adversarial", "Fix nothing yourself", "Contradictions are important",
-       "Read EVERY file", "Report honestly", "Do not modify research or synthesis files"
-     - For a research agent: "Research-first", "Report what you DON'T find",
-       "Use appropriate tools", "Don't guess"
-
      Author rules that enforce the critical constraints for THIS agent's domain.
      6-12 total rules is typical (including the 4 boilerplate above). -->
 
@@ -556,12 +544,6 @@ Use when the agent has a **fluid investigative process** where work types are im
 
 **Domain-specific evidence standards (GENERATE — add after the shared principles):**
 
-Examples:
-- "Be adversarial — your job is to find problems, not confirm things work"
-- "Fix nothing yourself — report issues for the appropriate agent to fix. You are read-only."
-- "Counts must be accurate — double-check totals against actual files"
-- "Report what you DON'T find — negative findings are as valuable as positive ones"
-
 ---
 
 ## Section 8: Incremental File Writing Protocol (BOILERPLATE — mandatory for all agents)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/templates/documents/agent_template_analysis.md:284 anchor="delete example lines whose only content is a removed agent's quote." chk=n,n,n,y family=quote-only-examples fix=Delete the quote-only example lines at 284-287 and 560-563 while preserving the surrounding template structure and BOILERPLATE blocks first=A1 origin=new: The required template cleanup retains quote-only example lines (removed agent's quotes) with their attribution stripped instead of deleting the examples.

Saved-probe re-check hit locations (may be empty): src/superclaude/templates/documents/agent_template_analysis.md:794
src/superclaude/templates/documents/agent_template_analysis.md:795
src/superclaude/templates/documents/agent_template_analysis.md:796
src/superclaude/templates/documents/agent_template_analysis.md:800
src/superclaude/templates/documents/agent_template_analysis.md:801
src/superclaude/templates/documents/agent_template_analysis.md:804
src/superclaude/templates/documents/agent_template_analysis.md:805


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
