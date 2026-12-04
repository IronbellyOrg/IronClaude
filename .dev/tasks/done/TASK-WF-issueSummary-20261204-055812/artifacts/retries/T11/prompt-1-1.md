16019bdcdc846f0b626f802637e1451e685c3ca8
Review one task for spec compliance.

Task brief: T11 (Task 11: Rework the three workflow templates)

Edit `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (lines 722 to 728, 790, 804, 813, 905, 944), `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (lines 638, 739 to 745, 807, 821, 830, 1057, 1096) and `src/superclaude/templates/workflow/03_component_authoring_template.md` (line 94, the `if-qa`, `if-analyst` example). The gate tables list agent counts such as "2 rf-analyst + 2 rf-qa + 1 rf-qa-qualitative = 5 agents": when rf-analyst goes, keep each gate's total agent count and floor (5 intermediate, 6 output or final) true by re-assigning the analyst slots to rf-qa and rf-qa-qualitative and fixing the arithmetic in the same row and in the partitioning example, or, where the row cannot be made consistent, say so in the row text. Remove the sentences "No rf-analyst." and "rf-analyst agents replace some rf-qa/rf-qa-qualitative slots per I19" and the long line 638 mention by rewording as the rule requires. For `03_component_authoring_template.md` line 94, replace the `rf-analyst` example with another kept agent name that still illustrates the `if-` prefix rule.

Acceptance criteria: (AC ids below are T11.AC1, T11.AC2, ... in order)
- [T11.AC1] `git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/workflow` prints nothing, and every changed table row's agent counts add up to its stated total.
- [T11.AC2] `uv run pytest tests/skills tests/audit -q` passes (these tests read the workflow templates).
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 16019bdcdc846f0b626f802637e1451e685c3ca8
Diff against the start snapshot: 
diff --git a/src/superclaude/templates/workflow/01_mdtm_template_generic_task.md b/src/superclaude/templates/workflow/01_mdtm_template_generic_task.md
index fe508823c..69318f31d 100644
--- a/src/superclaude/templates/workflow/01_mdtm_template_generic_task.md
+++ b/src/superclaude/templates/workflow/01_mdtm_template_generic_task.md
@@ -719,13 +719,13 @@ I19. LENS-BASED QA MINIMUM AGENTS
 
    | Gate | Minimum Agents | Agent Types |
    |------|---------------|-------------|
-   | Research gate (Phase 3) | 5 | 2 rf-analyst (completeness + cross-validation) + 2 rf-qa (evidence-quality + gap-detection) + 1 rf-qa-qualitative (research-depth) |
-   | Synthesis gate (Phase 5) | 5 | 2 rf-analyst (synthesis-accuracy + source-tracing) + 2 rf-qa (structure + content-quality) + 1 rf-qa-qualitative (synthesis coherence) |
-   | Task-integrity gate | 5 | 2 rf-qa (B2-self-containment + phase-structure) + 2 rf-qa-qualitative (operational-correctness + qa-gate-sufficiency) + 1 rf-analyst (task-research-alignment) |
+   | Research gate (Phase 3) | 5 | 3 rf-qa (evidence-quality + gap-detection + cross-validation) + 2 rf-qa-qualitative (research-depth + completeness) |
+   | Synthesis gate (Phase 5) | 5 | 4 rf-qa (structure + content-quality + synthesis-accuracy + source-tracing) + 1 rf-qa-qualitative (synthesis coherence) |
+   | Task-integrity gate | 5 | 3 rf-qa (B2-self-containment + phase-structure + task-research-alignment) + 2 rf-qa-qualitative (operational-correctness + qa-gate-sufficiency) |
 
    **Note:** Intermediate gate lens names (e.g., gap-detection, research-depth, synthesis-accuracy) are task-specific and defined by the agent type breakdown in the table above, not drawn from the 8 standard lenses.
 
-   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files → 4 rf-analyst + 4 rf-qa + 2 rf-qa-qualitative = 10 agents at research gate).
+   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files → 6 rf-qa + 4 rf-qa-qualitative = 10 agents at research gate).
 
    rf-qa-qualitative at intermediate gates is mandatory. It catches the gap where research/synthesis is structurally complete but qualitatively shallow.
 
