review: coordinator amendment, 2026-12-23 (not a reflect review)

# Coordinator amendment to Task 1: drop the median condition

Source: the coordinator's message of 2026-12-23 (COORD-IronClaude): "prepare your second option ... amend Task 1 and the Constraints so the median condition is gone (the raw-fixture check stays as the stop that proves a limit refuses raw logs), run the repair and its review, and compute the new plan hash. ... Do not run past the amended plan's review before I relay the answer." The owner has not answered yet; this is a prepared change that can be undone.

Reason: the condition "not below the median size of the excluded raw files of its kind" cannot be evaluated sensibly (for `old-plan` it compares with one raw file; for the `.dev` limit with 5,733 mostly tiny raw files), so it stops Task 1 on today's tree whatever the limits are. Recorded earlier as follow-up F4.

- B-1 (Task 1 body): remove the median condition from the sentence that lists the stops. The only stop that remains is that a derived limit would not refuse the raw fixtures (the 5,241-line `review-input-T3-A2.md`, the 2,000-line `t3-lc1.md` and the 70,000-line file of pytest PASSED lines); the sentence that ends the run names that one stop.
- B-2 (Constraints bullet on limits): remove the same condition there; the raw-fixture stop is the only stop that remains.
- B-3 (Task 1 acceptance lines): no acceptance line may require the median condition; the acceptance line about stops names the raw-fixture stop only and still shows the script prints "report to the owner" for it.

## Findings block

```findings-v1
{"id": "B-1", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "or when it is not below the median size of the excluded raw files for that kind", "refs": ["Task 1"], "claim": "The median condition must be removed from Task 1's stops; only the raw-fixture stop remains."}
{"id": "B-2", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "or that is not below the median size of the excluded raw files of its kind, stops the rollout", "refs": ["Constraints"], "claim": "The same condition must be removed from the Constraints bullet."}
{"id": "B-3", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "the script still prints \"report to the owner\" at every stop that remains", "refs": ["Task 1"], "claim": "The acceptance line about stops must name the raw-fixture stop only."}
```
