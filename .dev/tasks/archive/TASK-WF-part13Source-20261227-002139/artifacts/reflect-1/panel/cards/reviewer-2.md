persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The coverage matrix omits the prerequisite that part 10 be merged and the ban on running alongside another part. Its coverage total therefore excludes two source conditions. Record both as coordinator checks, not product tasks.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/source.md","line_start":42,"line_end":48},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/artifacts/reflect-1/artifacts/coverage-matrix.json","line_start":2,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261227-002139/artifacts/reflect-1/artifacts/coverage-matrix.json","line_start":209,"line_end":223}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.2
```
