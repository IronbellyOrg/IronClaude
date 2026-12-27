66e0c3ac5385a612342cfd26395ecdf5696ab178
Review one task for spec compliance.

Task brief: the section '## Task 3:' of .dev/tasks/to-do/TASK-WF-part06Source-20261227-110147/TASK-WF-part06Source-20261227-110147.md, acceptance bullets in order as T3.AC1, T3.AC2, T3.AC3, T3.AC4 ...
Global constraints: the '## Constraints' section of the same plan, and .dev/tasks/to-do/TASK-WF-part06Source-20261227-110147/artifacts/approval.md and .dev/tasks/to-do/TASK-WF-part06Source-20261227-110147/artifacts/code-only.md
Start sha: 66e0c3ac5385a612342cfd26395ecdf5696ab178
Diff against the start snapshot: .dev/tasks/to-do/TASK-WF-part06Source-20261227-110147/artifacts/t3-delta.diff (new files included)
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

Input is the task brief (Ti text + AC ids + global constraints) and the diff (`git diff "$start"` vs the Q0 snapshot, plus full contents of untracked files in the touched set, or tool-trace paths if `nogit`). Not "the tests passed". An empty git diff with new untracked writes is not `cannot-verify`.

One reviewer per review; never 2+ reviewer agents for the same review. No Part 2 code-quality ensemble. No `/sc:reflect`. No 6-agent panel.

## Compare the diff to

- that task's AC (`Ti.ACk`) — for informal/prompt sources this is the source text itself; extra comes only from a confirmed `harmful-effect` or `quoted-constraint-breach` finding
- parent spec constraints (`## Constraints` / `## Out of scope` / `## Non-goals` / `## Non-negotiable`)
- explicit instructions on the task ("do not X", "file Y only")

| Label | Meaning |
|-------|---------|
| Missing | AC/instruction not in the diff, with a confirmed B1 or B2 finding |
| Extra | behavior/files/API the brief did not ask for, with a confirmed B3 or B4 finding |
| Misunderstood | work present but solves the wrong thing |

## Citations

For each AC of Ti, cite `path:line` in the produced diff (or `Ti.ACk@path:line`).

