# Merged findings of the plan review, restated for the repair route (adds none)

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "Changed 2026-12-27 (issue 1170): the review counts only", "refs": [], "claim": "The plan says the authority is to be written as it is, including 'relayed by the coordinator', but the exact replacement text leaves those words out and the acceptance check locks it word for word, so the order would ship without saying the owner's quote was relayed (Decision: required text and acceptance check change)."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Authority, to be written as it is:", "refs": [], "claim": "The Decide record the plan relies on says changing the standing order still needs the owner's own words, and the plan neither mentions this nor says why the delegated authority is enough."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "How the coordinator reviews under standing order O1:", "refs": [], "claim": "The new 'how the coordinator reviews' line goes beyond the source, names one fixed command that no acceptance check exercises, and does not repeat that a changed plan needs a new review."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--spec <package>/source.md --tasklist <plan>", "refs": [], "claim": "The coordinator's own review is run against the package source.md in the worker's folder, which the worker can write, so the worker's statement of the request can still steer the review."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "passed a review the coordinator ran itself", "refs": [], "claim": "The new test phrase appears on both line 5 and line 8 of the approval page and the search does not match line 5's old wording, so either line could lose or miss the rule with every check passing."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "In `docs/designs/issue-watcher-chain-map.md`, row WRK-04", "refs": [], "claim": "Row WRK-04, which the plan edits, still says a failed review goes to the owner, contradicting the order's automatic fix cycle (an older error the plan leaves in place)."}
```