@@ -787,7 +787,7 @@ I22. QA INTENSITY LEVELS
    | Level | When to Use | Intermediate Gate Agents | Final Gate (M3) Agents | Fidelity Gate (M4) | Fix Cycles | Verification Agents |
    |-------|-------------|--------------------------|------------------------|---------------------|------------|---------------------|
    | **lite** | Quick/Lightweight tier, small outputs (<300 lines), basic tasks, user says "quick" or "light" | 2 (1 rf-qa + 1 rf-qa-qualitative) | 3 (1 structural + 1 content + 1 domain) | 1 agent (combined lenses) | 1 max per gate | 1 |
-   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (1 rf-analyst + 1 rf-qa + 1 rf-qa-qualitative) | 7 (3 structural + 3 content + 1 domain) | 2 agents | 2 max per gate | 2 |
+   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (2 rf-qa + 1 rf-qa-qualitative) | 7 (3 structural + 3 content + 1 domain) | 2 agents | 2 max per gate | 2 |
    | **full** | Deep/Heavyweight tier, large outputs (>1500 lines), critical docs, user says "thorough" | Per I19 tables (5+ intermediate, 6-12+ final) | Per I19 tables + all domain lenses | Per I21 (2-8 agents) | Per I16 (2 per gate) | 2 |
 
    **Default mapping (skills override in their tier section):**
@@ -801,7 +801,7 @@ I22. QA INTENSITY LEVELS
    - "standard" with no qualifier → standard research + standard QA (default mapping)
 
    **Lite intensity rules:**
-   - Intermediate gates: 1 rf-qa (combined evidence-quality + gap-detection) + 1 rf-qa-qualitative (combined research-depth + completeness). No rf-analyst.
+   - Intermediate gates: 1 rf-qa (combined evidence-quality + gap-detection) + 1 rf-qa-qualitative (combined research-depth + completeness).
    - Final gate: 1 rf-qa (combined structural lenses) + 1 rf-qa-qualitative (combined content lenses) + 1 domain lens agent (skill picks the highest-value domain lens). Total: 3 agents.
    - Fidelity gate (M4): 1 rf-qa agent with combined fidelity lenses (semantic-coverage + phantom-detection). Max 1 fix cycle.
    - Fix cycles: 1 max. After 1 fix cycle, HALT and escalate to the user with the open blocking findings; minor findings stay as notes.
@@ -810,7 +810,7 @@ I22. QA INTENSITY LEVELS
    - Double QA: DISABLED. If the task file contains skill-specific QA items AND /task would add phase-gate QA, only the skill-specific QA runs.
 
    **Standard intensity rules:**
-   - Intermediate gates: 1 rf-analyst (completeness) + 1 rf-qa (evidence-quality) + 1 rf-qa-qualitative (depth). Total: 3 agents.
+   - Intermediate gates: 2 rf-qa (completeness + evidence-quality) + 1 rf-qa-qualitative (depth). Total: 3 agents.
    - Final gate: 3 rf-qa structural (template-conformance, internal-consistency, evidence-quality) + 3 rf-qa-qualitative content (actionability, domain-accuracy, crossref-chain) + 1 domain lens (skill picks highest-value). Total: 7 agents.
    - Fidelity gate (M4): 2 agents (same as current minimum).
    - Fix cycles: 2 max per gate.
@@ -902,7 +902,7 @@ M2. PHASE-GATE APPLICABILITY
    | Research tasks | After research phase (research-gate), after synthesis phase (synthesis-gate), after assembly (report-validation) | Intermediate gates: 5 agents per I19. Assembly gate: M3 lens-based (6-12+ agents per I19) + M4 fidelity gate per I21 |
    | Document creation tasks | After content creation phase, before Post-Completion (document-type-specific gate) | M3 lens-based (6-12+ agents per I19) + M4 fidelity gate per I21 |
    | Code-modifying tasks | After implementation phase and before testing phase (if testing is separate), or after combined implement+test phase | M3 lens-based (minimum 6 agents per I19). Fidelity gate only if code was derived from spec documents |
