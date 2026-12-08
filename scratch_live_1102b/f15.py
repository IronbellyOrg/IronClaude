"""Disposable fixture 2 for issue 1102. Do not merge."""

import re


def slugify(text):
    """Lower-case text and join its alphanumeric runs with single dashes, no leading or trailing dash."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
