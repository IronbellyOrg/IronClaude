# Batch 66 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
Shared background for the report layouts in `modularization-template-review/`: they are installed and listed in the installer test, but a search of `src/superclaude` outside the templates folder found no skill, agent or command naming any of them. Their index names `task-builder` as a consumer, an older skill the installer now treats as retired (`src/superclaude/cli/install_retired_data.py:98`). Decide them as one set: removing them also means updating the installer test and, for some, the review-wording tests.

- [ ] `src/superclaude/templates/documents/supplemental_doc_template.md`: supporting-document layout; installed (`tests/unit/test_cli_install.py:305`), no shipped skill or agent names it.
- [ ] `src/superclaude/templates/documents/tdd_template.md`: technical design layout; installed (`tests/unit/test_cli_install.py:305`), otherwise named only by `src/superclaude/examples/tdd_template.md:1354`.
- [ ] `src/superclaude/templates/documents/technical_reference_template.md`: technical reference layout; installed (`tests/unit/test_cli_install.py:306`), otherwise named only by an example file.
- [ ] `src/superclaude/templates/modularization-template-review/INDEX.md`: index of the report layouts; installed (`tests/unit/test_cli_install.py:306`), decide with the set.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-completeness_report_template.md`: completeness report layout; installed (`tests/unit/test_cli_install.py:307`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md`: coverage table layout; installed (`tests/unit/test_cli_install.py:308`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-cross-validation_report_template.md`: cross-check report layout; installed (`tests/unit/test_cli_install.py:309`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md`: gap report layout; installed (`tests/unit/test_cli_install.py:310`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/analyst-synthesis-review_report_template.md`: summary-review layout; installed (`tests/unit/test_cli_install.py:311`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md`: claim-to-evidence table layout; installed (`tests/unit/test_cli_install.py:312`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/codebase-research_template.md`: code research notes layout; installed (`tests/unit/test_cli_install.py:313`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md`: end-of-run report layout; installed (`tests/unit/test_cli_install.py:314`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md`: acceptance-method audit layout; installed (`tests/unit/test_cli_install.py:315`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md`: combined findings layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:145`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-cross-source-contradictions_template.md`: contradictions report layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:153`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-fix-summary_template.md`: fix summary layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:161`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-inventory_report_template.md`: inventory report layout; installed (`tests/unit/test_cli_install.py:319`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md`: single-viewpoint review layout; installed (`tests/unit/test_cli_install.py:320`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-qualitative-operational_report_template.md`: operational review layout; installed (`tests/unit/test_cli_install.py:321`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-qualitative-sufficiency_report_template.md`: sufficiency review layout; installed (`tests/unit/test_cli_install.py:322`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md`: research depth review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:185`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-evidence_report_template.md`: evidence review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:193`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md`: research gap review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:201`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md`: faithfulness-to-source review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:209`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-research-alignment_report_template.md`: task-versus-research check layout; installed (`tests/unit/test_cli_install.py:327`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-validation-b2_report_template.md`: task validation layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:217`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/qa-task-validation-structure_report_template.md`: task structure check layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:225`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/research-notes_template.md`: research notes layout; installed (`tests/unit/test_cli_install.py:330`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/track-scope-map_template.md`: work-stream scope layout; installed (`tests/unit/test_cli_install.py:332`), no reader found.
- [ ] `src/superclaude/templates/modularization-template-review/web-research_template.md`: web research notes layout; installed (`tests/unit/test_cli_install.py:333`), no reader found.
- [ ] `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md`: variant task-file layout; named by `src/superclaude/rules/core/ib_agent_core.md:464`; no skill or agent found.
- [ ] `src/superclaude/templates/workflow/03_component_authoring_template.md`: component layout; cited only by the report layouts above as their format description.
- [ ] `src/superclaude/templates/workflow/03_project_plan_template.md`: project plan for a `/rf:project` command not found in this repository.
- [ ] `src/superclaude/templates/workflow/04_feature_brief_template.md`: feature brief for the same missing `/rf:project` command; only the installer test lists it.
- [ ] `src/superclaude/templates/workflow/05_prd_template.md`: product requirements layout for the same missing `/rf:project` command.
- [ ] `src/superclaude/templates/workflow/06_architecture_proposal_template.md`: architecture proposal for the same missing `/rf:project` command.
- [ ] `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`: superseded-looking "old" task layout; a wording-scan test expects it (`tests/skills/test_issue_worker_agents.py:970`).

## Keep (verified legitimate)
- `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`: installer test `tests/unit/test_cli_install.py:334`; plan layout also bundled with `/sc:workflow`.
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md`: content tested at `tests/skills/test_review_prompt_overrides.py:274`.
- `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`: content tested at `tests/skills/test_review_prompt_overrides.py:275`.
- `src/superclaude/templates/workflow/changelog_template.md`: `tests/release_prep/test_check.py:723`; `docs/developer-guide/release-procedure.md:59`.
- `LICENSE`: shipped in packages, `pyproject.toml:90` and `package.json:14`.
- `NOTICE`: third-party credits, checked by `tests/skills/test_closeout_protocol.py:3852`.
- `VERSION`: read by `scripts/build_superclaude_plugin.py:25`; its value 3.7 is out of date.
- `docs/memory/patterns_learned.jsonl`: old records that `docs/memory/README.md:107` says not to delete.
- `docs/memory/reflexion.jsonl.example`: sample rows, `docs/user-guide/memory-system.md:60`.
- `docs/memory/solutions_learned.jsonl`: error-learning store, `src/superclaude/pm_agent/reflexion.py:15`.
- `docs/memory/workflow_metrics.jsonl`: read by `scripts/ab_test_workflows.py:271`.
- `plugins/superclaude/skills/confidence-check/confidence.ts`: `plugins/superclaude/skills/confidence-check/SKILL.md:138`.
- `plugins/superclaude/skills/sc-closeout-protocol/LICENSE`: must match the source copy byte for byte, `tests/commands/test_closeout_command.py:169`.

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 37 | KEEP: 13 | .gitignore: 0
- Limits: most template files were judged from title or heading searches, not a full 20-30 line read. No tests were run.
