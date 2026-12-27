1666 part 02: the recorder pass rule change.

Coordinator order (2026-12-27, task task_a1e9f8f4416f): "1666 part 02: The owner ordered approvals and open questions decided by /sc:decide (chat, 2026-12-27). Run 20261227T074224Z-jev-guard-1790-1666 picked: not your rule as written. Adopt: the recorder sum equals exactly a saved-reply sum computed by separate code, does not exceed the client total, and a session fails if its shortfall against the client total is above 3% in any token kind. Record it as Decide's pick, freeze only after that code exists and its tests pass, then confirm the freeze order as you proposed. Plan the change and send me the path and hash. The task is still yours."

Decide result: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/decide/20261227T074224Z-jev-guard-1790-1666/result.json, decision d4, pick o3, confidence moderate. Rationale, verbatim: "The original 1% cannot be met for a reason not yet explained, and more exploring (o4) has no clear end. The proposed rule as written (o1) can hardly fail: if F is derived the same way as R they match by construction, and any amount of missing usage passes. Separate code for F keeps the check independent, and a 3% cap still catches a recorder that loses whole files or calls. The 3% is set from three sessions outside the 12, before the freeze."

Freeze order as proposed to the coordinator: the plan and all pass rules are frozen, each saving's own cases and scorer are frozen before that saving's first scored call, and the freeze is made only after question 1 is answered.

The part this changes: .dev/issues/1666/parts/02-recorder-check.md. Exploration it follows: artifacts/exploration.md of package TASK-WF-exploreRecorderG-20261227-070122.

Scope: work only in .dev/eval-workspaces/exp-cost-recording/ and this package. No eligibility walk, no choice of the 12, no verdict.

## Revision 1

- Replaces package: TASK-WF-ruleCheck-20261227-074400 (archived under .dev/tasks/archive/TASK-WF-ruleCheck-20261227-074400/)
- Review report: .dev/reflect/pre-ruleCheck-20261227074600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-ruleCheck-20261227-074647 (archived under .dev/tasks/archive/TASK-WF-ruleCheck-20261227-074647/)
- Review report: .dev/reflect/rereview-ruleCheck-20261227075300/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
