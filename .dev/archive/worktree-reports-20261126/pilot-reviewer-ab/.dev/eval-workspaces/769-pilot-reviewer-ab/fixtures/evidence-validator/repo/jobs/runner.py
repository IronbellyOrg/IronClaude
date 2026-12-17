"""Job runner: pulls jobs from the queue and executes them with retry."""

from __future__ import annotations

import logging
import time

from jobs.queue import JobQueue
from jobs.retry import RetryPolicy

log = logging.getLogger("jobs.runner")

MAX_BATCH = 25


class Runner:
    def __init__(self, queue: JobQueue, policy: RetryPolicy | None = None):
        self.queue = queue
        self.policy = policy or RetryPolicy()
        self.stopped = False

    def run_once(self) -> int:
        """Run one batch. Returns the number of jobs executed."""
        done = 0
        for job in self.queue.take(MAX_BATCH):
            try:
                job.fn(*job.args)
                done += 1
            except Exception as exc:  # noqa: BLE001
                log.warning("job %s failed: %s", job.id, exc)
                if self.policy.should_retry(job.attempts):
                    self.queue.requeue(job)
                else:
                    self.queue.dead_letter(job)
        return done

    def run_forever(self, idle_sleep: float = 0.5) -> None:
        while not self.stopped:
            if self.run_once() == 0:
                time.sleep(idle_sleep)

    def stop(self) -> None:
        # NOTE: do not call queue.close() here; the queue is shared with other runners.
        self.stopped = True
