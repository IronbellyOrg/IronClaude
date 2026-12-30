"""Tests for the dispatch record, part A: validation, migration, save, lock, kill switch.

Every path is under ``tmp_path`` (through the ``tmp_state`` fixture, which also
moves HOME and XDG inside it); no case sleeps. Test names carry the AC, FR and
NFR ids they assert. The literal key lists below are never read from the module
under test, so adding or dropping a field in ``record.py`` fails the pin test.
"""

from __future__ import annotations

import copy
import dataclasses
import fcntl
import json
import os
import stat
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.issue_watch import predicates, record
from superclaude.cli.issue_watch.audit import REASONS
from superclaude.cli.issue_watch.predicates import ApprovalResult
from superclaude.cli.issue_watch.record import (
    Entry,
    FileStore,
    LockError,
    LockHeld,
    PendingContext,
    StoreDoc,
    StoreError,
    TransitionError,
    init_state,
    migrate,
    validate,
)
from superclaude.cli.swarm import atomic

from .conftest import FIXED_NOW, orca_id_at

T0 = "2026-11-07T12:00:00Z"
OLD_NS = 1_700_000_000_000_000_000  # an mtime far from "now", in nanoseconds
DROP = object()  # marks a key the builders remove

TOP_KEYS = [
    "schema_version",
    "created_at",
    "next_permitted_at",
    "last_completed_cycle_at",
    "considered",
    "consumed_log",
    "entries",
    "seen_status",
    "rearmed",
    "completed",
]
ENTRY_KEYS = [
    "issue",
    "state",
    "attempts",
    "launches",
    "operation_id",
    "approver_id",
    "approval_event_id",
    "approved_at",
    "launch_cwd",
    "launch_login",
    "launch_account_id",
    "consumed_at",
    "pending_at",
    "created_at",
    "updated_at",
    "lease_expires_at",
    "last_reason",
    "retry_at",
    "launch_prompt",
]


def _apply(raw: dict, over: dict) -> dict:
    for key, value in over.items():
        if value is DROP:
            raw.pop(key, None)
        else:
            raw[key] = value
    return raw


def entry_raw(n: int = 7, **over: object) -> dict:
    """A valid ``pending`` entry (launches 1, consumed and pending set)."""
    raw = {
        "issue": n,
        "state": "pending",
        "attempts": 0,
        "launches": 1,
        "operation_id": None,
        "approver_id": 11,
        "approval_event_id": 22,
        "approved_at": "2026-11-07T11:00:00Z",
        "launch_cwd": "/work/repo",
        "launch_login": "watcher-bot",
        "launch_account_id": 33,
        "consumed_at": T0,
        "pending_at": T0,
        "created_at": T0,
        "updated_at": T0,
        "lease_expires_at": None,
        "last_reason": None,
        "retry_at": None,
        "launch_prompt": None,
    }
    return _apply(raw, over)


def failed_entry_raw(n: int = 9) -> dict:
    """A valid ``failed`` entry (launches 0, no consumed or pending time)."""
    return entry_raw(
        n,
        state="failed",
        attempts=1,
        launches=0,
        approver_id=None,
        approval_event_id=None,
        approved_at=None,
        launch_cwd=None,
        launch_login=None,
        launch_account_id=None,
        consumed_at=None,
        pending_at=None,
        last_reason="prompt_invalid",
    )


def store_raw(**over: object) -> dict:
    """A valid on-disk document with one ``pending`` and one ``failed`` entry."""
    raw = {
        "schema_version": 4,
        "created_at": "2026-11-07T10:00:00Z",
        "next_permitted_at": None,
        "last_completed_cycle_at": "2026-11-07T11:30:00Z",
        "considered": {"7": T0, "9": T0},
        "consumed_log": ["2026-11-06T13:00:00Z"],
        "entries": {"7": entry_raw(7), "9": failed_entry_raw(9)},
        "seen_status": {"7": {"status": "In review", "at": T0}},
        "rearmed": {"7": T0},
        "completed": {},
    }
    return _apply(raw, over)


def with_entry(**over: object) -> dict:
    """``store_raw`` whose entry 7 is changed by ``over`` (``DROP`` removes a key)."""
    return store_raw(entries={"7": entry_raw(7, **over)})


def put(store: FileStore, raw: object) -> bytes:
    """Write ``raw`` as the store file and return its bytes."""
    data = json.dumps(raw).encode()
    (store.state_dir / "dispatch.json").write_bytes(data)
    return data


def assert_invalid(store: FileStore, data: bytes) -> None:
    """``load`` raises ``store_invalid`` and leaves the file's bytes and mtime."""
    path = store.state_dir / "dispatch.json"
    path.write_bytes(data)
    os.utime(path, ns=(OLD_NS, OLD_NS))
    with pytest.raises(StoreError) as info:
        store.load()
    assert info.value.reason == "store_invalid"
    assert path.read_bytes() == data
    assert path.stat().st_mtime_ns == OLD_NS


def hold(store: FileStore):
    """Enter the store lock and discard the result; for ``pytest.raises`` blocks."""
    with store.lock():
        pass


# --------------------------------------------------------------------------- load


def test_valid_document_loads_with_int_keys_and_aware_times(tmp_state):
    put(tmp_state, store_raw())
    doc = tmp_state.load()
    assert doc.schema_version == 4
    assert doc.created_at == datetime(2026, 11, 7, 10, 0, tzinfo=timezone.utc)
    assert sorted(doc.entries) == [7, 9]
    assert sorted(doc.considered) == [7, 9]
    assert doc.entries[7].state == "pending"
    assert doc.entries[7].consumed_at == FIXED_NOW
    assert doc.entries[9].consumed_at is None
    assert doc.consumed_log == (datetime(2026, 11, 6, 13, tzinfo=timezone.utc),)
    assert doc.last_completed_cycle_at == datetime(
        2026, 11, 7, 11, 30, tzinfo=timezone.utc
    )
    assert doc.entries[7].approved_at == datetime(
        2026, 11, 7, 11, 0, tzinfo=timezone.utc
    )
    assert doc.entries[7].pending_at == FIXED_NOW
    assert tmp_state.migrated is False


def test_schema_key_lists_match_the_module():
    assert set(Entry.__dataclass_fields__) == set(ENTRY_KEYS)
    assert set(record._STORE_KEYS) == set(TOP_KEYS)


def test_ac22_load_missing_file_is_store_missing__nfr011(tmp_state, tmp_path):
    (tmp_state.state_dir / "dispatch.json").unlink()
    with pytest.raises(StoreError) as info:
        tmp_state.load()
    assert info.value.reason == "store_missing"
    assert not (tmp_state.state_dir / "dispatch.json").exists()
    with pytest.raises(StoreError) as info:
        FileStore(tmp_path / "no-such-dir").load()
    assert info.value.reason == "store_missing"


def test_ac22_load_unreadable_path_is_store_invalid__nfr011(tmp_state):
    path = tmp_state.state_dir / "dispatch.json"
    path.unlink()
    path.mkdir()
    with pytest.raises(StoreError) as info:
        tmp_state.load()
    assert info.value.reason == "store_invalid"


@pytest.mark.parametrize("cut", [0, 1, 20, 150])
def test_ac22_truncated_json_is_store_invalid__nfr011(tmp_state, cut):
    full = json.dumps(store_raw(), indent=2).encode()
    assert cut < len(full)
    assert_invalid(tmp_state, full[:cut])


@pytest.mark.parametrize(
    "data",
    [b"[]", b"null", b'"text"', b"7", b"\xff\xfe not utf-8", b"{} trailing"],
    ids=["list", "null", "string", "number", "binary", "trailing"],
)
def test_ac22_non_object_or_garbage_is_store_invalid__nfr011(tmp_state, data):
    assert_invalid(tmp_state, data)


@pytest.mark.parametrize("key", TOP_KEYS)
def test_ac22_missing_top_level_key_is_store_invalid__nfr011(tmp_state, key):
    assert_invalid(tmp_state, json.dumps(store_raw(**{key: DROP})).encode())


def test_ac22_extra_top_level_key_is_store_invalid__nfr011(tmp_state):
    assert_invalid(tmp_state, json.dumps(store_raw(surplus=1)).encode())


@pytest.mark.parametrize("key", ENTRY_KEYS)
def test_ac22_missing_entry_key_is_store_invalid__nfr011(tmp_state, key):
    assert_invalid(tmp_state, json.dumps(with_entry(**{key: DROP})).encode())


def test_ac22_extra_entry_key_is_store_invalid__nfr011(tmp_state):
    assert_invalid(tmp_state, json.dumps(with_entry(surplus=1)).encode())


@pytest.mark.parametrize(
    "over",
    [
        {"considered": []},
        {"considered": None},
        {"consumed_log": {}},
        {"consumed_log": "x"},
        {"entries": []},
        {"entries": None},
        {"created_at": 20261107100000},
        {"next_permitted_at": 5},
        {"last_completed_cycle_at": 5},
        {"last_completed_cycle_at": ["2026-11-07T11:30:00Z"]},
        {"considered": {"7": 5}},
        {"consumed_log": [5]},
        {"entries": {"7": []}},
        {"entries": {"7": None}},
    ],
    ids=lambda over: next(iter(over)) + "=" + json.dumps(over)[-14:],
)
def test_ac22_wrong_top_level_type_is_store_invalid__nfr011(tmp_state, over):
    assert_invalid(tmp_state, json.dumps(store_raw(**over)).encode())


@pytest.mark.parametrize(
    "over",
    [
        {"issue": "7"},
        {"issue": 7.0},
        {"issue": None},
        {"state": 3},
        {"state": "done"},
        {"state": None},
        {"attempts": "1"},
        {"attempts": True},
        {"attempts": 1.5},
        {"attempts": -1},
        {"launches": True},
        {"launches": "1"},
        {"operation_id": 5},
        {"approver_id": "11"},
        {"approval_event_id": 2.5},
        {"launch_account_id": "33"},
        {"launch_login": 5},
        {"launch_cwd": 5},
        {"launch_cwd": "relative/path"},
        {"last_reason": 5},
        {"approved_at": 5},
        {"lease_expires_at": ["x"]},
    ],
    ids=lambda over: next(iter(over)) + "=" + json.dumps(over)[-12:],
)
def test_ac22_wrong_entry_type_is_store_invalid__nfr011(tmp_state, over):
    assert_invalid(tmp_state, json.dumps(with_entry(**over)).encode())


@pytest.mark.parametrize("key", ["07", "0", "-7", "abc", "7.0", " 7", ""])
def test_ac22_entry_key_not_a_decimal_issue_is_store_invalid__nfr011(tmp_state, key):
    raw = store_raw(entries={key: entry_raw(7)})
    assert_invalid(tmp_state, json.dumps(raw).encode())


@pytest.mark.parametrize("where", ["entries", "considered"])
@pytest.mark.parametrize("digits", [10, 4301, 20000])
def test_ac22_overlong_digit_key_is_store_invalid_not_valueerror__nfr011(
    tmp_state, where, digits
):
    """A key of 4301+ digits made ``int(key)`` raise a raw ``ValueError`` (B-12)."""
    key = "1" * digits
    raw = store_raw(**{where: {key: entry_raw(7) if where == "entries" else T0}})
    assert_invalid(tmp_state, json.dumps(raw).encode())


def test_ac22_deeply_nested_json_is_store_invalid_not_recursionerror__nfr011(
    tmp_state,
):
    """``json.loads`` raises ``RecursionError`` on deep nesting; ``load`` must type it."""
    depth = 100_000
    assert_invalid(tmp_state, b"[" * depth + b"]" * depth)
    assert_invalid(tmp_state, b'{"a":' * depth + b"1" + b"}" * depth)


@pytest.mark.parametrize(
    "bad",
    ["a;b", "$(id)", "op\n1", "x; rm -rf ~\n\x1b[31m", "x" * 129, "", "a b", "a/b"],
    ids=[
        "semicolon",
        "subshell",
        "newline",
        "escape",
        "129-chars",
        "empty",
        "space",
        "slash",
    ],
)
def test_ac22_unsafe_operation_id_on_disk_is_store_invalid__nfr011(tmp_state, bad):
    """``status`` prints the stored id in a shell command, so ``load`` refuses a bad one."""
    assert_invalid(tmp_state, json.dumps(with_entry(operation_id=bad)).encode())


@pytest.mark.parametrize("good", ["a", "op-1", "A.b_c:d-9", "x" * 128])
def test_ac22_safe_operation_id_on_disk_loads__nfr011(tmp_state, good):
    put(tmp_state, with_entry(operation_id=good))
    assert tmp_state.load().entries[7].operation_id == good


def test_ac22_issue_not_equal_to_its_key_is_store_invalid__nfr011(tmp_state):
    assert_invalid(tmp_state, json.dumps(with_entry(issue=8)).encode())
    raw = store_raw(entries={"8": entry_raw(7)})
    assert_invalid(tmp_state, json.dumps(raw).encode())


def test_ac22_launches_two_is_store_invalid__nfr011(tmp_state):
    assert_invalid(tmp_state, json.dumps(with_entry(launches=2)).encode())
    assert_invalid(tmp_state, json.dumps(with_entry(launches=-1)).encode())


def test_ac22_failed_with_one_launch_is_store_invalid__nfr011(tmp_state):
    assert_invalid(tmp_state, json.dumps(with_entry(state="failed")).encode())


@pytest.mark.parametrize("missing", ["consumed_at", "pending_at"])
def test_ac22_one_launch_without_its_times_is_store_invalid__nfr011(tmp_state, missing):
    assert_invalid(tmp_state, json.dumps(with_entry(**{missing: None})).encode())


BAD_TIMES = [
    "2026-11-07T12:00:00",
    "2026-11-07T12:00:00+00:00",
    "2026-11-07T12:00:00-05:00",
    "2026-11-07 12:00:00Z",
    "2026-11-07T12:00:00z",
    "2026-11-07T12:00:00.5Z",
    "2026-11-07T12:00Z",
    "2026-11-7T12:00:00Z",
    "2026-13-07T12:00:00Z",
    "",
    "now",
]
TIME_PLACES = {
    "created_at": lambda t: store_raw(created_at=t),
    "next_permitted_at": lambda t: store_raw(next_permitted_at=t),
    "last_completed_cycle_at": lambda t: store_raw(last_completed_cycle_at=t),
    "considered": lambda t: store_raw(considered={"7": t}),
    "consumed_log": lambda t: store_raw(consumed_log=[t]),
    "consumed_at": lambda t: with_entry(consumed_at=t),
    "approved_at": lambda t: with_entry(approved_at=t),
    "pending_at": lambda t: with_entry(pending_at=t),
    "updated_at": lambda t: with_entry(updated_at=t),
    "lease_expires_at": lambda t: with_entry(lease_expires_at=t),
}


@pytest.mark.parametrize("place", sorted(TIME_PLACES))
@pytest.mark.parametrize("bad", BAD_TIMES)
def test_ac22_naive_or_non_z_time_is_store_invalid__nfr011(tmp_state, place, bad):
    assert_invalid(tmp_state, json.dumps(TIME_PLACES[place](bad)).encode())


@pytest.mark.parametrize(
    "version",
    [True, False, "1", 1.0, None, 5, 99, 0, -1],
    ids=["true", "false", "str", "float", "null", "five", "99", "zero", "minus1"],
)
def test_ac22_bad_schema_version_is_store_invalid__nfr011(tmp_state, version):
    assert_invalid(tmp_state, json.dumps(store_raw(schema_version=version)).encode())


def test_validate_rejects_non_dict_input_without_touching_files():
    for raw in (None, [], "x", 3):
        with pytest.raises(StoreError) as info:
            validate(raw)
        assert info.value.reason == "store_invalid"


# ------------------------------------------------------------------------ migrate


def v0_raw() -> dict:
    """A test-only v0 document: version 0 plus a legacy key the step removes."""
    raw = store_raw(schema_version=0, seen_status={}, rearmed={})
    for key in ("seen_status", "rearmed", "completed"):  # a v0 to v3 document has none
        del raw[key]
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    raw["legacy_note"] = "kept only in v0"
    return raw


def v0_to_v1(doc: dict) -> dict:
    """A pure v0 -> v1 step: drop ``legacy_note``, bump the version."""
    new = {k: v for k, v in doc.items() if k != "legacy_note"}
    new["schema_version"] = 1
    return new


V0_STEPS = {
    0: v0_to_v1,
    1: record.MIGRATIONS[1],
    2: record.MIGRATIONS[2],
    3: record.MIGRATIONS[3],
}
EMPTY_MAPS = {"seen_status": {}, "rearmed": {}}


def test_ac22_migrate_keeps_every_entry_and_consumed_at__nfr011():
    old = v0_raw()
    snapshot = json.dumps(old, sort_keys=True)
    moved = migrate(old, migrations=V0_STEPS)
    assert moved["schema_version"] == 4
    assert json.dumps(old, sort_keys=True) == snapshot  # input never mutated
    assert moved["entries"] == store_raw()["entries"]
    doc = validate(moved)
    assert doc == validate(store_raw(**EMPTY_MAPS))
    assert doc.entries[7].consumed_at == FIXED_NOW
    assert doc.entries[9].consumed_at is None


def test_migrate_current_version_is_returned_as_is():
    raw = store_raw()
    assert migrate(raw, migrations={}) is raw
    assert migrate(raw) is raw


def test_migrations_ship_the_v1_step_and_default_has_no_step_for_v0():
    assert set(record.MIGRATIONS) == {1, 2, 3}
    with pytest.raises(StoreError) as info:
        migrate(v0_raw())
    assert info.value.reason == "store_invalid"


def test_ac22_migrate_chains_steps_in_order__nfr011(monkeypatch):
    monkeypatch.setattr(record, "SCHEMA_VERSION", 4)
    order: list[int] = []

    def step(v: int):
        def run(doc: dict) -> dict:
            order.append(v)
            return {**doc, "schema_version": v + 1}

        return run

    out = migrate(
        {"schema_version": 0},
        migrations={0: step(0), 1: step(1), 2: step(2), 3: step(3)},
    )
    assert order == [0, 1, 2, 3]
    assert out["schema_version"] == 4


@pytest.mark.parametrize(
    "doc, migrations",
    [
        (None, {}),
        ([], {}),
        ({}, {}),
        ({"schema_version": True}, {}),
        ({"schema_version": "0"}, {0: v0_to_v1}),
        ({"schema_version": 5}, {0: v0_to_v1}),
        ({"schema_version": 0}, {}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 0}}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 2}}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": True}}),
        ({"schema_version": 0}, {0: lambda d: [d]}),
        ({"schema_version": 0}, {0: lambda d: {"entries": {}}}),
    ],
    ids=[
        "none",
        "list",
        "no-version",
        "bool",
        "str",
        "higher",
        "no-step",
        "step-stays",
        "step-skips",
        "step-bool",
        "step-list",
        "step-drops-version",
    ],
)
def test_ac22_migrate_refuses_unusable_input__nfr011(doc, migrations):
    with pytest.raises(StoreError) as info:
        migrate(doc, migrations=migrations)
    assert info.value.reason == "store_invalid"


