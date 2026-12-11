persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 excludes stale Dispatch-associated cut tails because production joining leaves them unjoined. Its Orca-joined test does not establish the source's untracked-session boundary; resolve that scope decision before execution.","refs":["INF-001","INF-039"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":54,"line_end":57},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md","line_start":3,"line_end":3},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md","line_start":28,"line_end":28}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The coverage matrix omits the source's release-and-Coder-template rollout boundary, and the plan Goal omits it too. Record it as an outcome limit, not as an added release task.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md","line_start":13,"line_end":13},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/reflect/pre-TASK-WF-remediationSourc-20261210-214456-20261210214654/artifacts/coverage.yaml","line_start":1,"line_end":24}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.8
    F2: 0.65
```
