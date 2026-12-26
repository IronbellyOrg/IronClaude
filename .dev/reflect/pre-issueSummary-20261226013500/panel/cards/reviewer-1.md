persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: claude-sonnet-5-6

## Findings block
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6's new skill line must read the PR head; a 'gh pr view' there fails the line-keyed write-verb audit that Tasks 7-9 run. No task adds the table row and Task 6 does not run that test.","refs":["REQ-1418003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":144,"line_end":150},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":171,"line_end":171},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":3282,"line_end":3285},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":3339,"line_end":3346},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":5326,"line_end":5327},{"role":"spec","path":"src/superclaude/skills/sc-pr-submit-protocol/SKILL.md","line_start":350,"line_end":350}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The PR skill note checks every head branch, but release PRs have the staging or release branch as head and the allowed-name list holds neither, so each would print a false naming warning.","refs":["REQ-1418003","REQ-1418005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":144,"line_end":144},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":553,"line_end":561},{"role":"spec","path":"src/superclaude/skills/sc-release-protocol/scripts/release.sh","line_start":648,"line_end":649}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"The launch prompt paragraph says the branch keeps its created name but only forbids renaming a pushed branch, while the guide allows a rename before push.","refs":["REQ-1418004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":163,"line_end":163}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9 gives the worker contract section as lines 311-316; it runs from 311 to 321.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":207,"line_end":207},{"role":"spec","path":"src/superclaude/core/WORKER-CONTRACT.md","line_start":311,"line_end":321}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8 puts a sentence 'at' release-procedure line 255, which is inside a command block; the plan does not say the sentence goes outside it.","refs":["REQ-1418005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":185,"line_end":185},{"role":"spec","path":"docs/developer-guide/release-procedure.md","line_start":253,"line_end":256}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan goal says every other instruction file drops the old prefixes, but the README template still prescribes feature/your-feature; the issue does not list it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023/TASK-WF-issueSummary-20261226-012023.md","line_start":15,"line_end":15},{"role":"spec","path":"src/superclaude/templates/documents/readme_template.md","line_start":418,"line_end":418}]}
```
reviewer_model_self_report: claude-gw-tier1b[1m] (the session also describes itself as Claude Fable 5.2)

```yaml
calibration:
  card_C: 0.81
  per_finding:
    F1: 0.76
    F2: 0.74
    F3: 0.57
    F4: 0.85
    F5: 0.70
    F6: 0.60
```
