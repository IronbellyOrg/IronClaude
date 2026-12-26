persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"No task checks unpushed commits (outside decide/shadow) or saves ignored files inside a .dev submodule before worktree removal; Task 13 wrongly says Task 7 enforces the push rule.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":135,"line_end":141},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":220,"line_end":220,"quote":"which the check of Task 7 enforces"}]}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"A checked-out .dev submodule makes the cleanup script keep the worktree (holds another checkout) and git refuses unforced removal; no task changes either, so worktrees cannot be retired.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":131,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":71,"line_end":71}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 11's 'removal keeps the worktree or saves the work' cannot fail: a local scratch clone is kept as 'not our repo' and for its nested .git, whatever Task 7 does.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":186,"line_end":186},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":196,"line_end":196}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 changes only _gate_touched; the gate's committed-copy read (_head_package) sees nothing inside a submodule, so an uncommitted delete can hide a failed review, and the only test misses it.","refs":["REQ-1442016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":147,"line_end":154},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":69,"line_end":69}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 adds the large-file exclusion only if the hook refuses via --files, but the hook checks only staged added files, so the test passes and real archives are later refused.","refs":["REQ-1442012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":103,"line_end":111},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":65,"line_end":65}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 13 updates one pinning test; test_implement_unattended, test_worker_contract and test_shadow_results_rules also pin the reworded text and would fail while its checks pass.","refs":["REQ-1442017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":222,"line_end":230},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":70,"line_end":70}]}
{"id":"F7","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"test_shadow_results_rules runs git check-ignore under .dev/, which errors inside a submodule; Task 12 searches only for tests needing files to exist, so it is missed and Task 14 fails.","refs":["REQ-1442014","REQ-1442015"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":207,"line_end":214},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":244,"line_end":244}]}
{"id":"F8","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 14 has no step for untracked or ignored files left in .dev in existing checkouts; they block the submodule and are exposed to deletion.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":236,"line_end":247}]}
{"id":"F9","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 14 converts the seven .tgz files to .zip but no step updates INDEX.tsv or the restore README, so lookup and restore point at removed files.","refs":["REQ-1442009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":238,"line_end":238},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":87,"line_end":95},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":62,"line_end":62}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 10 requires 'unknown' for a filter or fsmonitor setting, but its design (existing filter inspections, fsmonitor forced off) does not detect fsmonitor or an unselected filter.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":173,"line_end":177}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9's workflow template need not install the evidence rules file; in a CI run of the .dev repository the check would stop with 'policy missing'.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":161,"line_end":166}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6 compares git ls-files counts before and after packing with no staging step, so the count does not drop as written.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":119,"line_end":125}]}
```

```yaml
calibration:
  card_score: 0.75
  per_finding:
    F1: 0.82
    F2: 0.88
    F3: 0.82
    F4: 0.84
    F5: 0.87
    F6: 0.85
    F7: 0.86
    F8: 0.8
    F9: 0.8
    F10: 0.66
    F11: 0.68
    F12: 0.72
```
