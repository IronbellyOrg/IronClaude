# Batch 69 Audit (Pass 1)

**Status**: Complete
**Files audited**: 48 / 48 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

Shared evidence for the 19 `modularization-template-review/` lines below: `src/superclaude/templates/modularization-template-review/INDEX.md:3` calls the set "set aside here for review". The consumers they name (`/task`, `/task-builder`) have no skill folder (Glob `src/superclaude/skills/task*/SKILL.md`: 0 files). A grep for `modularization-template-review` in `src/superclaude/{skills,agents,commands,core}` returns 0. They are still installed by the templates folder copy and pinned in the expected install list in `tests/unit/test_cli_install.py`.

- [ ] `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md` — report template (status draft) for an "acceptance-methodology auditor agent"; no live skill names it; only INDEX.md:19 and the install pin tests/unit/test_cli_install.py:315.
- [ ] `src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md` — draft template for merged QA findings of `/task` and `/task-builder` (no such skills); only the install pin test_cli_install.py:316 and the edit fixture tests/skills/fixtures/review_severity_cap_edits.yaml:145.
- [ ] `src/superclaude/templates/modularization-template-review/qa-cross-source-contradictions_template.md` — draft template for the `/task` fidelity gate (skill absent); only the install pin test_cli_install.py:317 and review_severity_cap_edits.yaml:153.
- [ ] `src/superclaude/templates/modularization-template-review/qa-fix-summary_template.md` — draft sub-template for a fix agent's QA report; its frontmatter depends on the removed `.claude/templates/reports/` path; only the install pin test_cli_install.py:318 and review_severity_cap_edits.yaml:161.
- [ ] `src/superclaude/templates/modularization-template-review/qa-inventory_report_template.md` — draft template for the `/task` phase-gate inventory (skill absent); only INDEX.md:23 and the install pin test_cli_install.py:319.
- [ ] `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md` — draft base QA report template that 12 sibling templates depend on; no live skill names it; only the siblings and the install pin test_cli_install.py:320.
- [ ] `src/superclaude/templates/modularization-template-review/qa-qualitative-operational_report_template.md` — draft template for a `/task-builder` QA step (skill absent); only a sibling template and the install pin test_cli_install.py:321.
- [ ] `src/superclaude/templates/modularization-template-review/qa-qualitative-sufficiency_report_template.md` — draft template for a `/task-builder` QA step (skill absent); only INDEX.md:26 and the install pin test_cli_install.py:322.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md` — draft template for a `/task-builder` research gate (skill absent); only the install pin test_cli_install.py:323 and review_severity_cap_edits.yaml:185.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-evidence_report_template.md` — draft template for a `/task-builder` research gate (skill absent); only the install pin test_cli_install.py:324 and review_severity_cap_edits.yaml:193.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md` — draft template for a `/task-builder` research gate (skill absent); only the install pin test_cli_install.py:325 and review_severity_cap_edits.yaml:201.
- [ ] `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md` — draft template for the `/task` fidelity gate (skill absent); only the install pin test_cli_install.py:326 and review_severity_cap_edits.yaml:209.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-research-alignment_report_template.md` — draft template for a `/task-builder` QA step (skill absent); only INDEX.md:31 and the install pin test_cli_install.py:327.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-validation-b2_report_template.md` — draft template for a `/task-builder` validation gate (skill absent); only the install pin test_cli_install.py:328 and review_severity_cap_edits.yaml:217.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-validation-structure_report_template.md` — draft template for a `/task-builder` validation gate (skill absent); only the install pin test_cli_install.py:329 and review_severity_cap_edits.yaml:225.
- [ ] `src/superclaude/templates/modularization-template-review/research-notes_template.md` — draft template for `/task-builder` research notes (skill absent); only INDEX.md:34 and the install pin test_cli_install.py:330.
- [ ] `src/superclaude/templates/modularization-template-review/track-scope-map_template.md` — its own description says it models a block of the team-lead agent "removed in the issue 572 cleanup", so it describes something that no longer exists; only the install pin test_cli_install.py:332.
- [ ] `src/superclaude/templates/modularization-template-review/web-research_template.md` — draft template for a `/task-builder` web research step (skill absent); only two sibling templates and the install pin test_cli_install.py:333.
- [ ] `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract` — byte-exact copy of a contract defined in `.claude/skills/task-builder/SKILL.md:877-915`, a skill with no source folder; only INDEX.md:37 and the install pin test_cli_install.py:331.
- [ ] `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md` — variant of the generic task template; grep `__gfdoc` in src, tests, scripts, plugins: 1 hit, the install pin tests/unit/test_cli_install.py:335; no skill, rule or doc names it.
- [ ] `src/superclaude/templates/workflow/03_component_authoring_template.md` — scaffold for "IronFlow component" files, citing `.dev/` plans; named only by the set-aside modularization templates and the install pin test_cli_install.py:337.
- [ ] `src/superclaude/templates/workflow/03_project_plan_template.md` — plan template for a `/rf:project` pipeline; grep `rf:project` in `src/superclaude`: only these four templates; tests/commands/test_workflow_command.py:73 asserts the workflow skill does NOT name it.
- [ ] `src/superclaude/templates/workflow/04_feature_brief_template.md` — feature brief template for the `/rf:project` pipeline, which has no command or skill in `src/superclaude`; only the install pin test_cli_install.py:338.
- [ ] `src/superclaude/templates/workflow/05_prd_template.md` — requirements-document template for the `/rf:project` pipeline (no command or skill found); only the install pin test_cli_install.py:338.
- [ ] `src/superclaude/templates/workflow/06_architecture_proposal_template.md` — architecture proposal template for the `/rf:project` pipeline (no command or skill found); only the install pin test_cli_install.py:339.
- [ ] `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md` — named "old", superseded by `01_mdtm_template_generic_task.md`; still installed, and tests/skills/test_issue_worker_agents.py:970 requires it as a scanned file, so removal needs a test edit.
- [ ] `VERSION` — holds `3.7` while pyproject.toml:7 says `6.5.0` and package.json:3 says `4.1.7`; its only reader is scripts/build_superclaude_plugin.py:25, whose target Makefile:607 labels "broken".
- [ ] `docs/memory/patterns_learned.jsonl` — one 2025-10-16 record; docs/memory/README.md:68 says "existing records; nothing writes it"; grep `patterns_learned` in src, tests, scripts, plugins: 0 hits.
- [ ] `docs/memory/workflow_metrics.jsonl` — one 2025-10-17 test record; README.md:42 says "nothing writes it"; read only by scripts/ab_test_workflows.py:271 and scripts/analyze_workflow_metrics.py:332, whose own status was not checked.
- [ ] `superclaude` — two-line root wrapper running `uv run superclaude "$@"`; grep `\./superclaude\b|bash superclaude` in Makefile, root files, scripts, .github, tests, guides: 0 hits; duplicates the pyproject entry point.

