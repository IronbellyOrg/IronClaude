"""Disposable fixture 2 for issue 1102. Do not merge."""


def retry(fn, attempts):
    """Call fn up to `attempts` times and return the first result that does not raise."""
    last = None
    for _ in range(attempts - 1):
        try:
            return fn()
        except Exception as exc:
            last = exc
    raise last
