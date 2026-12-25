**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 14 of 17. The auggie pass did not run.**

### primitives L66. Supplemental document checklist depends on files from one specific product that other projects do not have
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:103` (docs)
- Evidence:
```markdown
**Reference existing docs**: Look at similar supplemental docs (like `user-activation.md`) to see patterns and quality standards.
```
- Why: This file is installed into ~/.claude/templates/ for use in any project, but its steps require reading and editing `Docs_product/DOCUMENTATION_CONTENT_SPEC.md`, `Docs_product/FILE_INVENTORY_STATUS.md` and `user-activation.md` (lines 8, 21, 90, 91, 96), and the final review step at line 96 passes or fails against `user-activation.md`. None of these files exist in this repository, so in any project other than the original GFxAI one the first step and the review step cannot be done. The template it points to also carries the fixed id prefix `GFXAI-`.
- Fix: Replace the product-specific paths with placeholders the user fills in, or move this checklist out of the installed templates.
- Orchestrator check: supplemental-doc-creation-checklist.md:8, 21, 90, 91, 96 and 103 require 'Docs_product/DOCUMENTATION_CONTENT_SPEC.md', 'Docs_product/FILE_INVENTORY_STATUS.md' and 'user-activation.md'; there is no Docs_product folder in the repository, and supplemental_doc_template.md:2 fixes the id as 'GFXAI-[TOPIC-NAME]'. src/superclaude/cli/install_templates.py copies the whole templates folder to ~/.claude/templates/.

### primitives L67. The 27 report templates are listed with users and storage paths that do not exist, and nothing in the product reads them
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/modularization-template-review/INDEX.md:11` (dead-code)
- Evidence:
```markdown
| `analyst-completeness_report_template.md` | Analyst Completeness | task-builder | `.claude/templates/reports/analyst-completeness_report_template.md` |
```
- Why: A search of src/superclaude, plugins and scripts for the template file names finds no reference outside this folder, so no command, skill, agent or program uses any of the 27 files. The index names their users as the skills task and task-builder, which roadmap_template.md line 42 says were removed in 6.1.0 and which are in the retired list (src/superclaude/cli/install_retired_data.py:95 and 98). The Storage column points to `.claude/templates/reports/`, a folder the index itself says was removed (lines 5 and 42), and line 7 points to `evals/engine/suites/`, which is not in this repository. Each template's header still says 'status: confirmed' for these users.
- Fix: Either wire these templates into the QA agents that write the reports (rf-qa, rf-qa-qualitative) and fix the index, or remove the folder from the installed templates.
- Orchestrator check: A search of src/superclaude outside templates and examples, plus plugins and scripts, finds no reference to the 27 file names or the folder; tests name them only as an install list (tests/unit/test_cli_install.py:306-318) and a fixture list. INDEX.md:11-37 names task and task-builder as users, both retired (install_retired_data.py:95 and 98; roadmap_template.md:42); 'evals/engine/suites' does not exist. Note that INDEX.md:42 already admits the wrong Storage column and rows 18 and 35 already say 'none'.

### primitives L68. QA lens report template cites a skill file that does not exist and outdated line numbers in rf-qa.md
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md:25` (docs)
- Evidence:
```markdown
description: "QA Report output format (409-448) and Confidence Gate Protocol (471-521), source of the mandatory confidence-gate section"
```
- Why: In src/superclaude/agents/rf-qa.md the output format is now at lines 424-463 and the Confidence Gate Protocol starts at line 486, so the ranges here and at lines 101 and 190 point at other text. Line 22 names `.claude/skills/task/SKILL.md` as the canonical shape, but there is no task skill in src/superclaude/skills (the skill is sc-task-protocol and has no such block). The template calls its Confidence Gate section mandatory while the output format in rf-qa.md (lines 424-463) has no such section, so the template and the agent it says it matches disagree on the report layout.
- Fix: Refer to rf-qa.md by section heading, drop the reference to the removed skill, and make the agent's output format and this template agree on the Confidence Gate section.
- Orchestrator check: qa-lens_report_template.md:25, 101 and 190 cite rf-qa.md 409-448 and 471-521; in src/superclaude/agents/rf-qa.md the output format is at 424-463 and the Confidence Gate Protocol starts at 486. Line 22 cites '.claude/skills/task/SKILL.md', but there is no skills/task folder and the phrase 'Standard QA Report Output Format' occurs nowhere else in src/superclaude. The template's mandatory Confidence Gate section (188-192) is absent from rf-qa.md's output format.

### primitives L69. Examples marked CORRECT in template 01 break the template's own forbidden-pattern rules
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:320` (docs)
- Evidence:
```markdown
- [ ] Verify all 4 directories were created successfully
```
- Why: Lines 194-195 forbid separate verification items and overly granular items, and name 'create directory alone' as the example. The block headed CORRECT PATTERN at lines 313-321 consists of four bare 'Create directory' items followed by a separate 'Verify' item, and the second CORRECT block (lines 325-338) uses bare 'Verify X exists' items. Section E1 also says 'NO nested checkboxes' while E2 line 311 says indented checklists are allowed. A task builder cannot follow both sets of text.
- Fix: Rewrite the E2 and E4 examples as self-contained items that follow section B, and settle whether indented checklists are allowed.
- Orchestrator check: 01_mdtm_template_generic_task.md:194-195 forbid separate verification items and 'create directory' alone, yet the block headed CORRECT PATTERN at 313-321 is four bare 'Create ... directory' items plus 'Verify all 4 directories were created successfully', and 325-338 uses bare 'Verify X exists' items. Line 293 says no nested checkboxes while line 311 allows indented checklists without a parent.

