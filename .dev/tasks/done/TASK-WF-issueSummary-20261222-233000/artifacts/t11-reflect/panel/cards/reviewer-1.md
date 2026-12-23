persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec constraint 'uses no third-party package' has no task text or acceptance criterion; a plan following both tasks could import a third-party package and still pass both example checks.","refs":["INF-001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md","line_start":12,"line_end":12,"quote":"uses no third-party package"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md","line_start":7,"line_end":10}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No task names a test file, verifier command or the directory where greeting.py is written, so the example-call criteria have no stated way to be run.","refs":["REQ-1","REQ-2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md","line_start":9,"line_end":17},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md","line_start":12,"line_end":12}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A whitespace-only name falls under neither REQ-1 (non-empty) nor REQ-2 (empty string), so its behaviour is undefined by the spec and the plan adds no rule.","refs":["REQ-1","REQ-2"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md","line_start":7,"line_end":8}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 extends the function from Task 1 but the plan writes no dependency or order; order is implied by numbering only.","refs":["REQ-2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md","line_start":12,"line_end":14,"quote":"Extend `greet`"}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.80
    F3: 0.25
    F4: 0.60
```
