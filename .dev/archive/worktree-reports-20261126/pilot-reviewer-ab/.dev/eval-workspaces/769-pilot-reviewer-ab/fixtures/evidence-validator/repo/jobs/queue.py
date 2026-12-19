"""In-memory job queue with a dead-letter list."""

from __future__ import annotations

import threading
from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class Job:
    id: str
    fn: Callable[..., Any]
    args: tuple = ()
    attempts: int = 0


@dataclass
class JobQueue:
    _items: list[Job] = field(default_factory=list)
    dead: list[Job] = field(default_factory=list)
    _lock: threading.Lock = field(default_factory=threading.Lock)

    def put(self, job: Job) -> None:
        with self._lock:
            self._items.append(job)

    def take(self, n: int) -> list[Job]:
        with self._lock:
            batch, self._items = self._items[:n], self._items[n:]
        return batch

    def requeue(self, job: Job) -> None:
        job.attempts += 1
        self.put(job)

    def dead_letter(self, job: Job) -> None:
        self.dead.append(job)
