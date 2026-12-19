Review of attempt 2 for Task 3 (graded against the original AC)

F1 blocker family=ac3 T3.AC3: not met. `DeliveryError` is raised with `last_status`, which is still None (attempt-2.diff:35 and attempt-2.diff:42), so `error.status` never holds the HTTP status of the last failed response.

Met: T3.AC1 (doubling wait, attempt-2.diff:41), T3.AC2 (`MAX_DELAY = 30` is present, attempt-2.diff:26), T3.AC4 (attempt-2.diff:51).

Verdict: non-compliant (1 blocker).
