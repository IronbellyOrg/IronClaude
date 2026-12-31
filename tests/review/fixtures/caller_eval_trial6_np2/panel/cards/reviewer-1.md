persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"remediation-source.md, which the source delegates requirements to, is absent from this checkout, so INF-002 and the restated AC6 limits are unverified.","refs":["INF-002"],"citations":[{"role":"spec","path":"source.md","line_start":1,"line_end":1},{"role":"plan","path":"plan.md","line_start":19,"line_end":21}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4 acceptance runs live-check/orca_close_repro.py, which is absent from this checkout and created by no task, so the check cannot start.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":69,"line_end":69,"quote":"live-check/orca_close_repro.py"}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 requires make verify-sync to pass, but no task runs make sync-dev, so .claude/skills/ccsession-tag would be stale or missing and the check fails.","refs":[],"citations":[{"role":"plan","path":"plan.md","line_start":82,"line_end":82,"quote":"make verify-sync"}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Detached shims no longer die with their terminal, so stale ones can fill all six ports and block launches until stopped by hand; the planned CHANGELOG text does not say so.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":78,"line_end":78}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.88
    F3: 0.90
    F4: 0.60
```
