"""Job runner."""
from .retry import RetryPolicy

policy = RetryPolicy(max_attempts=3)


def run(job):
    attempts = 0
    while True:
        attempts += 1
        try:
            return job()
        except Exception:
            if not policy.allow(attempts):
                raise