## Keep (verified legitimate)

- `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` — plan template that `/sc:workflow` fills in (referenced by: src/superclaude/skills/sc-workflow-protocol/SKILL.md:73)
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` — generic task-file template (referenced by: src/superclaude/rules/core/ib_agent_core.md:464, tests/skills/test_review_severity_rule.py:185)
- `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` — complex task-file template (referenced by: tests/skills/test_review_severity_rule.py:186, tests/skills/test_review_prompt_overrides.py:275)
- `src/superclaude/templates/workflow/changelog_template.md` — release notes template (referenced by: src/superclaude/rules/core/changelog_maintenance.md:35, tests/release_prep/test_check.py:723)
- `LICENSE` — MIT licence of the project (referenced by: pyproject.toml:90, package.json:14)
- `NOTICE` — third-party attribution list (referenced by: src/superclaude/cli/eval/pty/PROVENANCE.md:7, scripts/worktree_cleanup_PROVENANCE.md:3)
- `docs/memory/reflexion.jsonl.example` — six synthetic sample rows of the error-learning record (referenced by: docs/user-guide/memory-system.md:60, docs/memory/README.md:35)
- `docs/memory/solutions_learned.jsonl` — error-learning store, guarded by a test (referenced by: tests/conftest.py:33, src/superclaude/pm_agent/reflexion.py:77)
- `plugins/superclaude/skills/confidence-check/confidence.ts` — reference implementation in the plugin copy of the skill (referenced by: plugins/superclaude/skills/confidence-check/SKILL.md:138)
- `skills/confidence-check/confidence.ts` — same file in the root `skills/` copy, a third copy (referenced by: skills/confidence-check/SKILL.md:138; root folder listed by tests/cli/test_install_retired_files.py:89)
- `src/superclaude/skills/confidence-check/confidence.ts` — reference implementation in the source skill (referenced by: src/superclaude/skills/confidence-check/SKILL.md:140, tests/unit/test_cli_install.py:176)
- `plugins/superclaude/skills/sc-closeout-protocol/LICENSE` — Apache 2.0 text for adopted files, plugin copy (referenced by: plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md:3)
- `src/superclaude/skills/sc-closeout-protocol/LICENSE` — Apache 2.0 text for adopted files (referenced by: NOTICE:39, scripts/worktree_cleanup_PROVENANCE.md:11)
- `src/superclaude/hooks/auggie-projects.txt.example` — seed for the indexed-projects list (referenced by: src/superclaude/cli/install_hooks.py:111)
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` — subagent-start hook that injects the output style (referenced by: src/superclaude/hooks/hooks.json:203, tests/hooks/test_pragmatic_subagent.py:21)
- `src/superclaude/scripts/ic` — Claude launcher shell script (referenced by: src/superclaude/cli/ic.py:13)
- `src/superclaude/skills/ccsession-tag/ccsession` — session manager shell command of the ccsession skill (referenced by: src/superclaude/cli/coord_standing/evidence.py:7, src/superclaude/skills/ccsession-tag/SKILL.md:10)
- `src/superclaude/skills/ccsession-tag/ccsession-orca` — Orca's Claude command wrapper (referenced by: src/superclaude/cli/install_ccsession.py:16, src/superclaude/cli/doctor.py:62)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first lines of all 48 files were read. Greps covered `src/`, `tests/`, `scripts/`, `plugins/`, `skills/`, `agents/`, `.github/`, root files and the guides under `docs/`; `.dev/` was not searched. No Python file is in this batch, so the wiring check did not apply. Whether the two `workflow_metrics` reader scripts are still used was not checked.

## Summary

- DELETE: 0 | REVIEW: 30 | KEEP: 18 | .gitignore: 0