-   | Task-building tasks | After research phase (research-gate), after task file creation (task-integrity) | Intermediate gates: 5 agents per I19. Task-integrity: minimum 5 agents (2 rf-qa + 2 rf-qa-qualitative + 1 rf-analyst) per I19 intermediate gate floor |
+   | Task-building tasks | After research phase (research-gate), after task file creation (task-integrity) | Intermediate gates: 5 agents per I19. Task-integrity: minimum 5 agents (3 rf-qa + 2 rf-qa-qualitative) per I19 intermediate gate floor |
 
    The orchestrator uses the task's scope and outputs to determine which gate types apply. When in doubt, include a gate — the cost of a false-positive gate (QA passes quickly) is far lower than the cost of a missed gate (bad outputs propagate).
 
@@ -941,7 +941,7 @@ M3. LENS-BASED QA SEQUENCE
 
    **Step 8 (Conditional Proceed):** If all verification agents return PASS, proceed to the next phase. If any return FAIL, repeat consolidation (Step 5), fix (Step 6), and verification (Step 7). Maximum cycles as specified in I16 for this gate type, then HALT and escalate to user. At lite intensity per I22: max 1 fix cycle; then HALT and escalate to the user with the open blocking findings; minor findings stay as notes.
 
-   **Intermediate Gate Adaptation:** For INTERMEDIATE gates (research-gate, synthesis-gate, task-integrity), Steps 2-3 adapt to the agent types specified in I19's intermediate gate table. rf-analyst agents replace some rf-qa/rf-qa-qualitative slots per I19. The total agent count floor (5 for intermediate, 6 for output/final) and serialized fix protocol (I20) remain the same.
+   **Intermediate Gate Adaptation:** For INTERMEDIATE gates (research-gate, synthesis-gate, task-integrity), Steps 2-3 adapt to the agent types specified in I19's intermediate gate table. The total agent count floor (5 for intermediate, 6 for output/final) and serialized fix protocol (I20) remain the same.
 
    **Partitioning for large documents (>3000 lines):** In addition to lens focus, each agent gets a section range assignment. This means the agent checks its lens quality dimension only within its assigned sections. The total minimum agent count remains per I19 — partitioning does not reduce agent count.
 
diff --git a/src/superclaude/templates/workflow/02_mdtm_template_complex_task.md b/src/superclaude/templates/workflow/02_mdtm_template_complex_task.md
index 75c9a95fc..31e31d54a 100644
--- a/src/superclaude/templates/workflow/02_mdtm_template_complex_task.md
+++ b/src/superclaude/templates/workflow/02_mdtm_template_complex_task.md
@@ -635,7 +635,7 @@ I14. ANTI-HALLUCINATION CONTROLS INTEGRATION
 I15. PHASE-GATE QA ENFORCEMENT
    Every task with 2+ execution phases MUST include at least one phase-gate QA checkpoint between the primary execution phase and any subsequent phase that depends on its outputs. The orchestrator MUST insert QA gate checklist items at these boundaries.
 
-   **PROHIBITION:** QA gates using only 1-2 agents are PROHIBITED. For FINAL DOCUMENT / ASSEMBLED OUTPUT QA gates, the absolute minimum is 6 agents (3 rf-qa with structural lenses + 3 rf-qa-qualitative with content lenses). For INTERMEDIATE gates (research-gate, synthesis-gate), the absolute minimum is 5 agents (2 rf-analyst + 2 rf-qa + 1 rf-qa-qualitative) — see I19 for gate-specific lens assignments and size-based scaling. Gates with fewer than these floors will be REJECTED during task file validation.
+   **PROHIBITION:** QA gates using only 1-2 agents are PROHIBITED. For FINAL DOCUMENT / ASSEMBLED OUTPUT QA gates, the absolute minimum is 6 agents (3 rf-qa with structural lenses + 3 rf-qa-qualitative with content lenses). For INTERMEDIATE gates (research-gate, synthesis-gate), the absolute minimum is 5 agents (3 rf-qa + 2 rf-qa-qualitative) — see I19 for gate-specific lens assignments and size-based scaling. Gates with fewer than these floors will be REJECTED during task file validation.
 
    A phase-gate QA checkpoint MUST follow the M3 (Lens-Based QA Sequence) composite pattern. For skills that consume source documents, the checkpoint MUST additionally include the M4 (Source Fidelity Gate) pattern after the lens-based QA completes. The full checkpoint consists of:
    1. An aggregation item that collects all outputs from the preceding phase (L6 pattern)
