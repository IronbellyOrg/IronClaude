| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | touched | Wave 4 invokes the first review, and Wave 4R describes repeat-blocker escalation and the final handoff. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | touched | The routing table sends a repeated blocker to escalation, and the re-review brief scopes review to changed lines and prior blockers. |
| `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` | touched | The contract says a repeated blocker produces a failed review verdict and lists open blockers. |
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | touched | The routing code returns escalation for repeated blockers, and the plan gate refuses nonempty `open_blockers`. |
| `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | touched | The plan template puts acceptance criteria inside tasks and forbids plan-wide verification sections, so it is a likely place to define the after-merge list. |
| `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` | touched | The plan schema defines task acceptance criteria and requires every source requirement to be covered, which needs reconciliation with after-merge criteria. |
| `src/superclaude/commands/workflow.md` | touched | Its unattended-mode guidance says a repeated blocker ends the run with a failed review verdict. |
| `tests/skills/test_workflow_remediation.py` | touched | The issue asks for review and routing tests here; existing assertions require repeated blockers to escalate. |
| `tests/skills/test_plan_gate.py` | touched | The issue asks for an after-merge criterion test here; existing cases refuse failed verdicts and nonempty blocker lists. |
| `tests/agents/test_workflow_reviser_readonly.py` | touched | The issue names this test for possible updates, and it checks the reviser restrictions described in the remediation reference. |
| `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` | copy | This is the plugin mirror of the workflow skill, and the workflow command test compares plugin Markdown files with their source files. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | copy | This is the plugin mirror of the remediation reference, which is included in the plugin parity test. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` | copy | This is the plugin mirror of the return-contract reference, which is included in the plugin parity test. |
| `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | copy | This is the plugin twin of the remediation script; the remediation test compares their bytes. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | copy | This is the plugin mirror of the bundled plan template, covered by the plugin Markdown parity test. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` | copy | This is the plugin mirror of the workflow quality-gate reference, covered by the plugin Markdown parity test. |
| `plugins/superclaude/commands/workflow.md` | copy | This is the plugin mirror of the workflow command, and the command test compares the two files. |
| `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` | byte-copy-pin | The workflow command test requires this template and the bundled workflow skill template to have identical bytes. |
| `tests/commands/test_workflow_command.py` | byte-copy-pin | Its tests compare the bundled plan template with the source template and compare the workflow plugin files with their source files. |
| `docs/designs/surgical-remediation.md` | wording-pin-doc | The design describes re-review as “changed lines plus prior blockers” and describes an older failed-verdict handoff. |
| `docs/user-guide/commands.md` | wording-pin-doc | The workflow command guide describes the existing bounded review and repeat-blocker behavior. |
| `docs/user-guide/flags.md` | wording-pin-doc | The workflow flags guide describes the current repeat-blocker stop. |
| `docs/getting-started/upgrading.md` | wording-pin-doc | The upgrade guide says plan review stops early when the same blocker returns twice. |
| `src/superclaude/core/WORKER-CONTRACT.md` | wording-pin-doc | The standing-order section says a repeated blocker goes to the owner, which differs from the requested implementation handoff. |