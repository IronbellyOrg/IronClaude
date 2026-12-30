"""The watcher's state file (issue 1347, Task 8): load, validate, save and the sibling renames."""

from __future__ import annotations

import json
import os

import pytest

from superclaude.cli.coord_watch import state as watch_state
from superclaude.cli.coord_watch.changes import DetectorState
from superclaude.cli.coord_watch.state import (
    INVALID_PREFIX,
    RECOVERED_PREFIX,
    STATE_NAME,
    WatchState,
    load,
    mark_recovered,
    save,
)

SLOT = {
    "event_id": "abc",
    "subject": "Sweep change abc",
    "body": "[SWEEP-CHANGE] abc",
    "payload": {
        "event_id": "abc",
        "run": "run_1",
        "snapshot_observed_at": "2026-12-14T10:00:00Z",
        "coverage": {"complete": True},
    },
    "supersedes": None,
    "first_tried_at": "2026-12-14T10:00:00Z",
    "snapshot": {},
    "changes": [],
    "attempts": 0,
    "duplicate_possible": False,
}


CANDIDATE = {  # the older stored shape: ``detect`` no longer writes the last two keys
    "kind": "class_changed",
    "from": {"class": "working"},
    "to": {"class": "idle"},
    "first_obs_at": "2026-12-14T10:00:00Z",
    "agree_count": 1,
    "last_obs_id": "2026-12-14T10:00:00Z",
}


def full_state() -> WatchState:
    return WatchState(
        epoch=2,
        seq=7,
        run="run_aaaaaaaaaaaa",
        root="/checkout",
        window="6h",
        baseline={"orca:d1": {"class": "working", "first_seen_at": "t"}},
        candidates={"diff:orca:d1": CANDIDATE},
        unread_ticks={"orca:d1": 2},
        consecutive_unreadable=1,
        degraded=True,
        seeded=True,
        pending=SLOT,
        obligations=[{"kind": "new_row", "row_id": "orca:d9"}],
        send_refusals=1,
    )


def test_a_missing_folder_or_file_is_missing_and_not_recovering(tmp_path):
    for folder in (tmp_path, tmp_path / "nowhere"):
        assert load(folder) == watch_state.Loaded("missing", None, False, 1)


def test_a_saved_state_loads_back_the_same(tmp_path):
    original = full_state()

    save(tmp_path, original)
    loaded = load(tmp_path)

    assert loaded.status == "ok" and loaded.state == original
    assert json.loads((tmp_path / STATE_NAME).read_text())["schema_version"] == 1


def test_the_detector_part_round_trips_through_the_state():
    state = full_state()
    detector = DetectorState(baseline={"a": {"x": 1}}, seeded=False, degraded=False)

    changed = state.with_detector(detector)

    assert changed.detector() == detector
    assert (changed.epoch, changed.seq, changed.pending) == (2, 7, state.pending)


BAD = {
    "garbage": b"{not json",
    "empty": b"",
    "not an object": b'["x"]',
    "unknown version": json.dumps(
        {**full_state().to_json(), "schema_version": 2}
    ).encode(),
    "missing version": json.dumps(
        {k: v for k, v in full_state().to_json().items() if k != "schema_version"}
    ).encode(),
    "wrong type": json.dumps({**full_state().to_json(), "epoch": "two"}).encode(),
    "bool for an int": json.dumps({**full_state().to_json(), "seq": True}).encode(),
    "baseline row not an object": json.dumps(
        {**full_state().to_json(), "baseline": {"a": 1}}
    ).encode(),
    "pending not an object": json.dumps(
        {**full_state().to_json(), "pending": 5}
    ).encode(),
    "pending slot without its payload": json.dumps(
        {
            **full_state().to_json(),
            "pending": {k: v for k, v in SLOT.items() if k != "payload"},
        }
    ).encode(),
    "pending slot with a wrong type": json.dumps(
        {**full_state().to_json(), "pending": {**SLOT, "attempts": "one"}}
    ).encode(),
    "missing field": json.dumps(
        {k: v for k, v in full_state().to_json().items() if k != "obligations"}
    ).encode(),
    # hand-damaged entries that ``detect`` or the resend would read with a key access
    "candidate without its first sighting": json.dumps(
        {
            **full_state().to_json(),
            "candidates": {
                "diff:orca:d1": {
                    k: v for k, v in CANDIDATE.items() if k != "first_obs_at"
                }
            },
        }
    ).encode(),
    "candidate under a key that is not diff or gone": json.dumps(
        {**full_state().to_json(), "candidates": {"orca:d1": CANDIDATE}}
    ).encode(),
    "candidate not an object": json.dumps(
        {**full_state().to_json(), "candidates": {"diff:orca:d1": 5}}
    ).encode(),
    "obligation without a row id": json.dumps(
        {**full_state().to_json(), "obligations": [{"kind": "new_row"}]}
    ).encode(),
    "slot change without a kind": json.dumps(
        {
            **full_state().to_json(),
            "pending": {**SLOT, "changes": [{"row_id": "orca:d1"}]},
        }
    ).encode(),
    "slot snapshot row not an object": json.dumps(
        {**full_state().to_json(), "pending": {**SLOT, "snapshot": {"orca:d1": 3}}}
    ).encode(),
}