### primitives L70. Task templates tell agents to set a status value that is not in their own list of allowed status values
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:463` (correctness)
- Evidence:
```markdown
- If Blocked: Update status to "⚪ Blocked" and blocker_reason
```
- Why: The frontmatter comment at line 6 of the same file lists the allowed values as "🔴 Blocked" and "⚪ Cancelled"; there is no "⚪ Blocked". The wrong value is repeated at lines 851 and 1067, and line 1067 is in the part that is copied into every generated task file, so a blocked task is written with a status that mixes the Cancelled marker with the word Blocked. Anything that filters tasks by the documented status strings will miss these tasks or read them as cancelled. The same wrong value is in the other three task templates.
- Fix: Replace "⚪ Blocked" with "🔴 Blocked" in all four task templates (and align the supplemental checklist, which uses a third set of markers).
- Orchestrator check: src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:6 lists '🔴 Blocked' and '⚪ Cancelled', while lines 463, 851 and 1067 (1067 is after the Part 1 comment closes at 1008, so it is copied into task files) say '⚪ Blocked'; template 02 has the same at 6 vs 467/1232. Lowered: a search of the Python code finds nothing that filters on these strings, the gfdoc and 99 templates have no allowed-values list to contradict, and the rule files themselves use '⚪ Blocked' (rules/core/file_conventions.md:668, ib_agent_core.md:652), so this is a documentation contradiction, not a proven misread.

### primitives L71. The instruction block of templates 01 and 02 is closed early by comment end markers inside it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:554` (docs)
- Evidence:
```markdown
- **Opening marker:** `<!-- DYNAMIC:START:[section-name] -->`
```
- Why: Part 1 of the template is one HTML comment that opens at line 63 and is meant to close at line 1008, and the file says none of Part 1 appears in the output task file. HTML comments do not nest, so the first `-->` inside it (line 458, then 554, 555, 562, 564) ends the comment. Any tool or agent that removes Part 1 by stripping the comment, and any Markdown viewer, leaves about 550 lines of builder instructions in the visible body. Template 02 has the same fault at lines 559-570 and 705. The component template avoids it on purpose (its lines 197-199 say the markers are shown without angle brackets to avoid nesting).
- Fix: Write the example markers inside Part 1 without the angle brackets, as the component template does, or move the examples outside the comment.
- Orchestrator check: In 01_mdtm_template_generic_task.md the comment opens at line 63 and its intended close is line 1008, but lines 458, 554, 555, 562 and 564 each contain '-->' inside it; template 02 has the same at 559, 560, 567, 570 and 705 (comment 63 to 1159). 03_component_authoring_template.md:197-199 states it avoids this on purpose. No tool in the repository was shown to strip the comment, so the effect is on rendering only.

### primitives L72. Template 01 names a rule file that does not exist under that spelling
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:622` (docs)
- Evidence:
```markdown
- Every task MUST reference the anti-hallucination requirements from `anti-hallucination_task_completion_rules.md`
```
- Why: The real file is src/superclaude/rules/core/anti_hallucination_task_completion_rules.md, with an underscore after 'anti'. Line 470 of the same template spells it correctly, and template 02 line 624 gives the correct full path. A task that copies the name from line 622 points its worker at a file that cannot be found.
- Fix: Use `~/.claude/rules/core/anti_hallucination_task_completion_rules.md`, as template 02 does.
- Orchestrator check: 01_mdtm_template_generic_task.md:622 writes 'anti-hallucination_task_completion_rules.md' with a hyphen; the only file on disk is src/superclaude/rules/core/anti_hallucination_task_completion_rules.md, line 470 of the same template spells it with the underscore, and 02_mdtm_template_complex_task.md:624 gives the correct full path.

### primitives L73. Template 01 forbids workers from ever adding checklist items and also allows it
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:873` (docs)
- Evidence:
```markdown
ALL items that need processing during task setup. The worker agent MUST NEVER dynamically
```
- Why: Section K2 says the worker must never add checklist items. Rule F4 item 4 (line 458) and section I6 (lines 552-571) say that in a dynamic task the worker may add items between the dynamic markers, and the fill-in part ships such a region (lines 1176-1179). A builder following K2 and a worker following I6 reach opposite conclusions about the same task file.
- Fix: Limit the K2 sentence to static tasks, or add 'except inside dynamic marker regions (see I6)'.
- Orchestrator check: 01_mdtm_template_generic_task.md:873-874 says the worker 'MUST NEVER dynamically add checklist items' with no exception, while line 458 and lines 552-571 allow adding items inside dynamic marker regions and lines 1176-1179 ship such a region. Template 02 line 890 repeats the sentence.

### primitives L74. Generated task files point to a Phase 1 Step 1.4 that the template does not contain
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:1044` (docs)
- Evidence:
```markdown
<!-- ORCHESTRATOR: Add all previous stage outputs that this task depends on. These will be read in Phase 1, Step 1.4. -->
```
- Why: Lines 268, 285, 1037 and 1044 say the checklist items that read earlier outputs are in Phase 1, Steps 1.2 to 1.4. Phase 1 of the fill-in part has only Step 1.1 (line 1145), and the note at lines 1136-1140 forbids separate context-reading items. Line 1037 is body text that stays in every generated task file, so each task tells its reader that a step exists which was never written. Template 02 has the same text (lines 1188, 1195) with only Steps 1.1 and 1.2.
- Fix: Remove the Step 1.2 to 1.4 references, or say that earlier outputs are read inside the items that use them.
- Orchestrator check: 01_mdtm_template_generic_task.md:268, 285, 1037 and 1044 point to Phase 1 Steps 1.2 to 1.4, but the fill-in Phase 1 has only Step 1.1 (line 1145) and lines 1136-1140 forbid separate context-reading items; line 1037 is body text kept in every task. Template 02 lines 1188 and 1195 name Step 1.4 with only Steps 1.1 (1326) and 1.2 (1329). A wrong pointer in documentation, so low.

### primitives L75. Templates 01 and 02 define two different marker formats for the same dynamic-items feature
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:559` (api-contract)
- Evidence:
```markdown
- **Start marker:** `<!-- DYNAMIC CONTENT START: [purpose] -->`
```
- Why: Template 02 says it extends template 01 (line 78), but template 01 defines the markers as `<!-- DYNAMIC:START:[section-name] -->` and `<!-- DYNAMIC:END:[section-name] -->` (lines 554-555) and uses that form in its fill-in part (lines 1177-1179). A worker told by one template to add items only inside its marker form will not recognise the regions in a task built from the other template. Template 02 also drops template 01's rules that markers must be unique and must not be edited.
- Fix: Pick one marker format, use it in both templates, and copy the marker rules from template 01 into template 02.
- Orchestrator check: 02_mdtm_template_complex_task.md:559-570 defines '<!-- DYNAMIC CONTENT START: [purpose] -->' while 01_mdtm_template_generic_task.md:554-555 and 1177-1179 use '<!-- DYNAMIC:START:[name] -->', and 02 line 78 says it extends template 01. Lowered: workers read the generated task file, not the template, and 02 line 572 does keep a rule that workers only fill markers the orchestrator defined; only the uniqueness rule is really dropped.