def test_ac22_file_store_migrates_in_memory_and_never_writes__nfr011(tmp_state):
    data = put(tmp_state, v0_raw())
    path = tmp_state.state_dir / "dispatch.json"
    os.utime(path, ns=(OLD_NS, OLD_NS))
    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
    assert store.migrated is False
    doc = store.load()
    assert store.migrated is True
    assert doc == validate(store_raw(**EMPTY_MAPS))
    assert doc.entries[7].consumed_at == FIXED_NOW
    # A dry-run style flow loads (twice) and never saves: the file is untouched.
    assert store.load() == doc
    assert path.read_bytes() == data
    assert path.stat().st_mtime_ns == OLD_NS


def test_ac22_saving_a_migrated_store_writes_the_current_version__nfr011(tmp_state):
    put(tmp_state, v0_raw())
    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
    store.save(store.load())
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert written["schema_version"] == 4
    assert "legacy_note" not in written
    assert store.load().entries[7].consumed_at == FIXED_NOW
    assert store.migrated is False


def test_file_store_without_seam_uses_the_module_migrations(tmp_state):
    assert tmp_state.migrations is record.MIGRATIONS
    put(tmp_state, v0_raw())
    with pytest.raises(StoreError) as info:
        tmp_state.load()
    assert info.value.reason == "store_invalid"


def test_ac22_a_failed_load_resets_migrated__nfr011(tmp_state):
    put(tmp_state, v0_raw())
    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
    store.load()
    assert store.migrated is True
    put(store, store_raw(entries=[]))
    with pytest.raises(StoreError):
        store.load()
    assert store.migrated is False


# --------------------------------------------------------------------------- save


def test_ac13_second_save_of_the_same_doc_is_byte_identical__fr019(tmp_state):
    doc = validate(store_raw())
    path = tmp_state.state_dir / "dispatch.json"
    tmp_state.save(doc)
    first = path.read_bytes()
    tmp_state.save(doc)
    assert path.read_bytes() == first
    tmp_state.save(tmp_state.load())  # a load/save round trip changes nothing
    assert path.read_bytes() == first


def test_ac13_saved_file_is_sorted_indented_ascii_with_final_newline__fr019(
    tmp_state,
):
    tmp_state.save(validate(store_raw()))
    data = (tmp_state.state_dir / "dispatch.json").read_bytes()
    assert data.endswith(b"}\n") and not data.endswith(b"\n\n")
    data.decode("ascii")
    parsed = json.loads(data)
    assert list(parsed) == sorted(parsed)
    assert list(parsed["entries"]["7"]) == sorted(parsed["entries"]["7"])
    assert data == json.dumps(parsed, sort_keys=True, indent=2).encode() + b"\n"
    assert validate(parsed) == validate(store_raw())


def test_save_orders_issue_keys_as_decimal_strings(tmp_state):
    raw = store_raw(
        considered={"10": T0, "9": T0},
        entries={"10": entry_raw(10), "9": failed_entry_raw(9)},
    )
    tmp_state.save(validate(raw))
    parsed = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert list(parsed["considered"]) == ["10", "9"]  # string order, not int order
    assert tmp_state.load().entries[10].issue == 10


def test_save_forces_mode_0600_over_a_wider_existing_file(tmp_state):
    path = tmp_state.state_dir / "dispatch.json"
    os.chmod(path, 0o666)
    tmp_state.save(validate(store_raw()))
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_save_chmod_is_a_guard_when_the_writer_leaves_a_wider_file(
    tmp_state, monkeypatch
):
    real = atomic.write_prepared_bytes

    def wide(path, data):
        written = real(path, data)
        os.chmod(path, 0o666)
        return written

    monkeypatch.setattr(atomic, "write_prepared_bytes", wide)
    tmp_state.save(validate(store_raw()))
    path = tmp_state.state_dir / "dispatch.json"
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_init_state_makes_dir_0700_and_files_0600_under_a_permissive_umask(tmp_path):
    old = os.umask(0)
    try:
        store = init_state(tmp_path / "fresh" / "state", FIXED_NOW)
    finally:
        os.umask(old)
    state_dir = store.state_dir
    assert stat.S_IMODE(state_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE((state_dir / "lock").stat().st_mode) == 0o600
    assert stat.S_IMODE((state_dir / "dispatch.json").stat().st_mode) == 0o600
    assert store.load().created_at == FIXED_NOW


def test_ac22_save_fsyncs_the_state_directory_last__nfr005(tmp_state, monkeypatch):
    real = os.fsync
    seen: list[tuple[bool, int]] = []

    def counting(fd):
        st = os.fstat(fd)
        seen.append((stat.S_ISDIR(st.st_mode), st.st_ino))
        real(fd)

    monkeypatch.setattr(os, "fsync", counting)
    tmp_state.save(validate(store_raw()))
    dir_ino = tmp_state.state_dir.stat().st_ino
    assert (True, dir_ino) in seen
    assert seen[-1] == (True, dir_ino)  # after the file's own fsync
    assert any(not is_dir for is_dir, _ in seen)


def test_save_calls_write_prepared_bytes_through_the_lazy_import(
    tmp_state, monkeypatch
):
    real = atomic.write_prepared_bytes
    calls: list[tuple[object, bytes]] = []

    def spy(path, data):
        calls.append((path, data))
        return real(path, data)

    monkeypatch.setattr(atomic, "write_prepared_bytes", spy)
    assert not hasattr(record, "write_prepared_bytes")  # no module-level binding
    doc = validate(store_raw())
    tmp_state.save(doc)
    assert len(calls) == 1
    path, data = calls[0]
    assert path == tmp_state.state_dir / "dispatch.json"
    assert data.endswith(b"\n")
    assert validate(json.loads(data)) == doc


def test_save_surfaces_a_failed_write_and_keeps_the_old_file(tmp_state, monkeypatch):
    path = tmp_state.state_dir / "dispatch.json"
    before = path.read_bytes()

    def boom(path, data):
        raise OSError("disk full")

    monkeypatch.setattr(atomic, "write_prepared_bytes", boom)
    with pytest.raises(OSError):
        tmp_state.save(validate(store_raw()))
    assert path.read_bytes() == before


# --------------------------------------------------------------------------- lock


def test_ac11_lock_file_missing_is_lock_missing__fr017(tmp_state):
    (tmp_state.state_dir / "lock").unlink()
    with pytest.raises(LockError) as info:
        hold(tmp_state)
    assert info.value.reason == "lock_missing"


def test_ac11_lock_symlink_is_lock_invalid__fr017(tmp_state, tmp_path):
    target = tmp_path / "elsewhere"
    target.write_bytes(b"")
    lock = tmp_state.state_dir / "lock"
    lock.unlink()
    lock.symlink_to(target)
    with pytest.raises(LockError) as info:
        hold(tmp_state)
    assert info.value.reason == "lock_invalid"


def test_ac11_dangling_lock_symlink_is_lock_invalid__fr017(tmp_state, tmp_path):
    lock = tmp_state.state_dir / "lock"
    lock.unlink()
    lock.symlink_to(tmp_path / "does-not-exist")
    with pytest.raises(LockError) as info:
        hold(tmp_state)
    assert info.value.reason == "lock_invalid"


def test_ac11_lock_directory_is_lock_invalid__fr017(tmp_state):
    lock = tmp_state.state_dir / "lock"
    lock.unlink()
    lock.mkdir()
    with pytest.raises(LockError) as info:
        hold(tmp_state)
    assert info.value.reason == "lock_invalid"


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file permission bits")
def test_ac11_unopenable_lock_file_is_lock_invalid__fr017(tmp_state):
    """A lock the user cannot open is a typed ``lock_invalid``, not a raw OSError (B-3)."""
    lock = tmp_state.state_dir / "lock"
    os.chmod(lock, 0)
    try:
        with pytest.raises(LockError) as info:
            hold(tmp_state)
    finally:
        os.chmod(lock, 0o600)
    assert info.value.reason == "lock_invalid"
    hold(tmp_state)  # the failed open held nothing


def test_ac11_lock_with_a_foreign_owner_is_lock_invalid__fr017(tmp_state, monkeypatch):
    real = os.geteuid
    monkeypatch.setattr(os, "geteuid", lambda: real() + 1)
    with pytest.raises(LockError) as info:
        hold(tmp_state)
    assert info.value.reason == "lock_invalid"
    monkeypatch.setattr(os, "geteuid", real)
    hold(tmp_state)  # a rejected lock leaves nothing held


def test_ac11_second_open_file_description_gives_lock_held__fr017(tmp_state):
    lock = tmp_state.state_dir / "lock"
    other = os.open(lock, os.O_RDWR)
    try:
        fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with pytest.raises(LockHeld):
            hold(tmp_state)
        with pytest.raises(LockHeld):  # and again: the refusal released nothing
            hold(tmp_state)
    finally:
        os.close(other)
    hold(tmp_state)  # free once the other description is closed


def test_ac11_nested_lock_is_held_and_the_outer_lock_survives__fr017(tmp_state):
    probe = os.open(tmp_state.state_dir / "lock", os.O_RDWR)
    try:
        with tmp_state.lock():
            with pytest.raises(LockHeld):
                hold(tmp_state)
            with pytest.raises(BlockingIOError):  # outer lock still held
                fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)
        fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)  # released on exit
    finally:
        os.close(probe)


@pytest.mark.parametrize("swap", ["replace", "unlink", "rename_aside"])
def test_ac11_lock_replaced_or_unlinked_after_flock_is_lock_held__fr017(
    tmp_state, monkeypatch, swap
):
    """FR-017, design 7.6: any swap of the lock path after the flock is LockHeld.

    `rename_aside` keeps the old inode linked (``st_nlink`` stays 1) and leaves a
    file at the path, so only the ``(st_dev, st_ino)`` comparison can catch it.
    """
    lock = tmp_state.state_dir / "lock"
    real = fcntl.flock
    done: list[bool] = []

    def flock_then_swap(fd, op):
        real(fd, op)
        if op & fcntl.LOCK_EX and not done:
            done.append(True)
            if swap == "replace":
                # The old file is still open, so its inode cannot be reused.
                fresh = lock.with_name("lock.new")
                fresh.write_bytes(b"")
                os.replace(fresh, lock)
            elif swap == "rename_aside":
                os.rename(lock, lock.with_name("lock.aside"))
                lock.write_bytes(b"")
            else:
                lock.unlink()

    monkeypatch.setattr(fcntl, "flock", flock_then_swap)
    with pytest.raises(LockHeld):
        hold(tmp_state)
    assert done == [True]
    monkeypatch.setattr(fcntl, "flock", real)
    if swap in ("replace", "rename_aside"):
        hold(tmp_state)  # the new file is a normal lock
    else:
        with pytest.raises(LockError) as info:
            hold(tmp_state)
        assert info.value.reason == "lock_missing"


@pytest.mark.parametrize(
    "raised", [SystemExit(3), KeyboardInterrupt(), RuntimeError("boom")]
)
def test_ac22_lock_is_free_again_after_an_exit_inside_the_with__nfr005(
    tmp_state, raised
):
    with pytest.raises(type(raised)):
        with tmp_state.lock():
            raise raised
    probe = os.open(tmp_state.state_dir / "lock", os.O_RDWR)
    try:
        fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)  # not held by a leak
    finally:
        os.close(probe)
    with tmp_state.lock():  # and the store lock can be taken again
        pass


def test_lock_is_released_on_normal_exit_and_reusable(tmp_state):
    for _ in range(3):
        with tmp_state.lock():
            pass


# ------------------------------------------------------------------ kill switch


def test_ac12_disabled_absent_means_enabled__fr018(tmp_state):
    assert tmp_state.disabled() is False
    assert tmp_state.disabled_since() is None
    assert record.disabled_present(tmp_state.state_dir) is False


def test_ac12_disabled_present_reports_the_aware_mtime__fr018(tmp_state):
    flag = tmp_state.state_dir / "DISABLED"
    flag.write_bytes(b"")
    stamp = (FIXED_NOW - timedelta(days=2, hours=3)).timestamp()
    os.utime(flag, (stamp, stamp))
    assert tmp_state.disabled() is True
    assert record.disabled_present(tmp_state.state_dir) is True
    since = tmp_state.disabled_since()
    assert since == FIXED_NOW - timedelta(days=2, hours=3)
    assert since.tzinfo is not None
    assert since.utcoffset() == timedelta(0)


def test_ac12_disabled_counts_for_any_content_or_a_dangling_link__fr018(tmp_state):
    flag = tmp_state.state_dir / "DISABLED"
    flag.symlink_to(tmp_state.state_dir / "nowhere")
    assert tmp_state.disabled() is True
    flag.unlink()
    flag.write_text("stopped by the owner\n")
    assert tmp_state.disabled() is True


def test_disabled_since_reads_the_link_itself_and_never_raises(tmp_state, monkeypatch):
    flag = tmp_state.state_dir / "DISABLED"
    flag.symlink_to(tmp_state.state_dir / "nowhere")
    assert tmp_state.disabled_since() is not None

    def denied(*_a, **_k):
        raise PermissionError("no")

    monkeypatch.setattr(record.os, "lstat", denied)
    assert tmp_state.disabled_since() is None


def test_ac12_disabled_switch_never_touches_the_store_files__fr018(tmp_state):
    path = tmp_state.state_dir / "dispatch.json"
    before = (path.read_bytes(), path.stat().st_mtime_ns)
    (tmp_state.state_dir / "DISABLED").write_bytes(b"")
    tmp_state.disabled()
    tmp_state.disabled_since()
    assert (path.read_bytes(), path.stat().st_mtime_ns) == before


# ============================================================================
# Part B: transitions T-1 to T-13 (design section 7.4) and half-open windows
# (section 7.5). Every expected value below is a literal; nothing is read from
# the module under test. ``doc_of`` and ``ent`` check that every ``last_reason``
# a case builds or receives is a member of ``audit.REASONS`` (decision DF-42).
# ============================================================================

NOW_B = datetime(2026, 11, 7, 13, 0, 0, tzinfo=timezone.utc)
APPROVED = datetime(2026, 11, 7, 11, 0, 0, tzinfo=timezone.utc)
LEASE_END = "2026-11-07T14:00:00Z"  # 60 min after the 13:00 launch used below


def blank(**over: object) -> Entry:
    """Issue 7 as a ``failed`` entry of 12:00 with every optional field null."""
    fields: dict = {
        "issue": 7,
        "state": "failed",
        "attempts": 0,
        "launches": 0,
        "operation_id": None,
        "approver_id": None,
        "approval_event_id": None,
        "approved_at": None,
        "launch_cwd": None,
        "launch_login": None,
        "launch_account_id": None,
        "consumed_at": None,
        "pending_at": None,
        "created_at": FIXED_NOW,
        "updated_at": FIXED_NOW,
        "lease_expires_at": None,
        "last_reason": None,
    }
    fields.update(over)
    return Entry(**fields)


PENDING_FIELDS = {
    "state": "pending",
    "launches": 1,
    "approver_id": 11,
    "approval_event_id": 22,
    "approved_at": APPROVED,
    "launch_cwd": "/work/repo",
    "launch_login": "watcher-bot",
    "launch_account_id": 33,
    "consumed_at": FIXED_NOW,
    "pending_at": FIXED_NOW,
}


def pending(**over: object) -> Entry:
    """Issue 7 as the ``pending`` entry that ``entry_raw(7)`` describes."""
    return blank(**{**PENDING_FIELDS, **over})


CTX = PendingContext(
    approver_id=11,
    approval_event_id=22,
    approved_at=APPROVED,
    launch_cwd="/work/repo",
    launch_login="watcher-bot",
    launch_account_id=33,
)
APPROVAL = ApprovalResult(
    approved=True,
    reason=None,
    approver_id=44,
    approval_event_id=55,
    approved_at=datetime(2026, 11, 7, 12, 30, 0, tzinfo=timezone.utc),
)

STATE_RAWS = {
    "pending": lambda n=7: entry_raw(n),
    "launched": lambda n=7: entry_raw(
        n,
        state="launched",
        operation_id="op-1",
        lease_expires_at=LEASE_END,
        last_reason="launched",
    ),
    "unknown": lambda n=7: entry_raw(n, state="unknown", last_reason="launch_unknown"),
    "failed": lambda n=7: failed_entry_raw(n),
    "abandoned": lambda n=7: entry_raw(
        n, state="abandoned", last_reason="claim_not_observed"
    ),
    "claimed": lambda n=7: entry_raw(n, state="claimed", last_reason="claimed"),
}


def tombstone_raw(n: int = 7) -> dict:
    """An ``abandoned`` ``attempts_exhausted`` entry: no ``pending_at``, no launch."""
    return {
        **failed_entry_raw(n),
        "state": "abandoned",
        "attempts": 3,
        "last_reason": "attempts_exhausted",
    }


def check_reasons(doc: StoreDoc) -> None:
    for entry in doc.entries.values():
        assert entry.last_reason is None or entry.last_reason in REASONS


def doc_of(*raws: dict, consumed_log: tuple[str, ...] = ()) -> StoreDoc:
    """A validated document holding exactly ``raws`` (each keyed by its issue)."""
    doc = validate(
        store_raw(
            considered={},
            consumed_log=list(consumed_log),
            entries={str(raw["issue"]): raw for raw in raws},
        )
    )
    check_reasons(doc)
    return doc


def doc_in(state: str | None) -> StoreDoc:
    """A document with issue 7 in ``state``; ``None`` means no entry."""
    return doc_of() if state is None else doc_of(STATE_RAWS[state]())


def ent(doc: StoreDoc, n: int = 7) -> Entry:
    """Entry ``n`` of ``doc`` after checking every ``last_reason`` in it."""
    check_reasons(doc)
    return doc.entries[n]


def failed_with(attempts: int) -> StoreDoc:
    return doc_of({**failed_entry_raw(7), "attempts": attempts})


# ------------------------------------------------------------------ T-1 to T-3


@pytest.mark.parametrize("reason", ["prompt_invalid", "revalidation_transient"])
def test_t1_first_failure_makes_a_failed_entry_with_one_attempt__nfr005(reason):
    before = doc_of()
    after = record.fail(before, 7, reason, NOW_B)
    assert ent(after) == blank(
        state="failed",
        attempts=1,
        launches=0,
        created_at=NOW_B,
        updated_at=NOW_B,
        last_reason=reason,
    )
    assert before.entries == {}


def test_t2_failed_entry_is_eligible_after_ten_minutes_and_nothing_changes__nfr005():
    doc = doc_of(failed_entry_raw(7))
    before = copy.deepcopy(doc)
    result = record.backoff_elapsed(doc.entries[7], FIXED_NOW + timedelta(minutes=10))
    assert result is True
    assert doc == before
    assert ent(doc) == blank(state="failed", attempts=1, last_reason="prompt_invalid")


@pytest.mark.parametrize("attempts", [1, 2])
def test_t2_failed_entry_below_three_attempts_is_eligible__nfr005(attempts):
    entry = ent(failed_with(attempts))
    later = FIXED_NOW + timedelta(days=1)
    assert record.backoff_elapsed(entry, later) is True


