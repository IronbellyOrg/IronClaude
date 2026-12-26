persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 4 makes restore write files without a write flag, although the spec requires a flag before any write or removal. Its acceptance checks allow this forbidden behavior.","refs":["REQ-1442007","REQ-1442009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":87,"line_end":94},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":60,"line_end":62}]}
```

```yaml
calibration:
  card_score: 0.67
  per_finding:
    F1: 0.8
```
