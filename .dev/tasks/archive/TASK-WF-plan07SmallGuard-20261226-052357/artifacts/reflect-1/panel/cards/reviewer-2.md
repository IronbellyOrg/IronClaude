persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Task 4's regression run can invoke a real browser download through the read-only-folder installer test. Temporary HOME does not disable that path, so the run violates the source's no-network rule.","refs":["INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":149,"line_end":149},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":26,"line_end":27},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":61,"line_end":62}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The coverage record omits source clauses for seeded-home contents, parallel-work restrictions, helper disclosures, concrete link cases, case-specific assertions, loop behavior, reuse-call order and exact warning assertions. The plan includes them.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":69,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":109,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":131,"line_end":143}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.95
    F2: 0.85
```
