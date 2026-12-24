persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

## Findings block
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Quoted and underscore-joined names are accepted with 'is', so prose like 'The \"token\" is required' or 'the access_token is expired' is newly flagged.","refs":["REQ-1741001","INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":55,"line_end":55},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":46,"line_end":46}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"A field list inside a code span, `token: id,name`, is newly flagged: the closing backtick stays on the value and defeats the list-of-names rule.","refs":["REQ-1741001","REQ-1741003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":33,"line_end":35},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":46,"line_end":46}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Grouped numbers such as 'max token: 128,000' or 'token is 4,096' are newly flagged, because any digit means the value is not a list.","refs":["REQ-1741001","INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":35,"line_end":35},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/source.md","line_start":22,"line_end":22}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Quoted commands after 'token is' and literals such as \"token\": null or next_token = None are newly flagged; no exemption, test or stated limit covers them.","refs":["REQ-1741001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":32,"line_end":35}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reference exemption matches only the start of a value, so a value beginning with a dollar sign and capital letter after an underscore-joined name stays missed.","refs":["REQ-1741001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261224-191452/TASK-WF-issueSummary-20261224-191452.md","line_start":57,"line_end":57}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.88
    F3: 0.87
    F4: 0.85
    F5: 0.72
```
