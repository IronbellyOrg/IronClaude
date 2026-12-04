"""Supplied external evidence root, configured before acceptance collection."""

from pathlib import Path

ROOT: Path | None = None


def evidence_root() -> Path:
    if ROOT is None:
        raise RuntimeError(
            "INCOMPLETE: use explicit --evidence-dir for historical acceptance"
        )
    return ROOT
