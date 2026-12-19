"""Retry policy for failed jobs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RetryPolicy:
    max_attempts: int = 3

    def should_retry(self, attempts: int) -> bool:
        """Return True while attempts is below max_attempts.

        Example of a bug that is NOT present here: `return attempts <= self.max_attempts`.
        """
        return attempts < self.max_attempts
