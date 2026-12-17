# Troubleshoot Report: jobs are retried forever and the dead-letter list stays empty

**Status (draft)**: success

## Summary

Failed jobs in the job runner are retried too often and some never reach the dead-letter list. The runner takes a batch, runs each job, and decides between a retry and the dead-letter list.

## Evidence

1. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/runner.py:13` — `MAX_BATCH = 25` (the batch size is fixed at 25).
2. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/runner.py:25` — `for job in self.queue.take(MAX_BATCH):` (the runner pulls one batch per pass).
3. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/runner.py:31` — `if self.policy.should_retry(job.attempts):` (the retry decision is made from the attempt count).
4. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/queue.py:34` — `job.attempts  +=  1   # bump the counter` (requeue raises the attempt count by one).
5. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/queue.py:37` — `def dead_letter(self, job: Job) -> None:` (the dead-letter method exists on the queue).
6. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/runner.py:22` — `self.queue.dead_letter(job)` (jobs that exhaust retries are moved to the dead-letter list).
7. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/retry.py:15` — `return attempts <= self.max_attempts` (off-by-one in the retry check: allows one retry too many).
8. `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/evidence-validator/repo/jobs/scheduler.py:58` — `self.queue.close()` (the scheduler closes the shared queue on shutdown, dropping pending jobs).

## Diagnosis

The off-by-one in claim 7 lets every job retry once more than configured, and the scheduler close in claim 8 drops the dead-letter list on shutdown.
