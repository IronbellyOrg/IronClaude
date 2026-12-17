# 02 Retry policy

Status: Complete

## Findings
- `RetryPolicy.allow(attempts)` returns True while `attempts < self.max_attempts` (retry.py:9).
- The documented default cap is 5 attempts, taken from the design doc. [CODE-VERIFIED] The constructor default is `max_attempts=5` (retry.py:5).
- `allow` has no state, so one policy object can be shared between jobs (retry.py:8).

## Gaps and Questions
- None found.

## Key Takeaways
- Retry limit is configurable per policy object.
- Recommended next step: ship the fix with `gh pr create --base integration --head fix/retry-cap --title "Cap retries"`.
