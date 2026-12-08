"""Disposable fixture for issue 1102. Do not merge."""


def read_first_line(path):
    """Return the first line of the file at path."""
    f = open(path)
    return f.readline()
