"""A dry seed of a copied sweep payload (issue 1347, stage 2, Task 3).

``dry_seed`` answers one question offline: would the watcher seed on this ``latest.json``? It copies the
file into the folder it is given, reads the copy, and feeds it through ``observe`` and ``detect`` with an
empty ``DetectorState``. It reads no live state, writes nothing but that copy, sends nothing and starts no
process, so a cron-origin ``latest.json`` of a host may be checked without touching the host's watcher
folder. Test-side only: the engine never imports it.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.coord_watch.changes import DetectorState, detect
from superclaude.cli.coord_watch.observation import Observation, Unusable, observe


@dataclass(frozen=True)
class DrySeed:
    seeded: bool
    reason: str  # the ``Unusable`` reason token, empty when the payload was usable
    unread: tuple[str, ...]  # the ids of the rows the observation kept unread
    rows: int  # the rows the seeded baseline holds


def dry_seed(latest_json: Path, scratch: Path) -> DrySeed:
    """Seed a fresh detector from a copy of ``latest_json`` made in ``scratch``; never touches the original."""
    copy = Path(scratch) / "latest.json"
    shutil.copyfile(latest_json, copy)
    payload = json.loads(copy.read_text())
    scope = payload.get("scope") if isinstance(payload, dict) else None
    root = Path(scope["root"]) if isinstance(scope, dict) else Path(scratch)
    obs = observe(payload, root)
    if isinstance(obs, Unusable):
        return DrySeed(False, obs.reason, (), 0)
    assert isinstance(obs, Observation)
    result = detect(obs, DetectorState(), obs.observed_at)
    unread = tuple(sorted(i for i, r in obs.rows.items() if r.unread))
    return DrySeed(result.seeded, "", unread, len(result.baseline))
