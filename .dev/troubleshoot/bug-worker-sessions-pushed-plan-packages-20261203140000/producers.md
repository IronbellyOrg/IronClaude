observation-kind: trace

The observation is a recorded sequence of actions (a worker pushed a plan after an escalate result), not a categorical token such as an enum string, status word or exit code. There is no token to search for, so there are no producer rows.

producer-count=0 (grep hits for a categorical token: 0; table rows: 0). The failing run's own streams are on disk as transcripts (tier1-observation.md), so the datum is observed, not hidden.

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