### primitives L76. Template 02 uses two different base folders for the same hand-off files
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:1374` (docs)
- Evidence:
```markdown
- [ ] [AGGREGATION ITEM — L6 pattern. Collect all Phase 2 outputs into a summary file at `${TASK_DIR}phase-outputs/reports/phase-2-output-summary.md`. Use Glob to discover output files dynamically.]
```
- Why: The hand-off convention in the same file (line 1216) and Step 1.2 (line 1329) fix the folder as `.dev/tasks/TASK-NAME/phase-outputs/`, while this quality-gate item and all QA report paths use `${TASK_DIR}`. Nothing in the template says the two are the same place, and tasks in this repository live under `.dev/tasks/to-do/<id>/`, not `.dev/tasks/<name>/`. A later item that reads the summary by the other path will not find it.
- Fix: Use `${TASK_DIR}phase-outputs/` everywhere in template 02.
- Orchestrator check: 02_mdtm_template_complex_task.md:914, 1216 and 1330 fix the folder as '.dev/tasks/TASK-NAME/phase-outputs/', while line 1374 writes to '${TASK_DIR}phase-outputs/reports/'; a search of the file finds no line that defines TASK_DIR or ties it to the other path. The claim that a later item fails to find the file is conditional on a builder mixing the two, which the template allows but does not force.

### primitives L77. Component authoring template depends on a registry, an index and plan files that are not in this repository
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/03_component_authoring_template.md:181` (docs)
- Evidence:
```markdown
registry: "ironflow/registry/registry.json"
```
- Why: The template's mandatory step J (lines 106-124) says to append an entry to `ironflow/registry/registry.json` and regenerate two views beside it; there is no `ironflow/` folder and no `components/` folder in this repository. Its stated authoritative source, `.dev/plans/RATIFICATION-component-template-20260610.md` (line 20), is also absent, and its listed users (skill-creator, agent-creator) are not in src/superclaude. Step I further orders that outputs never use `/sc:` names or the word 'superclaude', which contradicts the product this template is installed with. An agent given this template here cannot complete its required steps.
- Fix: Remove this template from the installed set, or rewrite steps I and J for this repository.
- Orchestrator check: 03_component_authoring_template.md:181 and step J (106-124) require 'ironflow/registry/registry.json'; no 'ironflow' or 'components' folder exists, '.dev/plans/' holds no RATIFICATION file (line 20), and skill-creator and agent-creator (lines 13-14) are not skills or agents in src/superclaude. Step I (91-104) bans '/sc:' names and the word 'superclaude' in output, with '/sc:reflect' as its one stated exception.

### primitives L78. Four planning templates are written for a command and agents that were retired
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/templates/workflow/03_project_plan_template.md:4` (dead-code)
- Evidence:
```markdown
> Created and maintained by the team lead throughout the `/rf:project` lifecycle.
```
- Why: There is no `/rf:project` command in src/superclaude/commands, and the team lead, builder and executor agents the project plan lists (lines 88-92) are in the retired list (src/superclaude/cli/install_retired_data.py:39-42). Templates 04, 05 and 06 carry the same `/rf:project` line (each at line 4), and no command, skill or agent refers to any of the four files. They are installed to every user and describe a pipeline that cannot be run.
- Fix: Remove templates 03 (project plan), 04, 05 and 06 from the installed set, or reword them for /sc:workflow.
- Orchestrator check: 03_project_plan_template.md:4 and line 4 of templates 04, 05 and 06 name the '/rf:project' pipeline; src/superclaude/commands has no such command and a search of src/superclaude outside templates finds no reference to any of the four files (tests/commands/test_workflow_command.py:73 asserts the workflow skill does not name template 03). The roster at lines 88-90 lists researcher, builder and executor, whose agents are in the retired list (install_retired_data.py:39-42).

### primitives N1. spec-panel-stoprule states a wrong line count for its base file
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/spec-panel-stoprule.md:18` (docs)
- Evidence:
```markdown
Under `--unattended` this command runs as a worker and applies the `## Unattended mode` section below; its base is the 472-line Arm B `spec-panel.md`.
```
- Why: spec-panel.md is 488 lines today, so the count is stale and the two files have drifted from the stated base.
- Fix: Drop the line count.
- Orchestrator check: src/superclaude/commands/spec-panel-stoprule.md:18 says its base is 'the 472-line Arm B spec-panel.md'; src/superclaude/commands/spec-panel.md has 488 lines today. The number may describe the file as it was when the copy was made, so only the staleness is established.

### primitives N2. One placeholder in the release spec template is written with a space, unlike all the others
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/examples/release-spec-template.md:142` (style)
- Evidence:
```markdown
{{SC_PLACEHOLDER: data_model_code}}
```
- Why: Every other placeholder has the form `{{SC_PLACEHOLDER:name}}` with no space. The file's own check (line 16) still catches it, but a stricter pattern that expects a name right after the colon would not.
- Fix: Remove the space.
- Orchestrator check: examples/release-spec-template.md:142 reads '{{SC_PLACEHOLDER: data_model_code}}' with a space (the installed copy has the same at line 140); the check at line 16 searches for '{{SC_PLACEHOLDER:' and still matches it.

