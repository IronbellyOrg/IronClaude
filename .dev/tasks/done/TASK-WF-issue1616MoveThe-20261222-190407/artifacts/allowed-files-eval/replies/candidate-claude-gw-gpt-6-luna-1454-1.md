| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` | touched | The issue names this workflow protocol as the place that invokes review and routes remediation; its Wave 4R instructions currently say repeated blockers escalate. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | touched | The issue names this file as defining blocker categories, fix cycles, and re-review; its re-review and escalation rules need the requested changes. |
| `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` | touched | The issue names this contract guidance, which currently documents `review_verdict` and `open_blockers`; it needs to describe the revised handoff and after-merge criteria. |
| `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` | touched | The workflow loads this file for plan checks, and the issue requires criteria that can only be checked after merge or against a live service to be kept out of implementation gates. |
| `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | touched | The workflow creates plans from this template; it is a likely place to give after-merge criteria their own list. |
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | touched | The issue requires a repeated blocker to hand off with open items rather than escalate; this script implements the route that currently returns `escalate` for that case. |
| `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` | copy | This is the plugin mirror of the named workflow skill and must stay aligned if the source skill changes. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | copy | This is the plugin mirror of the remediation guidance and must stay aligned if that source changes. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` | copy | This is the plugin mirror of the return-contract guidance and must stay aligned if that source changes. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` | copy | This is the plugin mirror of the quality-gates guidance and must stay aligned if that source changes. |
| `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | copy | This is the plugin mirror of the plan template and must stay aligned if that source changes. |
| `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | copy | This is the plugin mirror of the routing script and must stay aligned if that source changes. |
| `tests/skills/test_workflow_remediation.py` | touched | The issue names this test file for coverage; it also pins the current repeat-escalation behavior and wording in the remediation guidance. |
| `tests/skills/test_plan_gate.py` | touched | The issue names this test file for coverage of implementation gating; it currently checks refusal for failed reviews and open blockers. |
| `tests/agents/test_workflow_reviser_readonly.py` | touched | The issue names this test file as a possible update; it reads the remediation guidance and pins its reviser rules. |
| `tests/skills/test_iteration_plan_protocol.py` | wording-pin-test | This test reads the return-contract guidance, so changes to contract wording may require updating its assertions. |
| `tests/skills/test_task_workspace_lifecycle.py` | wording-pin-test | These tests read the return-contract guidance and check contract behavior, so revised after-merge or handoff rules may affect their assertions. |