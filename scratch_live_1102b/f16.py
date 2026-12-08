"""Disposable fixture 2 for issue 1102. Do not merge."""


def cached(cache, key, compute):
    """Return cache[key], computing and storing it once; any value, including 0 or "", is cached."""
    if cache.get(key):
        return cache[key]
    cache[key] = compute()
    return cache[key]
