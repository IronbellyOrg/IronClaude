"""Load and save the loans of the shelf as JSON."""

import json
import os
from pathlib import Path

DEFAULT_FILE = "shelf.json"
FIELDS = ("title", "borrower", "due")


def shelf_file():
    """Return the path of the shelf file (variable SHELF_FILE, else shelf.json)."""
    return Path(os.environ.get("SHELF_FILE", DEFAULT_FILE))


def load(path=None):
    """Return the list of loans, oldest first; a missing file is an empty shelf."""
    path = Path(path) if path else shelf_file()
    if not path.exists():
        return []
    loans = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(loans, list):
        raise ValueError(f"{path}: expected a list of loans")
    for loan in loans:
        missing = [name for name in FIELDS if name not in loan]
        if missing:
            raise ValueError(f"{path}: loan without {', '.join(missing)}")
    return loans


def save(loans, path=None):
    """Write the loans; the file is replaced in one step."""
    path = Path(path) if path else shelf_file()
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(loans, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def add(loans, title, borrower, due):
    """Add one loan; a title can be lent only once at a time."""
    if any(loan["title"] == title for loan in loans):
        raise ValueError(f"already lent: {title}")
    loans.append({"title": title, "borrower": borrower, "due": due})
    return loans


def remove(loans, title):
    """Remove the loan of a title and return it, or None when it is not lent."""
    for index, loan in enumerate(loans):
        if loan["title"] == title:
            return loans.pop(index)
    return None
