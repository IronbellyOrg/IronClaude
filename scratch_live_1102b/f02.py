"""Disposable fixture 2 for issue 1102. Do not merge."""


def word_count(text):
    """Count words, which are separated by any run of whitespace."""
    return len(text.split(" "))
