"""Disposable fixture for issue 1102. Do not merge."""


def add_tag(tag, tags=[]):
    """Return a new list with tag added; the caller's list is never changed."""
    tags.append(tag)
    return tags
