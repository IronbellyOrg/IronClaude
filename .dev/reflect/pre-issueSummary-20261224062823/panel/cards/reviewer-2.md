persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The plan omits the source's full-suite, lint, sync and overall allowed-file diff checks. Its coverage matrix also misses that verification instruction, so every planned check can pass without completing required verification.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/source.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/TASK-WF-issueSummary-20261224-062634.md","line_start":89,"line_end":93}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.6
```
