review: 3 of 4

# Plan re-review: TASK-WF-issueSummary-20261227-075806

## In plain words

Background: third review of the part 1 plan for issue 1790, limited to the two repaired points.
What each answer does: No answer needed.
Risks: one medium point stays about which lines count toward the size limit.

Prior F1 resolved, prior F2 resolved. Verdict: PASS (changed lines and prior blockers).

| id | grade | evidence | defect |
|----|-------|----------|--------|
| R1 | Medium: | plan:19 | Leaving `.dev/tasks` records out of the 1,500-line limit is the plan's own reading; the pull request discloses it. |
| R2 | Note: | plan:41 | The repair notes carry no date, so "dated" is wrong. |
| R3 | Note: | plan:80 | The recorded size misses records written afterwards. |

## Carried over from review 2 (added by the coordinating session, not by the third reviewer)

| id | grade | evidence | defect |
|----|-------|----------|--------|
| R4 | Medium: | docs/testing/release/G09-swarm.md:5; G12-graph-context.md:5 | Parts 2 and 3 of the split leave out two sentences that will keep naming the old folder. |
| R5 | Medium: | plan:59 | pre-commit is not installed here, so the named command cannot run. |

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"id": "R4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "rewording the sentence on line 5 of release/G15-freshness-hooks.md", "refs": ["Constraints"], "claim": "Medium: line 5 of G09 (part 2) and of G12 (part 3) also go stale and are not listed."}
{"id": "R5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "also after `uv run pre-commit run --files` on the two copies", "refs": ["Task 3"], "claim": "Medium: pre-commit is not installed, so this check cannot run."}
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The `.dev/tasks` records that the repository requires to be staged are not counted", "refs": ["Constraints"], "claim": "Medium: the issue names only deleted files as uncounted."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and dated notes about later repairs", "refs": ["Task 2"], "claim": "Note: the repair notes carry no date."}
{"id": "R3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and the size of the uncounted `.dev/tasks` records.", "refs": ["Task 4"], "claim": "Note: later records are missed."}
```
