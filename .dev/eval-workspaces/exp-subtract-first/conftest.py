"""Puts this folder on the import path so the tests can `import cases` and `import run`."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

# old test code and its records: the experiment's own test command never runs them on this machine
collect_ignore = ["frozen", "private"]
