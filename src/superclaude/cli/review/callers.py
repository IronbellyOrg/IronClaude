"""The review settings file: one row of panel settings per review command (schema review-callers/1).

The file is the explicit path, else ``$SUPERCLAUDE_REVIEW_CALLERS``, else the packaged file. No project or home
folder is searched.
"""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Mapping
from pathlib import Path

SCHEMA = "review-callers/1"
ENV_VAR = "SUPERCLAUDE_REVIEW_CALLERS"
PACKAGED = Path(__file__).resolve().parent / "data/review-callers.default.json"
CALLERS = ("spec-panel", "reflect-pre")
# key -> (accepted, what the message says)
KEYS = {
    "template": (
        lambda v: v is None or (isinstance(v, str) and v.startswith("@")),
        "null or a packaged template as @name",
    ),
    "env": (
        lambda v: v is None or (isinstance(v, str) and bool(v)),
        "null or an environment name",
    ),
    "strict_distinct": (lambda v: isinstance(v, bool), "true or false"),
}


def load_row(
    caller: str, path: str | None = None, environ: Mapping[str, str] | None = None
) -> tuple[dict, dict]:
    """(the caller's row, ``callers_file`` and its sha256 for a file that is not the packaged one).

    Every row of the file is checked, not only the asked one. Raises ValueError naming the file and the item.
    """
    environ = os.environ if environ is None else environ
    file = Path(path or environ.get(ENV_VAR) or PACKAGED).resolve()
    try:
        raw = file.read_bytes()
        data = json.loads(raw)
    except (OSError, ValueError) as exc:
        raise ValueError(f"cannot read the settings file {file}: {exc}") from exc

    def refuse(text: str):
        raise ValueError(f"settings file {file}: {text}")

    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        refuse(f"schema must be {SCHEMA}")
    for key in sorted(set(data) ^ {"schema", "callers"}):
        refuse(f"{'unknown' if key in data else 'missing'} top-level key '{key}'")
    if not isinstance(data["callers"], dict):
        refuse("'callers' is not an object")
    for name, row in data["callers"].items():
        if name not in CALLERS:
            refuse(f"unknown caller '{name}' (known: {', '.join(CALLERS)})")
        if not isinstance(row, dict):
            refuse(f"the row of '{name}' is not an object")
        for key in sorted(set(row) ^ set(KEYS)):
            refuse(f"{'unknown' if key in row else 'missing'} key '{key}' in '{name}'")
        for key, (accepted, wanted) in KEYS.items():
            if not accepted(row[key]):
                refuse(f"'{key}' of '{name}' must be {wanted}, got {row[key]!r}")
    if caller not in data["callers"]:
        refuse(f"unknown caller '{caller}' (has: {', '.join(data['callers'])})")
    named = {}
    if file != PACKAGED:
        named = {
            "callers_file": str(file),
            "callers_file_sha256": hashlib.sha256(raw).hexdigest(),
        }
    return data["callers"][caller], named
