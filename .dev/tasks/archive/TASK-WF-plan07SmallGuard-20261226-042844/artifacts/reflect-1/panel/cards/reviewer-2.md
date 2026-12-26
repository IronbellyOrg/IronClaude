persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The command prefix creates a shared temporary HOME outside each test's tmp_path, and no task supplies the required per-test home setup. The source's home-isolation requirement remains undelivered.","refs":["INF-016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":34,"line_end":49},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":61,"line_end":61}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The manual check uses an empty temporary HOME instead of the required home seeded with settings and a personal hook. The coverage matrix also omits those setup commands, so required manual preparation is missing.","refs":["INF-027"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":69,"line_end":74},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":69,"line_end":74}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 forbids all reads outside tmp_path, but its required kept-file tests read shipped package resources through the real installers. That acceptance criterion cannot pass with the prescribed tests and change restrictions.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":45,"line_end":54}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.45
    F2: 0.65
    F3: 0.5
```
