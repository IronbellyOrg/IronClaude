persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Coverage evidence omits explicit scope exclusions, reader-based line classification, known-valid mutation baselines and the whole-line 20,000-character check. The plan includes these obligations; correcting the evidence does not change implementation.","refs":["REQ-1301002","REQ-1301003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":22,"line_end":23},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":52,"line_end":52},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":34,"line_end":34},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":66,"line_end":66},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":61,"line_end":61},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":93,"line_end":93},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":159,"line_end":159}]}
```

reviewer_model_self_report: claude-gw-tier2[1m] (session-supplied identifier; underlying model identity is not independently exposed).

```yaml
calibration:
  per_finding:
    F1: 0.88
```