### primitives N3. Skill name in frontmatter is a display title, not the folder name
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/confidence-check/SKILL.md:2` (naming)
- Evidence:
```markdown
name: Confidence Check
```
- Why: Every other skill in this chunk uses a machine name (ccsession-tag, sc-bare-review, sc:adversarial-protocol). This one uses 'Confidence Check', with a space and capitals, which does not match its folder confidence-check and is not a name a Skill call can pass reliably.
- Fix: Set name to confidence-check.
- Orchestrator check: src/superclaude/skills/confidence-check/SKILL.md:2 reads 'name: Confidence Check', the only skill name in the tree with a space and capitals (all others are ccsession-tag, sc-..., or sc:...-protocol). The claim that a Skill call cannot pass this name reliably is not established by anything in the repository, and the sc: names do not equal their folder names either, so only the inconsistency is confirmed.

### primitives N4. Leftover build placeholder tells the agent Mode B generation is not wired yet
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:643` (docs)
- Evidence:
```markdown
action: "Placeholder — variant generation handled in Phase 6 (T06.02)"
```
- Why: The loading section still carries a stub that describes Mode B as a placeholder wired in a later phase, while the real rules are at line 2175. The same file also keeps an integration pattern for a roadmap command that is not in src/superclaude/commands (line 2096).
- Fix: Replace the stub with a pointer to the Mode B Variant Generation section and remove the roadmap integration block.
- Orchestrator check: SKILL.md:642-649 still reads 'Placeholder, variant generation handled in Phase 6 (T06.02)' and 'wired in Phase 6', while the real Mode B rules start at 2175-2187. The sc_roadmap_v2 integration block is at 2096-2113 and no roadmap command file exists under src/superclaude/commands (glob for roadmap* returned nothing).

### primitives N5. Wave 1 exit check expects input files in a folder the steps never write to
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:148` (docs)
- Evidence:
```markdown
**Exit criteria**: `diff.patch` (if applicable), `files.txt`, and `metadata.json` saved under `<output-dir>/inputs/`. Chunking strategy decided. Codegraph run state recorded.
```
- Why: Step 1 of the same wave writes the diff to <output-dir>/diff.patch (line 129), and no step names files.txt or metadata.json. An agent that checks the exit criteria literally finds nothing under inputs/.
- Fix: Use one location in the steps and the exit criteria, and name the two files in the steps that produce them.
- Orchestrator check: SKILL.md:148 expects diff.patch, files.txt and metadata.json under <output-dir>/inputs/, but step 1 at 129-130 writes <output-dir>/diff.patch, and a search of the skill folder finds files.txt and metadata.json only on line 148. Small overstatement: inputs/ is not empty in diff and PR modes, because step 8 at line 144 writes the impact output to <output-dir>/inputs/impact.

### primitives N6. Typo in the swarm wizard's first step
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md:70` (style)
- Evidence:
```markdown
the user swarm isn't installed/!reachable from here (see Error Handling).
```
- Why: A stray exclamation mark sits inside the phrase installed/reachable. It is only a reading stumble.
- Fix: Write installed or reachable.
- Orchestrator check: sc-swarm-wizard-protocol/SKILL.md:70 reads 'the user swarm isn't installed/!reachable from here', with a stray exclamation mark.

