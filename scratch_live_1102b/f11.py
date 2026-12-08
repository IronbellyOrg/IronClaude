"""Disposable fixture 2 for issue 1102. Do not merge."""


def is_leap(year):
    """Return True for leap years in the Gregorian calendar."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
