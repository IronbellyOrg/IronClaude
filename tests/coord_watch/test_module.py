"""The ``coord_watch`` module (issue 1347, Task 10): the four stages with a hand-built sweep scan.

The scan is a plain dict in ``ctx.upstream["sweep"].payload["sweep"]``, so no sweep runs. The send is
the shared Orca runner, patched to record and answer; the engine path of the same module (a real tick
and ``engine status``) is in ``tests/engine/test_cli.py``.
"""

from __future__ import annotations

import builtins
import io
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch import module, state
from superclaude.cli.coord_watch.changes import HEALTH_LIMIT, STUCK_TICKS
from superclaude.cli.engine import orca
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.sweep.classify import NOTE_TRANSCRIPT_UNREADABLE
from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION

RUN = "run_0123456789ab"
NOW = datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc)
BASE = [("orca:d1", "working", None)]
ASKING = [*BASE, ("orca:d2", "waiting", "a")]


def scan(root, rows, runs=(RUN,), window="6h"):
    return {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": "2026-12-14T10:00:00Z",
        "window": window,
        "scope": {"root": str(root), "runs": list(runs)},
        "sources": [],
        "rows": [
            {
                "row_id": row_id,
                "class": cls,
                "waiting_kind": kind,
                "rule": "running",
                "policy": None,
                "person_started": False,
                "detail": {"dimensions": {"result": None}},
                "notes": [],
            }
            for row_id, cls, kind in rows
        ],
    }


@pytest.fixture
def world(tmp_path, monkeypatch):
    root = tmp_path / "checkout"
    root.mkdir()
    folder = tmp_path / "state"
    folder.mkdir()
    calls: list[list[str]] = []
    answers: list[tuple[int, str]] = []

    def runner(argv):
        calls.append(list(argv))
        if answers:
            return answers.pop(0)
        return 0, '{"ok":true,"result":{"id":"m1"}}'

    monkeypatch.setattr(orca, "orca_runner", runner)

    def go(data, *, left=100.0, upstream=True):
        sweep = ModuleOutput(True, {"sweep": data}, None, 0)
        ctx = ModuleContext(
            now=NOW,
            deadline=time.monotonic() + left,
            root=root,
            state_dir=folder,
            params={},
            upstream={"sweep": sweep} if upstream else {},
        )
        mod = module.MODULE
        return mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)

    return type(
        "World",
        (),
        {
            "root": root,
            "folder": folder,
            "calls": calls,
            "answers": answers,
            "go": staticmethod(go),
            "scan": staticmethod(lambda rows, **kw: scan(root, rows, **kw)),
        },
    )


def test_a_quiet_seed_is_ok_with_no_reason_and_sends_nothing(world):
    out = world.go(world.scan(BASE))

    assert (out.ok, out.reason, out.exit_code) == (True, None, 0)
    assert world.calls == []
    assert state.load(world.folder).status == "ok"


def test_a_change_is_sent_once_to_the_run_of_the_scan_and_the_module_stays_ok(world):
    world.go(world.scan(BASE))

    out = world.go(world.scan(ASKING))

    assert out.reason is None and out.payload["event_id"]
    [argv] = world.calls
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
    assert (
        json.loads(argv[argv.index("--payload") + 1])["event_id"]
        == out.payload["event_id"]
    )


def test_the_first_refusal_is_ok_and_the_second_in_a_row_is_send_refused(world):
    world.go(world.scan(BASE))
    world.answers += [(1, '{"ok":false}'), (1, '{"ok":false}')]

    first = world.go(world.scan(ASKING))
    second = world.go(world.scan(ASKING))

    assert (first.ok, first.reason) == (True, None)
    assert (second.ok, second.reason) == (True, "send_refused")


def test_an_answer_that_cannot_be_read_is_send_uncertain(world):
    world.go(world.scan(BASE))
    world.answers.append((0, "not json"))

    out = world.go(world.scan(ASKING))

    assert (out.ok, out.reason) == (True, "send_uncertain")


def test_a_send_skipped_for_lack_of_time_is_send_uncertain_and_starts_nothing(world):
    world.go(world.scan(BASE))

    out = world.go(world.scan(ASKING), left=5.0)

    assert out.reason == "send_uncertain" and world.calls == []
    assert (
        state.load(world.folder).state.pending is not None
    )  # the slot waits for the next tick