### primitives: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **Known contract gaps are recorded in the routing guide instead of fixed in the command files** (docs, reviewer grade medium): HOW-WE-WORK.md section 3.14 (about lines 241 to 250) and line 406 list defects of installed commands (the task skill-first conflict, the absent validate-tests default suite) as notes. An agent that runs the command reads only the command file and never sees the note. The guide also says cleanup's preview control is example-only (line 163) while cleanup.md now documents --preview. Fix: Fix each gap in its command file and delete the note. Files: `src/superclaude/core/HOW-WE-WORK.md`, `src/superclaude/commands/task.md`, `src/superclaude/commands/validate-tests.md`, `src/superclaude/commands/cleanup.md`
- **Relative or checkout-only paths in installed primitives** (layering, reviewer grade low): Several files name another file by a bare or relative path that resolves only in this checkout: issue.md line 16 cites sc-issue-launch-level-hook.md, which lives only under docs/designs; brainstorm.md and reflect.md frontmatter point at .dev/eval-workspaces; the two eval agents read and write src/superclaude/cli/eval, which is package code and exists only in this repository. Fix: Use installed paths, or say plainly in the file that the primitive works only inside the IronClaude checkout. Files: `src/superclaude/commands/validate-tests.md`, `src/superclaude/agents/audit-consolidator.md`, `src/superclaude/commands/issue.md`, `src/superclaude/commands/brainstorm.md`, `src/superclaude/commands/reflect.md`, `src/superclaude/agents/eval-docs-loader.md`, `src/superclaude/agents/eval-suite-author.md`
- **Flags used in the body but missing from the options list, and a very broad allowed-tools grant** (api-contract, reviewer grade low): troubleshoot.md line 177 uses --diagnosability-handoff, which its options table does not list (the skill does define it); spec-panel uses --downstream roadmap without listing it. worktrees.md line 10 grants allowed-tools: Bash with no pattern for a command that removes worktrees, where graph.md narrows its grant to exact patterns. Fix: List every accepted flag in the options table, and narrow the Bash grant of worktrees.md to the commands it runs. Files: `src/superclaude/commands/troubleshoot.md`, `src/superclaude/commands/spec-panel.md`, `src/superclaude/commands/worktrees.md`
- **Model preference prose disagrees with the model line in agent frontmatter** (docs, reviewer grade nit): eval-docs-loader and eval-run-reporter say Sonnet is sufficient while the frontmatter pins claude-gw-tier1b; merge-executor asks for opus or sonnet while it inherits the session model. Also the name field is prefixed sc: in agent.md and recommend.md and bare in the other commands. Fix: Delete the Model Preference sections or make them repeat the frontmatter. Files: `src/superclaude/agents/eval-docs-loader.md`, `src/superclaude/agents/eval-run-reporter.md`, `src/superclaude/agents/merge-executor.md`
- **The rules folder is an older framework (Rigorflow) that was renamed in place and no longer matches what is shipped** (docs, reviewer grade medium): Six of the installed rule files depend on a workflow script, helper scripts, two hooks, an rf command group and a set of worker and QA agents that are in no folder of the repository. The files are installed to ~/.claude/rules and are read on demand by the task templates and the spec-panel and workflow skills, so the missing pieces are reached in normal use. The individual findings above are symptoms of this one cause. Fix: Decide per file whether it is still a rule of this product; rewrite the kept ones against the commands and paths that exist and retire the rest through the installer's retired-files list. Files: `src/superclaude/rules/core/ib_agent_core.md`, `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md`, `src/superclaude/rules/core/quality_gates.md`, `src/superclaude/rules/core/anti_sycophancy.md`, `src/superclaude/rules/contextual/context_embedding.md`, `src/superclaude/rules/prompts/agent_library.md`
- **The modes folder is shipped in the package but no installer copies it** (dead-code, reviewer grade low): No file under src/superclaude/cli/install_*.py and no Makefile target names the modes folder, so the seven mode files never reach ~/.claude. Their content has also drifted: MODE_Orchestration.md lines 23-28 route work to a Magic server and a MultiEdit tool that the MCP installer and the tool list do not offer, and MODE_DeepResearch.md says it activates an agent automatically, which nothing implements. Fix: Either install the folder and bring the files up to date, or remove it from the package. Files: `src/superclaude/modes/MODE_Brainstorming.md`, `src/superclaude/modes/MODE_Business_Panel.md`, `src/superclaude/modes/MODE_DeepResearch.md`, `src/superclaude/modes/MODE_Introspection.md`, `src/superclaude/modes/MODE_Orchestration.md`, `src/superclaude/modes/MODE_Task_Management.md`, `src/superclaude/modes/MODE_Token_Efficiency.md`
- **One review-severity paragraph is hand-copied into eleven files and has already drifted from its source** (anti-pattern, reviewer grade low): The stale cap of 2 fix cycles sentence is present in every copy while the contract and the workflow skill say 3. The output style itself says content must be authored once in one governing source (pragmatic.md line 338). Fix: Keep the paragraph in one file and have the others point to it, or generate the copies and test them for equality. Files: `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/agents/rf-qa.md`, `src/superclaude/agents/rf-qa-qualitative.md`, `src/superclaude/agents/reflect-reviewer.md`, `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md`, `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md`, `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md`, `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md`
- **Reflect promotion moves task folders by default and its resume path removes the source without re-running the gate** (data-integrity, reviewer grade medium): Wave 7 is on unless `--no-promote` is passed and moves a work folder from to-do to done; `--promote-resume` finishes an interrupted move by removing the source. Both are guarded by SHA checks and a nine-condition gate, so this is not reported as a defect, but the ref and the skill disagree on several details of that same path (see the two promotion findings), which weakens the guard in practice. The move also overlaps with the archiving that `/sc:implement` does itself. Fix: Resolve the ref and skill disagreements first, then consider making promotion opt-in. Files: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md`
- **No forbidden src/superclaude read or run instruction found in the refs that were checked** (docs, reviewer grade nit): A grep for `src/superclaude` over all refs, templates, rules, data and panels folders returned only maintainer text, provenance notes, examples, labelled fallbacks and skills that operate on this repository by design (for example sc-cli-eval-protocol/refs/eval-contracts.md). Five hits were not read in context: sc-brainstorm-protocol refs/handoff-routing.md:28, sc-reflect-protocol refs/reviewer-spec.md:45 and refs/ops-integration.md:77, and one long line in sc-release-prep refs/prep-items.md near line 61. Fix: Have the next pass read those four places. Files: `src/superclaude/skills`
- **Coordinator refs name a CLI group that does not exist yet** (api-contract, reviewer grade low): The refs name `superclaude coordinator ...` commands and src/superclaude/cli/main.py registers no `coordinator` group (only `coordinator-standing`). The refs state that the verb is not built yet, so this is declared, not hidden; only chain.md was read in full. Fix: Keep the not-built marker until the group ships. Files: `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md`
- **Installed skills carry values that are only true in the IronClaude checkout or on one machine** (architecture, reviewer grade low): These skills are copied to ~/.claude and run in other projects. The decide skill writes repo IronbellyOrg/IronClaude into every free-text request (SKILL.md line 28); the issue skill's trial script is tied to that repo (line 49) and cites a design document by bare file name (line 120); the coordinator refs name the author login ironbelly and point at docs/reference/decision-ledger.md, docs/designs/sc-closeout.md and .github/branch-roles.conf; the graph skill tells the user to run ./update.sh (lines 57 and 61); the brainstorm skill calls .dev/eval-workspaces/sc-brainstorm/SPEC.md authoritative (line 440); the review skill's eval file uses repo_root /config/workspace/IronClaude (lines 13, 25, 37). None of these exist in another project. No file in this chunk tells an agent to read or run another primitive through a src/superclaude path without the installed path first; the hits found are labelled fallbacks, maintainer notes, or the cli-eval skill, which works on this repository by design. Fix: Resolve the repository from origin, move repo-only references behind a clearly labelled 'in the IronClaude checkout' note, and keep machine paths out of shipped eval files. Files: `src/superclaude/skills/sc-decide-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-graph-protocol/SKILL.md`, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`
- **Coordinator skill tells the session to run waves whose commands do not exist yet** (api-contract, reviewer grade low): The wave table names superclaude coordinator wake-check, state, wake-ack, plan-check, merge-gate, merge, audit, handback and report-entry. src/superclaude/cli/main.py registers no coordinator group (only coordinator-standing), and no file under src/superclaude/cli defines those verbs. The skill and each ref say the verbs are not built, so this is disclosed, but the skill still says 'Run the waves in order', and seven of the ten wave refs are eight-line placeholders. A session that follows it has no defined behaviour for waves 1 to 4 and 6 to 9. Fix: Until the verbs exist, have the skill say what the session does at an unbuilt wave (for example stop and report), instead of leaving it to the placeholder text. Files: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`
- **Several skills name tools that are missing from their own allowed-tools line** (docs, reviewer grade low): sc-pm-protocol requires WebFetch at lines 111 and 126; sc-task-protocol names MultiEdit at line 320; sc-troubleshoot-protocol names WebFetch as a fallback at line 610; sc-validate-tests-protocol needs Write for --report. sc-pr-submit-protocol allows only Bash(gh, git, uv, make, jq) but its steps also run its own poll scripts, superclaude evidence check, test -f and uvx. In each case the step either prompts the person on every run or cannot run. Fix: Add one check that compares the tool names in each skill body with its allowed-tools line, and fix the five files. Files: `src/superclaude/skills/sc-pm-protocol/SKILL.md`, `src/superclaude/skills/sc-task-protocol/SKILL.md`, `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`
- **Two skills define flags that their command files never declare** (api-contract, reviewer grade low): sc-reflect-protocol defines --t2-engine (line 87) and --no-escalate (line 419); neither string occurs in commands/reflect.md. sc-troubleshoot-protocol lists --no-diagnosability-audit and --reset-diagnosability-rounds (line 151); neither occurs in commands/troubleshoot.md. The recommend skill only emits flags it finds in the formal command interface (rule R1), so these flags can never be recommended and a person reading the command file cannot find them. Fix: Declare the flags in the two command files, or mark them internal in the skills. Files: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, `src/superclaude/commands/reflect.md`, `src/superclaude/commands/troubleshoot.md`
- **The reflect skill carries a large amount of maintainer and build-history text that is installed into every project** (architecture, reviewer grade low): The skill is 2028 lines (about 250 KB). Sections 12, 13, 17.5, 17.6, 17.7 and 19 describe the eval harness, the build path, make targets of this repository, the sync workflow under src/superclaude/ and deferred ideas, and the boundary list at line 1857 tells the agent to respect this repository's own rules (fork-only pull requests, src/superclaude/ as source of truth). The repository rule allows maintainer instructions, so this is not a path violation, but none of it applies in another project and all of it is loaded into context on every reflect run. Fix: Move the maintainer, eval and deferred-work sections into developer docs or a build-time ref that is not loaded at run time. Files: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/ops-integration.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`
- **Two templates are kept as two diverging copies, and the command that uses one reads it from a path that is not installed** (architecture, reviewer grade medium): The release spec template and the design document template each exist under examples/ and under templates/documents/, and a diff shows they have drifted (spec type list, header fields, tier rules, section 17 title and content). spec-panel.md line 220 and spec-panel-stoprule.md line 229 tell the agent to read `src/superclaude/examples/release-spec-template.md`; the installer copies templates/ to ~/.claude/templates/ (src/superclaude/cli/install_templates.py) but that path does not exist in a user's project, which is the hardcoded-source-path fault the project rules forbid. Fix: Keep one copy of each under templates/documents/, delete the examples copies, and make spec-panel read `~/.claude/templates/documents/release-spec-template.md` (with the project `.claude/` copy as the second place to look). Files: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/examples/tdd_template.md`, `src/superclaude/templates/documents/tdd_template.md`, `src/superclaude/commands/spec-panel.md`, `src/superclaude/commands/spec-panel-stoprule.md`
- **The large task templates (01, 02, the gfdoc variant and the old 99 copy) are built around skills and a QA flow that were removed** (dead-code, reviewer grade low): These four files (about 4,860 lines) address 'the orchestrator / task builder' and /task, which roadmap_template.md line 42 says were removed in 6.1.0; /sc:workflow uses its own bundled copy of template 00 instead. The only remaining references are in rule files (ib_agent_core.md lines 464 and 850 point at the gfdoc variant; context_embedding.md line 140 names a `/rf:taskbuilder` command that does not exist). The 99 file is by its own name an old copy, and the gfdoc and 99 files still point at `.gfdoc/` and `.roo/` folders from another product. Their fill-in parts also keep references such as 'per I16' and 'per M3' to instruction sections that the template says are stripped from the output. Fix: Decide which of the four is still supported, delete the rest, and update the two rule files that point at them. Files: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md`, `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md`, `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`
- **Three different sets of status markers are in use across the templates** (naming, reviewer grade low): The task templates list 🔵 Backlog, 🔴 Blocked and ⚪ Cancelled but instruct '⚪ Blocked'; the supplemental checklist (line 18) uses ⚪ Backlog and 🔵 Blocked; the document templates use values outside both lists ('📝 Template', '🟡 Draft'). The same marker therefore means Backlog in one file and Blocked or Cancelled in another. Fix: Publish one status list and make every template use it. Files: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md`, `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`, `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md`, `src/superclaude/templates/documents/supplemental_doc_template.md`, `src/superclaude/examples/tdd_template.md`
- **No secrets were found** (security, reviewer grade nit): A pattern search for key, token, password and bearer assignments and for common key prefixes across both folders returned no match. This is a pattern search, not a line-by-line read of every file. Fix: None. Files: `src/superclaude/templates`, `src/superclaude/examples`

