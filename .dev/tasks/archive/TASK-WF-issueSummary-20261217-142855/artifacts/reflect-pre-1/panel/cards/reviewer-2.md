persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The plan omits the required full test suite, lint and sync checks. It schedules only the two installer test files, leaving required verification work absent.","refs":["INF-005"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/source.md","line_start":16,"line_end":16},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md","line_start":45,"line_end":48},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md","line_start":58,"line_end":61}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 4 replaces the required live-session checks with source reading and permits 'not checked'. It can finish without verifying fresh-session silence, subagent silence or manual activation.","refs":["REQ-1252004","REQ-1252005"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/source.md","line_start":25,"line_end":25},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/source.md","line_start":60,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md","line_start":71,"line_end":76}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage matrix omits the source requirement to document an optional, backed-up migration for existing users. Task 5 already covers it, so only the coverage record is incomplete.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/source.md","line_start":14,"line_end":14},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md","line_start":92,"line_end":92},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/artifacts/reflect-pre-1/reviewer-briefs/reviewer-2.md","line_start":16,"line_end":36}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.75
    F2: 0.85
    F3: 0.7
```
