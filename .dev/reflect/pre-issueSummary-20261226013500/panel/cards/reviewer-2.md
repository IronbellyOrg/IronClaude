persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): The submitting session is not assigned two required PR statements: no repository tool creates auto/upstream/... branches, and the documentation-index edit is outside the issue's file list. The coverage table omits these binding requirements.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":29,"line_end":30},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/source.md","line_start":105,"line_end":105},{"role":"spec","path":".dev/issues/1418/decisions.md","line_start":17,"line_end":18},{"role":"spec","path":".dev/reflect/pre-issueSummary-20261226013500/reviewer-briefs/reviewer-2.md","line_start":798,"line_end":818}]}
```
reviewer_model_self_report: claude-fable-5-2; session model label: claude-gw-tier2[1m]

```yaml
calibration:
  card_C: 0.63
  per_finding:
    F1: 0.65
```