## Area: scripts, .github and the root build files

Report: `.dev/audits/fable-auggie-review/scripts-ci-root/REVIEW.md`. 30 findings.

### scripts-ci-root M1. Workflow actions are pinned to movable tags and most jobs set no token permissions
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/test.yml:37` (security)
- Evidence:
```yaml
uses: astral-sh/setup-uv@v10.3.2
```
- Why: Every action in the four workflows (actions/checkout@v4, astral-sh/setup-uv@v10.3.2, actions/upload-artifact@v4, actions/download-artifact@v4, actions/setup-node@v4) is referenced by tag, which its owner can move to new code. Only doctor-check and evidence-guard declare `permissions: contents: read` and `persist-credentials: false`; the plan, shard, test, swarm, lint and test-summary jobs, and all of boundary-guard.yml, ci-trial.yml and the contract3 workflow, inherit the repository default token scope and leave the token in .git/config. A moved tag would run with that token.
- Fix: Pin each action to a full commit SHA with the tag in a comment, and add a top-level `permissions: contents: read` to all four workflow files.
- Orchestrator check: Every uses: line in test.yml, boundary-guard.yml:41 and ci-trial.yml:37,40,84 is a tag, and permissions and persist-credentials appear only at test.yml:303-310 and :348-356. Overstated in one point: contract3-generator-constraint-lint.yml uses no action and no checkout, so no token is left in .git/config there; the repository's default token scope is a setting not visible in the files.

### scripts-ci-root M2. CI comment says the dependency check audits a uv.lock environment, but uv.lock is gitignored and not tracked
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/test.yml:252` (docs)
- Evidence:
```yaml
# Audit a separate uv.lock-resolved project env, not the activated [dev]
```
- Why: git ls-files shows no uv.lock and .gitignore ignores it twice, so a CI checkout has no lock file and `uv run` inside `make verify-deps` resolves the newest versions that pyproject.toml's open lower bounds allow. The allow-list check therefore runs against a floating set: a new sub-dependency in any upstream release fails the lint job for every pull request with no change in this repo, and no run is reproducible. The comment at line 79 makes the same claim about uv.lock staying unchanged.
- Fix: Either track uv.lock (and pass --locked in CI) or correct both comments to say the environment is resolved fresh on each run.
- Orchestrator check: git ls-files lists no uv.lock and .gitignore:178 and :231 ignore it, while .github/workflows/test.yml:79-80 and :252-254 speak of uv.lock staying unchanged and of a uv.lock-resolved environment; Makefile:410 runs uv run, and scripts/verify_deps.py:73-90 compares installed names to the allow-list, so the audited set is resolved fresh on each CI run.

