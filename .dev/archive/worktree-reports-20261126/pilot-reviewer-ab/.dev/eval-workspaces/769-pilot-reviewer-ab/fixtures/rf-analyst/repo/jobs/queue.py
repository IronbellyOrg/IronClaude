"""FIFO queue of pending jobs."""
from collections import deque

pending = deque()


def push(job):
    pending.append(job)


def pop():
    return pending.popleft() if pending else None