@pytest.mark.parametrize("attempts", [3, 4])
def test_t2_failed_entry_with_three_attempts_is_never_eligible__nfr005(attempts):
    entry = ent(failed_with(attempts))
    assert entry.state == "failed"
    assert record.backoff_elapsed(entry, FIXED_NOW + timedelta(minutes=10)) is False
    assert record.backoff_elapsed(entry, FIXED_NOW + timedelta(days=30)) is False


def test_t3_third_failure_abandons_with_attempts_exhausted__nfr005():
    before = failed_with(2)
    after = record.fail(before, 7, "revalidation_transient", NOW_B)
    assert ent(after) == blank(
        state="abandoned",
        attempts=3,
        launches=0,
        created_at=FIXED_NOW,
        updated_at=NOW_B,
        last_reason="attempts_exhausted",
    )
    assert ent(before) == blank(
        state="failed", attempts=2, last_reason="prompt_invalid"
    )


def test_df43_fail_on_a_failed_entry_counts_up_one_two_three_then_abandons__nfr005():
    t2 = datetime(2026, 11, 7, 12, 10, 0, tzinfo=timezone.utc)
    t3 = datetime(2026, 11, 7, 12, 20, 0, tzinfo=timezone.utc)
    first = record.fail(doc_of(), 7, "prompt_invalid", FIXED_NOW)
    second = record.fail(first, 7, "revalidation_transient", t2)
    third = record.fail(second, 7, "prompt_invalid", t3)
    assert ent(first) == blank(state="failed", attempts=1, last_reason="prompt_invalid")
    assert ent(second) == blank(
        state="failed", attempts=2, updated_at=t2, last_reason="revalidation_transient"
    )
    assert ent(third) == blank(
        state="abandoned", attempts=3, updated_at=t3, last_reason="attempts_exhausted"
    )
    with pytest.raises(TransitionError):  # an exhausted entry takes no more failures
        record.fail(third, 7, "prompt_invalid", t3)


# ------------------------------------------------------------------ T-4 to T-9


def test_t4_pending_from_no_entry_sets_launch_and_approval_fields__fr010_fr011():
    before = doc_of()
    after = record.mark_pending(before, 7, CTX, NOW_B)
    assert ent(after) == pending(
        attempts=0,
        launches=1,
        consumed_at=NOW_B,
        pending_at=NOW_B,
        created_at=NOW_B,
        updated_at=NOW_B,
        last_reason=None,
    )
    assert before.entries == {}


def test_t4_pending_from_failed_keeps_attempts_and_clears_the_reason__fr010_fr011():
    before = failed_with(2)
    after = record.mark_pending(before, 7, CTX, NOW_B)
    assert ent(after) == pending(
        attempts=2,
        launches=1,
        consumed_at=NOW_B,
        pending_at=NOW_B,
        created_at=FIXED_NOW,
        updated_at=NOW_B,
        last_reason=None,
    )
    assert ent(before) == blank(
        state="failed", attempts=2, last_reason="prompt_invalid"
    )


def test_t5_launched_outcome_sets_operation_id_and_a_sixty_minute_lease__fr013():
    before = doc_in("pending")
    after = record.mark_launched(before, 7, "op-123", NOW_B)
    assert ent(after) == pending(
        state="launched",
        operation_id="op-123",
        lease_expires_at=datetime(2026, 11, 7, 14, 0, 0, tzinfo=timezone.utc),
        updated_at=NOW_B,
        last_reason="launched",
    )
    assert ent(before) == pending()


@pytest.mark.parametrize("operation_id", ["op-9", None])
def test_t6_unknown_outcome_keeps_the_operation_id_if_any__fr014(operation_id):
    before = doc_in("pending")
    after = record.mark_unknown(before, 7, operation_id, NOW_B)
    assert ent(after) == pending(
        state="unknown",
        operation_id=operation_id,
        updated_at=NOW_B,
        last_reason="launch_unknown",
    )
    assert after.entries[7].lease_expires_at is None
    assert ent(before) == pending()


def test_t7_spawn_error_abandons_a_pending_entry__fr013_fr014():
    before = doc_in("pending")
    after = record.mark_spawn_error(before, 7, NOW_B)
    assert ent(after) == pending(
        state="abandoned", updated_at=NOW_B, last_reason="spawn_error"
    )
    assert ent(before) == pending()


def test_t8_sweep_abandons_a_pending_entry_as_pending_orphan__nfr005():
    before = doc_of(
        entry_raw(7),
        failed_entry_raw(8),
        STATE_RAWS["launched"](10),  # lease ends at 14:00, still running at 13:00
    )
    after, changed = record.sweep(before, NOW_B)
    orphan = pending(state="abandoned", updated_at=NOW_B, last_reason="pending_orphan")
    assert ent(after) == orphan
    assert changed == [orphan]
    assert after.entries[8] == before.entries[8]
    assert after.entries[10] == before.entries[10]
    assert ent(before) == pending()


def test_t9_sweep_abandons_an_expired_launched_entry_as_claim_not_observed__nfr005():
    before = doc_in("launched")
    after, changed = record.sweep(
        before, datetime(2026, 11, 7, 14, 30, tzinfo=timezone.utc)
    )
    expired = pending(
        state="abandoned",
        operation_id="op-1",
        lease_expires_at=datetime(2026, 11, 7, 14, 0, 0, tzinfo=timezone.utc),
        updated_at=datetime(2026, 11, 7, 14, 30, 0, tzinfo=timezone.utc),
        last_reason="claim_not_observed",
    )
    assert ent(after) == expired
    assert changed == [expired]
    assert ent(before).state == "launched"


# ----------------------------------------------------------------- T-10 to T-13

LEASE_END_AT = datetime(2026, 11, 7, 14, 0, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "state, kept",
    [
        ("launched", {"operation_id": "op-1", "lease_expires_at": LEASE_END_AT}),
        ("unknown", {}),
        ("abandoned", {}),
    ],
)
def test_t10_claim_marker_after_a_launch_moves_the_entry_to_claimed__fr009(state, kept):
    before = doc_in(state)
    after = record.mark_claimed(before, 7, NOW_B)
    assert ent(after) == pending(
        state="claimed", updated_at=NOW_B, last_reason="claimed", **kept
    )
    assert after.entries[7].launches == 1
    assert ent(before).state == state


def test_t10_claim_with_a_current_approval_replaces_only_the_approval_fields__fr009():
    after = record.mark_claimed(doc_in("launched"), 7, NOW_B, approval=APPROVAL)
    assert ent(after) == pending(
        state="claimed",
        operation_id="op-1",
        lease_expires_at=LEASE_END_AT,
        approver_id=44,
        approval_event_id=55,
        approved_at=datetime(2026, 11, 7, 12, 30, 0, tzinfo=timezone.utc),
        updated_at=NOW_B,
        last_reason="claimed",
    )


def test_t10_claim_on_an_attempts_exhausted_tombstone_uses_the_approval__fr009():
    before = doc_of(tombstone_raw(7))
    assert ent(before).pending_at is None
    after = record.mark_claimed(before, 7, NOW_B, approval=APPROVAL)
    assert ent(after) == blank(
        state="claimed",
        attempts=3,
        launches=0,
        approver_id=44,
        approval_event_id=55,
        approved_at=datetime(2026, 11, 7, 12, 30, 0, tzinfo=timezone.utc),
        updated_at=NOW_B,
        last_reason="claimed",
    )
    bare = record.mark_claimed(before, 7, NOW_B)
    assert ent(bare) == blank(
        state="claimed", attempts=3, updated_at=NOW_B, last_reason="claimed"
    )


def test_t11_claim_marker_with_no_entry_makes_claimed_without_a_launch__fr009():
    before = doc_of()
    after = record.mark_claimed(before, 7, NOW_B, approval=APPROVAL)
    assert ent(after) == blank(
        state="claimed",
        attempts=0,
        launches=0,
        approver_id=44,
        approval_event_id=55,
        approved_at=datetime(2026, 11, 7, 12, 30, 0, tzinfo=timezone.utc),
        consumed_at=None,
        pending_at=None,
        created_at=NOW_B,
        updated_at=NOW_B,
        last_reason="claimed",
    )
    assert before.entries == {}
    assert ent(record.mark_claimed(before, 7, NOW_B)).approver_id is None


def test_t12_claim_marker_on_a_failed_entry_keeps_zero_launches__fr009():
    before = doc_in("failed")
    after = record.mark_claimed(before, 7, NOW_B)
    assert ent(after) == blank(
        state="claimed",
        attempts=1,
        launches=0,
        consumed_at=None,
        pending_at=None,
        created_at=FIXED_NOW,
        updated_at=NOW_B,
        last_reason="claimed",
    )
    assert ent(before).state == "failed"


# NOW_B is 13:00, so the first time is exactly 24 h old and is pruned.
LOG_IN = ("2026-11-06T13:00:00Z", "2026-11-06T13:00:01Z", "2026-11-07T00:00:00Z")
LOG_KEPT = (
    datetime(2026, 11, 6, 13, 0, 1, tzinfo=timezone.utc),
    datetime(2026, 11, 7, 0, 0, 0, tzinfo=timezone.utc),
)


@pytest.mark.parametrize(
    "raw, log_after, count",
    [
        (STATE_RAWS["abandoned"], (*LOG_KEPT, FIXED_NOW), 3),
        (STATE_RAWS["unknown"], (*LOG_KEPT, FIXED_NOW), 3),
        (tombstone_raw, LOG_KEPT, 2),
    ],
    ids=["abandoned", "unknown", "tombstone-no-consumed_at"],
)
def test_t13_reset_removes_the_entry_and_keeps_its_consumed_at__fr016_fr023_fr024(
    raw, log_after, count
):
    before = doc_of(raw(7), failed_entry_raw(8), consumed_log=LOG_IN)
    after = record.reset_entry(before, 7, NOW_B)
    assert sorted(after.entries) == [8]
    assert after.entries[8] == before.entries[8]
    assert after.consumed_log == log_after  # the 24 h old time is pruned
    assert record.day_cap_count(before, NOW_B) == count
    assert record.day_cap_count(after, NOW_B) == count  # the cap holds through reset
    assert sorted(before.entries) == [7, 8]


# ------------------------------------------- every other (state, trigger) pair

STATES = (None, "pending", "launched", "unknown", "failed", "abandoned", "claimed")

ACTIONS = {
    "fail": lambda doc: record.fail(doc, 7, "prompt_invalid", NOW_B),
    "pending": lambda doc: record.mark_pending(doc, 7, CTX, NOW_B),
    "launched": lambda doc: record.mark_launched(doc, 7, "op-1", NOW_B),
    "launch_unknown": lambda doc: record.mark_unknown(doc, 7, None, NOW_B),
    "spawn_error": lambda doc: record.mark_spawn_error(doc, 7, NOW_B),
    "claimed": lambda doc: record.mark_claimed(doc, 7, NOW_B),
    "reset": lambda doc: record.reset_entry(doc, 7, NOW_B),
    "backoff": lambda doc: record.backoff_elapsed(doc.entries[7], NOW_B),
}

# The allowed rows of design section 7.4, written out by hand. The ``failed`` to
# ``failed`` retry is the ``fail`` row of "failed"; ``backoff`` needs an entry.
ALLOWED = {
    "fail": {None, "failed"},
    "pending": {None, "failed"},
    "launched": {"pending"},
    "launch_unknown": {"pending"},
    "spawn_error": {"pending"},
    "claimed": {None, "failed", "launched", "unknown", "abandoned"},
    "reset": {"abandoned", "unknown"},
    "backoff": {"failed"},
}


def pairs(allowed: bool, *, skip: tuple[str, ...] = ()) -> list:
    return [
        pytest.param(state, trigger, id=f"{state}-{trigger}")
        for trigger, ok in ALLOWED.items()
        for state in STATES
        if (state in ok) is allowed
        and trigger not in skip
        and not (trigger == "backoff" and state is None)
    ]


def test_the_pair_table_covers_every_state_and_trigger_once():
    assert len(pairs(True)) == 15
    assert len(pairs(False)) == 40  # 8 triggers x 7 states, minus backoff of no entry


@pytest.mark.parametrize("state, trigger", pairs(False))
def test_every_other_state_trigger_pair_raises_transition_error__nfr005(state, trigger):
    doc = doc_in(state)
    before = copy.deepcopy(doc)
    with pytest.raises(TransitionError):
        ACTIONS[trigger](doc)
    assert doc == before


@pytest.mark.parametrize("state, trigger", pairs(True))
def test_every_allowed_pair_runs_without_transition_error__nfr005(state, trigger):
    result = ACTIONS[trigger](doc_in(state))
    if trigger == "backoff":
        assert result is True  # failed at 12:00 with attempts 1, checked at 13:00
        return
    assert isinstance(result, StoreDoc)
    check_reasons(result)


@pytest.mark.parametrize("state", STATES)
@pytest.mark.parametrize("reason", ["spawn_error", "claimed", ""])
def test_fail_with_a_reason_that_is_not_a_failure_trigger_raises__nfr005(state, reason):
    doc = doc_in(state)
    with pytest.raises(TransitionError):
        record.fail(doc, 7, reason, NOW_B)


# --------------------------------------------------------------- half-open windows


@pytest.mark.parametrize(
    "now, abandoned",
    [
        (datetime(2026, 11, 7, 13, 59, 59, tzinfo=timezone.utc), False),
        (datetime(2026, 11, 7, 14, 0, 0, tzinfo=timezone.utc), True),
        (datetime(2026, 11, 7, 14, 0, 1, tzinfo=timezone.utc), True),
    ],
    ids=["one-second-before", "exactly-at-lease-end", "one-second-after"],
)
def test_lease_is_expired_at_exactly_lease_expires_at_not_one_second_before__nfr005(
    now, abandoned
):
    after, changed = record.sweep(doc_in("launched"), now)
    assert ent(after).state == ("abandoned" if abandoned else "launched")
    assert len(changed) == (1 if abandoned else 0)
    if abandoned:
        assert ent(after).last_reason == "claim_not_observed"


@pytest.mark.parametrize(
    "now, eligible",
    [
        (datetime(2026, 11, 7, 12, 9, 59, tzinfo=timezone.utc), False),
        (datetime(2026, 11, 7, 12, 10, 0, tzinfo=timezone.utc), True),
        (datetime(2026, 11, 7, 12, 10, 1, tzinfo=timezone.utc), True),
    ],
    ids=["one-second-before", "exactly-ten-minutes", "one-second-after"],
)
def test_t2_backoff_is_elapsed_at_exactly_updated_at_plus_ten_minutes__nfr005(
    now, eligible
):
    entry = ent(doc_in("failed"))  # attempts 1, updated_at 12:00:00
    assert record.backoff_elapsed(entry, now) is eligible


def consumed(n: int, when: str) -> dict:
    """A ``pending`` entry for issue ``n`` consumed (and pending) at ``when``."""
    return entry_raw(n, consumed_at=when, pending_at=when)


def test_ac10_consumed_at_exactly_24h_old_no_longer_counts__fr016_fr023():
    doc = doc_of(consumed(7, "2026-11-06T13:00:00Z"))  # NOW_B minus exactly 24 h
    assert record.day_cap_count(doc, NOW_B) == 0
    one_second_earlier = NOW_B - timedelta(seconds=1)
    assert record.day_cap_count(doc, one_second_earlier) == 1


def test_ac10_consumed_log_time_exactly_24h_old_no_longer_counts__fr016_fr023():
    assert (
        record.day_cap_count(doc_of(consumed_log=("2026-11-06T13:00:00Z",)), NOW_B) == 0
    )
    assert (
        record.day_cap_count(doc_of(consumed_log=("2026-11-06T13:00:01Z",)), NOW_B) == 1
    )


def test_ac10_day_cap_window_is_open_at_now_minus_24h_and_closed_at_now__fr016_fr023():
    doc = doc_of(
        consumed(7, "2026-11-06T13:00:00Z"),  # exactly 24 h: out
        consumed(8, "2026-11-06T13:00:01Z"),  # 23 h 59 min 59 s: in
        consumed(9, "2026-11-07T13:00:00Z"),  # exactly now: in
        consumed(10, "2026-11-07T13:00:01Z"),  # after now: out
        failed_entry_raw(11),  # no consumed_at: out
        consumed_log=("2026-11-06T13:00:00Z", "2026-11-06T13:00:01Z"),
    )
    assert record.day_cap_count(doc, NOW_B) == 3


# ---------------------------------------------------------- purity and reasons


@pytest.mark.parametrize("state, trigger", pairs(True, skip=("backoff",)))
def test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005(
    state, trigger
):
    doc = doc_in(state)
    before = copy.deepcopy(doc)
    after = ACTIONS[trigger](doc)
    assert isinstance(after, StoreDoc)
    assert after is not doc
    assert after.entries is not doc.entries
    assert doc == before
    assert after != before
    check_reasons(after)


def test_sweep_returns_a_new_document_and_leaves_its_input__nfr005():
    doc = doc_of(entry_raw(7), STATE_RAWS["launched"](8))
    before = copy.deepcopy(doc)
    after, changed = record.sweep(
        doc, datetime(2026, 11, 7, 14, 0, tzinfo=timezone.utc)
    )
    assert after is not doc
    assert doc == before
    assert [e.issue for e in changed] == [7, 8]
    assert [e.last_reason for e in changed] == ["pending_orphan", "claim_not_observed"]
    assert doc.entries[7].state == "pending"
    assert doc.entries[8].state == "launched"


LITERAL_REASONS = [
    "prompt_invalid",
    "revalidation_transient",
    "attempts_exhausted",
    "launched",
    "launch_unknown",
    "spawn_error",
    "pending_orphan",
    "claim_not_observed",
    "claimed",
]


@pytest.mark.parametrize("reason", LITERAL_REASONS)
def test_df42_every_reason_these_tests_write_is_in_the_audit_table(reason):
    assert reason in REASONS


def test_df42_every_reason_the_transitions_write_is_in_the_audit_table():
    written = set()
    for state, trigger in [p.values[:2] for p in pairs(True, skip=("backoff",))]:
        after = ACTIONS[trigger](doc_in(state))
        written.update(e.last_reason for e in after.entries.values())  # reset: none
    after, _ = record.sweep(
        doc_of(entry_raw(7), STATE_RAWS["launched"](8)),
        datetime(2026, 11, 7, 14, 0, tzinfo=timezone.utc),
    )
    written.update(e.last_reason for e in after.entries.values())
    written.discard(None)  # mark_pending writes no reason: the table has none for it
    assert written
    assert written <= REASONS
    assert written <= set(LITERAL_REASONS)


# ============================================================================
# Part C: day cap, sweep, init-state, resets and the dry-run file (design
# sections 7.1, 7.2 and 7.5; decisions DF-03, DF-04 and DF-44). Expected values
# are literals; the real umask is set (and restored) where a test needs one,
# because a patched ``os.umask`` would not change what the kernel applies.
# ============================================================================