@pytest.mark.parametrize("name", list(BAD))
def test_an_unusable_file_is_invalid_and_load_leaves_it_untouched(tmp_path, name):
    path = tmp_path / STATE_NAME
    path.write_bytes(BAD[name])
    before = (path.read_bytes(), os.stat(path).st_mtime_ns)

    assert load(tmp_path).status == "invalid"

    assert (path.read_bytes(), os.stat(path).st_mtime_ns) == before
    assert sorted(p.name for p in tmp_path.iterdir()) == [STATE_NAME]


def test_a_file_over_the_size_bound_is_invalid_without_being_read(tmp_path):
    path = tmp_path / STATE_NAME
    with open(path, "wb") as handle:
        handle.truncate(watch_state.MAX_BYTES + 1)

    assert load(tmp_path).status == "invalid"


def test_a_folder_or_a_symlink_named_watch_json_is_invalid(tmp_path):
    (tmp_path / STATE_NAME).mkdir()
    assert load(tmp_path).status == "invalid"

    other = tmp_path / "other"
    other.mkdir()
    real = other / "real.json"
    save(other, full_state())
    (other / STATE_NAME).rename(real)
    (other / STATE_NAME).symlink_to(real)
    assert load(other).status == "invalid"


def test_a_missing_file_next_to_an_invalid_sibling_is_recovering_with_a_new_epoch(
    tmp_path,
):
    (tmp_path / f"{INVALID_PREFIX}20261214T100000Z").write_text("old bytes")

    loaded = load(tmp_path)

    assert (loaded.status, loaded.recovering, loaded.epoch) == ("missing", True, 2)


def test_each_earlier_recovery_adds_one_to_the_new_epoch(tmp_path):
    (tmp_path / f"{RECOVERED_PREFIX}20261201T100000Z").write_text("older")
    (tmp_path / f"{INVALID_PREFIX}20261214T100000Z").write_text("old")

    assert load(tmp_path).epoch == 3


# --- the per-source seed marker (issue 1347, stage 2, Task 4) -----------------------------------


def old_file(**override) -> dict:
    """The saved shape of a file written before ``sources`` existed."""
    data = {**full_state().to_json(), **override}
    del data["sources"]
    return data


def test_a_state_with_sources_round_trips(tmp_path):
    original = WatchState(
        seeded=True, sources={"workers": "2026-12-14T10:00:00Z", "pr": "t2"}
    )

    save(tmp_path, original)
    loaded = load(tmp_path)

    assert loaded.status == "ok" and loaded.state == original
    saved = json.loads((tmp_path / STATE_NAME).read_text())
    assert saved["sources"] == original.sources


def test_a_state_without_sources_round_trips_as_the_empty_mapping(tmp_path):
    save(tmp_path, WatchState())

    loaded = load(tmp_path)

    assert loaded.status == "ok" and loaded.state.sources == {}
    assert json.loads((tmp_path / STATE_NAME).read_text())["sources"] == {}


def test_an_old_file_without_the_key_is_valid_and_gets_only_the_workers_marker(
    tmp_path,
):
    (tmp_path / STATE_NAME).write_text(json.dumps(old_file()))

    loaded = load(tmp_path)

    assert loaded.status == "ok"
    assert set(loaded.state.sources) == {"workers"}  # never pr or inbox
    assert loaded.state.detector().sources == loaded.state.sources


def test_an_old_file_that_was_never_seeded_gets_no_marker(tmp_path):
    (tmp_path / STATE_NAME).write_text(json.dumps(old_file(seeded=False)))

    assert load(tmp_path).state.sources == {}


