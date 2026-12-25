# Batch 68 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md` — documentation template of another product (GFxAI, 15 mentions); no command, skill, agent or cli file names it (grep of those folders: 0); only the install manifest test lists it.
- [ ] `src/superclaude/templates/documents/agent_template_analysis.md` — agent skeleton whose own line 4 says "COVERS: none (no agent in src/superclaude/agents/ follows this template today)"; the rf-analyst agent it modelled was removed (docs/developer-guide/agent-dispositions.md:58).
- [ ] `src/superclaude/templates/documents/agent_template_worker.md` — agent skeleton whose own line 4 says "COVERS: none"; the rf-assembler agent it modelled was removed (docs/developer-guide/agent-dispositions.md:59); no primitive names it.
- [ ] `src/superclaude/templates/documents/roadmap_template.md` — roadmap template with broken emoji escapes in its frontmatter ("ud83dudfe1 Draft"); docs/releases/v6.1.0.md:152 says it still describes the retired task-file flow; no primitive names it.
- [ ] `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md` — checklist for the GFxAI documentation system (30 mentions of GFxAI or `Docs_product/`, a folder not in this repo); no command, skill or agent names it.
- [ ] `src/superclaude/templates/documents/supplemental_doc_template.md` — GFxAI supplemental-doc template (`id: "GFXAI-[TOPIC-NAME]"`); named only by the sibling checklist and sibling templates, no live primitive.
- [ ] `src/superclaude/templates/documents/tdd_template.md` — technical design template; a second, drifted copy exists at src/superclaude/examples/tdd_template.md (cross-links at lines 1299 vs 1344); no command, skill or agent names either path (grep: 0).
- [ ] `src/superclaude/templates/modularization-template-review/INDEX.md` — catalog of report templates "set aside here for review"; its Storage column still points at the removed `.claude/templates/reports/` folder (own note, line 42); no primitive names the folder.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-completeness_report_template.md` — status "draft" report template from a July 2026 task; listed consumer "task-builder"; no command, skill, agent or cli file names it (grep src: only INDEX.md:11).
- [ ] `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md` — status "draft" report template; named only by INDEX.md:12 and as donor in claim-evidence-matrix_template.md:17; no live primitive loads it.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-cross-validation_report_template.md` — status "draft" report template; named only by INDEX.md:13; no command, skill, agent or cli file loads it.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md` — status "draft" report template; named only by INDEX.md:14; no command, skill, agent or cli file loads it.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-synthesis-review_report_template.md` — status "draft" report template; named only by INDEX.md:15; no command, skill, agent or cli file loads it.
- [ ] `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md` — status "draft" template for an acceptance-proof matrix (August 2026 task); its listed consumers (run4-harness generator, auditor agent) were not found by name in src primitives.
- [ ] `src/superclaude/templates/modularization-template-review/codebase-research_template.md` — status "draft" research template; named only by INDEX.md:17 and two sibling templates; no command, skill, agent or cli file loads it.
- [ ] `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md` — template for the output of the team-lead agent, which was removed (own line 5; INDEX.md:18 says consumer "none"); kept from DELETE only because tests/unit/test_cli_install.py:314 pins it.

## Keep (verified legitimate)

- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` — skill behind `/sc:sweep` (referenced by: src/superclaude/commands/sweep.md:51; tests/commands/test_sweep_command.py:27)
- `src/superclaude/skills/sc-task-protocol/SKILL.md` — skill behind `/sc:task` (referenced by: src/superclaude/commands/task.md:104; tests/commands/test_impact_command.py:352)
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md` — skill behind `/sc:troubleshoot` (referenced by: src/superclaude/commands/troubleshoot.md:84)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/agent-assertions.md` — shared checks for the calibrator and validator (referenced by: SKILL.md:207 and :707; tests/troubleshoot/test_inline_fallback_parity.py:42)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/calibrator-eval-cases.md` — golden cases for the confidence calibrator (referenced by: tests/troubleshoot/test_calibrator_eval_cases.py:14; tests/unit/test_cli_install.py:269)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/contract-enumeration.md` — hardening step HC2 rules (referenced by: sc-troubleshoot-protocol/SKILL.md:494 and :703)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/diagnosability-audit.md` — Wave 1.6 logging audit rules (referenced by: sc-troubleshoot-protocol/SKILL.md:130 and :699)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/doc-discovery.md` — Wave 1.5 documentation grounding rules (referenced by: sc-troubleshoot-protocol/SKILL.md:129 and :695)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/effective-input-proof.md` — hardening step HC4 rules (referenced by: sc-troubleshoot-protocol/SKILL.md:496 and :705)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/environment-deltas.md` — optional environment-difference prompt table (referenced by: sc-troubleshoot-protocol/SKILL.md:208 and :709; tests/unit/test_cli_install.py:274)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md` — confidence scoring and escalation rules (referenced by: sc-troubleshoot-protocol/SKILL.md:20 and :693; tests/troubleshoot/_procedures.py:19)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/hardening-output-contract.md` — result fields and verdict table for hardening (referenced by: sc-troubleshoot-protocol/SKILL.md:92 and :701)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md` — template for one proposed cause and fix (referenced by: sc-troubleshoot-protocol/SKILL.md:340 and :696)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/pipeline-hardening-closure.md` — skeleton of the hardening mode (referenced by: sc-troubleshoot-protocol/SKILL.md:486 and :700)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/primitive-differential.md` — probe forms and bracketing rules (referenced by: sc-troubleshoot-protocol/SKILL.md:287 and :706)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/probe-packs/read-parse.md` — optional probe pack, loaded by kind (referenced by: sc-troubleshoot-protocol/SKILL.md:708; glob at tests/troubleshoot/test_hc_rename_guard.py:16)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md` — Wave 6 handoff rules for `--fix` (referenced by: sc-troubleshoot-protocol/SKILL.md:587 and :698)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` — template of the final troubleshoot report (referenced by: sc-troubleshoot-protocol/SKILL.md:136 and :697; tests/commands/test_plain_language_rule.py:47)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/runtime-entrypoint-verification.md` — hardening step HC1 rules (referenced by: sc-troubleshoot-protocol/SKILL.md:493 and :702)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md` — Tier 1 investigation checklist (referenced by: sc-troubleshoot-protocol/SKILL.md:128 and :694)
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/unmask-and-sweep.md` — hardening step HC3 rules (referenced by: sc-troubleshoot-protocol/SKILL.md:495 and :704)
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md` — skill behind `/sc:workflow` (referenced by: src/superclaude/commands/troubleshoot.md:103; src/superclaude/commands/reflect.md:172)
- `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` — plan body template the skill fills in (referenced by: sc-workflow-protocol/SKILL.md:73; refs/quality-gates.md:18)
- `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` — input checks and package creation rules (referenced by: sc-workflow-protocol/SKILL.md:45 and :51)
- `src/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` — handoff rules to neighbour commands (referenced by: sc-workflow-protocol/SKILL.md:107)
- `src/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` — phase skeleton per strategy (referenced by: sc-workflow-protocol/SKILL.md:61)
- `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` — plan schema and gates (referenced by: sc-workflow-protocol/SKILL.md:73; tests/cli/reflect/test_remediation_source_template.py:16)
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` — plan repair rules (referenced by: sc-workflow-protocol/SKILL.md:51; tests/agents/test_workflow_reviser_readonly.py:10)
- `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` — result file format (referenced by: sc-workflow-protocol/SKILL.md:107; tests/skills/test_worker_contract.py:2667)
- `src/superclaude/templates/documents/agent_template_qa.md` — review-agent skeleton whose wording is test-pinned (referenced by: tests/skills/test_review_severity_rule.py:184; tests/skills/test_review_prompt_overrides.py:261)
- `src/superclaude/templates/documents/operational_guide_template.md` — operations guide template (referenced by: docs/docs-product/ops/jev-litellm-gateway-operational-guide.md:17; tests/unit/test_cli_install.py:301)
- `src/superclaude/templates/documents/prd_template.md` — generic product requirements template, installed by the templates folder copy (referenced by: tests/unit/test_cli_install.py:302; src/superclaude/cli/install_templates.py:49)
- `src/superclaude/templates/documents/readme_template.md` — generic README template, installed by the templates folder copy (referenced by: tests/unit/test_cli_install.py:302; src/superclaude/cli/install_templates.py:49)
- `src/superclaude/templates/documents/technical_reference_template.md` — generic technical reference template (referenced by: tests/unit/test_cli_install.py:306; src/superclaude/templates/documents/prd_template.md:1386)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 20 to 60 lines of all 50 files were read. Greps covered `src/`, `tests/`, `scripts/`, `plugins/` and `docs/`; `.dev/`, `.github/` and the root files were not searched. Hits in `docs/testing/*/c-e2e-transcript.txt` (old install transcripts) were not counted as references.

## Summary

- DELETE: 0 | REVIEW: 16 | KEEP: 34 | .gitignore: 0

Every template file in this batch is copied whole-folder by `src/superclaude/cli/install_templates.py` and listed in the install manifest at `tests/unit/test_cli_install.py:299-314`, so removing any Need Decision file also means editing that test.
