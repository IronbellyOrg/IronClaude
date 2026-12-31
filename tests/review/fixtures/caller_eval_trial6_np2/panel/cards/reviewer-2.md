persona: qa
model_class: haiku
model: claude-haiku-5-5

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"INF-002 defers all requirements to remediation-source.md, which is absent from the snapshot. No task traces to its ACs beyond citing AC6 and doc-context.md, so coverage cannot be verified.","refs":["INF-002"],"citations":[{"role":"spec","path":"source.md","line_start":1,"line_end":1},{"role":"plan","path":"plan.md","line_start":19,"line_end":21}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 says live shim pids match before and after, but no before read is scheduled. With no listener on 4013 or 4114 both reads are empty and the check passes vacuously.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":70,"line_end":70}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 5 requires make verify-sync to pass, but it diffs src/superclaude/skills against .claude/skills (Makefile:171-198). No mirror exists in the snapshot and the four-file scope forbids adding one.","refs":["INF-003"],"citations":[{"role":"plan","path":"plan.md","line_start":82,"line_end":82},{"role":"plan","path":"plan.md","line_start":19,"line_end":19}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4 live check runs .dev/troubleshoot/.../live-check/orca_close_repro.py and writes after.txt there. Neither the directory nor the script exists in this snapshot, so the check cannot be run or verified here.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":69,"line_end":69}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 live check invokes python3 -I on a script. The user's CLAUDE.md requires uv run python and forbids python script.py, so an implementer following the plan breaks that rule.","refs":[],"citations":[{"role":"plan","path":"plan.md","line_start":69,"line_end":69}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 leftover check uses pgrep -f on the tmp copy path, which cannot match the exec'd sleep 60 (argv is 'sleep 60'). A leftover sleep would pass the check.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":29,"line_end":29},{"role":"plan","path":"plan.md","line_start":34,"line_end":34}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 teardown criterion cannot be asserted inside the test, because fixture teardown runs after it. The pgrep -f alternative on the shared SKILL_DIR path also matches other shims from that tree.","refs":["INF-001"],"citations":[{"role":"plan","path":"plan.md","line_start":44,"line_end":44}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraints fix scope at exactly four files, yet Task 4 writes after.txt under .dev/troubleshoot and the tasks write ./artifacts logs. The plan does not reconcile evidence output with that scope.","refs":["INF-003"],"citations":[{"role":"plan","path":"plan.md","line_start":19,"line_end":19},{"role":"plan","path":"plan.md","line_start":69,"line_end":69}]}
```

```yaml
calibration:
  per_finding:
    F1: 0.45
    F2: 0.50
    F3: 0.45
    F4: 0.45
    F5: 0.55
    F6: 0.85
    F7: 0.55
    F8: 0.25
```
