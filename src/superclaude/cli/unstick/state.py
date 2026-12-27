"""The sender's own state file, under the job's state folder (issue 1264).

A step is written before it is taken, so a crash never leaves a key unrecorded. A file that cannot
be read as this state is never overwritten: the load says damaged and the job sends nothing.

shortcut: incidents are kept for ever (a few lines each); prune when the file grows noticeably.
"""

from __future__ import annotations

import json
from collections.abc import Iterable
from datetime import datetime
from pathlib import Path

from superclaude.cli.engine.state import write_atomic

from .proof import Record, Verdict

FILE_NAME = "unstick.json"
_EMPTY = {"marks": {}, "incidents": {}, "attempts": {}, "failed": []}


class Damaged(Exception):
    """The state file exists and is not this state."""


def _checked(data: object) -> dict:
    if not isinstance(data, dict) or set(data) != set(_EMPTY):
        raise ValueError("shape")
    for name, empty in _EMPTY.items():
        if type(data[name]) is not type(empty):
            raise ValueError(name)
    for incident in data["incidents"].values():
        if not isinstance(incident["steps"], list) or "outcome" not in incident:
            raise ValueError("incident")
        if not all(isinstance(s["step"], str) for s in incident["steps"]):
            raise ValueError("step")
        for name in ("noted", "owed"):
            if not isinstance(incident.get(name, []), list):
                raise ValueError(name)
    if not all(isinstance(v, bool) for v in data["marks"].values()):
        raise ValueError("mark")
    if not all(isinstance(k, str) for k in data["failed"]):
        raise ValueError("failed")
    for at in data["attempts"].values():
        if datetime.fromisoformat(at).tzinfo is None:
            raise ValueError("attempt time")
    return data


class SenderState:
    def __init__(self, path: Path, data: dict | None) -> None:
        self.path = path
        self._data = data

    @classmethod
    def load(cls, state_dir: Path) -> SenderState:
        path = Path(state_dir) / FILE_NAME
        try:
            text = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return cls(path, json.loads(json.dumps(_EMPTY)))
        except (OSError, UnicodeError):
            return cls(path, None)
        try:
            return cls(path, _checked(json.loads(text)))
        except (ValueError, TypeError, KeyError):
            return cls(path, None)

    @property
    def damaged(self) -> bool:
        return self._data is None

    def _state(self) -> dict:
        if self._data is None:
            raise Damaged(str(self.path))
        return self._data

    def _save(self) -> None:
        write_atomic(self.path, self._state())

    def record(self) -> Record:
        data = self._state()
        return Record(
            marks=dict(data["marks"]),
            stepped=frozenset(k for k, v in data["incidents"].items() if v["steps"]),
            attempts={
                sid: datetime.fromisoformat(at) for sid, at in data["attempts"].items()
            },
            failed=frozenset(data["failed"]),
        )

    def record_step(self, key: str, session_id: str, step: str, now: datetime) -> None:
        """Write the step before it is taken; it also counts as this session's attempt."""
        data = self._state()
        incident = data["incidents"].setdefault(
            key, {"session_id": session_id, "steps": [], "outcome": None}
        )
        incident["steps"].append({"step": step, "at": now.isoformat()})
        data["attempts"][session_id] = now.isoformat()
        self._save()

    def incident(self, key: str) -> dict:
        """The incident's entry, made when missing; ``save`` writes it."""
        incident = self._state()["incidents"].setdefault(
            key,
            {"session_id": key.rpartition("@")[0], "steps": [], "outcome": None},
        )
        incident.setdefault("noted", [])
        incident.setdefault("owed", [])
        return incident

    def save(self) -> None:
        self._save()

    def owed(self) -> list[tuple[str, dict]]:
        """Every message still owed, with the incident it belongs to."""
        return [
            (key, entry)
            for key, value in self._state()["incidents"].items()
            for entry in value.get("owed", ())
        ]

    def step_result(self, key: str, result: str) -> None:
        """What the send of the last step answered: a written step alone proves nothing sent."""
        self._state()["incidents"][key]["steps"][-1]["sent"] = result
        self._save()

    def has_step(self, key: str) -> bool:
        return bool(self._state()["incidents"].get(key, {}).get("steps"))

    def steps(self, key: str) -> list[str]:
        incident = self._state()["incidents"].get(key, {})
        return [s["step"] for s in incident.get("steps", ())]

    def unfinished(self) -> tuple[str, ...]:
        """Incidents with a recorded step and no final outcome."""
        return tuple(
            key
            for key, value in self._state()["incidents"].items()
            if value["steps"] and value["outcome"] is None
        )

    def outcome(self, key: str) -> str | None:
        return self._state()["incidents"].get(key, {}).get("outcome")

    def unreported(self) -> tuple[tuple[str, str, str | None], ...]:
        """Closed incidents whose outcome has no report line: a crash or a failed write."""
        return tuple(
            (key, value["outcome"], value.get("clause"))
            for key, value in self._state()["incidents"].items()
            if value["outcome"] is not None
            and value["outcome"] not in value.get("noted", ())
        )

    def close(self, key: str, outcome: str, clause: str | None = None) -> None:
        data = self._state()
        incident = data["incidents"].setdefault(
            key, {"session_id": key.rpartition("@")[0], "steps": [], "outcome": None}
        )
        incident.update(outcome=outcome, clause=clause)
        self._save()

    def store_scan(self, verdicts: Iterable[Verdict]) -> None:
        """Keep this scan's marked incidents: they are the "previous scan" of the next tick."""
        marks = {v.key: v.log_complete for v in verdicts if v.marked}
        data = self._state()
        if marks != data["marks"]:
            data["marks"] = marks
            self._save()

    def set_failed(self, keys: Iterable[str]) -> None:
        """The incidents whose fresh check failed on this tick."""
        data = self._state()
        failed = sorted(set(keys))
        if failed != data["failed"]:
            data["failed"] = failed
            self._save()
