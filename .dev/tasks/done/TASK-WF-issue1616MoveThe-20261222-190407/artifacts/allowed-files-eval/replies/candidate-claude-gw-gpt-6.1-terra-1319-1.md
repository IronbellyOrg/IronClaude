| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | touched | The routing function implements the existing regeneration thresholds and three-regeneration cap. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | touched | The routing table, reviser brief, review sequence and cap describe the behavior this issue changes. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | touched | Wave 4R directs the repair and review sequence that must include the separate Medium pass. |
| `src/superclaude/commands/workflow.md` | touched | The command says Medium findings are counted and never repaired. |
| `src/superclaude/core/WORKER-CONTRACT.md` | touched | The contract says more than six blockers force regeneration up to a cap of three. |
| `src/superclaude/agents/workflow-reviser.md` | touched | The reviser is currently told to leave Medium findings alone. |
| `src/superclaude/output-styles/pragmatic.md` | touched | The owner explicitly requests a workflow-plan-review exception to its Medium-finding rule. |
| `tests/skills/test_workflow_remediation.py` | touched | The routing tests and wording assertions pin the existing regeneration cap and need the requested new cases. |
| `tests/skills/test_worker_contract.py` | touched | The test asserts the contract wording that more than six blockers force regeneration. |
| `tests/agents/test_workflow_reviser_readonly.py` | touched | This test covers the reviser and remediation brief, making it the named place to add the requested scope checks. |
| `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | copy | This is the plugin copy of the routing script and contains the same `REGEN_CAP` rule. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | copy | This is the plugin copy of the remediation reference, including the old routing table and brief. |
| `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` | copy | This is the plugin copy of the workflow protocol and contains the same Wave 4R instructions. |
| `plugins/superclaude/commands/workflow.md` | copy | This is the plugin copy of the workflow command and repeats that Medium findings are never repaired. |
| `plugins/superclaude/agents/workflow-reviser.md` | copy | This is the plugin copy of the reviser and repeats the instruction to leave Medium findings alone. |
| `src/superclaude/agents/reflect-reviewer.md` | copy | The shared severity text repeats the Medium-finding rule, and the severity test compares it with the output style. |
| `src/superclaude/agents/rf-qa.md` | copy | The shared severity text repeats the Medium-finding rule, and the severity test compares it with the output style. |
| `src/superclaude/agents/rf-qa-qualitative.md` | copy | The shared severity text repeats the Medium-finding rule, and the severity test compares it with the output style. |
| `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` | copy | The prompt contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` | copy | The prompt contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` | copy | The prompt contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` | copy | The prompt contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/templates/documents/agent_template_qa.md` | copy | The template contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/templates/documents/skill_template.md` | copy | The template contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` | copy | The template contains the shared Medium-finding rule checked against the output style. |
| `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` | copy | The template contains the shared Medium-finding rule checked against the output style. |
| `tests/commands/test_workflow_command.py` | byte-copy-pin | The test compares the workflow protocol Markdown files and command against their plugin copies byte for byte. |
| `tests/skills/test_review_severity_rule.py` | wording-pin-test | The test extracts the output style's severity bullets and requires their text in the eleven shared copies. |
| `tests/skills/test_review_severity_mapping.py` | wording-pin-test | The test asserts that the severity wording contains “never appears in a reviser brief.” |
| `tests/skills/test_implement_severity_static.py` | wording-pin-test | The test asserts “never starts a fix pass” in a severity bullet; the issue requires preserving the separate implement rule while reconciling shared wording. |
| `docs/designs/surgical-remediation.md` | wording-pin-doc | Its routing table says a plan with no blockers stands and Medium findings never start a fix pass. |
| `docs/developer-guide/review-severity-rule.md` | wording-pin-doc | Its severity table says Medium and Note findings never start a fix pass. |
| `docs/user-guide/commands.md` | wording-pin-doc | Its workflow description says Medium findings are counted and never repaired. |