persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The live-read step omits the five board iteration values and two completed owner changes, so the plan can publish without satisfying the source's required live verification.","refs":["INF-021"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md","line_start":11,"line_end":13,"quote":"Facts already true (read them from the live state, do not redo the writes)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":57,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":68,"line_end":73},{"role":"spec","path":".dev/research/release-planning-20261127/william-removal/reassign-rows.tsv","line_start":17,"line_end":18},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":215,"line_end":232}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The supplied coverage slice omits the source requirement that the builder work under the general IronFlow coordinator's supervision; the plan does retain coordinator escalation.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md","line_start":9,"line_end":9,"quote":"You are a supervised builder for the general IronFlow coordinator session."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/artifacts/reflect-1/reviewer-briefs/reviewer-2.md","line_start":499,"line_end":506},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":180,"line_end":180}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.75
    F2: 0.65
```
