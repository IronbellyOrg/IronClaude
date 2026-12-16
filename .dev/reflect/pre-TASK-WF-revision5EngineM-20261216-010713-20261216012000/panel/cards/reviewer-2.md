persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 updates release command names but omits the status-output expectation: the release test still requires the removed installed field, so its documented check cannot pass for the specified implementation.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/TASK-WF-revision5EngineM-20261216-010713.md","line_start":177,"line_end":184},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md","line_start":39,"line_end":39},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-010713/source.md","line_start":49,"line_end":49}]}
```
reviewer_model_self_report: GPT-5.5; the brief's haiku model-class label does not identify the model running this review.

```yaml
calibration:
  per_finding:
    F1: 0.88
```
