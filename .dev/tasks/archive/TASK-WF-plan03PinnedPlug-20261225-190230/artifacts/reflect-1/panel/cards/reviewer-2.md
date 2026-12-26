persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): No task performs the required fresh install and plugin-load check on another disposable workspace. A disclosure and a settings-only trial replace it, so completion never proves that the new source installs or loads.","refs":["INF-022"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":66,"line_end":66},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":168,"line_end":175}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): The migration task's passing test selection includes pin, selecting the browser test ending in pinned before the browser change. It also selects the deferred notice test through unpinned. The task cannot pass its stated check.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":71,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":105,"line_end":105},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":133,"line_end":145}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Missing): No task adjusts the existing Ponytail opt-out fixture, which disables only two catalogue plugins before asserting no catalogue exists. The new enabled third plugin writes it, breaking the required selected and full-file passing runs.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":89,"line_end":100},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":105,"line_end":106},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":172,"line_end":172},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":65,"line_end":65}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): No task sets temporary HOME and all relevant path overrides before importing the tested code. Explicit home arguments and mocked program calls do not deliver the source's required pre-import isolation for tests and the by-hand run.","refs":["INF-030"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":83,"line_end":83},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":23,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":63,"line_end":79},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":169,"line_end":169}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: The requirement extraction omits the safe-settings prerequisite and both ordering rules for the later dangerous-mode-default and shared-copy-loop work. Its 42-row denominator is incomplete; the plan already states the latter two ordering rules.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":94,"line_end":94},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":108,"line_end":112},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/artifacts/reflect-1/artifacts/inferred-requirements.md","line_start":37,"line_end":44},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":30,"line_end":30}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.62
    F2: 0.93
    F3: 0.95
    F4: 0.42
    F5: 0.88
```
