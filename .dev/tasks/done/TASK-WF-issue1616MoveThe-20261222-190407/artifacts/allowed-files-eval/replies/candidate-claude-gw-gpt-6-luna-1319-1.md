| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | touched | The routing function and regeneration cap are implemented here; the issue requires changing the post-regeneration route and its Medium-only pass. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | touched | This file defines the routing thresholds, regeneration cap, surgical repair steps, and reviser brief that must change for blocker and Medium passes. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | touched | Wave 4R is sequenced here, and its current instructions say only blocking findings are repaired. |
| `src/superclaude/commands/workflow.md` | touched | Its behavioral summary says Medium and Note findings are never repaired, which conflicts with the requested separate Medium pass. |
| `src/superclaude/core/WORKER-CONTRACT.md` | touched | The workflow rule at the contract’s dated decision entry says more than six blockers force regeneration up to three times and each run regenerates at most once. |
| `src/superclaude/agents/workflow-reviser.md` | touched | Its role and method limit edits to blocking findings and say to leave Medium findings alone; the requested Medium pass needs a narrowly scoped exception. |
| `src/superclaude/output-styles/pragmatic.md` | touched | The shared severity rules say Medium findings never trigger a fix pass, and the issue explicitly requires changing that wording for workflow plan review. |
| `src/superclaude/agents/reflect-reviewer.md` | touched | The issue lists this file as a copy of the shared “Medium never triggers a fix pass” rule that must be reconciled for workflow review. |
| `src/superclaude/agents/rf-qa.md` | touched | The issue lists this file among copies of the shared Medium-finding rule to inspect and align where it governs workflow plan review. |
| `src/superclaude/agents/rf-qa-qualitative.md` | touched | The issue lists this file among copies of the shared Medium-finding rule to inspect and align where it governs workflow plan review. |
| `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` | touched | The issue identifies this prompt as a copy of the shared Medium-finding rule to inspect and update if it serves the workflow review loop. |
| `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` | touched | The issue identifies this prompt as a copy of the shared Medium-finding rule to inspect and update if it serves the workflow review loop. |
| `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` | touched | The issue identifies this prompt as a copy of the shared Medium-finding rule to inspect and update if it serves the workflow review loop. |
| `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` | touched | The issue identifies this prompt as a copy of the shared Medium-finding rule to inspect and update if it serves the workflow review loop. |
| `src/superclaude/templates/documents/agent_template_qa.md` | touched | The issue lists this template as a copy of the shared Medium-finding rule to inspect and update if it describes workflow review behavior. |
| `src/superclaude/templates/documents/skill_template.md` | touched | The issue lists this template as a copy of the shared Medium-finding rule to inspect and update if it describes workflow review behavior. |
| `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` | touched | The issue lists this workflow template as a copy of the shared Medium-finding rule to inspect and align with the new workflow pass. |
| `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` | touched | The issue lists this workflow template as a copy of the shared Medium-finding rule to inspect and align with the new workflow pass. |
| `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | copy | This is the plugin mirror of the source routing script, so it must carry the same routing change. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | copy | This is the plugin mirror of the source remediation reference, so it must carry the same protocol wording. |
| `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` | copy | This is the plugin mirror of the source workflow skill, so it must carry the same Wave 4R sequence. |
| `plugins/superclaude/commands/workflow.md` | copy | This is the plugin mirror of the source workflow command, so its repair summary must match the new behavior. |
| `plugins/superclaude/agents/workflow-reviser.md` | copy | `tests/agents/test_workflow_reviser_readonly.py` compares this file byte-for-byte with `src/superclaude/agents/workflow-reviser.md`, and the plugin file is the tracked mirror. |
| `docs/designs/surgical-remediation.md` | wording-pin-doc | Its routing table says that zero blockers means no fix pass regardless of Medium findings, which would be false after adding the separate Medium pass. |
| `docs/developer-guide/review-severity-rule.md` | wording-pin-doc | Its severity summary says Medium and Note findings never start a fix pass, so it must be reconciled with the workflow-specific exception. |
| `docs/user-guide/commands.md` | wording-pin-doc | Its workflow repair description says Medium findings are never repaired and regeneration happens at most once, both of which need updating. |
| `tests/skills/test_workflow_remediation.py` | wording-pin-test | It asserts the current route cases, the more-than-six-blocker regeneration cap, and exact protocol wording that the new route and sequencing change. |
| `tests/skills/test_worker_contract.py` | wording-pin-test | The issue identifies this as the contract test to update if the standing regeneration wording changes. |
| `tests/agents/test_workflow_reviser_readonly.py` | wording-pin-test | It checks the reviser’s scope-related reference text and pins the source/plugin byte-for-byte relationship. |
| `tests/skills/test_review_severity_mapping.py` | wording-pin-test | Its assertions read the shared severity wording in `pragmatic.md`, including the Medium finding’s reviser-brief rule. |
| `tests/skills/test_review_severity_rule.py` | wording-pin-test | Its module description says minor findings never trigger a fix pass, and it extracts and checks the shared severity bullets. |
| `tests/skills/test_implement_severity_static.py` | wording-pin-test | It asserts the old “never starts a fix pass” wording while the issue explicitly preserves the separate `/sc:implement` severity model. |