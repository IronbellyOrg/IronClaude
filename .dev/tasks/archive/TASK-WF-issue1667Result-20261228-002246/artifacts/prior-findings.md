review: final, outside the 4-review cap

## In plain words

Background: final check of the plan after its one Medium repair.
What each answer does: No answer needed.
Risks: the new check could never pass as written.

## Findings (reflect-reviewer, verbatim in substance)

- B1, Blocking (Decision): the new line requires 5 baseline records; run.py writes 4, one per fault, with the clean copy's results as fields inside each (/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002110/TASK-WF-issue1667Result-20261228-002110.md:53; run.py:618-623). Fix: require one arm A record per fault, each showing the clean copy's test and lint exit 0 with no timeout, and the 6 arm C2 records.
- M1, Medium (origin=unchanged): the raw-file index does not name the baseline's runs/baseline-*.json (/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002110/TASK-WF-issue1667Result-20261228-002110.md:30; run.py:611).
- N1, Note: records cannot show that no job was running; the runner's lock enforces it (run.py:569-579).

## Findings block

```findings-v1
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "impossible-check", "anchor": "holds the 5 baseline runs (four faults and the clean copy)", "claim": "the runner writes 4 baseline records", "citations": [{"role": "plan", "path": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002110/TASK-WF-issue1667Result-20261228-002110.md", "line_start": 53}]}
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "missing-raw-file", "claim": "baseline json not named in the raw index", "citations": [{"role": "plan", "path": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002110/TASK-WF-issue1667Result-20261228-002110.md", "line_start": 30}]}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "unprovable", "claim": "no job running is enforced by the runner", "citations": [{"role": "plan", "path": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002110/TASK-WF-issue1667Result-20261228-002110.md", "line_start": 53}]}
```
