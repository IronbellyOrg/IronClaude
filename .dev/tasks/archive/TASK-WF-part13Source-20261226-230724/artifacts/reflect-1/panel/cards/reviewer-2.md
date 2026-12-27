persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 1 removes the shared SHA constant but explicitly retains a test that reads it. That test also expects the removed installation behavior. The required whole-file pass cannot occur before Task 2. Move the dependent test removal into Task 1 or combine the tasks.","refs":["INF-005","INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":41,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":53,"line_end":54},{"role":"spec","path":"tests/cli/test_install_user_setup.py","line_start":941,"line_end":956}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Task 3's keep tests do not specify an enabled shipped catalog plugin. With only the stated legacy key, the current writer is skipped and both keep tests already pass. Specify a fixture that forces a catalog rewrite so the tests exercise preservation and produce the required failing run.","refs":["INF-001","INF-008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":91,"line_end":100},{"role":"spec","path":"src/superclaude/cli/install_user_setup.py","line_start":509,"line_end":513}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Note: The coverage matrix omits the source's ban on running this part in parallel. Although this governs coordination rather than product behavior, it is still a requirement-bearing span and must be represented separately from the prerequisite that part 10 has merged.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/source.md","line_start":31,"line_end":33},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/artifacts/reflect-1/artifacts/coverage-matrix.json","line_start":158,"line_end":172}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: The source requires an Unreleased changelog entry but its search check permits only released changelog lines. Task 5 follows the deliverable, so literal source compliance is impossible. Clarify that the new Unreleased entry is an allowed search result; do not remove the required entry.","refs":["INF-005","INF-009"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/source.md","line_start":16,"line_end":16},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/source.md","line_start":23,"line_end":23},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part13Source-20261226-230724/TASK-WF-part13Source-20261226-230724.md","line_start":137,"line_end":140}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.97
    F2: 0.9
    F3: 0.55
    F4: 0.72
```
