persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: claude-gw-tier1b[1m]

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Update locks the Coordinator checkout's engine key, but the recorded cron tick locks the main checkout while running Coordinator code, so the two never exclude each other and tests pass anyway.","refs":["REQ-1368001","INF-008","INF-019"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":65,"line_end":65}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 2's git filter rejects any first argument outside six commands, but Task 4 sends '-c merge.autoStash=false merge' through it, so every update raises before git runs.","refs":["REQ-1368003","INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Start check imports superclaude with the calling Python, not the updated checkout's; via the documented install path it can report starts true for broken new code.","refs":["INF-008","INF-019","INF-024"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":75,"line_end":75}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"A git time limit can kill the merge half way, leaving mixed files and a git lock, and the command then exits 3 without reporting the previous commit; no test covers it.","refs":["INF-026","INF-027"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":62,"line_end":62},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":75,"line_end":76}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"No test makes a tracked file's timestamp stale with unchanged content, so the index byte comparison passes even without the no-index-write protection the spec says to check.","refs":["INF-016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":66,"line_end":70},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md","line_start":62,"line_end":62}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Existing doc text saying the command writes only its own state files, and the user guide's exit-code list without 6, become false and no task corrects them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":36},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":145,"line_end":145}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"The branch is checked before the locks and not again after them, so a branch switch during the wait lets the merge move a branch other than Coordinator.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"An unstaged local deletion of a file the update changes is likely restored by git without refusal (not run); no test case covers it.","refs":["REQ-1368003","INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":41,"line_end":41},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":100,"line_end":111}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"'Ledger job locks only for its final write' is untrue of the --add path, and holding the ledger lock across merge and start check can make --add calls time out.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":96,"line_end":96}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The nothing-calls-it test searches only src/superclaude although 'not switched on' also covers scripts, scheduled jobs and hooks.","refs":["INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":128,"line_end":128}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The page is told to say a fetch updates only the remote-tracking reference, but a fetch also writes FETCH_HEAD and new objects.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":42,"line_end":42},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"A timed-out fetch is a failed fetch reported as fetch-failed in Task 2, but any git timeout exits 3 with no answer in Task 5.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":64,"line_end":64},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":126,"line_end":126}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 1 says the section adds no absolute path, yet requires call lines with the absolute install path.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md","line_start":36,"line_end":38}]}
```

```yaml
calibration:
  calibrator_model_class: opus
  C: 0.82
  per_finding:
    F1: 0.84
    F2: 0.90
    F3: 0.80
    F4: 0.74
    F5: 0.60
    F6: 0.80
    F7: 0.72
    F8: 0.72
    F9: 0.70
    F10: 0.82
    F11: 0.85
    F12: 0.80
    F13: 0.74
```