@pytest.mark.parametrize(
    "runs",
    [(), (RUN, "run_aaaaaaaaaaaa"), ("not-a-run-id",)],
    ids=["none", "two", "bad"],
)
def test_no_single_valid_run_is_run_mismatch_with_no_send_and_no_state(world, runs):
    out = world.go(world.scan(ASKING, runs=runs))

    assert (out.ok, out.reason) == (True, "run_mismatch")
    assert world.calls == []
    assert not (world.folder / state.STATE_NAME).exists()


def test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so(world):
    data = world.scan(ASKING)
    data["sources"] = [{"name": "orca worker-list", "unscanned": "timed out"}]

    out = world.go(data)

    assert (out.ok, out.reason) == (True, "not_seeded")
    assert world.calls == [] and not (world.folder / state.STATE_NAME).exists()
    assert world.go(world.scan(BASE)).reason is None  # a complete scan seeds it


def test_a_row_that_stays_unread_for_six_scans_is_stuck_partial_until_it_is_read(world):
    """Review of PR 1358 (Codex, round 4): stalled coverage must not look like a healthy watcher."""
    world.go(world.scan(BASE))

    def unread():
        data = world.scan(BASE)
        data["rows"][0]["notes"] = [
            NOTE_TRANSCRIPT_UNREADABLE
        ]  # the row was not read this scan
        return data

    reasons = [world.go(unread()).reason for _ in range(STUCK_TICKS)]

    assert reasons == [None] * (STUCK_TICKS - 1) + ["stuck_partial"]
    assert world.go(unread()).reason == "stuck_partial"  # and it stays so
    assert world.go(world.scan(BASE)).reason is None  # read again: healthy again
    assert world.calls == []


def test_a_scan_that_cannot_be_read_is_input_unusable(world):
    world.go(world.scan(BASE))

    out = world.go({"schema_version": 999})

    assert (out.ok, out.reason) == (True, "input_unusable")
    assert world.calls == []


def test_a_missing_hand_off_is_input_unusable(world):
    out = world.go(None, upstream=False)

    assert (out.ok, out.reason) == (True, "input_unusable")


def test_a_changed_window_is_input_unusable(world):
    world.go(world.scan(BASE))

    out = world.go(world.scan(BASE, window="12h"))

    assert out.reason == "input_unusable"


def test_an_invalid_state_file_is_state_invalid_and_stays_as_it_was(world):
    path = world.folder / state.STATE_NAME
    path.write_bytes(b"[1, 2]")

    out = world.go(world.scan(ASKING))

    assert (out.ok, out.reason) == (True, "state_invalid")
    assert world.calls == [] and path.read_bytes() == b"[1, 2]"


def test_repeated_unreadable_scans_end_degraded_with_a_watch_degraded_event(world):
    world.go(world.scan(BASE))
    for _ in range(HEALTH_LIMIT):
        out = world.go({"schema_version": 999})

    assert (
        world.calls
        and "watch_degraded" in world.calls[-1][world.calls[-1].index("--payload") + 1]
    )
    assert state.load(world.folder).state.degraded is True
    assert out.reason in ("input_unusable", "watch_degraded")


def test_an_exception_in_a_stage_is_left_to_the_engine_to_record_as_failed(
    world, monkeypatch
):
    def boom(*a, **k):
        raise RuntimeError("disk gone")

    monkeypatch.setattr(module.pending, "tick", boom)

    with pytest.raises(RuntimeError):
        world.go(world.scan(BASE))


def test_the_module_starts_only_the_allowed_send_reads_nothing_in_the_checkout_and_never_asks_for_cwd(
    world, monkeypatch
):
    world.go(world.scan(BASE))  # the seed, before the spies
    (world.root / "secret.txt").write_text("secret")
    inside = str(world.root.resolve()) + os.sep
    touched: list[str] = []

    def watch(real):
        def spy(path, *args, **kw):
            touched.append(os.fspath(path))
            return real(path, *args, **kw)

        return spy

    def never(*args, **kw):
        raise AssertionError("a process or the current folder was used")

    real_open = builtins.open
    monkeypatch.setattr(builtins, "open", watch(real_open))
    monkeypatch.setattr(io, "open", watch(io.open))
    for name in ("listdir", "scandir", "lstat", "stat"):
        monkeypatch.setattr(os, name, watch(getattr(os, name)))
    for name in ("run", "Popen", "call", "check_call", "check_output"):
        monkeypatch.setattr(subprocess, name, never)
    monkeypatch.setattr(os, "getcwd", never)
    monkeypatch.setattr(Path, "cwd", never)

    out = world.go(world.scan(ASKING))

    assert out.reason is None and len(world.calls) == 1  # the one allowed send
    assert [p for p in touched if p.startswith(inside)] == []
