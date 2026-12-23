persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The plan omits the ban on third-party packages and any check for it. Both greeting acceptance checks could pass with an external dependency, violating the spec.","refs":["INF-001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md","line_start":12,"line_end":12,"quote":"The function lives in one Python file `greeting.py` and uses no third-party package."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md","line_start":5,"line_end":17}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.85
```
