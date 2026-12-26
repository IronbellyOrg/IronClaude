persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): prepare ignores the required starting snapshot list. Its live-ledger census and draw have no reconciliation check, so the initial case pool can silently differ from the specified input; the coverage matrix omits this requirement.","refs":["INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":38,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":63}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): eligible adds completion, second-review and criteria-block requirements absent from the specified selection rule. A case meeting that rule but lacking its second review is silently removed before the draw, changing the eligible count and selected cases.","refs":["FR-2","INF-003","INF-006"],"citations":[{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":175,"line_end":181},{"role":"spec","path":".dev/issues/1670/sub-issues/01-cases-pin-draw-save.md","line_start":22,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-153931/TASK-WF-buildSubIssue188-20261225-153931.md","line_start":55,"line_end":55}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.66
    F2: 0.72
```