@@ -736,13 +736,13 @@ I19. LENS-BASED QA MINIMUM AGENTS
 
    | Gate | Minimum Agents | Agent Types |
    |------|---------------|-------------|
-   | Research gate (Phase 3) | 5 | 2 rf-analyst (completeness + cross-validation) + 2 rf-qa (evidence-quality + gap-detection) + 1 rf-qa-qualitative (research-depth) |
-   | Synthesis gate (Phase 5) | 5 | 2 rf-analyst (synthesis-accuracy + source-tracing) + 2 rf-qa (structure + content-quality) + 1 rf-qa-qualitative (synthesis coherence) |
-   | task-integrity (Phase 5.5) | 5 | 2 rf-qa (structure + evidence-quality) + 2 rf-qa-qualitative (actionability + domain-accuracy) + 1 rf-analyst (completeness) |
+   | Research gate (Phase 3) | 5 | 3 rf-qa (evidence-quality + gap-detection + cross-validation) + 2 rf-qa-qualitative (research-depth + completeness) |
+   | Synthesis gate (Phase 5) | 5 | 4 rf-qa (structure + content-quality + synthesis-accuracy + source-tracing) + 1 rf-qa-qualitative (synthesis coherence) |
+   | task-integrity (Phase 5.5) | 5 | 3 rf-qa (structure + evidence-quality + completeness) + 2 rf-qa-qualitative (actionability + domain-accuracy) |
 
    **Note:** The minimum agent counts above are per-lens-per-partition, not total across all partitions. Partitioning increases agent count.
 
-   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files -> 4 rf-analyst + 4 rf-qa + 2 rf-qa-qualitative = 10 agents at research gate).
+   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files -> 6 rf-qa + 4 rf-qa-qualitative = 10 agents at research gate).
 
    rf-qa-qualitative at intermediate gates is mandatory. It catches the gap where research/synthesis is structurally complete but qualitatively shallow.
 
@@ -804,7 +804,7 @@ I22. QA INTENSITY LEVELS
    | Level | When to Use | Intermediate Gate Agents | Final Gate (M3) Agents | Fidelity Gate (M4) | Fix Cycles | Verification Agents |
    |-------|-------------|--------------------------|------------------------|---------------------|------------|---------------------|
    | **lite** | Quick/Lightweight tier, small outputs (<300 lines), basic tasks, user says "quick" or "light" | 2 (1 rf-qa + 1 rf-qa-qualitative) | 3 (1 structural + 1 content + 1 domain) | 1 agent (combined lenses) | 1 max per gate | 1 |
-   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (1 rf-analyst + 1 rf-qa + 1 rf-qa-qualitative) | 7 (3 structural + 3 content + 1 domain) | 2 agents | 2 max per gate | 2 |
+   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (2 rf-qa + 1 rf-qa-qualitative) | 7 (3 structural + 3 content + 1 domain) | 2 agents | 2 max per gate | 2 |
    | **full** | Deep/Heavyweight tier, large outputs (>1500 lines), critical docs, user says "thorough" | Per I19 tables (5+ intermediate, 6-12+ final) | Per I19 tables + all domain lenses | Per I21 (2-8 agents) | Per I16 (2 per gate) | 2 |
 
    **Default mapping (skills override in their tier section):**
@@ -818,7 +818,7 @@ I22. QA INTENSITY LEVELS
    - "standard" with no qualifier → standard research + standard QA (default mapping)
 
    **Lite intensity rules:**
-   - Intermediate gates: 1 rf-qa (combined evidence-quality + gap-detection) + 1 rf-qa-qualitative (combined research-depth + completeness). No rf-analyst.
+   - Intermediate gates: 1 rf-qa (combined evidence-quality + gap-detection) + 1 rf-qa-qualitative (combined research-depth + completeness).
    - Final gate: 1 rf-qa (combined structural lenses) + 1 rf-qa-qualitative (combined content lenses) + 1 domain lens agent (skill picks the highest-value domain lens). Total: 3 agents.
    - Fidelity gate (M4): 1 rf-qa agent with combined fidelity lenses (semantic-coverage + phantom-detection). Max 1 fix cycle.
    - Fix cycles: 1 max. After 1 fix cycle, HALT and escalate to the user with the open blocking findings; minor findings stay as notes.
