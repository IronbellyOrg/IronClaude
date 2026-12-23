"""Loader of ``lanes.yaml``: the exclusion source and the lane table (issue 1420).

``lanes.yaml`` is the one place that lists the paths that never run in a parallel or shared run and
names the recorded test lanes. This module reads it with ``yaml.safe_load`` and returns plain
dictionaries and lists; it imports nothing from pytest, so ``scripts/ci_selection.py`` and the
summary job of the workflow can use it with PyYAML alone.

One lane may be a template (``selection: {sharded: true}``, an ``artifact`` with ``{index}``): the loader
replaces it by the lanes ``<name>-0`` to ``<name>-<K-1>``, K being the top-level ``shards``. A lane may carry
an optional ``group``, a string that names a set of lanes.
"""

from __future__ import annotations

import hashlib
import warnings
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
LANES_PATH = Path(__file__).with_name("lanes.yaml")

EXCLUSION_KINDS = ("ignore-everywhere", "serial-only")
TRIGGERS = ("per-push", "merge-only", "scheduled")
LANE_KEYS = (
    "name",
    "trigger",
    "runs_on_event",
    "selection",
    "artifact",
    "approved_assignment",
)
SHARD_TOKEN = "{index}"


def _is_template(lane: object) -> bool:
    selection = lane.get("selection") if isinstance(lane, dict) else None
    return isinstance(selection, dict) and selection.get("sharded") is True


def _expand_templates(lanes: list, shards: object, source: Path) -> list:
    """Replace each template lane (``selection: {sharded: true}``) by one lane per shard, ``<name>-0`` to ``<name>-<K-1>``."""
    expanded: list = []
    for lane in lanes:
        if not _is_template(lane):
            expanded.append(lane)
            continue
        if not isinstance(shards, int) or isinstance(shards, bool) or shards < 1:
            raise ValueError(
                f"{source}: lane {lane.get('name')!r} is a sharded template, so `shards` must be an "
                f"integer of at least 1, not {shards!r}"
            )
        artifact = lane.get("artifact")
        if not isinstance(artifact, str) or SHARD_TOKEN not in artifact:
            raise ValueError(
                f"{source}: the artifact of sharded template lane {lane.get('name')!r} must contain "
                f"{SHARD_TOKEN}, got {artifact!r}"
            )
        for index in range(shards):
            expanded.append(
                {
                    **lane,
                    "name": f"{lane.get('name')}-{index}",
                    "selection": {"sharded": True, "shard": index},
                    "artifact": artifact.replace(SHARD_TOKEN, str(index)),
                }
            )
    return expanded


def _validate(data: object, source: Path) -> dict:
    if not isinstance(data, dict):
        raise ValueError(f"{source}: the lane table must be a mapping")
    exclusions = data.get("exclusions") or []
    lanes = data.get("lanes") or []
    if not isinstance(exclusions, list) or not isinstance(lanes, list):
        raise ValueError(f"{source}: `exclusions` and `lanes` must be lists")
    lanes = _expand_templates(lanes, data.get("shards"), source)
    for entry in exclusions:
        if not isinstance(entry, dict) or "path" not in entry or "kind" not in entry:
            raise ValueError(
                f"{source}: every exclusion needs a `path` and a `kind`: {entry!r}"
            )
        if entry["kind"] not in EXCLUSION_KINDS:
            raise ValueError(
                f"{source}: unknown exclusion kind {entry['kind']!r} for {entry['path']!r}; "
                f"expected one of {', '.join(EXCLUSION_KINDS)}"
            )
        if not (REPO_ROOT / entry["path"]).exists():
            warnings.warn(
                f"{source}: exclusion path {entry['path']!r} does not exist under {REPO_ROOT}",
                stacklevel=3,
            )
    names: set[str] = set()
    artifacts: dict[str, str] = {}
    for lane in lanes:
        if not isinstance(lane, dict):
            raise ValueError(f"{source}: every lane must be a mapping: {lane!r}")
        missing = [key for key in LANE_KEYS if key not in lane]
        if missing:
            raise ValueError(
                f"{source}: lane {lane.get('name')!r} lacks {', '.join(missing)}"
            )
        if lane["trigger"] not in TRIGGERS:
            raise ValueError(
                f"{source}: lane {lane['name']!r} has unknown trigger {lane['trigger']!r}"
            )
        if lane["name"] in names:
            raise ValueError(f"{source}: two lanes are named {lane['name']!r}")
        names.add(lane["name"])
        other = artifacts.get(lane["artifact"])
        if other is not None:
            raise ValueError(
                f"{source}: lanes {other!r} and {lane['name']!r} share the artifact name "
                f"{lane['artifact']!r}"
            )
        artifacts[lane["artifact"]] = lane["name"]
    return {"exclusions": exclusions, "shards": data.get("shards"), "lanes": lanes}


def load_lanes(path: str | Path | None = None) -> dict:
    """The lane table at ``path`` (default ``lanes.yaml`` beside this module), validated."""
    source = Path(path) if path is not None else LANES_PATH
    return _validate(yaml.safe_load(source.read_text(encoding="utf-8")), source)


def exclusions(kind: str, path: str | Path | None = None) -> list[str]:
    """Repository-relative exclusion paths of ``kind`` (``ignore-everywhere`` or ``serial-only``)."""
    if kind not in EXCLUSION_KINDS:
        raise ValueError(
            f"unknown exclusion kind {kind!r}; expected one of {', '.join(EXCLUSION_KINDS)}"
        )
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]


def lane_names(path: str | Path | None = None) -> list[str]:
    return [lane["name"] for lane in load_lanes(path)["lanes"]]


def expected_artifacts(event: str, path: str | Path | None = None) -> list[str]:
    """Artifact names of the per-push lanes that run on ``event``, in table order."""
    return [
        lane["artifact"]
        for lane in load_lanes(path)["lanes"]
        if lane["trigger"] == "per-push" and event in lane["runs_on_event"]
    ]


def marker_expression(lane: str, path: str | Path | None = None) -> str | None:
    """The marker expression of ``lane`` (``imm`` or ``inv`` for the swarm lanes), else ``None``."""
    for entry in load_lanes(path)["lanes"]:
        if entry["name"] == lane:
            return (entry["selection"] or {}).get("marker_expression")
    raise KeyError(f"no lane named {lane!r}")


def fingerprint(path: str | Path | None = None) -> str:
    """sha256 of the bytes of the lane table file."""
    source = Path(path) if path is not None else LANES_PATH
    return hashlib.sha256(source.read_bytes()).hexdigest()