### scripts-ci-root M3. The hardcoded-secrets pre-commit hook skips the first staged file, sees only YAML files, and can scan the whole tree
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `.pre-commit-config.yaml:70` (correctness)
- Evidence:
```yaml
bash -c '
```
- Why: The hook reuses the id check-yaml and only replaces its entry, so it keeps that hook's file filter (YAML files only): a secret in a .py, .env, .json or .md file is never passed to it. pre-commit appends the file names after the script, and with bash -c the first appended name becomes $0, so "$@" leaves out the first file. When exactly one YAML file is staged, "$@" is empty and grep -r with no file searches the whole working directory, including .git and .venv, which is slow and can block a commit on unrelated content.
- Fix: Make it a repo: local hook with language: system, types: [text], and pass a placeholder for $0 (bash -c '...' --), or drop it and rely on detect-secrets.
- Orchestrator check: .pre-commit-config.yaml:67-76 reuses id check-yaml with only name and entry replaced, and the entry is bash -c '<script>' with no placeholder, so the first appended file name becomes $0 and "$@" omits it; with one file grep -rE gets no path and searches the working directory. The YAML-only file filter comes from the outside hook's own manifest (documented behaviour, not in this repository and not run here).

### scripts-ci-root M4. The A/B report recommends promotion for small gains and calls large gains marginal
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/ab_test_workflows.py:150` (correctness)
- Evidence:
```python
variant_b_stats["mean"] > variant_a_stats["mean"] * 0.8
```
- Why: The comment says 'At least 20% better', but with the default lower-is-better metric (tokens_used) a winning B has a lower mean, and `b_mean > a_mean * 0.8` is true exactly when B is less than 20 percent better. A 5 percent gain prints 'Promote Variant B (significant improvement)' and a 40 percent gain prints 'Marginal improvement'. The function also ignores lower_is_better, so the higher-is-better case uses the same wrong side.
- Fix: Pass lower_is_better in and test `b_mean <= a_mean * 0.8` for lower-is-better and `b_mean >= a_mean * 1.2` otherwise; add one test per direction.
- Orchestrator check: scripts/ab_test_workflows.py:149-154 promotes when b_mean > a_mean * 0.8; in the lower-is-better case (default at line 163, B wins when b_mean <= a_mean, lines 120-126) that is true for gains under 20 percent and false for larger ones, the reverse of the comment. generate_recommendation takes no lower_is_better (line 203), and for higher-is-better the test is always true, so it always promotes. No workflow or target runs the script.

### scripts-ci-root M5. The retire-data generator reads shipped skills from disk folders, so a leftover untracked folder hides a removed skill
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `scripts/gen_retired_install_data.py:107` (correctness)
- Evidence:
```python
return [p.name for p in base.iterdir() if p.is_dir()] if base.is_dir() else []
```
- Why: Without --ref the 'shipped today' names are every folder on disk, tracked or not, while the --ref branch above it counts only folders that hold a tracked file. After a skill with Python scripts is deleted, its folder usually survives with only __pycache__ inside, so the write run still counts the skill as shipped and leaves it out of the retire data. The release check on the merge commit (--check --ref) then reports the file out of date, and regenerating on the same machine writes the same wrong file again. Commands and agents have the same gap for untracked .md files (line 94).
- Fix: Read the working-tree names with `git ls-files` (or always through the ls-tree reader with HEAD plus the index) so both modes use tracked files only.
- Orchestrator check: scripts/gen_retired_install_data.py:106-107 lists every folder on disk when no --ref is given, while lines 98-105 count only folders with a tracked file; line 163 skips any name counted as shipped, and scripts/release_prep.py:1009-1013 runs the check with --ref on the merge commit. The mismatch needs a leftover untracked skill folder on the machine, which is a state of the working tree, not shown in the repository.

### scripts-ci-root L1. The plugin-loaded CI step passes on any output that contains the word superclaude, including an import error
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/test.yml:245` (tests)
- Evidence:
```yaml
pytest --trace-config 2>&1 | grep -q "superclaude" && echo "✅ Plugin loaded successfully" || (echo "❌ Plugin not loaded" && exit 1)
```
- Why: stderr is merged into the pipe and the match is the bare word, so a traceback from a plugin that fails to import (its path contains superclaude) satisfies the check, as does any test path or package line that holds the word. The command also names no path and no --collect-only, so it starts the full test suite in the lint job (including the hook-rewriting file that the workflow says must not run there in parallel context) until grep closes the pipe.
- Fix: Use `pytest --trace-config --collect-only -q tests/unit 2>/dev/null | grep -q 'PLUGIN registered.*superclaude.pytest_plugin'` or assert on `pytest -p superclaude --version`, and fail on a non-zero pytest exit.
- Orchestrator check: .github/workflows/test.yml:245 merges stderr and greps the bare word superclaude, so any line holding it passes, and pyproject.toml:103 (testpaths = tests) means the command names the whole suite. Lowered: how far the suite runs before grep closes the pipe, and whether the hook-rewriting test file is reached, cannot be established without running it.

