review: 2 of 4

Scoped re-review of TASK-WF-runChecks-20261227-170834 by one reflect-reviewer (Sonnet). Verdict: PASS with notes. Written down by the coordinator session from the reviewer's reply.
finding_counts: blocking 0, label_high 0, medium 3, note 1

F1 resolved. F2 resolved.

M1 Medium: a failed call is recorded at 0.25 USD whatever it cost, so dollars can be under-counted. Fix: charge the higher of 0.25 and any reported cost, and have the results file say how many charges are estimates.
M2 Medium: missing token counts are saved as 0; source.md line 40 says a missing figure is never zero. Fix: save null.
M3 Medium: the saved error text passes only pattern redaction, not removal of the exact gateway token. Fix: live.py removes the exact token from its error text before raising.
N1 Note: ccsession-models.json and workspace model settings can change the substitute the proxy tries; a substitute's reply is rejected, so no change.

## Findings block

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`usd` 0.25 (10 USD over 40 calls, whatever it really cost)", "refs": ["source Constraints"], "claim": "The recorded dollar total can understate real spending."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "`tokens_in` and `tokens_out` 0", "refs": ["source requirement 5"], "claim": "A missing token count is saved as zero."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "the redacted error as `rejected`", "refs": ["source Constraints"], "claim": "The exact gateway token is not removed from saved error text."}
```
