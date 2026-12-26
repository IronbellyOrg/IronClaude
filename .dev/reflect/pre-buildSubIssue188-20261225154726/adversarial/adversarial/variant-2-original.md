persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

**Verdict: FAIL.** Two blocking defects change which historical cases can enter the experiment.

| Status | Result |
|---|---|
| DONE | Checked all five assigned coverage rows, all seven acceptance checks and all seven required failing-first tests against the source documents. |
| NEXT | Correct the two selection defects before execution. |

### Coverage verdicts

| Assigned requirement | Verdict |
|---|---|
| Frozen case list (INF-003) | FAIL: preparation ignores the required starting snapshot list and adds eligibility restrictions. |
| Frozen snapshot records (INF-004) | PASS: tasks specify all three snapshot roles, hashes, sizes and checks against files on disk. |
| Case tests (INF-005) | PASS: all seven required failing-first tests appear in acceptance criteria. |
| Exact compliance with the sub-issue (INF-006) | FAIL: the two findings below contradict or omit source requirements. |
| Specification files and oversized generated records (INF-010) | PASS: the plan includes the specification folder and requires an exclusion list with measured counts and hashes. |

The excerpt correctly maps the seven acceptance checks and seven failing-first tests. Sharing an archive between identical snapshot trees is not itself a defect: every selected case still has three recorded snapshot roles.

### Findings

1. **Blocking (Missing): preparation does not use or check the required starting snapshot list.** The source explicitly names that input at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md:26`. The plan instead reconstructs candidates from live ledgers and draws from them without comparing against that list at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:38` and `:55`. The coverage matrix has no separate row for this requirement. Add the missing input reconciliation and a check that exposes discrepancies rather than silently changing the starting pool.

2. **Blocking (Decision): the eligibility rule silently becomes stricter.** The plan requires a completion record, the second review and an acceptance-criteria block at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md:40`. These are not eligibility conditions in `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md:175-181`. A case satisfying the stated rule but missing its second-review file would be removed before the draw, changing counts and selection. Keep eligibility faithful to the source and handle missing replay inputs explicitly.

No commands or tests were run, and no files were changed. This checks the proposed work, not whether archive restoration actually succeeds.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): prepare ignores the required starting snapshot list. Its live-ledger census and draw have no reconciliation check, so the initial case pool can silently differ from the specified input; the coverage matrix omits this requirement.","refs":["INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":63}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): eligible adds completion, second-review and criteria-block requirements absent from the specified selection rule. A case meeting that rule but lacking its second review is silently removed before the draw, changing the eligible count and selected cases.","refs":["FR-2","INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":181},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":55}]}
```

reviewer_model_self_report: claude-fable-5-2; session hook reports routing label claude-gw-tier2[1m].

## Blind calibration (confidence-calibrator, opus)

```yaml
calibration:
  card_confidence: 0.70
  per_finding:
    F1: 0.66
    F2: 0.72
```