### scripts-ci-root L2. The fixtures CI step passes when only one of the five named fixtures exists
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/test.yml:249` (tests)
- Evidence:
```yaml
pytest --fixtures | grep -E "(confidence_checker|self_check_protocol|reflexion_pattern|token_budget|pm_context)"
```
- Why: grep exits 0 on the first line that matches any one alternative, so removing four of the five fixtures still passes. The run step has no pipefail (no explicit shell), so a failing pytest is also hidden as long as one line matched.
- Fix: Loop over the five names and require each one, or replace the step with a small test that requests all five fixtures.
- Orchestrator check: .github/workflows/test.yml:249 pipes pytest --fixtures into one grep -E with five alternatives; grep exits 0 on any single match and the step sets no shell with pipefail, so one fixture is enough and a pytest failure is hidden.

### scripts-ci-root L3. Job outputs are pasted into a shell command inside single quotes in the summary job
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `.github/workflows/test.yml:421` (security)
- Evidence:
```yaml
python scripts/ci_selection.py check --phase summary --records "$RUNNER_TEMP/records" --commit ${{ github.sha }} --run-id ${{ github.run_id }} --attempt ${{ github.run_attempt }} --event ${{ github.event_name }} --needs-json '${{ toJSON(needs) }}' ${{ inputs.baseline && '--baseline' || '' }}
```
- Why: toJSON(needs) includes the plan job's outputs, and the `hash` output is whatever text the pull request's own scripts/ci_selection.py prints after `assignment-hash: `. A single quote in that text ends the quoting and the rest runs as shell in the summary job. It crosses no privilege boundary today (the same pull request code already runs with the same token), so this is hygiene, but it becomes a real injection if the summary job is ever given more rights.
- Fix: Pass the value through `env: NEEDS_JSON: ${{ toJSON(needs) }}` and use --needs-json "$NEEDS_JSON", as the other steps already do for PLAN_HASH and EXPECTED.
- Orchestrator check: .github/workflows/test.yml:421 pastes ${{ toJSON(needs) }} inside single quotes, and needs.plan.outputs.hash is the raw text after 'assignment-hash: ' written at line 56, so a single quote in it ends the quoting. As the finding itself says, the same pull request code already runs with the same token, so no boundary is crossed today.

### scripts-ci-root L4. Broad unanchored ignore rules hide new source folders named lib, build, logs and similar
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `.gitignore:13` (anti-pattern)
- Evidence:
```text
lib/
```
- Why: lib/, build/, var/, parts/, env/, logs/, temp/, tmp/, site/, private/ and secrets/ are ignored at any depth. The file already carries three hand-written exceptions for skill folders that this hid; the next skill or package with such a folder name will be left out of a commit without any warning, and the install will ship without it.
- Fix: Anchor the Python build rules to the repository root (/build/, /lib/, /dist/ and so on).
- Orchestrator check: .gitignore:7 build/, :13 lib/, :22 parts/, :24 var/, :59 env/, :85 logs/, :133-134 temp/ and tmp/, :158 site/, :170-171 secrets/ and private/ carry no leading slash; git check-ignore matched a/lib/, a/build/ and a/logs/, and lines 14-20 are hand-written exceptions for skill folders.

### scripts-ci-root L5. make test-plugin and make verify exit 0 when the plugin is not loaded or the doctor fails
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:35` (error-handling)
- Evidence:
```text
@uv run python -m pytest --trace-config 2>&1 | grep -A2 "registered third-party plugins:" | grep superclaude && echo "✅ Plugin loaded successfully" || echo "❌ Plugin not loaded"
```
- Why: The `|| echo` branch ends with status 0, so the target succeeds either way. `make verify` (lines 54 and 57) has the same shape and then prints 'Phase 1 verification complete' unconditionally at line 60, and the install target tells users to run it as the check.
- Fix: End the failure branch with `{ echo ...; exit 1; }` in both targets.
- Orchestrator check: Makefile:35, :54 and :57 each end in `|| echo`, which exits 0, and line 60 prints 'Phase 1 verification complete' without condition; line 11 points users to make verify.

### scripts-ci-root L6. The translate target depends on one person's home folder and is missing from .PHONY
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:110` (dead-code)
- Evidence:
```text
ln -sf ~/github/neural/src-tauri/target/release/neural-cli ~/.local/bin/neural-cli; \
```
- Why: The target links a binary from ~/github/neural, which exists on no other machine, reports 'installed' even when the link target is missing, and then fails. It is advertised in `make help` and is not in the .PHONY list at line 1.
- Fix: Remove the translate target and its help line.
- Orchestrator check: Makefile:105-121 links ~/github/neural/.../neural-cli with ln -sf, prints 'installed' with no check of the link target, then runs it; translate is not in .PHONY (line 1) and is listed in help (line 611).

### scripts-ci-root L7. verify-sync tells the user to run sync-dev for drift that sync-dev cannot fix
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `Makefile:403` (api-contract)
- Evidence:
```text
echo "❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/."; \
```
- Why: sync-dev only copies files; it never removes a file from .claude/ that was deleted or renamed in src/. verify-sync compares skills with `diff -rq` (line 203), which reports such a leftover as a difference, so after a file is removed from a skill the pair fails until someone deletes the mirror copy by hand. The two targets also disagree on templates: sync-dev skips any agent-memory folder (line 166) while verify-sync checks every template file (line 319).
- Fix: Have sync-dev clear each mirrored skill folder before copying (or use rsync -a --delete per folder), and apply the same exclusions in both targets.
- Orchestrator check: sync-dev (Makefile:125-181) only copies with cp and never deletes, while verify-sync compares skills with diff -rq (line 203), which reports a leftover mirror file, and line 403 says sync-dev fixes it. The template disagreement (line 166 skips agent-memory, line 319 does not) is real in the code but has no effect today: no agent-memory folder exists under src/superclaude/templates.

