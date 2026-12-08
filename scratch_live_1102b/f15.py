"""Disposable fixture 2 for issue 1102. Do not merge."""

import re
import unicodedata


def slugify(text):
    """Lower-case text and join its alphanumeric runs with single dashes, no leading or trailing dash."""
    return re.sub(r"[\W_]+", "-", unicodedata.normalize("NFC", text.lower())).strip("-")
