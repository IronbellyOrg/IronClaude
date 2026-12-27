persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: "OpenAI ChatGPT; exact model identifier unavailable (reviewer self-report)"

## Findings block
```findings-v2
{"id":"F1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Two matrix task labels are unsupported: the always-run-both-Run-checks rule belongs to Task 2, not Task 1; keeping the issue open is not handled by Task 3's typed-send edit. This is a mapping-only error, not missing implementation.","refs":["INF-015","INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/artifacts/reflect-pre/artifacts/coverage-union.json","line_start":146,"line_end":152},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/artifacts/reflect-pre/artifacts/coverage-union.json","line_start":209,"line_end":215},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":60,"line_end":64},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md","line_start":95,"line_end":103},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md","line_start":120,"line_end":120},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md","line_start":127,"line_end":127}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.78
```
