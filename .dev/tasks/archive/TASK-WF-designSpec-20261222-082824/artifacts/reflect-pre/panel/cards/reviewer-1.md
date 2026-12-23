persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The plan drops the spec's 'level-2' limit on headings after Priority. The Task 8 acceptance check ('only non-wrapper heading after Priority') fails for ISSUE-FULL.md, whose Pick-up note has level-3 headings.","refs":["REQ-1301003","REQ-1301002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":21,"line_end":21,"quote":"after `## Priority` only the template's closing headings follow"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":136,"line_end":136,"quote":"only non-wrapper heading after `## Priority`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":48,"line_end":48,"quote":"the non-wrapper level-2 headings after Priority equal the template's closing set"},{"role":"spec","path":"src/superclaude/core/ISSUE-FULL.md","line_start":265,"line_end":301,"quote":"### Read this first (30 seconds)"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraints require the new test to be 'committed red' before template edits. The source says only to write and run it, and the plan elsewhere says push nothing and leave staging to the coordinator.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md","line_start":26,"line_end":26,"quote":"The new test is committed red before any template edit"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md","line_start":97,"line_end":97,"quote":"Write the new test first; run it alone"}]}
```

reviewer_model_self_report: claude-gw-tier1b (1M-context variant), running as reflect-pre reviewer 1.

```yaml
calibration:
  per_finding:
    F1: 0.80
    F2: 0.70
```
