"""Shared retry helpers."""
import time


def call_with_backoff(fn, until=None, attempts=8, deadline=None,
                      first_delay=1.0, cap=30.0, sleep=time.sleep):
    """Call fn() repeatedly with exponential backoff.

    Stops when until(result) is true (default: fn did not raise). Gives up
    after `attempts` tries or `deadline` seconds and raises the last error,
    or TimeoutError when the predicate never held.
    """
    start = time.monotonic()
    delay = first_delay
    last = None
    for _ in range(attempts):
        try:
            result = fn()
            if until is None or until(result):
                return result
            last = TimeoutError("predicate not met")
        except Exception as exc:
            last = exc
        if deadline is not None and time.monotonic() - start >= deadline:
            break
        sleep(delay)
        delay = min(delay * 2, cap)
    raise last
