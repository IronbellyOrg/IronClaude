# 01 Runner

Status: Complete

## Findings
- `run(job)` loops until the job returns or the policy refuses another attempt (runner.py:9, runner.py:14).
- The runner builds its own policy with `RetryPolicy(max_attempts=3)` (runner.py:4).
- The README says "failed jobs are retried forever". [CODE-CONTRADICTED] The policy refuses the fourth attempt (runner.py:14), so retries stop; the README is stale.

## ADJACENT
- `jobs/__init__.py` re-exports `run` (jobs/__init__.py:1).

## Gaps and Questions
- Where jobs wait before `run` is called is not covered here.

## Key Takeaways
- Retry stops after 3 attempts at runner level; the README claim is stale.