WINDOW_STATES = ("pending", "launched", "unknown", "abandoned", "claimed")
WINDOW_TIMES = (
    "2026-11-06T13:00:01Z",  # 23 h 59 min 59 s before NOW_B
    "2026-11-06T18:00:00Z",
    "2026-11-07T00:00:00Z",
    "2026-11-07T06:00:00Z",
    "2026-11-07T12:59:59Z",
)
LOG_TIME = "2026-11-07T01:00:00Z"


def six_in_window() -> StoreDoc:
    """Issues 7-11 (one per launched state) plus one ``consumed_log`` time: six.

    Issue 20 is ``failed`` with no ``consumed_at``, so it never counts.
    """
    raws = [
        {**STATE_RAWS[state](n), "consumed_at": when}
        for n, (state, when) in enumerate(zip(WINDOW_STATES, WINDOW_TIMES), start=7)
    ]
    raws.append(failed_entry_raw(20))
    return doc_of(*raws, consumed_log=(LOG_TIME,))


def at(hour: int, minute: int = 0, second: int = 0, day: int = 7) -> datetime:
    return datetime(2026, 11, day, hour, minute, second, tzinfo=timezone.utc)


def snapshot(path) -> tuple[bytes, int]:
    """A file's bytes and mtime, to show that nothing wrote it."""
    return path.read_bytes(), path.stat().st_mtime_ns


# ------------------------------------------------------------------- day cap


def test_ac10_day_cap_counts_every_state_plus_consumed_log__fr024():
    doc = six_in_window()
    assert sorted(e.state for e in doc.entries.values()) == sorted(
        [*WINDOW_STATES, "failed"]
    )
    assert record.day_cap_count(doc, NOW_B) == 6
    after_seventh = record.mark_pending(doc, 30, CTX, NOW_B)
    assert record.day_cap_count(after_seventh, NOW_B) == 7
    assert record.day_cap_count(doc, NOW_B) == 6  # the input document is unchanged


def test_ac10_day_cap_count_drops_the_oldest_time_when_it_turns_24h_old__fr024():
    doc = six_in_window()
    assert record.day_cap_count(doc, at(13, 0, 0)) == 6
    assert record.day_cap_count(doc, at(13, 0, 1)) == 5  # 11-06 13:00:01 is now 24 h
    # 18:00 on the 6th and 00:00 on the 7th are gone; log 01:00, 06:00 and 12:59:59 stay.
    assert record.day_cap_count(doc, at(0, 0, 0, day=8)) == 3


def test_ac10_day_cap_of_an_empty_or_failed_only_store_is_zero__fr024():
    assert record.day_cap_count(doc_of(), NOW_B) == 0
    assert record.day_cap_count(doc_of(failed_entry_raw(7)), NOW_B) == 0


@pytest.mark.parametrize("victim, state", [(9, "unknown"), (10, "abandoned")])
def test_ac10_reset_keeps_the_day_cap_count_through_consumed_log__fr024_fr026(
    victim, state
):
    before = six_in_window()
    assert before.entries[victim].state == state
    moved = before.entries[victim].consumed_at
    after = record.reset_entry(before, victim, NOW_B)
    assert victim not in after.entries
    assert sorted(after.entries) == [n for n in sorted(before.entries) if n != victim]
    assert after.consumed_log == (at(1), moved)  # the old log time, then the moved one
    assert moved in after.consumed_log
    assert record.day_cap_count(before, NOW_B) == 6
    assert record.day_cap_count(after, NOW_B) == 6
    assert victim in before.entries and before.consumed_log == (at(1),)


def test_ac10_reset_then_a_new_issue_adds_one_to_the_day_cap_count__fr024_fr026():
    after = record.reset_entry(six_in_window(), 10, NOW_B)
    assert record.day_cap_count(record.mark_pending(after, 30, CTX, NOW_B), NOW_B) == 7


def test_ac10_consumed_log_is_pruned_after_24h_in_reset__fr024_fr026():
    before = six_in_window()
    # 06:00 on the 7th is the victim's consumed_at; a day later both it and the
    # 01:00 log time are at least 24 h old, so neither survives the reset.
    later = at(6, day=8)
    after = record.reset_entry(before, 10, later)
    assert after.consumed_log == ()
    just_before = at(5, 59, 59, day=8)
    kept = record.reset_entry(before, 10, just_before)
    assert kept.consumed_log == (at(6),)  # 01:00 is pruned, 06:00 is 23 h 59 min old
    assert before.consumed_log == (at(1),)


def test_ac10_prune_consumed_log_drops_t_at_or_before_now_minus_24h__fr024():
    doc = doc_of(
        consumed_log=(
            "2026-11-06T12:59:59Z",
            "2026-11-06T13:00:00Z",  # exactly NOW_B minus 24 h: dropped
            "2026-11-06T13:00:01Z",
            "2026-11-07T13:00:00Z",
        )
    )
    pruned = record.prune_consumed_log(doc, NOW_B)
    assert pruned.consumed_log == (at(13, 0, 1, day=6), at(13))
    assert doc.consumed_log[0] == at(12, 59, 59, day=6)  # input untouched
    assert pruned.entries == doc.entries


# -------------------------------------------------------------------- resets


@pytest.mark.parametrize("state", ["pending", "launched", "failed", "claimed", None])
def test_ac17_reset_entry_refuses_states_it_may_not_remove__fr026(state):
    doc = doc_in(state)  # None: no entry for issue 7
    before = copy.deepcopy(doc)
    with pytest.raises(TransitionError) as info:
        record.reset_entry(doc, 7, NOW_B)
    assert "issue 7" in str(info.value)
    assert doc == before


def test_ac17_reset_entry_of_an_absent_issue_leaves_other_entries_alone__fr026():
    doc = doc_of(STATE_RAWS["abandoned"](8))
    with pytest.raises(TransitionError):
        record.reset_entry(doc, 7, NOW_B)
    assert sorted(doc.entries) == [8]


def test_ac18_reset_rate_limit_clears_next_permitted_at_only__fr028():
    raw = store_raw(next_permitted_at="2026-11-07T13:30:00Z")
    doc = validate(raw)
    assert doc.next_permitted_at == at(13, 30)
    cleared = record.reset_rate_limit(doc)
    assert cleared.next_permitted_at is None
    assert cleared == validate(store_raw())  # nothing else differs
    assert doc.next_permitted_at == at(13, 30)  # the input is not mutated
    assert record.reset_rate_limit(cleared) == cleared  # clearing twice is a no-op


# --------------------------------------------------------------------- sweep


def test_ac13_sweep_returns_the_change_list_and_writes_nothing__fr019(
    tmp_state, monkeypatch
):
    put(
        tmp_state,
        store_raw(
            considered={},
            entries={
                "7": entry_raw(7),
                "8": STATE_RAWS["launched"](8),  # lease ended 14:00
                "9": entry_raw(
                    9,
                    state="launched",
                    operation_id="op-2",
                    lease_expires_at="2026-11-07T15:00:00Z",
                    last_reason="launched",
                ),
                "10": entry_raw(
                    10,
                    state="unknown",
                    lease_expires_at="2026-11-07T12:30:00Z",
                    last_reason="launch_unknown",
                ),
                "11": STATE_RAWS["abandoned"](11),
                "12": STATE_RAWS["claimed"](12),
                "13": failed_entry_raw(13),
            },
        ),
    )
    path = tmp_state.state_dir / "dispatch.json"
    files = sorted(p.name for p in tmp_state.state_dir.iterdir())
    stored = snapshot(path)

    def no_save(self, doc):
        raise AssertionError("sweep must not save")

    monkeypatch.setattr(FileStore, "save", no_save)
    before = tmp_state.load()
    when = at(14, 30)
    after, changed = record.sweep(before, when)

    assert [e.issue for e in changed] == [7, 8]
    assert changed[0] == pending(
        state="abandoned", updated_at=when, last_reason="pending_orphan"
    )
    assert changed[1] == pending(
        issue=8,
        state="abandoned",
        operation_id="op-1",
        lease_expires_at=LEASE_END_AT,
        updated_at=when,
        last_reason="claim_not_observed",
    )
    assert {n: e.state for n, e in after.entries.items()} == {
        7: "abandoned",
        8: "abandoned",
        9: "launched",  # lease runs until 15:00
        10: "unknown",  # an unknown entry never moves on the lease
        11: "abandoned",
        12: "claimed",
        13: "failed",
    }
    assert after.entries[10] == before.entries[10]
    assert after.entries[11] == before.entries[11]
    assert before.entries[7].state == "pending"  # the input document is unchanged
    assert snapshot(path) == stored
    assert sorted(p.name for p in tmp_state.state_dir.iterdir()) == files


def test_ac13_sweep_of_a_store_with_nothing_to_abandon_changes_nothing__fr019():
    doc = doc_of(
        STATE_RAWS["unknown"](7),
        STATE_RAWS["claimed"](8),
        STATE_RAWS["abandoned"](9),
        failed_entry_raw(10),
    )
    after, changed = record.sweep(doc, at(23, 0, 0, day=9))
    assert changed == []
    assert after == doc


def test_sweep_abandons_a_launched_entry_with_no_lease_at_once__nfr005():
    doc = doc_of(entry_raw(7, state="launched", operation_id="op-1", last_reason=None))
    after, changed = record.sweep(doc, FIXED_NOW)
    assert [e.last_reason for e in changed] == ["claim_not_observed"]
    assert ent(after).state == "abandoned"


# ---------------------------------------------------------------- init-state


def init_under(umask: int, state_dir):
    old = os.umask(umask)
    try:
        return init_state(state_dir, FIXED_NOW)
    finally:
        os.umask(old)