@@ -827,7 +827,7 @@ I22. QA INTENSITY LEVELS
    - Double QA: DISABLED. If the task file contains skill-specific QA items AND /task would add phase-gate QA, only the skill-specific QA runs.
 
    **Standard intensity rules:**
-   - Intermediate gates: 1 rf-analyst (completeness) + 1 rf-qa (evidence-quality) + 1 rf-qa-qualitative (depth). Total: 3 agents.
+   - Intermediate gates: 2 rf-qa (completeness + evidence-quality) + 1 rf-qa-qualitative (depth). Total: 3 agents.
    - Final gate: 3 rf-qa structural (template-conformance, internal-consistency, evidence-quality) + 3 rf-qa-qualitative content (actionability, domain-accuracy, crossref-chain) + 1 domain lens (skill picks highest-value). Total: 7 agents.
    - Fidelity gate (M4): 2 agents (same as current minimum).
    - Fix cycles: 2 max per gate.
@@ -1054,7 +1054,7 @@ M2. PHASE-GATE APPLICABILITY
    | Research tasks | After research phase (research-gate), after synthesis phase (synthesis-gate), after assembly (report-validation) | Intermediate gates: 5 agents per I19. Assembly gate: M3 lens-based (6-12+ agents per I19) + M4 fidelity gate per I21 |
    | Document creation tasks | After content creation phase, before Post-Completion (document-type-specific gate) | M3 lens-based (6-12+ agents per I19) + M4 fidelity gate per I21 |
    | Code-modifying tasks | After implementation phase and before testing phase (if testing is separate), or after combined implement+test phase | M3 lens-based (minimum 6 agents per I19). Fidelity gate only if code was derived from spec documents |
-   | Task-building tasks | After research phase (research-gate), after task file creation (task-integrity) | Intermediate gates: 5 agents per I19. Task-integrity: minimum 5 agents (2 rf-qa + 2 rf-qa-qualitative + 1 rf-analyst) per I19 intermediate gate floor |
+   | Task-building tasks | After research phase (research-gate), after task file creation (task-integrity) | Intermediate gates: 5 agents per I19. Task-integrity: minimum 5 agents (3 rf-qa + 2 rf-qa-qualitative) per I19 intermediate gate floor |
 
    The orchestrator uses the task's scope and outputs to determine which gate types apply. When in doubt, include a gate — the cost of a false-positive gate (QA passes quickly) is far lower than the cost of a missed gate (bad outputs propagate).
 
@@ -1093,7 +1093,7 @@ M3. LENS-BASED QA SEQUENCE
 
    **Step 8 (Conditional Proceed — L5 pattern):** IF both verification agents report PASS, proceed. IF either reports FAIL, repeat Steps 5-7 (consolidate new + remaining findings, fix, verify). Maximum cycles per I16 gate-type table (2 for every gate) (per I16). After 2 fix cycles (3 reviews), HALT and escalate to the user with the open blocking findings. At lite intensity per I22: max 1 fix cycle; then HALT and escalate to the user with the open blocking findings; minor findings stay as notes.
 
-   **Intermediate Gate Adaptation:** For INTERMEDIATE gates (research-gate, synthesis-gate, task-integrity), Steps 2-3 adapt to the agent types specified in I19's intermediate gate table. rf-analyst agents replace some rf-qa/rf-qa-qualitative slots per I19. The total agent count floor (5 for intermediate, 6 for output/final) and serialized fix protocol (I20) remain the same.
+   **Intermediate Gate Adaptation:** For INTERMEDIATE gates (research-gate, synthesis-gate, task-integrity), Steps 2-3 adapt to the agent types specified in I19's intermediate gate table. The total agent count floor (5 for intermediate, 6 for output/final) and serialized fix protocol (I20) remain the same.
 
    **Partitioning for large documents (>3000 lines):** Partitioning applies WITHIN a single lens, not ACROSS lenses. Each lens still requires full-document coverage. For a 3500-line document with 4 structural lens agents: the template-conformance lens might be split across 2 agents (Agent 1a covers sections 1-7, Agent 1b covers sections 8-14), while internal-consistency is split across 2 agents (Agent 2a covers sections 1-7, Agent 2b covers sections 8-14). Partitioning INCREASES agent count; it does not reassign lenses. The minimum agent counts in I19 are per-lens-per-partition, not total across all partitions.
 
