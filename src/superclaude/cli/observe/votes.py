"""The person's yes/no votes on coordinator questions: one JSON line per vote, local only.

A line holds ids, the vote and the time, never question text. The latest line for a
``(run id, message id)`` wins. A vote is feedback: it answers nothing and grants nothing.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

VOTES_NAME = "votes.jsonl"


def load_votes(path: Path) -> dict[tuple[str, str], bool]:
    """``{(run id, message id): right call}``; an unreadable file or bad line is skipped."""
    try:
        data = Path(path).read_bytes()
    except OSError:
        return {}
    votes: dict[tuple[str, str], bool] = {}
    for line in data.split(b"\n"):
        try:
            row = json.loads(line.decode("utf-8"))
            key = (row["runId"], row["id"])
            right = row["rightCall"]
        except (ValueError, KeyError, TypeError, RecursionError):
            continue
        if all(isinstance(part, str) for part in key) and isinstance(right, bool):
            votes[key] = right
    return votes


def append_vote(
    path: Path, run_id: str, message_id: str, right_call: bool, at: str
) -> None:
    """Append one vote, keeping the file mode 0600. Raises ``OSError`` on failure."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    row = {"runId": run_id, "id": message_id, "rightCall": right_call, "at": at}
    line = (json.dumps(row) + "\n").encode("ascii")
    fd = os.open(path, os.O_RDWR | os.O_APPEND | os.O_CREAT, 0o600)
    try:
        os.fchmod(fd, 0o600)
        size = os.fstat(fd).st_size
        if size and os.pread(fd, 1, size - 1) != b"\n":  # close a torn last line
            line = b"\n" + line
        if os.write(fd, line) != len(line):
            raise OSError("short write")
    finally:
        os.close(fd)
