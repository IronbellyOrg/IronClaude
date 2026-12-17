persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: GPT-5.5 (reviewer_model_self_report)

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Blocking (Safety): job migration removes the old job before replacement succeeds, against the required preservation rule. Failed recovery also loses the disabled setting and can recreate the job enabled.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":203},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":180,"line_end":186},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":349,"line_end":349},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":183,"line_end":183}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): the migration task returns exists when the session-reuse field is absent, but the specification explicitly requires treating that missing field as not reused. Its acceptance check pins the opposite behavior.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":194,"line_end":201},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":347},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":12,"line_end":12}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): the answer step can write the first standing record before the alert step reads a corrupt waiting-state file. This contradicts the required unreadable-input-first order and no-write behavior.","refs":["REQ-1399002","REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":73,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":106,"line_end":115},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":123,"line_end":123},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":85,"line_end":85}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the coverage matrix omits the missing-field migration rule, replacement-failure preservation, release-catalogue changes and routing-list changes. Broad requirement matches hide two explicit plan contradictions.","refs":[],"citations":[{"role":"plan","path":".dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json","line_start":15,"line_end":489},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":222,"line_end":223},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md","line_start":347,"line_end":349},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md","line_start":225,"line_end":230}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.9
    F3: 0.45
    F4: 0.65
```