diff --git a/src/superclaude/templates/workflow/03_component_authoring_template.md b/src/superclaude/templates/workflow/03_component_authoring_template.md
index ac7e5f3c9..aa281bd03 100644
--- a/src/superclaude/templates/workflow/03_component_authoring_template.md
+++ b/src/superclaude/templates/workflow/03_component_authoring_template.md
@@ -91,7 +91,7 @@ H. CONSISTENCY (gate rider R2).
 I. IRONFLOW NAMING (born-at-build; CHANGE-SPEC-ironflow-rename-20260624.md section 3).
    Every component you author is born IronFlow. In the OUTPUT component file:
    - reference agents as `if-<agent>` (never `rf-<agent>`): e.g. consumers/depends_on
-     list `if-qa`, `if-analyst`, not `rf-qa`, `rf-analyst`;
+     list `if-qa`, `if-qa-qualitative`, not `rf-qa`, `rf-qa-qualitative`;
    - reference skills/commands as `/if:<skill>` (never `/rf:*` or `/sc:*`);
    - write the prose brand as "IronFlow" (never "RF-harness"/"Rigorflow"/"superclaude");
    - write plugin self-paths as `ironflow/` (never `rf-harness/`).
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t11-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t11-test.log
new file mode 100644
index 000000000..edd966243
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261204-055812/artifacts/t11-test.log
@@ -0,0 +1,23 @@
+== T11.AC1: git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/workflow
+grep exit code 1 (1 = no match)
+== case-insensitive probe: git grep -n -i -e rf-analyst -e rf-assembler -e rf-task-researcher -e rf_analyst -e rf_assembler -e if-analyst -- src/superclaude/templates/workflow
+grep exit code 1 (1 = no match)
+== other 'analyst' words left in the workflow templates
+== changed gate rows and their sums
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:656:   | task-integrity | 2 | HALT and escalate to the user with the open blocking findings; minor findings stay as notes |
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:722:   | Research gate (Phase 3) | 5 | 3 rf-qa (evidence-quality + gap-detection + cross-validation) + 2 rf-qa-qualitative (research-depth + completeness) |
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:723:   | Synthesis gate (Phase 5) | 5 | 4 rf-qa (structure + content-quality + synthesis-accuracy + source-tracing) + 1 rf-qa-qualitative (synthesis coherence) |
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:724:   | Task-integrity gate | 5 | 3 rf-qa (B2-self-containment + phase-structure + task-research-alignment) + 2 rf-qa-qualitative (operational-correctness + qa-gate-sufficiency) |
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:669:   | task-integrity | 2 | HALT and escalate to the user with the open blocking findings; minor findings stay as notes |
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:739:   | Research gate (Phase 3) | 5 | 3 rf-qa (evidence-quality + gap-detection + cross-validation) + 2 rf-qa-qualitative (research-depth + completeness) |
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:740:   | Synthesis gate (Phase 5) | 5 | 4 rf-qa (structure + content-quality + synthesis-accuracy + source-tracing) + 1 rf-qa-qualitative (synthesis coherence) |
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:741:   | task-integrity (Phase 5.5) | 5 | 3 rf-qa (structure + evidence-quality + completeness) + 2 rf-qa-qualitative (actionability + domain-accuracy) |
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:728:   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files → 6 rf-qa + 4 rf-qa-qualitative = 10 agents at research gate).
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:745:   Partitioning applies on top: if research files >6, each agent type gets partitioned (e.g., 10 research files -> 6 rf-qa + 4 rf-qa-qualitative = 10 agents at research gate).
+src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:790:   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (2 rf-qa + 1 rf-qa-qualitative) | 7 (3 struct
+src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:807:   | **standard** | Standard tier, medium outputs (300-1500 lines), most tasks | 3 (2 rf-qa + 1 rf-qa-qualitative) | 7 (3 struct
+arithmetic: research 3+2=5, synthesis 4+1=5, task-integrity 3+2=5, partitioned research 2x(3+2)=6+4=10, standard level 2+1=3
+== T11.AC2: uv run pytest tests/skills tests/audit -q
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+====== 5813 passed, 2 skipped, 2 xfailed, 2 warnings in 320.78s (0:05:20) ======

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
