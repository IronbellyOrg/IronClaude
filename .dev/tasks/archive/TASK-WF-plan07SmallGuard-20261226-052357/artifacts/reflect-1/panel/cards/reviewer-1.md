persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"If .claude is itself a link, a refs link straight into its real folder plus a README link leading out passes both checks, and the scaffold writes inside .claude/. The stated limit does not cover this.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":80,"line_end":100},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":107,"line_end":138},{"role":"spec","path":"src/superclaude/cli/init_lite.py","line_start":206,"line_end":233}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The by-hand run nests uv run under the seeded HOME, so uv writes .cache/uv there and the required identical before and after listings of that home cannot match.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":106,"line_end":111},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":69,"line_end":74}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"No test or criterion checks the advice in the new agent and template note (--force, superclaude update, .bak naming), so a note without it passes everything although the source requires the core note.","refs":["C-1239"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":139,"line_end":147},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/source.md","line_start":27,"line_end":27}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Goal and changelog say any way to a scaffold file through .claude/ is refused, but a scaffold file that is itself a link passing through .claude/ and ending outside is not. Nothing is written into .claude/.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":161,"line_end":161}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Reuse with an already complete receipt leaves fresh false even when links move back to an older version, so cleanup can delete the newer version in the same run; the download path would keep it one run.","refs":["C-0526"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md","line_start":123,"line_end":123},{"role":"spec","path":"src/superclaude/cli/install_codegraph.py","line_start":368,"line_end":404}]}
```


```yaml
calibration:
  per_finding:
    F1: 0.98
    F2: 0.78
    F3: 0.9
    F4: 0.98
    F5: 0.96
```
