persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The plan omits the required final full-suite run, lint check, and clean-base comparison of full-suite failures.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":198,"line_end":198},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md","line_start":163,"line_end":169}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Tasks 5 and 6 require passing checks whose prerequisites are deferred to Tasks 6 and 7, so the stated execution order cannot pass its acceptance checks.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md","line_start":99,"line_end":99},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md","line_start":107,"line_end":114},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md","line_start":122,"line_end":126},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":180,"line_end":180}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Task 9 conditionally directs an installer edit outside the specification's explicit allowed file set.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md","line_start":152,"line_end":152},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":200,"line_end":202}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The coverage matrix omits requirement-bearing spans, including individual test cases, protocol-test changes, final verification, and the allowed-file boundary; its percentage covers only selected requirements.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":178,"line_end":185},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":188,"line_end":193},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md","line_start":198,"line_end":202}]}
```

reviewer_model_self_report: OpenAI assistant; exact runtime model identifier unavailable.

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.85
    F3: 0.50
    F4: 0.60
```
