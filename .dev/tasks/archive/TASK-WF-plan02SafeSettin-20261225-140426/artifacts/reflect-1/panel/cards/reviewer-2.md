persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): the plan omits the required prohibition on parallel work with default-plugin/browser changes, unused-code removal and copy-loop consolidation, and omits the requirement that this work finishes first.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":198,"line_end":204},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/TASK-WF-plan02SafeSettin-20261225-140426.md","line_start":17,"line_end":30}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Decision): linked-hook acceptance tests never exercise a failed backup of a live link, so acceptance can pass code that overwrites or changes permissions on the target after its backup fails.","refs":["INF-027"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":94,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/TASK-WF-plan02SafeSettin-20261225-140426.md","line_start":62,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/TASK-WF-plan02SafeSettin-20261225-140426.md","line_start":158,"line_end":170}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the inferred coverage table omits source clauses covering accepted limits, architecture, existing backup messages, completed-backup permissions, ordinary-hook behavior, manual-command restrictions and scope exclusions.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":8,"line_end":8},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":26,"line_end":27},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":35,"line_end":39},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":96,"line_end":96},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":175,"line_end":175},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/source.md","line_start":208,"line_end":212},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-140426/artifacts/reflect-1/artifacts/inferred-requirements.md","line_start":1,"line_end":68}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.6
    F2: 0.78
    F3: 0.86
```
