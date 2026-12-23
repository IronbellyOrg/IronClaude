"""The sweep JSON as the change watcher reads it (issue 1347, Task 4).

``cli/sweep/contract.py`` names the paths the watcher reads (``WATCH_CONSUMED_FIELDS``) and the
subset that decides a quiet tick (``QUIET_FINGERPRINT_FIELDS``). These tests run the real sweep
module on a fixture with one transcript session, check that every path is in ``payload["sweep"]``
with the type the watcher reads, and rename or delete each path in turn: the presence check of this
file must then report exactly that path, which is the failure the contract test exists to raise.
The payload under test is the in-process one the sweep module hands on (``ModuleOutput.payload``).
"""

from __future__ import annotations

import copy
import json
from datetime import timedelta

import pytest

from superclaude.cli.sweep import commands, contract

from .test_module_stages import (  # noqa: F401  (world is a fixture)
    RUN,
    run_module,
    world,
)

SID = "00000000-0000-4000-8000-0000000000d2"


@pytest.fixture
def session(world):  # noqa: F811
    """A person session whose last words are an ask, so the sweep has one row."""
    stamp = (world.now - timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    record = {
        "type": "assistant",
        "uuid": "uuid-0001",
        "sessionId": SID,
        "timestamp": stamp,
        "message": {
            "role": "assistant",
            "content": [
                {"type": "text", "text": "Plan is ready.\n\nDECISION NEEDED: Merge it?"}
            ],
        },
    }
    world.sweep_root.transcript(
        session_id=SID, raw=(json.dumps(record) + "\n").encode("utf-8")
    )


@pytest.fixture
def module_output(world, session):  # noqa: F811
    """The sweep module's output on that session."""
    return run_module(world)


@pytest.fixture
def payload(module_output) -> dict:
    return module_output.payload["sweep"]


def locations(data: dict, path: str) -> list[tuple[dict, str]]:
    """Every ``(object, key)`` the path points at; empty when a step of the path is missing."""
    *steps, last = path.split(".")
    nodes: list = [data]
    for step in steps:
        found: list = []
        for node in nodes:
            if step.endswith("[]"):
                items = node.get(step[:-2]) if isinstance(node, dict) else None
                if isinstance(items, list):
                    found.extend(items)
            elif isinstance(node, dict) and step in node:
                found.append(node[step])
        nodes = found
    return [(n, last) for n in nodes if isinstance(n, dict) and last in n]


def missing_fields(data: dict, paths=contract.WATCH_CONSUMED_FIELDS) -> list[str]:
    """The presence check: the paths the payload does not carry."""
    return [p for p in paths if not locations(data, p)]


def delete(data: dict, path: str) -> dict:
    mutated = copy.deepcopy(data)
    for node, key in locations(mutated, path):
        del node[key]
    return mutated


def rename(data: dict, path: str) -> dict:
    mutated = copy.deepcopy(data)
    for node, key in locations(mutated, path):
        node[f"{key}_renamed"] = node.pop(key)
    return mutated


def _str_or_none(value) -> bool:
    return value is None or isinstance(value, str)


# The type the watcher reads each path as.
TYPES = {
    "schema_version": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "observed_at": lambda v: isinstance(v, str) and v.endswith("Z"),
    "window": lambda v: isinstance(v, str) and v,
    "scope.root": lambda v: isinstance(v, str) and v,
    "scope.runs": lambda v: isinstance(v, list) and all(isinstance(r, str) for r in v),
    "rows[].row_id": lambda v: isinstance(v, str) and v,
    "rows[].class": lambda v: isinstance(v, str) and v,
    "rows[].waiting_kind": _str_or_none,
    "rows[].rule": lambda v: isinstance(v, str) and v,
    "rows[].policy": _str_or_none,
    "rows[].person_started": lambda v: (
        v is None or isinstance(v, bool)
    ),  # None: not known
    "rows[].notes": lambda v: (
        isinstance(v, list) and all(isinstance(n, str) for n in v)
    ),
    "rows[].detail.dimensions.result": _str_or_none,
    "sources[].name": lambda v: isinstance(v, str),
    "sources[].unscanned": _str_or_none,
    "ask_coverage.complete": lambda v: isinstance(v, bool),
}


def test_every_watched_field_has_a_reader_type():
    assert set(TYPES) == set(contract.WATCH_CONSUMED_FIELDS)
    assert len(set(contract.WATCH_CONSUMED_FIELDS)) == len(
        contract.WATCH_CONSUMED_FIELDS
    )


def test_the_payload_carries_every_watched_field_with_the_type_the_watcher_reads(
    payload,
):
    assert missing_fields(payload) == []
    for path in contract.WATCH_CONSUMED_FIELDS:
        for node, key in locations(payload, path):
            assert TYPES[path](node[key]), (path, node[key])
    assert payload["rows"], "the fixture must emit at least one row"
    assert payload["sources"], "the fixture must emit at least one source"


@pytest.mark.parametrize("how", ["delete", "rename"])
@pytest.mark.parametrize("path", contract.WATCH_CONSUMED_FIELDS)
def test_a_deleted_or_renamed_watched_path_is_reported_by_the_presence_check(
    payload, path, how
):
    mutated = (delete if how == "delete" else rename)(payload, path)

    assert missing_fields(mutated) == [path]


# The change watcher reads one more path, ``rows[].detail.dimensions.lifecycle`` (issue 1443): a row whose
# lifecycle is exactly "settled" may be read although its contract and exit evidence never can be. The path
# is not in ``WATCH_CONSUMED_FIELDS`` (``contract.py`` is outside this change), so this file pins it alone;
# ``TYPES`` above must keep the same keys as ``WATCH_CONSUMED_FIELDS``.
LIFECYCLE = "rows[].detail.dimensions.lifecycle"


def test_every_row_carries_a_lifecycle_the_watcher_can_read(payload):
    found = locations(payload, LIFECYCLE)

    assert missing_fields(payload, (LIFECYCLE,)) == []
    assert payload["rows"] and len(found) == len(payload["rows"])
    for node, key in found:
        assert node[key] in {"settled", "running", "unknown"}, node[key]


def test_a_renamed_lifecycle_path_is_reported_by_the_presence_check(payload):
    assert missing_fields(rename(payload, LIFECYCLE), (LIFECYCLE,)) == [LIFECYCLE]


# The change watcher reads ``rows[].detail.dimensions.progress`` too (issue 1599): ``quiet`` is one of the
# compared fields, so a running worker that goes quiet sends one wake. Like ``lifecycle`` above, the path is
# not in ``WATCH_CONSUMED_FIELDS`` (``contract.py`` is outside this change), so this file pins it alone. A quiet
# publication tick still hands the watcher the fresh scan, so the watcher sees a change on that tick too
# (see ``test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair``).
PROGRESS = "rows[].detail.dimensions.progress"


def test_every_row_carries_a_progress_the_watcher_can_read(payload):
    found = locations(payload, PROGRESS)

    assert missing_fields(payload, (PROGRESS,)) == []
    assert payload["rows"] and len(found) == len(payload["rows"])
    for node, key in found:
        assert node[key] in {"advancing", "quiet", "unknown", None}, node[key]


def test_a_renamed_progress_path_is_reported_by_the_presence_check(payload):
    assert missing_fields(rename(payload, PROGRESS), (PROGRESS,)) == [PROGRESS]


def test_the_quiet_list_is_the_watch_list_without_observed_at_or_a_subset_of_it():
    watch = set(contract.WATCH_CONSUMED_FIELDS)
    quiet = set(contract.QUIET_FINGERPRINT_FIELDS)

    assert "observed_at" in watch
    assert "observed_at" not in quiet
    assert quiet <= watch - {"observed_at"}
    assert quiet  # an empty list would make every tick quiet


@pytest.mark.parametrize("path", contract.QUIET_FINGERPRINT_FIELDS)
def test_a_renamed_quiet_path_is_reported_by_the_presence_check(payload, path):
    assert missing_fields(rename(payload, path), contract.QUIET_FINGERPRINT_FIELDS) == [
        path
    ]


def test_on_a_tick_that_publishes_a_pair_the_payload_equals_the_published_json(
    world,  # noqa: F811
    module_output,
):
    published = json.loads((world.sweeps / "latest.json").read_text(encoding="utf-8"))

    assert module_output.payload["sweep"] == published
    assert module_output.payload["report_path"] == published["report_path"]
    assert module_output.payload["stderr_lines"] == 0
    assert set(module_output.payload) == {"report_path", "stderr_lines", "sweep"}
    assert RUN in published["scope"]["runs"]


def test_a_key_renamed_in_to_json_fails_the_presence_check(
    world,  # noqa: F811
    session,
    monkeypatch,
):
    """The mutation case: a rename inside the real ``to_json`` output is caught by this file."""
    real = commands.to_json

    def renamed(result, ctx, report_path):
        data = real(result, ctx, report_path)
        data["window_renamed"] = data.pop("window")
        return data

    monkeypatch.setattr(commands, "to_json", renamed)

    out = run_module(world)

    assert missing_fields(out.payload["sweep"]) == ["window"]


def test_no_progress_path_is_watched_or_part_of_the_quiet_fingerprint():
    """Issue 1099: ``progress`` rides in every published scan but is read only by the observer,
    so the watcher neither consumes it nor lets a ledger change end a quiet tick."""
    for paths in (
        contract.WATCH_CONSUMED_FIELDS,
        contract.QUIET_FINGERPRINT_FIELDS,
        contract.CONSUMED_FIELDS,
    ):
        assert not [p for p in paths if p == "progress" or p.startswith("progress.")]