def test_a_file_saved_with_empty_sources_is_current_and_is_not_given_a_marker(
    tmp_path,
):
    save(tmp_path, WatchState(seeded=True, sources={}))

    assert load(tmp_path).state.sources == {}


@pytest.mark.parametrize(
    "bad",
    [[], "workers", 5, {"pr": 3}, {"pr": None}, {"pr": ["t"]}],
    ids=["list", "text", "number", "int value", "null value", "list value"],
)
def test_a_wrong_typed_sources_is_invalid_and_the_file_is_untouched(tmp_path, bad):
    path = tmp_path / STATE_NAME
    path.write_text(json.dumps({**full_state().to_json(), "sources": bad}))
    before = (path.read_bytes(), os.stat(path).st_mtime_ns)

    assert load(tmp_path).status == "invalid"

    assert (path.read_bytes(), os.stat(path).st_mtime_ns) == before
    assert sorted(p.name for p in tmp_path.iterdir()) == [STATE_NAME]


def test_the_detector_part_carries_the_sources():
    state = full_state()
    detector = DetectorState(seeded=True, sources={"workers": "t", "pr": "t2"})

    changed = state.with_detector(detector)

    assert changed.sources == detector.sources
    assert changed.detector() == detector


def test_a_recovered_sibling_alone_is_not_a_recovery(tmp_path):
    (tmp_path / f"{RECOVERED_PREFIX}20261201T100000Z").write_text("older")

    assert load(tmp_path) == watch_state.Loaded("missing", None, False, 1)


def test_mark_recovered_renames_each_sibling_to_its_own_suffix_and_keeps_the_bytes(
    tmp_path,
):
    (tmp_path / f"{INVALID_PREFIX}A").write_bytes(b"first")
    (tmp_path / f"{INVALID_PREFIX}B").write_bytes(b"second")

    done = mark_recovered(tmp_path)

    assert done == [f"{RECOVERED_PREFIX}A", f"{RECOVERED_PREFIX}B"]
    assert (tmp_path / f"{RECOVERED_PREFIX}A").read_bytes() == b"first"
    assert (tmp_path / f"{RECOVERED_PREFIX}B").read_bytes() == b"second"
    assert not list(tmp_path.glob(f"{INVALID_PREFIX}*"))


def test_mark_recovered_never_replaces_a_name_that_is_taken(tmp_path):
    (tmp_path / f"{RECOVERED_PREFIX}A").write_bytes(b"already there")
    (tmp_path / f"{INVALID_PREFIX}A").write_bytes(b"new")

    done = mark_recovered(tmp_path)

    assert done == [f"{RECOVERED_PREFIX}A-2"]
    assert (tmp_path / f"{RECOVERED_PREFIX}A").read_bytes() == b"already there"
    assert (tmp_path / f"{RECOVERED_PREFIX}A-2").read_bytes() == b"new"


def test_save_replaces_the_file_whole_and_leaves_no_temp_file(tmp_path):
    save(tmp_path, full_state())
    save(tmp_path, WatchState(run="run_bbbbbbbbbbbb"))

    assert sorted(p.name for p in tmp_path.iterdir()) == [STATE_NAME]
    assert load(tmp_path).state.run == "run_bbbbbbbbbbbb"


@pytest.mark.parametrize(
    "slot",
    [
        {k: v for k, v in SLOT.items() if k != "supersedes"},
        {k: v for k, v in SLOT.items() if k != "first_tried_at"},
        {**SLOT, "payload": {**SLOT["payload"], "coverage": {}}},
        {**SLOT, "payload": {k: v for k, v in SLOT["payload"].items() if k != "run"}},
        {**SLOT, "changes": [{"kind": "no_such_kind", "row_id": "orca:d1"}]},
    ],
)
def test_a_slot_the_resend_could_not_read_is_invalid(tmp_path, slot) -> None:
    save(tmp_path, full_state())
    path = tmp_path / STATE_NAME
    data = json.loads(path.read_text())
    data["pending"] = slot
    path.write_text(json.dumps(data))
    assert load(tmp_path).status == "invalid"


def test_a_candidate_with_the_two_old_keys_still_loads(tmp_path) -> None:
    save(tmp_path, full_state())
    path = tmp_path / STATE_NAME
    data = json.loads(path.read_text())
    data["candidates"] = {"diff:orca:d1": CANDIDATE}
    data["pending"] = SLOT  # no full_event and no recovery
    path.write_text(json.dumps(data))
    assert load(tmp_path).status == "ok"
