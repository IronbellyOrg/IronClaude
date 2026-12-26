persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: ChatGPT; exact model identifier unavailable

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The git gate rejects the planned merge call because its first post-prefix argument is -c, not an allowed command. Successful-update acceptance cases cannot pass as written.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":100,"line_end":111}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The updater locks the updated checkout's engine key, but the engine locks its scanned root. Tests holding the updater's same key can pass without excluding the relevant scheduled engine job.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":107,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":65,"line_end":65}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The default start check imports the updater's installation rather than requiring the updated checkout's code. Broken updated code can therefore receive starts=true and exit 0; patched checks do not detect this.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":110,"line_end":110},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":128},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":65,"line_end":75}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"One occurrence of index cannot prove preservation assertions exist in every state test. The fixtures also do not require a metadata-refresh challenge, leaving the required no-index-write proof incomplete.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":66,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":83,"line_end":83},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":62,"line_end":62}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The nothing-calls-it test searches only part of the package source, excluding repository scripts and workflow configuration covered by the declared boundary. It can pass while automatic activation exists.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":135},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":60,"line_end":60}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Keeping the existing interface text unchanged preserves its claim that the group writes only its own state files, contradicting the new checkout-mutating update command. Consumer-unknown; non-blocking.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":43}]}
```

```yaml
calibration:
  calibrator_model_class: opus
  C: 0.77
  per_finding:
    F1: 0.87
    F2: 0.80
    F3: 0.77
    F4: 0.76
    F5: 0.74
    F6: 0.72
```