@pytest.mark.parametrize("mask", [0o022, 0o077, 0o000])
def test_ac17_init_state_modes_hold_under_any_umask__fr026(tmp_path, mask):
    store = init_under(mask, tmp_path / "outer" / "state")
    state_dir = store.state_dir
    assert stat.S_IMODE(state_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE((state_dir / "dispatch.json").stat().st_mode) == 0o600
    assert stat.S_IMODE((state_dir / "lock").stat().st_mode) == 0o600
    assert sorted(p.name for p in state_dir.iterdir()) == ["dispatch.json", "lock"]


def test_ac17_init_state_chmods_an_existing_wider_directory__fr026(tmp_path):
    state_dir = tmp_path / "state"
    state_dir.mkdir(mode=0o755)
    os.chmod(state_dir, 0o755)
    init_under(0o022, state_dir)
    assert stat.S_IMODE(state_dir.stat().st_mode) == 0o700


def test_ac17_init_state_writes_an_empty_store_stamped_with_now__fr026(tmp_path):
    store = init_state(tmp_path / "state", FIXED_NOW)
    doc = store.load()
    assert doc.created_at == FIXED_NOW
    assert doc.schema_version == 4
    assert doc.next_permitted_at is None
    assert doc.last_completed_cycle_at is None
    assert (dict(doc.considered), doc.consumed_log, dict(doc.entries)) == ({}, (), {})
    assert json.loads((store.state_dir / "dispatch.json").read_bytes()) == {
        "schema_version": 4,
        "created_at": T0,
        "next_permitted_at": None,
        "last_completed_cycle_at": None,
        "considered": {},
        "consumed_log": [],
        "entries": {},
        "seen_status": {},
        "rearmed": {},
        "completed": {},
    }
    assert (store.state_dir / "lock").read_bytes() == b""
    later = init_state(tmp_path / "later", NOW_B)
    assert later.load().created_at == NOW_B


def test_ac17_init_state_creates_the_lock_exclusively_and_nofollow__fr026(
    tmp_path, monkeypatch
):
    real = os.open
    seen: list[tuple[int, int]] = []

    def spy(path, flags, mode=0o777, **kwargs):
        if os.fspath(path).endswith("/lock"):
            seen.append((flags, mode))
        return real(path, flags, mode, **kwargs)

    monkeypatch.setattr(os, "open", spy)
    init_state(tmp_path / "state", FIXED_NOW)
    assert len(seen) == 1
    flags, mode = seen[0]
    need = os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
    assert flags & need == need
    assert mode == 0o600


def test_ac17_init_state_refuses_an_existing_store_and_changes_nothing__fr026(
    tmp_path,
):
    store = init_state(tmp_path / "state", FIXED_NOW)
    state_dir = store.state_dir
    store.save(validate(store_raw()))  # a non-empty store
    watched = [state_dir / "dispatch.json", state_dir / "lock"]
    before = [snapshot(p) for p in watched]
    mode = stat.S_IMODE(state_dir.stat().st_mode)
    with pytest.raises(record.StateExists):
        init_state(state_dir, NOW_B)
    with pytest.raises(record.StateExists):
        init_state(state_dir, NOW_B)
    assert [snapshot(p) for p in watched] == before
    assert sorted(p.name for p in state_dir.iterdir()) == ["dispatch.json", "lock"]
    assert stat.S_IMODE(state_dir.stat().st_mode) == mode
    assert store.load().created_at == at(10)


@pytest.mark.parametrize("keep", ["dispatch.json", "lock"])
def test_ac17_init_state_refuses_when_either_file_exists__fr026(tmp_path, keep):
    state_dir = init_state(tmp_path / "state", FIXED_NOW).state_dir
    (state_dir / ("lock" if keep == "dispatch.json" else "dispatch.json")).unlink()
    before = snapshot(state_dir / keep)
    with pytest.raises(record.StateExists):
        init_state(state_dir, NOW_B)
    assert [p.name for p in state_dir.iterdir()] == [keep]
    assert snapshot(state_dir / keep) == before


def test_ac17_init_state_exclusive_create_catches_a_lock_made_in_a_race__fr026(
    tmp_path, monkeypatch
):
    state_dir = init_state(tmp_path / "state", FIXED_NOW).state_dir
    watched = [state_dir / "dispatch.json", state_dir / "lock"]
    before = [snapshot(p) for p in watched]
    monkeypatch.setattr(os.path, "lexists", lambda path: False)  # the pre-check misses
    with pytest.raises(record.StateExists):
        init_state(state_dir, NOW_B)
    assert [snapshot(p) for p in watched] == before


def test_ac17_init_state_on_a_read_only_parent_is_state_dir_unwritable__fr026(
    tmp_path,
):
    parent = tmp_path / "readonly"
    parent.mkdir()
    os.chmod(parent, 0o500)
    try:
        with pytest.raises(StoreError) as info:
            init_state(parent / "state", FIXED_NOW)
        assert info.value.reason == "state_dir_unwritable"
        assert list(parent.iterdir()) == []
    finally:
        os.chmod(parent, 0o700)


def test_ac17_init_state_under_a_plain_file_is_state_dir_unwritable__fr026(tmp_path):
    plain = tmp_path / "plain"
    plain.write_bytes(b"x")
    with pytest.raises(StoreError) as info:
        init_state(plain / "state", FIXED_NOW)
    assert info.value.reason == "state_dir_unwritable"
    assert plain.read_bytes() == b"x"


def test_ac17_init_state_removes_the_lock_it_made_when_the_store_cannot_save__fr026(
    tmp_path, monkeypatch
):
    def boom(self, doc):
        raise OSError("disk full")

    monkeypatch.setattr(FileStore, "save", boom)
    state_dir = tmp_path / "state"
    with pytest.raises(StoreError) as info:
        init_state(state_dir, FIXED_NOW)
    assert info.value.reason == "state_dir_unwritable"
    assert not (state_dir / "lock").exists()
    assert not (state_dir / "dispatch.json").exists()


# ------------------------------------------------------------ dry-run shadow

SHADOW = {
    "schema_version": 1,
    "considered": {"9": T0, "10": "2026-11-07T13:00:00Z"},
    "shadow_launches": [T0],
}


def test_ac13_load_dry_run_missing_file_is_an_empty_shadow_not_replaced__fr019(
    tmp_state,
):
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is False
    assert dict(shadow.considered) == {}
    assert shadow.shadow_launches == ()
    assert not (tmp_state.state_dir / "dry-run.json").exists()  # load never writes


@pytest.mark.parametrize(
    "data",
    [
        b"",
        b"{not json",
        b"\xff\xfe binary",
        b"[]",
        json.dumps({"schema_version": 1}).encode(),
        json.dumps({**SHADOW, "extra": 1}).encode(),
        json.dumps({**SHADOW, "schema_version": 2}).encode(),
        json.dumps({**SHADOW, "schema_version": True}).encode(),
        json.dumps({**SHADOW, "considered": []}).encode(),
        json.dumps({**SHADOW, "considered": {"0": T0}}).encode(),
        json.dumps({**SHADOW, "considered": {"9": "2026-11-07T12:00:00"}}).encode(),
        json.dumps({**SHADOW, "shadow_launches": {}}).encode(),
        json.dumps({**SHADOW, "shadow_launches": [5]}).encode(),
    ],
    ids=[
        "empty",
        "garbage",
        "binary",
        "list",
        "missing-keys",
        "extra-key",
        "version-two",
        "version-bool",
        "considered-list",
        "issue-zero",
        "naive-time",
        "launches-dict",
        "launch-int",
    ],
)
def test_ac13_load_dry_run_unparseable_file_is_an_empty_shadow_and_replaced__fr019(
    tmp_state, data
):
    path = tmp_state.state_dir / "dry-run.json"
    path.write_bytes(data)
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is True
    assert dict(shadow.considered) == {}
    assert shadow.shadow_launches == ()
    assert path.read_bytes() == data  # load itself never rewrites the file


def test_ac13_load_dry_run_unreadable_path_is_replaced__fr019(tmp_state):
    (tmp_state.state_dir / "dry-run.json").mkdir()
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is True
    assert shadow == record.DryRunDoc(considered={}, shadow_launches=())


def test_ac13_load_dry_run_reads_a_valid_shadow__fr019(tmp_state):
    (tmp_state.state_dir / "dry-run.json").write_text(json.dumps(SHADOW))
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is False
    assert dict(shadow.considered) == {9: FIXED_NOW, 10: NOW_B}
    assert shadow.shadow_launches == (FIXED_NOW,)


def test_ac13_save_dry_run_writes_sorted_ascii_json_at_mode_0600__fr019(tmp_state):
    doc = record.DryRunDoc(
        considered={9: FIXED_NOW, 10: NOW_B}, shadow_launches=(NOW_B,)
    )
    old = os.umask(0)
    try:
        record.save_dry_run(tmp_state.state_dir, doc)
    finally:
        os.umask(old)
    path = tmp_state.state_dir / "dry-run.json"
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    expected = {
        "schema_version": 1,
        "considered": {"10": "2026-11-07T13:00:00Z", "9": T0},
        "shadow_launches": ["2026-11-07T13:00:00Z"],
    }
    data = path.read_bytes()
    assert data == json.dumps(expected, sort_keys=True, indent=2).encode() + b"\n"
    assert record.load_dry_run(tmp_state.state_dir) == (doc, False)


def test_ac13_save_dry_run_forces_0600_over_a_wider_existing_file__fr019(
    tmp_state, monkeypatch
):
    """The writer leaves a 0666 file, so only ``save_dry_run``'s own chmod gives 0600.

    ``mkstemp`` already creates 0600, so a plain wider-file case passes even with the
    chmod deleted; this twin of ``test_save_chmod_is_a_guard_...`` makes the writer
    leave the wide mode.
    """
    path = tmp_state.state_dir / "dry-run.json"
    path.write_text("old")
    os.chmod(path, 0o666)
    real = atomic.write_prepared_bytes

    def wide(target, data):
        written = real(target, data)
        os.chmod(target, 0o666)
        return written

    monkeypatch.setattr(atomic, "write_prepared_bytes", wide)
    record.save_dry_run(tmp_state.state_dir, record.DryRunDoc({}, ()))
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert record.load_dry_run(tmp_state.state_dir) == (record.DryRunDoc({}, ()), False)


def test_ac13_save_dry_run_fsyncs_the_state_directory_last__fr019(
    tmp_state, monkeypatch
):
    """The directory fsync after the replace is observed, as for ``FileStore.save``."""
    real = os.fsync
    seen: list[tuple[bool, int]] = []

    def counting(fd):
        st = os.fstat(fd)
        seen.append((stat.S_ISDIR(st.st_mode), st.st_ino))
        real(fd)

    monkeypatch.setattr(os, "fsync", counting)
    record.save_dry_run(tmp_state.state_dir, record.DryRunDoc({}, ()))
    dir_ino = tmp_state.state_dir.stat().st_ino
    assert seen[-1] == (True, dir_ino)  # after the file's own fsync
    assert any(not is_dir for is_dir, _ in seen)


def test_ac13_load_dry_run_deep_nesting_is_an_empty_shadow_and_replaced__fr019(
    tmp_state,
):
    """``RecursionError`` from ``json.loads`` is a replaced shadow, never a raise (B-12)."""
    path = tmp_state.state_dir / "dry-run.json"
    data = b"[" * 100_000 + b"]" * 100_000
    path.write_bytes(data)
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is True
    assert shadow == record.DryRunDoc(considered={}, shadow_launches=())
    assert path.read_bytes() == data


@pytest.mark.parametrize("digits", [10, 4301, 20000])
def test_ac13_load_dry_run_overlong_digit_key_is_replaced__fr019(tmp_state, digits):
    """A 4301+ digit key made ``int(key)`` raise ``ValueError`` out of the loader (B-12)."""
    path = tmp_state.state_dir / "dry-run.json"
    path.write_text(json.dumps({**SHADOW, "considered": {"1" * digits: T0}}))
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is True
    assert shadow == record.DryRunDoc(considered={}, shadow_launches=())


def test_ac13_a_replaced_shadow_is_fixed_by_the_next_save__fr019(tmp_state):
    (tmp_state.state_dir / "dry-run.json").write_bytes(b"{not json")
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is True
    record.save_dry_run(tmp_state.state_dir, shadow)
    assert record.load_dry_run(tmp_state.state_dir) == (shadow, False)


def test_ac13_a_flow_using_only_the_dry_run_helpers_never_saves_dispatch_json__fr019(
    tmp_state, monkeypatch
):
    put(tmp_state, store_raw())
    path = tmp_state.state_dir / "dispatch.json"
    stored = snapshot(path)
    saves: list[StoreDoc] = []

    def no_save(self, doc):
        saves.append(doc)
        raise AssertionError("a dry-run flow must not save dispatch.json")

    monkeypatch.setattr(FileStore, "save", no_save)
    doc = tmp_state.load()
    swept, _changed = record.sweep(doc, NOW_B)  # reported, not written
    shadow, replaced = record.load_dry_run(tmp_state.state_dir)
    assert replaced is False
    count = record.day_cap_count(swept, NOW_B) + len(shadow.shadow_launches)
    record.save_dry_run(
        tmp_state.state_dir,
        record.DryRunDoc(
            considered={**shadow.considered, 9: NOW_B},
            shadow_launches=(*shadow.shadow_launches, NOW_B),
        ),
    )
    again, _ = record.load_dry_run(tmp_state.state_dir)
    # Entry 7 (consumed 12:00) counts; the log time is exactly 24 h old and does not.
    assert count == 1
    assert dict(again.considered) == {9: NOW_B}
    assert again.shadow_launches == (NOW_B,)
    assert saves == []
    assert snapshot(path) == stored
    assert sorted(p.name for p in tmp_state.state_dir.iterdir()) == [
        "dispatch.json",
        "dry-run.json",
        "lock",
    ]


# ============================================================================
# Part D: the input guards of the transitions and setters, the operation-id
# pattern at the record layer, and the round trip of every written document
# (Gate B findings B-4 to B-8, B-10, B-11). Every case checks that the input
# document is untouched and that nothing was created.
# ============================================================================

BAD_POSITIVE_IDS = [0, -1, True, False, "11", None, 1.5]
NAIVE = datetime(2026, 11, 7, 11, 0, 0)
UNSAFE_IDS = [
    "a;b",
    "$(id)",
    "op\n1",
    "a b",
    "a/b",
    "x" * 129,
    "x; rm -rf ~\n\x1b[31m",
    "",
]
NOT_STR_IDS = [None, 5, b"op", ["op"], True]


def refused(call, doc: StoreDoc) -> None:
    """``call`` raises ``ValueError`` and ``doc`` is exactly as it was."""
    before = copy.deepcopy(doc)
    with pytest.raises(ValueError):
        call()
    assert doc == before


@pytest.mark.parametrize("bad", BAD_POSITIVE_IDS)
@pytest.mark.parametrize(
    "field", ["approver_id", "approval_event_id", "launch_account_id"]
)
def test_mark_pending_refuses_a_non_positive_or_non_int_id__nfr001(field, bad):
    """Ids reach audit lines and the retry command, so only positive ints are kept."""
    doc = doc_of()
    ctx = dataclasses.replace(CTX, **{field: bad})
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries == {}


@pytest.mark.parametrize(
    "bad", [NAIVE, None, "2026-11-07T11:00:00Z", 5], ids=["naive", "none", "str", "int"]
)
def test_mark_pending_refuses_a_naive_or_non_datetime_approved_at__nfr001(bad):
    doc = doc_of()
    ctx = dataclasses.replace(CTX, approved_at=bad)
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries == {}


@pytest.mark.parametrize("bad", ["relative/path", "", None, 5, "./x"])
def test_mark_pending_refuses_a_non_absolute_launch_cwd__nfr001(bad):
    """``launch_cwd`` becomes the directory of the operator's retry command."""
    doc = doc_of()
    ctx = dataclasses.replace(CTX, launch_cwd=bad)
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries == {}


@pytest.mark.parametrize("bad", ["", None, 5, b"bot"])
def test_mark_pending_refuses_an_empty_or_non_str_launch_login__nfr001(bad):
    doc = doc_of()
    ctx = dataclasses.replace(CTX, launch_login=bad)
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries == {}


def test_mark_pending_guards_also_protect_a_failed_entry__nfr001():
    doc = doc_in("failed")
    ctx = dataclasses.replace(CTX, launch_account_id=0)
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries[7].state == "failed"


@pytest.mark.parametrize("bad", BAD_POSITIVE_IDS)
@pytest.mark.parametrize("field", ["approver_id", "approval_event_id"])
def test_mark_claimed_refuses_a_bad_approval_id__nfr001(field, bad):
    doc = doc_in("launched")
    approval = dataclasses.replace(APPROVAL, **{field: bad})
    refused(lambda: record.mark_claimed(doc, 7, NOW_B, approval=approval), doc)


@pytest.mark.parametrize(
    "bad", [NAIVE, None, "2026-11-07T12:30:00Z"], ids=["naive", "none", "str"]
)
def test_mark_claimed_refuses_a_naive_or_non_datetime_approved_at__nfr001(bad):
    doc = doc_in("launched")
    approval = dataclasses.replace(APPROVAL, approved_at=bad)
    refused(lambda: record.mark_claimed(doc, 7, NOW_B, approval=approval), doc)


@pytest.mark.parametrize("bad", ["", "a;b", "$(id)", "op\n1", "x" * 129, *NOT_STR_IDS])
def test_mark_launched_refuses_an_unsafe_or_non_str_operation_id__fr015(bad):
    """The id is printed in a shell command by ``status``; only the pattern is stored."""
    doc = doc_in("pending")
    refused(lambda: record.mark_launched(doc, 7, bad, NOW_B), doc)
    assert doc.entries[7].state == "pending"


@pytest.mark.parametrize("good", ["a", "A.b_c:d-9", "x" * 128])
def test_mark_launched_keeps_a_safe_operation_id_at_the_boundaries__fr015(good):
    after = record.mark_launched(doc_in("pending"), 7, good, NOW_B)
    assert ent(after).operation_id == good


@pytest.mark.parametrize("bad", [*UNSAFE_IDS, *NOT_STR_IDS[1:]])
def test_mark_unknown_refuses_an_unsafe_or_non_str_operation_id__fr015(bad):
    """Only None or a pattern-conforming str may be saved (a bad id once broke load)."""
    doc = doc_in("pending")
    refused(lambda: record.mark_unknown(doc, 7, bad, NOW_B), doc)
    assert doc.entries[7].state == "pending"


@pytest.mark.parametrize("good", [None, "a", "A.b_c:d-9", "x" * 128])
def test_mark_unknown_keeps_none_or_a_safe_operation_id__fr015(good):
    after = record.mark_unknown(doc_in("pending"), 7, good, NOW_B)
    assert ent(after).operation_id == good


SAVED_ID = orca_id_at(NOW_B - timedelta(minutes=10), 1)
OTHER_ID = orca_id_at(NOW_B - timedelta(minutes=10), 2)


@pytest.mark.parametrize(
    "saved, supplied, expected",
    [
        (SAVED_ID, None, SAVED_ID),
        (SAVED_ID, OTHER_ID, SAVED_ID),
        (None, SAVED_ID, SAVED_ID),
        (None, None, None),
    ],
    ids=["saved-none", "saved-other", "unsaved-valid", "unsaved-none"],
)
def test_mark_unknown_keeps_a_saved_operation_id_and_stores_a_supplied_one_otherwise(
    tmp_state, saved, supplied, expected
):
    before = doc_of(entry_raw(7, operation_id=saved))
    after = record.mark_unknown(before, 7, supplied, NOW_B)
    assert ent(after) == pending(
        state="unknown",
        operation_id=expected,
        updated_at=NOW_B,
        last_reason="launch_unknown",
    )
    tmp_state.save(after)
    assert tmp_state.load().entries[7] == after.entries[7]


@pytest.mark.parametrize("saved", [None, SAVED_ID])
def test_mark_unknown_refuses_a_malformed_id_even_when_one_is_saved(saved):
    doc = doc_of(entry_raw(7, operation_id=saved))
    refused(lambda: record.mark_unknown(doc, 7, "op\n1", NOW_B), doc)


def test_mark_spawn_error_clears_a_saved_operation_id(tmp_state):
    before = doc_of(entry_raw(7, operation_id=SAVED_ID))
    after = record.mark_spawn_error(before, 7, NOW_B)
    assert ent(after) == pending(
        state="abandoned",
        operation_id=None,
        updated_at=NOW_B,
        last_reason="spawn_error",
    )
    assert before.entries[7].operation_id == SAVED_ID
    tmp_state.save(after)
    assert tmp_state.load().entries[7] == after.entries[7]


@pytest.mark.parametrize("state, trigger", pairs(True, skip=("backoff",)))
def test_every_transition_output_is_a_document_load_accepts__fr019(state, trigger):
    """A saved document must always load again, so each result must validate."""
    after = ACTIONS[trigger](doc_in(state))
    assert validate(record._to_raw(after)) == after


def test_sweep_output_is_a_document_load_accepts__fr019():
    doc = doc_of(entry_raw(7), STATE_RAWS["launched"](8))
    after, _ = record.sweep(doc, datetime(2026, 11, 7, 14, 0, tzinfo=timezone.utc))
    assert validate(record._to_raw(after)) == after


def test_a_hostile_operation_id_never_reaches_a_saved_file__fr019(tmp_state):
    """No transition can write the id that ``load`` would then refuse for ever."""
    doc = tmp_state.load()
    pending_doc = record.mark_pending(doc, 7, CTX, NOW_B)
    for call in (
        lambda: record.mark_launched(pending_doc, 7, "x; rm -rf ~\n", NOW_B),
        lambda: record.mark_unknown(pending_doc, 7, 5, NOW_B),
    ):
        with pytest.raises(ValueError):
            call()
    tmp_state.save(record.mark_unknown(pending_doc, 7, "op-ok", NOW_B))
    assert tmp_state.load().entries[7].operation_id == "op-ok"


@pytest.mark.parametrize("bad", [0, -1, True, "7", None, 7.0, 10**9])
def test_fail_refuses_an_invalid_issue_number__fr012(bad):
    doc = doc_of()
    refused(lambda: record.fail(doc, bad, "prompt_invalid", NOW_B), doc)
    assert doc.entries == {}


@pytest.mark.parametrize("bad", [0, -1, True, "7", None, 7.0, 10**9])
def test_mark_pending_refuses_an_invalid_issue_number__fr012(bad):
    doc = doc_of()
    refused(lambda: record.mark_pending(doc, bad, CTX, NOW_B), doc)
    assert doc.entries == {}


def test_init_state_refuses_a_naive_now_and_creates_nothing__fr026(tmp_path):
    state_dir = tmp_path / "state"
    with pytest.raises(ValueError):
        init_state(state_dir, datetime(2026, 11, 7, 12, 0, 0))
    assert not state_dir.exists()


# ------------------------------------------------- set_considered and the setters

T_OLD = datetime(2026, 11, 7, 9, 0, 0, tzinfo=timezone.utc)


def with_considered(considered: dict) -> StoreDoc:
    return dataclasses.replace(doc_of(), considered=considered)


def test_fr023_set_considered_stamps_examined_and_drops_undiscovered():
    doc = with_considered({7: T_OLD, 8: T_OLD, 9: T_OLD})
    after = record.set_considered(doc, [7], [7, 8], NOW_B)
    # 7 examined: stamped now. 8 discovered but not examined: keeps its old time.
    # 9 not discovered any more: dropped.
    assert dict(after.considered) == {7: NOW_B, 8: T_OLD}


def test_fr023_set_considered_does_not_stamp_an_examined_but_undiscovered_issue():
    doc = with_considered({7: T_OLD})
    after = record.set_considered(doc, [7, 99], [7], NOW_B)
    assert dict(after.considered) == {7: NOW_B}


def test_fr023_set_considered_adds_a_newly_discovered_examined_issue():
    after = record.set_considered(
        with_considered({}), iter([5, 6]), iter([5, 6]), NOW_B
    )
    assert dict(after.considered) == {5: NOW_B, 6: NOW_B}


def test_fr023_set_considered_with_nothing_discovered_empties_the_map():
    after = record.set_considered(with_considered({7: T_OLD}), [7], [], NOW_B)
    assert dict(after.considered) == {}


def test_fr023_set_considered_leaves_its_input_and_other_fields_alone():
    doc = with_considered({7: T_OLD, 9: T_OLD})
    before = copy.deepcopy(doc)
    after = record.set_considered(doc, [7], [7], NOW_B)
    assert doc == before
    assert after is not doc
    assert dataclasses.replace(after, considered=doc.considered) == doc


def test_fr028_set_next_permitted_sets_and_clears_only_that_field():
    doc = doc_of()
    before = copy.deepcopy(doc)
    when = at(13, 30)
    set_doc = record.set_next_permitted(doc, when)
    assert set_doc.next_permitted_at == when
    assert dataclasses.replace(set_doc, next_permitted_at=None) == doc
    assert record.set_next_permitted(set_doc, None).next_permitted_at is None
    assert doc == before


def test_set_last_completed_stamps_exactly_now_and_nothing_else():
    doc = doc_of()
    assert doc.last_completed_cycle_at == at(11, 30)  # store_raw's own value
    before = copy.deepcopy(doc)
    after = record.set_last_completed(doc, NOW_B)
    assert after.last_completed_cycle_at == NOW_B
    assert (
        dataclasses.replace(after, last_completed_cycle_at=doc.last_completed_cycle_at)
        == doc
    )
    assert doc == before


# ------------------------------------------------- seen_status, rearmed, rearm (891)


def v1_raw() -> dict:
    """A version 1 store: no ``seen_status`` and no ``rearmed``."""
    raw = store_raw(schema_version=1)
    del raw["seen_status"], raw["rearmed"], raw["completed"]
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    return raw


def test_a_version_1_store_loads_migrated_and_is_saved_at_version_4(tmp_state):
    put(tmp_state, v1_raw())
    doc = tmp_state.load()
    assert tmp_state.migrated is True
    assert doc.schema_version == 4
    assert (dict(doc.seen_status), dict(doc.rearmed)) == ({}, {})
    assert sorted(doc.entries) == [7, 9]
    tmp_state.save(doc)
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert written["schema_version"] == 4
    assert written["seen_status"] == {} and written["rearmed"] == {}
    assert tmp_state.load() == doc and tmp_state.migrated is False


def test_a_version_5_store_is_still_refused(tmp_state):
    assert_invalid(tmp_state, json.dumps(store_raw(schema_version=5)).encode())


# ---------------------------------------- schema 3: retry_at and launch_prompt (W11)


def v2_raw() -> dict:
    """A version 2 store: entries have neither ``retry_at`` nor ``launch_prompt``."""
    raw = store_raw(schema_version=2)
    del raw["completed"]
    raw["entries"]["8"] = entry_raw(
        8,
        state="unknown",
        last_reason="launch_unknown",
        updated_at="2026-11-07T12:30:00Z",
    )
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    return raw


def test_a_version_2_store_migrates_with_the_retry_stamp(tmp_state):
    put(tmp_state, v2_raw())
    doc = tmp_state.load()
    assert tmp_state.migrated is True
    assert doc.schema_version == 4
    assert doc.entries[8].retry_at == datetime(2026, 11, 7, 12, 30, tzinfo=timezone.utc)
    assert doc.entries[7].retry_at is None and doc.entries[9].retry_at is None
    assert all(e.launch_prompt is None for e in doc.entries.values())
    tmp_state.save(doc)
    assert tmp_state.load() == doc and tmp_state.migrated is False


def test_the_2_to_3_migration_is_pure_and_does_not_mutate_its_input():
    old = v2_raw()
    snapshot = json.dumps(old, sort_keys=True)
    moved = record._migrate_2_to_3(old)
    assert json.dumps(old, sort_keys=True) == snapshot
    assert moved["entries"]["8"]["retry_at"] == "2026-11-07T12:30:00Z"
    assert moved["entries"]["7"]["retry_at"] is None
    assert moved["entries"]["8"]["launch_prompt"] is None


@pytest.mark.parametrize(
    "raw",
    [
        {"schema_version": 2},
        {**store_raw(schema_version=2), "entries": []},
        {**store_raw(schema_version=2), "entries": {"7": 5}},
        {
            **store_raw(schema_version=2),
            "entries": {"7": {k: v for k, v in entry_raw(7).items() if k != "state"}},
        },
        {
            **store_raw(schema_version=2),
            "entries": {
                "7": {k: v for k, v in entry_raw(7).items() if k != "updated_at"}
            },
        },
    ],
    ids=["no-entries", "entries-list", "entry-not-dict", "no-state", "no-updated-at"],
)
def test_a_damaged_version_2_store_is_store_invalid_not_a_crash(tmp_state, raw):
    assert_invalid(tmp_state, json.dumps(raw).encode())


def test_retry_fields_round_trip(tmp_state):
    raw = store_raw(
        entries={
            "7": entry_raw(
                7,
                state="unknown",
                retry_at="2026-11-07T12:30:00Z",
                launch_prompt="hello",
            )
        }
    )
    put(tmp_state, raw)
    doc = tmp_state.load()
    assert doc.entries[7].retry_at == datetime(2026, 11, 7, 12, 30, tzinfo=timezone.utc)
    assert doc.entries[7].launch_prompt == "hello"
    tmp_state.save(doc)
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert written["entries"]["7"]["retry_at"] == "2026-11-07T12:30:00Z"
    assert written["entries"]["7"]["launch_prompt"] == "hello"


@pytest.mark.parametrize(
    "bad",
    [5, ["x"], {"a": 1}, True, "x" * 201],
    ids=["int", "list", "dict", "bool", "long"],
)
def test_a_hostile_launch_prompt_is_store_invalid(tmp_state, bad):
    assert_invalid(tmp_state, json.dumps(with_entry(launch_prompt=bad)).encode())


def test_a_launch_prompt_of_200_characters_is_valid():
    assert (
        validate(with_entry(launch_prompt="x" * 200)).entries[7].launch_prompt
        == "x" * 200
    )


@pytest.mark.parametrize("bad", ["yesterday", 5, "2026-11-07 12:00:00"])
def test_a_bad_retry_at_is_store_invalid(tmp_state, bad):
    assert_invalid(tmp_state, json.dumps(with_entry(retry_at=bad)).encode())


def test_mark_pending_writes_the_launch_prompt():
    doc = validate(store_raw(entries={}))
    ctx = dataclasses.replace(CTX, launch_prompt="the prompt")
    after = record.mark_pending(doc, 7, ctx, FIXED_NOW)
    assert after.entries[7].launch_prompt == "the prompt"
    assert after.entries[7].retry_at is None
    plain = record.mark_pending(doc, 7, CTX, FIXED_NOW)
    assert plain.entries[7].launch_prompt is None


def test_seen_status_and_rearmed_round_trip(tmp_state):
    raw = store_raw(
        seen_status={"7": {"status": "Backlog", "at": T0}}, rearmed={"9": T0}
    )
    doc = validate(raw)
    assert doc.seen_status == {7: ("Backlog", FIXED_NOW)}
    assert doc.rearmed == {9: FIXED_NOW}
    assert record._to_raw(doc) == raw
    tmp_state.save(doc)
    assert tmp_state.load() == doc


@pytest.mark.parametrize(
    "bad",
    [
        {"7": ["Backlog", T0]},
        {"7": {"status": "Backlog"}},
        {"7": {"status": "x" * 41, "at": T0}},
        {"7": {"status": "", "at": T0}},
        {"7": {"status": "Back\nlog", "at": T0}},
        {"7": {"status": 5, "at": T0}},
        {"7": {"status": "Backlog", "at": "yesterday"}},
        {"0": {"status": "Backlog", "at": T0}},
        [],
    ],
)
def test_a_bad_seen_status_is_store_invalid(tmp_state, bad):
    assert_invalid(tmp_state, json.dumps(store_raw(seen_status=bad)).encode())


@pytest.mark.parametrize("bad", [{"7": 5}, {"7": "x"}, {"x": T0}, []])
def test_a_bad_rearmed_is_store_invalid(tmp_state, bad):
    assert_invalid(tmp_state, json.dumps(store_raw(rearmed=bad)).encode())


def test_set_seen_status_keeps_closed_words_and_prunes_undiscovered():
    doc = validate(store_raw())
    later = NOW_B
    moved = record.set_seen_status(doc, 9, "Ready", later, discovered=[7, 9])
    assert moved.seen_status == {7: ("In review", FIXED_NOW), 9: ("Ready", later)}
    for word in ("", "x" * 41, "a\nb", "<b>", 7):
        assert record.set_seen_status(doc, 9, word, later) == doc
    pruned = record.set_seen_status(moved, 9, "Done", later, discovered=[9])
    assert pruned.seen_status == {9: ("Done", later)}
    assert pruned.rearmed == {}  # issue 7's floor goes with it


def test_restore_seen_status_puts_the_prior_value_back_or_removes_it():
    doc = validate(store_raw())
    moved = record.set_seen_status(doc, 9, "Implement", NOW_B)
    prior = ("In review", FIXED_NOW)
    assert record.restore_seen_status(moved, 9, prior).seen_status[9] == prior
    assert 9 not in record.restore_seen_status(moved, 9, None).seen_status
    # the other issues' records and the re-arm floors are untouched
    kept = record.restore_seen_status(moved, 9, prior)
    assert kept.seen_status[7] == doc.seen_status[7]
    assert kept.rearmed == moved.rearmed


def claimed_doc() -> StoreDoc:
    raw = entry_raw(7, state="claimed")
    return doc_of(raw, consumed_log=("2026-11-07T11:30:00Z",))


def test_rearm_removes_the_claimed_entry_and_keeps_the_day_cap_count():
    doc = claimed_doc()
    before = record.day_cap_count(doc, NOW_B)
    after = record.rearm(doc, 7, NOW_B)
    assert 7 not in after.entries
    assert after.rearmed[7] == NOW_B
    assert record.day_cap_count(after, NOW_B) == before == 2
    assert FIXED_NOW in after.consumed_log


def test_rearm_prunes_the_consumed_log():
    doc = doc_of(entry_raw(7, state="claimed"), consumed_log=("2026-11-01T00:00:00Z",))
    after = record.rearm(doc, 7, NOW_B)
    assert datetime(2026, 11, 1, tzinfo=timezone.utc) not in after.consumed_log


@pytest.mark.parametrize("state", sorted(record.ENTRY_STATES - {"claimed"}))
def test_rearm_is_refused_from_every_other_state(state):
    doc = doc_in(state)
    with pytest.raises(TransitionError):
        record.rearm(doc, 7, NOW_B)


def test_rearm_is_refused_without_an_entry():
    with pytest.raises(TransitionError):
        record.rearm(doc_in(None), 7, NOW_B)


def test_a_version_1_dry_run_file_still_loads_and_save_keeps_version_1(tmp_path):
    assert record.DRY_RUN_SCHEMA_VERSION == 1
    (tmp_path / record.DRY_RUN_FILE).write_text(
        json.dumps(
            {"schema_version": 1, "considered": {"7": T0}, "shadow_launches": [T0]}
        )
    )
    doc, replaced = record.load_dry_run(tmp_path)
    assert replaced is False
    assert doc.considered == {7: FIXED_NOW}
    record.save_dry_run(tmp_path, doc)
    saved = json.loads((tmp_path / record.DRY_RUN_FILE).read_text())
    assert saved["schema_version"] == 1
    assert record.load_dry_run(tmp_path) == (doc, False)


# ---------------------------------------------- W11: retry_due, T-14 and T-15
# The retry reasons join audit.REASONS in a later task, so these cases build
# documents with ``_with_entry`` and read ``doc.entries`` directly instead of
# going through ``doc_of`` / ``ent`` (which check ``last_reason``).

RETRY_NOW = FIXED_NOW + timedelta(hours=2)
ORCA_ID = orca_id_at(RETRY_NOW - timedelta(hours=1))


def retry_entry(**over: object) -> Entry:
    """Issue 7 as a replayable ``unknown`` entry; ``over`` overrides fields."""
    base = dataclasses.replace(
        doc_in("unknown").entries[7], operation_id=ORCA_ID, launch_prompt="go"
    )
    return dataclasses.replace(base, **over)


def retry_doc(**over: object) -> StoreDoc:
    return record._with_entry(doc_in(None), retry_entry(**over))


RETRY_DUE_CASES = [
    ("not_unknown", {"state": "launched"}),
    ("retry_closed", {"retry_at": FIXED_NOW}),
    ("retry_no_id", {"operation_id": None}),
    ("retry_id_unusable", {"operation_id": "op-1"}),
    ("retry_id_unusable", {"operation_id": "1764662400000-" + "AB12" * 8}),
    ("retry_no_prompt", {"launch_prompt": None}),
    ("retry_context_changed", {"launch_cwd": None}),
    ("retry_too_old", {"pending_at": None}),
    ("retry_too_old", {"pending_at": RETRY_NOW - timedelta(hours=24)}),
    (None, {}),
    (None, {"pending_at": RETRY_NOW - timedelta(hours=24) + timedelta(seconds=1)}),
]


@pytest.mark.parametrize("expected, over", RETRY_DUE_CASES)
def test_retry_due_returns_the_first_failing_reason_or_none__w11(expected, over):
    assert record.retry_due(retry_entry(**over), RETRY_NOW) == expected


def test_retry_due_checks_the_reasons_in_the_documented_order__w11():
    worst = retry_entry(
        state="claimed",
        retry_at=FIXED_NOW,
        operation_id=None,
        launch_prompt=None,
        launch_cwd=None,
        pending_at=None,
    )
    order = []
    for field, value in [
        ("state", "unknown"),
        ("retry_at", None),
        ("operation_id", ORCA_ID),
        ("launch_prompt", "go"),
        ("launch_cwd", "/work/repo"),
        ("pending_at", FIXED_NOW),
    ]:
        order.append(record.retry_due(worst, RETRY_NOW))
        worst = dataclasses.replace(worst, **{field: value})
    assert order == [
        "not_unknown",
        "retry_closed",
        "retry_no_id",
        "retry_no_prompt",
        "retry_context_changed",
        "retry_too_old",
    ]
    assert record.retry_due(worst, RETRY_NOW) is None


def test_retry_due_takes_a_max_age_and_is_pure__w11():
    entry = retry_entry()
    before = copy.deepcopy(entry)
    assert record.RETRY_MAX_AGE == timedelta(hours=24)
    assert record.retry_due(entry, RETRY_NOW, max_age=timedelta(hours=1)) == (
        "retry_too_old"
    )
    assert entry == before


def test_record_orca_id_is_the_shared_predicates_pattern():
    assert record._ORCA_ID is predicates.ORCA_ID_PATTERN


@pytest.mark.parametrize(
    "when",
    [
        RETRY_NOW,
        RETRY_NOW - timedelta(hours=1),
        datetime(2026, 12, 11, 13, 30, 0, 123456, tzinfo=timezone.utc),
        datetime(2026, 12, 11, 15, 30, 0, 987999, tzinfo=timezone(timedelta(hours=2))),
    ],
)
@pytest.mark.parametrize("n", [0, 1, 9, 123456])
def test_orca_id_at_builds_an_id_that_reads_back_to_its_time(when, n):
    op_id = orca_id_at(when, n)
    assert predicates.ORCA_ID_PATTERN.fullmatch(op_id)
    assert op_id.split("-")[1] == f"{n:032x}"
    whole_ms = when.astimezone(timezone.utc).replace(
        microsecond=when.microsecond // 1000 * 1000
    )
    assert predicates.orca_id_time(orca_id_at(when, 0)) == whole_ms
    assert predicates.orca_id_time(op_id) == whole_ms + timedelta(milliseconds=n)


def test_orca_id_at_default_n_is_nine():
    when = RETRY_NOW - timedelta(minutes=10)
    assert orca_id_at(when) == orca_id_at(when, 9)
    assert orca_id_at(when).endswith("-" + f"{9:032x}")


# ------------------------------- Task 4: PendingContext id and the id-time age

_MS = timedelta(milliseconds=1)
_DAY = timedelta(hours=24)
_AHEAD = timedelta(minutes=5)


def test_pending_context_operation_id_defaults_to_none():
    assert CTX.operation_id is None
    assert dataclasses.fields(PendingContext)[-1].name == "operation_id"


def test_mark_pending_writes_a_good_operation_id():
    ctx = dataclasses.replace(CTX, operation_id=ORCA_ID)
    after = record.mark_pending(doc_of(), 7, ctx, NOW_B)
    assert after.entries[7].operation_id == ORCA_ID
    assert after.entries[7].state == "pending"


@pytest.mark.parametrize(
    "bad",
    ["op-1", "1764662400000-" + "AB12" * 8, ORCA_ID + "\n", "", 5, b"x"],
)
def test_mark_pending_refuses_a_malformed_operation_id(bad):
    doc = doc_of()
    ctx = dataclasses.replace(CTX, operation_id=bad)
    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
    assert doc.entries == {}


def test_mark_pending_with_no_id_leaves_operation_id_none():
    assert record.mark_pending(doc_of(), 7, CTX, NOW_B).entries[7].operation_id is None


def test_mark_pending_overwrites_a_stale_id_on_a_failed_entry_with_the_context_id():
    # Defensive: normal code never leaves an id on a failed entry.
    stale = dataclasses.replace(doc_in("failed").entries[7], operation_id=SAVED_ID)
    doc = record._with_entry(doc_of(), stale)
    ctx = dataclasses.replace(CTX, operation_id=OTHER_ID)
    assert record.mark_pending(doc, 7, ctx, NOW_B).entries[7].operation_id == OTHER_ID
    assert record.mark_pending(doc, 7, CTX, NOW_B).entries[7].operation_id is None


@pytest.mark.parametrize(
    "expected, over",
    [
        (None, {"pending_at": RETRY_NOW - _DAY + _MS}),
        ("retry_too_old", {"pending_at": RETRY_NOW - _DAY}),
        # The id time is older than 24 h although pending_at looks fresh.
        (
            "retry_too_old",
            {"operation_id": orca_id_at(RETRY_NOW - _DAY, 0), "pending_at": RETRY_NOW},
        ),
        (
            "retry_too_old",
            {
                "operation_id": orca_id_at(RETRY_NOW - _DAY - _MS, 0),
                "pending_at": RETRY_NOW,
            },
        ),
        (
            None,
            {
                "operation_id": orca_id_at(RETRY_NOW - _DAY + _MS, 0),
                "pending_at": RETRY_NOW,
            },
        ),
        (None, {"operation_id": orca_id_at(RETRY_NOW + _AHEAD, 0)}),
        (
            "retry_id_unusable",
            {"operation_id": orca_id_at(RETRY_NOW + _AHEAD + _MS, 0)},
        ),
    ],
    ids=[
        "pending-24h-minus-1ms",
        "pending-exactly-24h",
        "id-exactly-24h",
        "id-24h-plus-1ms",
        "id-24h-minus-1ms",
        "id-5min-ahead",
        "id-5min-plus-1ms-ahead",
    ],
)
def test_retry_due_counts_the_age_from_the_earlier_of_pending_at_and_the_id(
    expected, over
):
    assert record.retry_due(retry_entry(**over), RETRY_NOW) == expected


def test_retry_due_unusable_future_id_ranks_before_the_prompt_check():
    entry = retry_entry(
        operation_id=orca_id_at(RETRY_NOW + _AHEAD + _MS, 0), launch_prompt=None
    )
    assert record.retry_due(entry, RETRY_NOW) == "retry_id_unusable"


def test_a_store_with_null_ids_loads_saves_and_reloads_with_no_id_invented(tmp_state):
    doc = doc_of(entry_raw(7), STATE_RAWS["unknown"](8), failed_entry_raw(9))
    tmp_state.save(doc)
    loaded = tmp_state.load()
    assert loaded.entries == doc.entries
    assert {e.operation_id for e in loaded.entries.values()} == {None}


def test_a_pending_entry_holding_an_id_survives_save_and_reload(tmp_state):
    doc = doc_of(entry_raw(7, operation_id=ORCA_ID))
    tmp_state.save(doc)
    entry = tmp_state.load().entries[7]
    assert entry == doc.entries[7]
    assert (entry.state, entry.operation_id) == ("pending", ORCA_ID)


@pytest.mark.parametrize("reason", ["retry_started", "retry_not_attempted"])
def test_t14_closes_the_retry_allowance_and_leaves_updated_at__w11(reason):
    before = retry_doc()
    after = record.mark_retry_closed(before, 7, reason, NOW_B)
    assert after.entries[7] == dataclasses.replace(
        before.entries[7], retry_at=NOW_B, last_reason=reason
    )
    assert after.entries[7].updated_at == FIXED_NOW
    assert before.entries[7].retry_at is None


@pytest.mark.parametrize("reason", ["launch_unknown", "retry_launched", "", None])
def test_t14_refuses_a_reason_that_is_not_a_close_reason__w11(reason):
    with pytest.raises(ValueError):
        record.mark_retry_closed(retry_doc(), 7, reason, NOW_B)


def test_t14_table_rejects_unintended_edges__w11():
    cases = [
        retry_doc(retry_at=FIXED_NOW),
        record._with_entry(
            doc_in(None), retry_entry(retry_at=FIXED_NOW, last_reason="retry_started")
        ),
        doc_in(None),
    ]
    cases += [
        record._with_entry(doc_in(None), retry_entry(state=s))
        for s in ("pending", "launched", "failed", "abandoned", "claimed")
    ]
    for doc in cases:
        for reason in ("retry_started", "retry_not_attempted"):
            with pytest.raises(TransitionError):
                record.mark_retry_closed(doc, 7, reason, NOW_B)


def started_doc(**over: object) -> StoreDoc:
    return retry_doc(retry_at=FIXED_NOW, last_reason="retry_started", **over)


def test_t15_success_launches_with_a_sixty_minute_lease__w11():
    before = started_doc()
    after = record.mark_retry_outcome(before, 7, "retry_launched", NOW_B)
    got = after.entries[7]
    assert got == dataclasses.replace(
        before.entries[7],
        state="launched",
        lease_expires_at=NOW_B + timedelta(minutes=60),
        updated_at=NOW_B,
        last_reason="retry_launched",
    )
    assert got.operation_id == ORCA_ID
    assert got.retry_at == FIXED_NOW
    assert got.launches == 1
    assert before.entries[7].state == "unknown"


@pytest.mark.parametrize(
    "reason",
    ["retry_unknown", "retry_refused", "retry_protocol_fault", "retry_spawn_error"],
)
def test_t15_a_refused_or_lost_reply_changes_only_the_reason__w11(reason):
    before = started_doc()
    after = record.mark_retry_outcome(before, 7, reason, NOW_B)
    assert after.entries[7] == dataclasses.replace(
        before.entries[7], last_reason=reason
    )
    got = after.entries[7]
    assert (got.operation_id, got.launches, got.updated_at, got.retry_at) == (
        ORCA_ID,
        1,
        FIXED_NOW,
        FIXED_NOW,
    )
    assert got.state == "unknown"
    assert got.lease_expires_at is None


@pytest.mark.parametrize(
    "reason", ["launch_unknown", "retry_started", "launched", None]
)
def test_t15_refuses_a_reason_that_is_not_an_outcome__w11(reason):
    with pytest.raises(ValueError):
        record.mark_retry_outcome(started_doc(), 7, reason, NOW_B)


def test_t15_table_rejects_unintended_edges__w11():
    cases = [
        retry_doc(),  # retry_at not set
        retry_doc(last_reason="retry_started"),  # retry_at not set
        retry_doc(retry_at=FIXED_NOW, last_reason="retry_not_attempted"),
        retry_doc(retry_at=FIXED_NOW, last_reason="retry_unknown"),
        doc_in(None),
    ]
    cases += [
        record._with_entry(
            doc_in(None),
            retry_entry(state=s, retry_at=FIXED_NOW, last_reason="retry_started"),
        )
        for s in ("pending", "launched", "failed", "abandoned", "claimed")
    ]
    for doc in cases:
        for reason in sorted(record._RETRY_OUTCOME_REASONS):
            with pytest.raises(TransitionError):
                record.mark_retry_outcome(doc, 7, reason, NOW_B)


def test_t15_cannot_run_twice_so_a_retry_is_at_most_one_replay__w11():
    once = record.mark_retry_outcome(started_doc(), 7, "retry_unknown", NOW_B)
    with pytest.raises(TransitionError):
        record.mark_retry_outcome(once, 7, "retry_launched", NOW_B)
    with pytest.raises(TransitionError):
        record.mark_retry_closed(once, 7, "retry_started", NOW_B)


# ------------------------------------------------- W13: the store size bound (issue 821)


def test_serialize_store_is_the_exact_saved_bytes__w13(tmp_state):
    path = tmp_state.state_dir / "dispatch.json"
    plain = validate(store_raw())
    accented = validate(
        store_raw(entries={"7": entry_raw(7, launch_login="wätcher-bot")})
    )
    for doc in (plain, accented):
        tmp_state.save(doc)
        assert path.read_bytes() == record.serialize_store(doc)
    saved = path.read_bytes()
    saved.decode("ascii")  # the non-ASCII login is escaped inside the same bytes
    assert b"\\u00e4" in saved
    assert saved.endswith(b"}\n") and not saved.endswith(b"\n\n")


def test_store_size_limit_is_one_mib__w13():
    assert record.STORE_SIZE_LIMIT == 1_048_576 == 1024 * 1024


W13_T0 = datetime(
    2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc
)  # updated_at of a failed entry
W13_LATER = W13_T0 + timedelta(days=1)  # well past every backoff


def sized_store(target: int) -> StoreDoc:
    """A valid document whose saved bytes are exactly ``target``.

    It holds three launch-free ``failed`` entries (issues 101 to 103, the otherwise
    eligible ones) and one ``pending`` entry (issue 7) whose absolute ``launch_cwd``
    carries the padding: a plain letter is one byte in the ASCII-escaped file, and a
    ``failed`` entry has ``launch_cwd`` null, so it cannot carry the padding.
    """

    def build(pad: int) -> StoreDoc:
        return doc_of(
            entry_raw(7, launch_cwd="/work/" + "a" * pad),
            failed_entry_raw(101),
            failed_entry_raw(102),
            failed_entry_raw(103),
        )

    base = len(record.serialize_store(build(0)))
    doc = build(target - base)
    assert len(record.serialize_store(doc)) == target
    return doc


@pytest.mark.parametrize(
    ("target", "removed"),
    [(1_048_575, ()), (1_048_576, ()), (1_048_577, (101, 102, 103))],
)
def test_trim_threshold_is_strict_at_byte_exact_stores__w13(tmp_state, target, removed):
    tmp_state.save(sized_store(target))
    assert (tmp_state.state_dir / "dispatch.json").stat().st_size == target
    doc = tmp_state.load()  # the store the cycle trims is a loaded one
    trimmed, gone, size = record.trim_store(doc, frozenset(), W13_LATER)
    assert gone == removed
    if removed:
        assert sorted(trimmed.entries) == [7]
        assert size == len(record.serialize_store(trimmed)) < target
    else:
        assert trimmed is doc and size == target


def eligible_of(raw: dict, now=W13_LATER, discovered=frozenset()) -> bool:
    entry = doc_of(raw).entries[raw["issue"]]
    return record.trim_eligible(entry, discovered, now)


def test_trim_eligible_by_state_and_fields__w13():
    # Only a launch-free, past-backoff ``failed`` entry of an absent issue is removable.
    assert eligible_of(failed_entry_raw(7))
    for state in ("pending", "launched", "unknown", "abandoned", "claimed"):
        assert not eligible_of(STATE_RAWS[state](7))  # no state raises TransitionError
    for reason in ("spawn_error", "pending_orphan", "claim_not_observed"):
        assert not eligible_of(entry_raw(7, state="abandoned", last_reason=reason))
    assert not eligible_of(tombstone_raw(7))  # a launch block until a person's reset
    # still in backoff, and a hand-edited entry that has used its 3 attempts
    assert not eligible_of(failed_entry_raw(7), now=W13_T0 + timedelta(minutes=9))
    assert not eligible_of({**failed_entry_raw(7), "attempts": 3})
    # a discovered issue stays, whatever its state
    assert not eligible_of(failed_entry_raw(7), discovered=frozenset({7}))
    assert eligible_of(failed_entry_raw(7), discovered=frozenset({8}))
    # each protecting field, set in turn on an otherwise eligible entry
    failed = doc_of(failed_entry_raw(7)).entries[7]
    for over in (
        {"launches": 1},
        {"consumed_at": W13_T0},
        {"pending_at": W13_T0},
        {"operation_id": "op-1"},
    ):
        protected = dataclasses.replace(failed, **over)
        assert not record.trim_eligible(protected, frozenset(), W13_LATER)


def test_trim_backoff_boundary__w13():
    doc = doc_of(failed_entry_raw(7))
    entry = doc.entries[7]
    just_before = entry.updated_at + record.BACKOFF - timedelta(seconds=1)
    exactly = entry.updated_at + record.BACKOFF
    assert not record.trim_eligible(entry, frozenset(), just_before)
    assert record.trim_eligible(entry, frozenset(), exactly)
    kept, gone, _ = record.trim_store(doc, frozenset(), just_before, limit=1)
    assert kept is doc and gone == ()
    trimmed, gone, _ = record.trim_store(doc, frozenset(), exactly, limit=1)
    assert gone == (7,) and trimmed.entries == {}


def test_trim_discovery_guard__w13():
    doc = doc_of(failed_entry_raw(7), failed_entry_raw(8), entry_raw(9))
    kept, gone, size = record.trim_store(doc, None, W13_LATER, limit=1)
    assert kept is doc and gone == () and size == len(record.serialize_store(doc))
    trimmed, gone, _ = record.trim_store(doc, frozenset(), W13_LATER, limit=1)
    assert gone == (7, 8) and sorted(trimmed.entries) == [9]  # empty read is complete
    trimmed, gone, _ = record.trim_store(doc, frozenset({7}), W13_LATER, limit=1)
    assert gone == (8,) and sorted(trimmed.entries) == [
        7,
        9,
    ]  # a discovered issue stays


def test_trim_over_a_mixed_store_keeps_every_protected_entry__w13():
    protected = [STATE_RAWS["claimed"](n) for n in range(1000, 2200)]  # about 1,200
    kinds = (
        STATE_RAWS["pending"],
        STATE_RAWS["launched"],
        STATE_RAWS["unknown"],
        lambda n: entry_raw(n, state="abandoned", last_reason="spawn_error"),
        lambda n: entry_raw(n, state="abandoned", last_reason="pending_orphan"),
        lambda n: entry_raw(n, state="abandoned", last_reason="claim_not_observed"),
        tombstone_raw,
    )
    for i, make in enumerate(kinds):
        protected += [make(3000 + 100 * i + k) for k in range(50)]
    eligible = [failed_entry_raw(5000 + k) for k in range(600)]
    doc = doc_of(*protected, *eligible)
    assert len(record.serialize_store(doc)) > record.STORE_SIZE_LIMIT
    trimmed, gone, size = record.trim_store(doc, frozenset(), W13_LATER)
    assert gone == tuple(range(5000, 5600))
    assert size == len(record.serialize_store(trimmed)) <= record.STORE_SIZE_LIMIT
    assert sorted(trimmed.entries) == sorted(raw["issue"] for raw in protected)
    for raw in protected:  # every protected entry survives field for field
        assert trimmed.entries[raw["issue"]] == doc.entries[raw["issue"]]


def test_trim_is_pure_idempotent_and_deterministic__w13():
    doc = doc_of(failed_entry_raw(7), failed_entry_raw(8), entry_raw(9))
    before = copy.deepcopy(doc)
    first = record.trim_store(doc, frozenset(), W13_LATER, limit=1)
    assert doc == before  # the input document is not mutated
    assert record.trim_store(doc, frozenset(), W13_LATER, limit=1) == first
    again, gone, _ = record.trim_store(first[0], frozenset(), W13_LATER, limit=1)
    assert again is first[0] and gone == ()  # a second call removes nothing


def test_trim_changes_only_entries__w13():
    doc = validate(
        store_raw(
            entries={"7": entry_raw(7), "9": failed_entry_raw(9)},
            considered={"7": T0, "9": T0, "11": T0},
            consumed_log=["2026-11-07T11:00:00Z", "2026-11-07T11:00:00Z"],
            rearmed={"7": T0, "9": T0},
        )
    )
    trimmed, gone, _ = record.trim_store(doc, frozenset(), W13_LATER, limit=1)
    assert gone == (9,)
    assert dataclasses.replace(trimmed, entries=doc.entries) == doc


def test_trim_over_a_store_with_nothing_eligible_returns_it_whole__w13():
    doc = doc_of(entry_raw(7), STATE_RAWS["claimed"](8), tombstone_raw(9))
    trimmed, gone, size = record.trim_store(doc, frozenset(), W13_LATER, limit=1)
    assert trimmed is doc and gone == ()
    assert size == len(record.serialize_store(doc)) > 1


def test_trim_keeps_the_day_cap_count_at_the_24_h_boundary__w13():
    consumed = "2026-11-07T12:00:00Z"
    doc = doc_of(
        entry_raw(7, state="claimed", last_reason="claimed", consumed_at=consumed),
        failed_entry_raw(8),
        failed_entry_raw(9),
        consumed_log=(consumed, consumed, "2026-11-07T12:30:00Z"),
    )
    for now in (
        W13_T0 + timedelta(hours=24),  # the consumed time has just left the window
        W13_T0 + timedelta(hours=24) - timedelta(seconds=1),  # and one second before
        W13_T0 + timedelta(hours=1),
    ):
        trimmed, gone, _ = record.trim_store(doc, frozenset(), now, limit=1)
        assert gone == (8, 9)
        assert record.day_cap_count(trimmed, now) == record.day_cap_count(doc, now)


def test_a_trimmed_store_validates_and_loads__w13(tmp_state):
    doc = doc_of(entry_raw(7), failed_entry_raw(8), STATE_RAWS["claimed"](9))
    trimmed, gone, _ = record.trim_store(doc, frozenset(), W13_LATER, limit=1)
    assert gone == (8,)
    assert validate(record._to_raw(trimmed)) == trimmed
    tmp_state.save(trimmed)
    assert tmp_state.load() == trimmed


# ------------------------------------ compaction into rows (W13 stage 2, issue 821)

W13S2_NOW = W13_T0 + timedelta(
    days=40
)  # every entry of the builders below is 40 days old


def compactable_store(target: int) -> StoreDoc:
    """A valid document whose saved bytes are exactly ``target`` and that compaction shrinks.

    Unlike ``sized_store`` it holds a compactable tombstone (issue 101) and an aged
    ``claimed`` entry (102), beside a ``failed`` entry (103) that compaction must keep
    and the ``pending`` entry (7) that carries the padding.
    """

    def build(pad: int) -> StoreDoc:
        return doc_of(
            entry_raw(7, launch_cwd="/work/" + "a" * pad),
            tombstone_raw(101),
            STATE_RAWS["claimed"](102),
            failed_entry_raw(103),
        )

    base = len(record.serialize_store(build(0)))
    doc = build(target - base)
    assert len(record.serialize_store(doc)) == target
    return doc


def compact_kind(raw: dict, discovered=frozenset(), now=W13S2_NOW):
    entry = doc_of(raw).entries[raw["issue"]]
    return record.compact_eligible(entry, discovered, now)


def test_compact_eligible_by_state_and_fields__w13s2():
    assert compact_kind(tombstone_raw(7)) == "exhausted"  # finished at once
    assert compact_kind(STATE_RAWS["claimed"](7)) == "claimed"  # 40 days old
    for state in ("pending", "launched", "unknown", "failed"):
        assert compact_kind(STATE_RAWS[state](7)) is None, state
    for reason in ("spawn_error", "pending_orphan", "claim_not_observed"):
        raw = entry_raw(7, state="abandoned", last_reason=reason)
        assert compact_kind(raw) is None, reason
    # a claimed entry: 10 days is the line (the owner's choice), whatever the other fields say
    claimed = STATE_RAWS["claimed"](7)
    ten = record.COMPACT_CLAIMED_AGE
    assert ten == timedelta(days=10)
    just_before = W13_T0 + ten - timedelta(seconds=1)
    assert compact_kind(claimed, now=just_before) is None  # 9 d 23 h 59 min 59 s
    assert compact_kind(claimed, now=W13_T0 + ten) == "claimed"  # exactly 10 days
    just_after = W13_T0 + ten + timedelta(seconds=1)
    assert compact_kind(claimed, now=just_after) == "claimed"  # 10 d 0 h 0 min 1 s
    # each protecting field, set in turn on an otherwise finished tombstone
    tomb = doc_of(tombstone_raw(7)).entries[7]
    for over in (
        {"launches": 1},
        {"consumed_at": W13_T0},
        {"pending_at": W13_T0},
        {"operation_id": "op-1"},
    ):
        protected = dataclasses.replace(tomb, **over)
        assert record.compact_eligible(protected, frozenset(), W13S2_NOW) is None, over
    # a complete read lacks the issue; a discovered issue stays; no read stays
    assert compact_kind(tombstone_raw(7), frozenset({8})) == "exhausted"
    assert compact_kind(tombstone_raw(7), frozenset({7})) is None
    assert compact_kind(claimed, frozenset({7})) is None
    assert compact_kind(tombstone_raw(7), None) is None
    assert compact_kind(claimed, None) is None
    assert (
        compact_kind(tombstone_raw(7), frozenset()) == "exhausted"
    )  # empty is complete


@pytest.mark.parametrize(
    ("target", "compacted"),
    [(1_048_575, ()), (1_048_576, ()), (1_048_577, (101, 102))],
)
def test_compact_store_threshold_is_strict__w13s2(tmp_state, target, compacted):
    tmp_state.save(compactable_store(target))
    assert (tmp_state.state_dir / "dispatch.json").stat().st_size == target
    doc = tmp_state.load()  # the store the cycle compacts is a loaded one
    result, done, size = record.compact_store(doc, frozenset(), W13S2_NOW)
    assert done == compacted
    if compacted:
        assert size == len(record.serialize_store(result)) < target
        assert sorted(result.completed) == [101, 102] and sorted(result.entries) == [
            7,
            103,
        ]
    else:
        assert result is doc and size == target  # `>` written as `>=` would fail here


def test_compact_store_keeps_every_protected_entry__w13s2():
    claimed = [STATE_RAWS["claimed"](n) for n in range(1000, 2500)]  # about 1,500
    tombstones = [tombstone_raw(n) for n in range(5000, 5300)]
    kinds = (
        STATE_RAWS["pending"],
        STATE_RAWS["launched"],
        STATE_RAWS["unknown"],
        failed_entry_raw,
        lambda n: entry_raw(n, state="abandoned", last_reason="spawn_error"),
        lambda n: entry_raw(n, state="abandoned", last_reason="pending_orphan"),
        lambda n: entry_raw(n, state="abandoned", last_reason="claim_not_observed"),
    )
    protected = []
    for i, make in enumerate(kinds):
        protected += [make(3000 + 100 * i + k) for k in range(50)]
    doc = doc_of(*claimed, *tombstones, *protected)
    assert len(record.serialize_store(doc)) > record.STORE_SIZE_LIMIT
    result, done, size = record.compact_store(doc, frozenset(), W13S2_NOW)
    assert done == tuple(range(1000, 2500)) + tuple(range(5000, 5300))
    assert size == len(record.serialize_store(result)) <= record.STORE_SIZE_LIMIT
    assert sorted(result.entries) == sorted(raw["issue"] for raw in protected)
    for raw in protected:  # every protected entry survives field for field
        assert result.entries[raw["issue"]] == doc.entries[raw["issue"]]
    assert {n: row.kind for n, row in result.completed.items()} == {
        **{raw["issue"]: "claimed" for raw in claimed},
        **{raw["issue"]: "exhausted" for raw in tombstones},
    }
    assert validate(record._to_raw(result)) == result
    assert record.day_cap_count(result, W13S2_NOW) == record.day_cap_count(
        doc, W13S2_NOW
    )


def test_compact_store_keeps_the_day_cap_count__w13s2():
    consumed = W13_T0 + timedelta(
        days=40
    )  # a hand-built claimed entry: old, with a recent launch
    text = "2026-12-17T12:00:00Z"
    assert datetime.fromisoformat(text.replace("Z", "+00:00")) == consumed
    doc = doc_of(
        entry_raw(7, state="claimed", last_reason="claimed", consumed_at=text),
        failed_entry_raw(8),
        consumed_log=(text, text, "2026-12-17T12:30:00Z"),
    )
    for now in (
        consumed + timedelta(hours=24) + timedelta(seconds=1),  # just after the edge
        consumed + timedelta(hours=24),  # the consumed time has just left the window
        consumed + timedelta(hours=24) - timedelta(seconds=1),  # one second before
        consumed + timedelta(hours=1),
    ):
        result, done, _ = record.compact_store(doc, frozenset(), now, limit=1)
        assert done == (7,)
        assert record.day_cap_count(result, now) == record.day_cap_count(doc, now)
        assert result.completed[7].kind == "claimed" and 7 not in result.entries


def test_compact_store_never_drops_a_row_and_never_loses_an_issue__w13s2():
    base = doc_of(tombstone_raw(101), failed_entry_raw(103), STATE_RAWS["claimed"](102))
    doc = with_rows(base, n12=ROW, n13=EXHAUSTED_ROW)
    result, done, _ = record.compact_store(doc, frozenset(), W13S2_NOW, limit=1)
    assert done == (101, 102)
    assert {12, 13} <= set(result.completed) and set(result.completed) == {
        12,
        13,
        101,
        102,
    }
    assert set(doc.entries) | set(doc.completed) == set(result.entries) | set(
        result.completed
    )
    assert not set(result.entries) & set(result.completed)  # one place only
    for n, row in doc.completed.items():
        assert result.completed[n] == row
    # a store of rows only stays above the limit and comes back whole: nothing is dropped
    rows_only = with_rows(doc_of(), n12=ROW, n13=EXHAUSTED_ROW)
    again, done, size = record.compact_store(rows_only, frozenset(), W13S2_NOW, limit=1)
    assert again is rows_only and done == () and size > 1


def test_compact_store_is_pure_idempotent_and_deterministic__w13s2():
    doc = doc_of(tombstone_raw(7), STATE_RAWS["claimed"](8), entry_raw(9))
    before = copy.deepcopy(doc)
    first = record.compact_store(doc, frozenset(), W13S2_NOW, limit=1)
    assert doc == before  # the input document is not mutated
    assert record.compact_store(doc, frozenset(), W13S2_NOW, limit=1) == first
    again, done, _ = record.compact_store(first[0], frozenset(), W13S2_NOW, limit=1)
    assert again is first[0] and done == ()  # a second call changes nothing
    none_read, done, _ = record.compact_store(doc, None, W13S2_NOW, limit=1)
    assert none_read is doc and done == ()  # no complete read, no compaction


def test_a_compacted_store_validates_loads_and_is_smaller__w13s2(tmp_state):
    doc = doc_of(entry_raw(7), tombstone_raw(8), STATE_RAWS["claimed"](9))
    result, done, size = record.compact_store(doc, frozenset(), W13S2_NOW, limit=1)
    assert done == (8, 9)
    assert validate(record._to_raw(result)) == result
    tmp_state.save(result)
    assert tmp_state.load() == result
    assert (
        size == len(record.serialize_store(result)) < len(record.serialize_store(doc))
    )
    # a row adds less than a third of the bytes its full entry added
    empty = len(record.serialize_store(doc_of()))
    for raw, kind in (
        (tombstone_raw(8), "exhausted"),
        (STATE_RAWS["claimed"](9), "claimed"),
    ):
        full = len(record.serialize_store(doc_of(raw))) - empty
        compact, _, _ = record.compact_store(
            doc_of(raw), frozenset(), W13S2_NOW, limit=1
        )
        assert compact.completed[raw["issue"]].kind == kind
        row = len(record.serialize_store(compact)) - empty
        assert row * 3 < full, (kind, row, full)


# ------------------------- completed rows: one place, rehydrate, reset (W13 stage 2)

ROW = record.Completed("claimed", FIXED_NOW, NOW_B, 22)
EXHAUSTED_ROW = record.Completed("exhausted", FIXED_NOW, FIXED_NOW, None)


def with_rows(doc: StoreDoc, **rows: record.Completed) -> StoreDoc:
    """``doc`` plus rows keyed ``n<issue>=row``; a test-only builder (validate skips it)."""
    completed = {**doc.completed, **{int(k[1:]): v for k, v in rows.items()}}
    return dataclasses.replace(doc, completed=completed)


def test_a_transition_that_writes_an_entry_drops_the_issue_row__w13s2():
    now = NOW_B + timedelta(hours=1)
    cases = {
        "mark_claimed from launched": (
            STATE_RAWS["launched"],
            lambda d: record.mark_claimed(d, 7, now),
        ),
        "mark_launched from pending": (
            STATE_RAWS["pending"],
            lambda d: record.mark_launched(d, 7, "op-1", now),
        ),
        "mark_retry_closed from unknown": (
            STATE_RAWS["unknown"],
            lambda d: record.mark_retry_closed(d, 7, "retry_not_attempted", now),
        ),
        "fail from failed": (
            STATE_RAWS["failed"],
            lambda d: record.fail(d, 7, "prompt_invalid", now),
        ),
        "mark_pending from failed": (
            STATE_RAWS["failed"],
            lambda d: record.mark_pending(d, 7, CTX, now),
        ),
    }
    for name, (raw, verb) in cases.items():
        before = with_rows(doc_of(raw(7)), n7=ROW)  # a state validate would refuse
        snapshot = copy.deepcopy(before)
        after = verb(before)
        assert 7 in after.entries and 7 not in after.completed, name
        assert before == snapshot, name  # the input is not changed
        assert validate(record._to_raw(after)) == after, name  # one map only


def test_every_writing_verb_refuses_a_row_only_issue__w13s2():
    doc = with_rows(doc_of(failed_entry_raw(9)), n7=ROW)
    snapshot = copy.deepcopy(doc)
    verbs = {
        "fail": lambda d: record.fail(d, 7, "prompt_invalid", NOW_B),
        "mark_pending": lambda d: record.mark_pending(d, 7, CTX, NOW_B),
        "mark_claimed": lambda d: record.mark_claimed(d, 7, NOW_B),
        "mark_retry_closed": lambda d: record.mark_retry_closed(
            d, 7, "retry_not_attempted", NOW_B
        ),
        "mark_retry_outcome": lambda d: record.mark_retry_outcome(
            d, 7, "retry_launched", NOW_B
        ),
        "rearm": lambda d: record.rearm(d, 7, NOW_B),
        "mark_launched": lambda d: record.mark_launched(d, 7, "op-1", NOW_B),
        "mark_unknown": lambda d: record.mark_unknown(d, 7, None, NOW_B),
        "mark_spawn_error": lambda d: record.mark_spawn_error(d, 7, NOW_B),
    }
    for name, verb in verbs.items():
        with pytest.raises(TransitionError):
            verb(doc)
        assert doc == snapshot, name
    assert 7 not in doc.entries and doc.completed[7] == ROW


def test_rehydrate_builds_the_full_entry_of_each_kind__w13s2():
    base = doc_of(failed_entry_raw(9))
    claimed = record.rehydrate(with_rows(base, n12=ROW), 12)
    assert 12 not in claimed.completed and sorted(claimed.entries) == [9, 12]
    assert claimed.entries[12] == blank(
        issue=12,
        state="claimed",
        approval_event_id=22,
        pending_at=NOW_B,
        created_at=FIXED_NOW,
        updated_at=FIXED_NOW,
        last_reason="claimed",
    )
    # what the row does not keep (the approver and the approval time) is None
    assert claimed.entries[12].approver_id is None
    assert claimed.entries[12].approved_at is None
    assert validate(record._to_raw(claimed)) == claimed  # validates and round-trips
    exhausted = record.rehydrate(with_rows(base, n12=EXHAUSTED_ROW), 12)
    assert 12 not in exhausted.completed
    assert validate(record._to_raw(exhausted)) == exhausted
    failed = doc_of()
    for _ in range(record.MAX_ATTEMPTS):
        failed = record.fail(failed, 12, "prompt_invalid", FIXED_NOW)
    assert exhausted.entries[12] == failed.entries[12]  # the tombstone fail writes


def test_rehydrate_returns_the_same_document_when_there_is_nothing_to_do__w13s2():
    doc = with_rows(doc_of(failed_entry_raw(9)), n12=ROW)
    assert record.rehydrate(doc, 13) is doc  # neither entry nor row
    assert record.rehydrate(doc, 9) is doc  # an entry, no row
    both = with_rows(doc_of(failed_entry_raw(9)), n9=ROW)  # an invalid document
    assert record.rehydrate(both, 9) is both  # the entry wins; nothing is replaced
    once = record.rehydrate(doc, 12)
    assert record.rehydrate(once, 12) is once  # a second rehydrate changes nothing


def test_rehydrate_keeps_the_rearm_floor__w13s2():
    # the floor the cycle computes for an entry (cycle.py _rearm)
    def floor(e: Entry) -> datetime:
        return max(t for t in (e.pending_at or e.updated_at, e.retry_at) if t)

    full = validate(
        store_raw(
            entries={
                "7": entry_raw(
                    7,
                    state="claimed",
                    pending_at="2026-11-07T12:05:00Z",
                    updated_at="2026-11-07T12:09:00Z",
                    last_reason="claimed",
                )
            }
        )
    ).entries[7]
    row = record.Completed(
        "claimed", full.updated_at, floor(full), full.approval_event_id
    )
    back = record.rehydrate(with_rows(doc_of(), n7=row), 7).entries[7]
    assert (
        floor(back) == floor(full) == datetime(2026, 11, 7, 12, 5, tzinfo=timezone.utc)
    )
    assert back.retry_at is None


def test_expand_completed_turns_every_row_into_its_entry_and_changes_nothing_else__w13s2():
    doc = with_rows(doc_of(failed_entry_raw(9)), n12=ROW, n13=EXHAUSTED_ROW)
    snapshot = copy.deepcopy(doc)
    expanded = record.expand_completed(doc)
    assert doc == snapshot  # the input is not changed
    assert dict(expanded.completed) == {} and sorted(expanded.entries) == [9, 12, 13]
    assert expanded.entries[12] == record.rehydrate(doc, 12).entries[12]
    assert expanded.entries[13] == record.rehydrate(doc, 13).entries[13]
    assert (
        dataclasses.replace(expanded, entries=doc.entries, completed=doc.completed)
        == doc
    )
    plain = doc_of(failed_entry_raw(9))
    assert record.expand_completed(plain) is plain  # no row: the same object
    assert record.day_cap_count(expanded, NOW_B) == record.day_cap_count(doc, NOW_B)


def test_reset_entry_removes_a_compact_tombstone_and_refuses_a_compact_claimed_row__w13s2():
    doc = with_rows(
        doc_of(failed_entry_raw(8), consumed_log=LOG_IN), n12=EXHAUSTED_ROW, n13=ROW
    )
    after = record.reset_entry(doc, 12, NOW_B)
    assert 12 not in after.completed and after.completed[13] == ROW
    assert after.entries == doc.entries
    assert after.consumed_log == LOG_KEPT  # pruned like any reset
    assert record.day_cap_count(after, NOW_B) == record.day_cap_count(doc, NOW_B)
    assert 12 in doc.completed  # the input is not changed
    for n in (13, 14):  # a claimed row, and neither entry nor row
        with pytest.raises(TransitionError):
            record.reset_entry(doc, n, NOW_B)


# ------------------------------------------- completed rows, schema 4 (W13 stage 2)


def completed_raw(kind: str = "claimed", **over: object) -> dict:
    """A valid row of the ``completed`` map."""
    raw = {
        "kind": kind,
        "since": T0,
        "floor": "2026-11-07T12:05:00Z",
        "approval_event_id": 22,
    }
    return _apply(raw, over)


def test_migration_3_to_4_adds_an_empty_completed_map__w13s2():
    old = store_raw(schema_version=3)
    del old["completed"]
    snapshot = json.dumps(old, sort_keys=True)
    moved = migrate(old)
    assert moved["schema_version"] == 4 and moved["completed"] == {}
    assert json.dumps(old, sort_keys=True) == snapshot  # input never mutated
    assert {
        k: v for k, v in moved.items() if k not in ("schema_version", "completed")
    } == {k: v for k, v in old.items() if k != "schema_version"}
    doc = validate(moved)
    assert dict(doc.completed) == {} and sorted(doc.entries) == [7, 9]


def test_a_schema_3_file_loads_migrated_with_an_empty_completed_map__w13s2(tmp_state):
    old = store_raw(schema_version=3)
    del old["completed"]
    put(tmp_state, old)
    doc = tmp_state.load()
    assert tmp_state.migrated is True
    assert dict(doc.completed) == {}


def test_a_store_with_completed_rows_round_trips__w13s2(tmp_state):
    raw = store_raw(
        entries={"9": failed_entry_raw(9)},
        completed={
            "7": completed_raw("claimed"),
            "12": completed_raw("exhausted", approval_event_id=None),
        },
    )
    put(tmp_state, raw)
    doc = tmp_state.load()
    assert tmp_state.migrated is False
    assert doc.completed[7] == record.Completed(
        "claimed",
        datetime(2026, 11, 7, 12, 0, tzinfo=timezone.utc),
        datetime(2026, 11, 7, 12, 5, tzinfo=timezone.utc),
        22,
    )
    assert (
        doc.completed[12].kind == "exhausted"
        and doc.completed[12].approval_event_id is None
    )
    assert validate(record._to_raw(doc)) == doc
    tmp_state.save(doc)
    first = (tmp_state.state_dir / "dispatch.json").read_bytes()
    assert tmp_state.load() == doc
    tmp_state.save(tmp_state.load())
    assert (
        tmp_state.state_dir / "dispatch.json"
    ).read_bytes() == first  # byte-identical
    assert json.loads(first)["completed"] == record._to_raw(doc)["completed"]


@pytest.mark.parametrize(
    "row",
    [
        completed_raw("running"),
        completed_raw(kind=None),
        {**completed_raw(), "extra": 1},
        {k: v for k, v in completed_raw().items() if k != "floor"},
        {k: v for k, v in completed_raw().items() if k != "approval_event_id"},
        completed_raw(since="2026-11-07 12:00:00"),
        completed_raw(floor="2026-11-07T12:05:00+00:00"),
        completed_raw(approval_event_id=True),
        completed_raw(approval_event_id="22"),
        "claimed",
        None,
    ],
    ids=[
        "unknown-kind",
        "null-kind",
        "extra-key",
        "missing-floor",
        "missing-event-id",
        "bad-since",
        "bad-floor",
        "bool-event-id",
        "str-event-id",
        "not-an-object",
        "null-row",
    ],
)
def test_validate_rejects_a_malformed_completed_row__w13s2(tmp_state, row):
    assert_invalid(tmp_state, json.dumps(store_raw(completed={"12": row})).encode())


@pytest.mark.parametrize("key", ["0", "abc", "-3", "012", "1" * 10])
def test_validate_rejects_a_bad_completed_key__w13s2(tmp_state, key):
    assert_invalid(
        tmp_state, json.dumps(store_raw(completed={key: completed_raw()})).encode()
    )


def test_validate_rejects_a_completed_map_that_is_not_an_object__w13s2(tmp_state):
    assert_invalid(tmp_state, json.dumps(store_raw(completed=[])).encode())


def test_validate_rejects_an_issue_in_both_maps__w13s2(tmp_state):
    # 7 and 9 are entries of store_raw
    for n in ("7", "9"):
        assert_invalid(
            tmp_state, json.dumps(store_raw(completed={n: completed_raw()})).encode()
        )
    ok = store_raw(completed={"12": completed_raw()})
    assert validate(ok).completed[12].kind == "claimed"


def test_completed_is_the_last_defaulted_field_of_the_store_doc__w13s2():
    fields = list(StoreDoc.__dataclass_fields__)
    assert fields[-1] == "completed"
    doc = StoreDoc(
        schema_version=4,
        created_at=FIXED_NOW,
        next_permitted_at=None,
        last_completed_cycle_at=None,
        considered={},
        consumed_log=(),
        entries={},
        seen_status={},
        rearmed={},
    )
    assert dict(doc.completed) == {}


# -- the blocked mark (issue 999) ---------------------------------------------

_DUE = NOW_B + timedelta(hours=1)  # T0 is 12:00, so 13:00 is exactly one lease later


def _unknown_raw(n: int = 7, **over: object) -> dict:
    return entry_raw(n, state="unknown", last_reason="launch_unknown", **over)


def _marked(*raws: dict, now: datetime = NOW_B) -> StoreDoc:
    return record.mark_blocked(doc_of(*(raws or (_unknown_raw(),))), 7, now)


@pytest.mark.parametrize(
    "raw",
    [
        _unknown_raw(),
        entry_raw(7, state="abandoned", last_reason="claim_not_observed"),
        _unknown_raw(retry_at="2026-11-07T12:00:00Z"),
    ],
    ids=["unknown", "claim-not-observed", "retried-at-the-start"],
)
def test_a_started_claim_is_due_one_lease_after_its_start__i999(raw):
    entry = doc_of(raw).entries[7]
    assert record.blocked_mark_due(entry, NOW_B)  # exactly 60 minutes after T0
    assert not record.blocked_mark_due(entry, NOW_B - timedelta(seconds=1))


def test_the_retry_time_restarts_the_lease__i999():
    entry = doc_of(_unknown_raw(retry_at="2026-11-07T12:30:00Z")).entries[7]
    half_past = NOW_B + timedelta(minutes=30)
    assert not record.blocked_mark_due(entry, half_past - timedelta(seconds=1))
    assert record.blocked_mark_due(entry, half_past)


@pytest.mark.parametrize(
    "raw",
    [
        STATE_RAWS["pending"](),
        STATE_RAWS["launched"](),
        STATE_RAWS["failed"](),
        STATE_RAWS["claimed"](),
        tombstone_raw(),
        entry_raw(7, state="abandoned", last_reason="pending_orphan"),
        entry_raw(7, state="abandoned", last_reason="blocked"),
        _unknown_raw(launches=0, pending_at=None),
    ],
    ids=[
        "pending",
        "launched",
        "failed",
        "claimed",
        "attempts-exhausted",
        "pending-orphan",
        "already-blocked",
        "no-pending-time",
    ],
)
def test_no_other_entry_is_marked__i999(raw):
    doc = doc_of(raw)
    assert not record.blocked_mark_due(doc.entries[7], _DUE)
    with pytest.raises(TransitionError):
        record.mark_blocked(doc, 7, _DUE)


def test_marking_a_missing_or_early_entry_raises__i999():
    with pytest.raises(TransitionError):
        record.mark_blocked(doc_of(), 7, _DUE)
    with pytest.raises(TransitionError):
        record.mark_blocked(doc_of(_unknown_raw()), 7, NOW_B - timedelta(seconds=1))


@pytest.mark.parametrize("state", ["unknown", "abandoned"])
def test_a_marked_entry_is_abandoned_blocked_and_frees_its_slot__i999(state):
    before = doc_in(state)
    after = record.mark_blocked(before, 7, NOW_B)
    assert ent(after) == dataclasses.replace(
        before.entries[7], state="abandoned", last_reason="blocked", updated_at=NOW_B
    )
    assert record.is_blocked_entry(ent(after))
    assert not record.is_blocked_entry(before.entries[7])
    assert record.day_cap_count(before, NOW_B) == 1
    assert record.day_cap_count(after, NOW_B) == 0


def test_a_late_claim_makes_a_marked_start_count_again__i999():
    claimed = record.mark_claimed(_marked(), 7, NOW_B)
    assert ent(claimed).state == "claimed"
    assert record.day_cap_count(claimed, NOW_B) == 1


def test_reset_of_a_marked_entry_logs_nothing_and_works_once__i999():
    removed = record.reset_entry(_marked(), 7, NOW_B)
    assert 7 not in removed.entries and removed.consumed_log == ()
    assert record.day_cap_count(removed, NOW_B) == 0
    with pytest.raises(TransitionError):
        record.reset_entry(removed, 7, NOW_B)


def test_reset_of_a_plain_unknown_entry_still_logs_its_start__i999():
    removed = record.reset_entry(doc_of(_unknown_raw()), 7, NOW_B)
    assert removed.consumed_log == (FIXED_NOW,)
    assert record.day_cap_count(removed, NOW_B) == 1


def test_compaction_and_trimming_leave_a_marked_entry__i999():
    marked = _marked()
    later = NOW_B + timedelta(days=60)
    compacted, done, _ = record.compact_store(marked, frozenset(), later, limit=1)
    assert done == () and compacted.entries == marked.entries
    assert record.compact_eligible(marked.entries[7], frozenset(), later) is None
    assert not record.trim_eligible(marked.entries[7], frozenset(), later)
    trimmed, gone, _ = record.trim_store(marked, frozenset(), later, limit=1)
    assert gone == () and trimmed.entries == marked.entries
