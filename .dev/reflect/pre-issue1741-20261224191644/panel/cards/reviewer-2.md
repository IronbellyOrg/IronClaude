persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): Task 1 excludes digit-bearing field names from its list exemption, newly flagging ordinary short field lists that pass today. This contradicts the required no-increase behavior.","refs":["REQ-1741001","REQ-1741003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":30,"line_end":35},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":46,"line_end":48}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): Task 3 prints issue numbers and requires per-issue verdicts, while the specification requires counts-only reporting. The comparison output and acceptance check must be reconciled.","refs":["REQ-1741004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":74,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":21,"line_end":21}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Note: The coverage matrix omits the planning route, trial hold, tests-first instruction, caller-test requirement and conditional duplicate-follow-up action. Tests-first and caller checks are implemented in the plan but unmapped.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":7,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":30,"line_end":31},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":38,"line_end":38}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The three additional name and value shapes are authorized expansion under the coordinator comment quoted in the plan, replacing their original follow-up-only treatment.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":20,"line_end":20},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":38,"line_end":38}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.80
    F2: 0.50
    F3: 0.65
    F4: 0.90
```
