"""A quiet engine tick publishes no new report pair (issue 1347, Task 5; FU-2 of the engine guide).

A tick is quiet when the fingerprint of ``QUIET_FINGERPRINT_FIELDS`` equals the one stored with the
last published pair and that pair is under 30 minutes old. A quiet tick writes no ``.md`` or ``.json``
pair, rewrites ``latest.json`` in place with the newest pair's path, and ``_trim_history`` keeps that
pair. ``superclaude sweep run`` is unchanged: it publishes a pair on every run.
"""
# ruff: noqa: F811  (the tests take the imported ``world`` fixture as a parameter)

from __future__ import annotations

import json
from datetime import timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import commands, contract
from superclaude.cli.sweep import module as sweep_module

from .test_module_stages import (  # noqa: F401  (world is a fixture)
    RUN,
    run_sweep,
    world,
)


def write_session(world, session_id: str, text: str, age_minutes: int = 3):  # noqa: F811
    stamp = (world.now - timedelta(minutes=age_minutes)).strftime(
        "%Y-%m-%dT%H:%M:%S.000Z"
    )
    record = {
        "type": "assistant",
        "uuid": f"uuid-{session_id[-4:]}",
        "sessionId": session_id,
        "timestamp": stamp,
        "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
    }
    world.sweep_root.transcript(
        session_id=session_id, raw=(json.dumps(record) + "\n").encode("utf-8")
    )


SID_A = "00000000-0000-4000-8000-0000000000a1"
SID_B = "00000000-0000-4000-8000-0000000000b2"


@pytest.fixture
def session(world):  # noqa: F811
    write_session(world, SID_A, "Plan is ready.\n\nDECISION NEEDED: Merge it?")


@pytest.fixture
def state_dir(tmp_path) -> Path:
    return tmp_path / "engine-state" / "sweep"


def tick(world, state_dir: Path, at):  # noqa: F811
    """One engine-path run of the sweep module at ``at`` (stage by stage, as the worker does)."""
    mod = sweep_module.SweepModule()
    ctx = ModuleContext(
        now=at,
        deadline=0.0,
        root=world.root,
        state_dir=state_dir,
        params={"runs": (RUN,)},
    )
    return mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)


def pairs(world) -> list[str]:  # noqa: F811
    return sorted(
        p.name
        for p in world.sweeps.iterdir()
        if p.name.endswith(("-sweep.md", "-sweep.json")) or "-sweep-" in p.name
    )


def latest(world) -> dict:  # noqa: F811
    return json.loads((world.sweeps / "latest.json").read_text(encoding="utf-8"))


def test_two_runs_over_an_unchanged_payload_write_one_pair_and_rewrite_latest_both_times(
    world,
    session,
    state_dir,  # noqa: F811
):
    first = tick(world, state_dir, world.now)
    first_latest = latest(world)
    second = tick(world, state_dir, world.now + timedelta(seconds=61))
    second_latest = latest(world)

    assert len(pairs(world)) == 2  # one report and its json
    assert (
        first_latest["observed_at"] != second_latest["observed_at"]
    )  # latest.json was rewritten
    assert second_latest["report_path"] == first_latest["report_path"]
    assert Path(second_latest["report_path"]).is_file()
    assert second.payload["report_path"] == first.payload["report_path"]
    assert (second.ok, second.reason) == (True, None)


def test_a_clock_that_advances_between_two_runs_still_writes_one_pair(
    world,
    session,
    state_dir,  # noqa: F811
):
    tick(world, state_dir, world.now)
    for step in (61, 122, 183):  # three more ticks, each a later ``observed_at``
        tick(world, state_dir, world.now + timedelta(seconds=step))

    assert len(pairs(world)) == 2


def test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair(
    world,
    session,
    state_dir,  # noqa: F811
):
    first = tick(world, state_dir, world.now)
    at = world.now + timedelta(seconds=61)
    second = tick(world, state_dir, at)

    one, two = first.payload["sweep"], second.payload["sweep"]
    assert two["observed_at"] != one["observed_at"]
    assert two["observed_at"] == at.astimezone(timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )
    assert two["report_path"] == one["report_path"]
    assert Path(two["report_path"]).is_file()
    assert second.payload["stderr_lines"] == 0


def test_a_changed_row_writes_a_new_pair(world, session, state_dir):  # noqa: F811
    tick(world, state_dir, world.now)
    write_session(world, SID_B, "All done.\n\nDECISION NEEDED: Ship it?")
    second = tick(world, state_dir, world.now + timedelta(seconds=61))

    assert len(pairs(world)) == 4
    assert latest(world)["report_path"] == second.payload["report_path"]


def test_a_pair_older_than_30_minutes_writes_a_new_pair(world, session, state_dir):  # noqa: F811
    tick(world, state_dir, world.now)
    record = json.loads((state_dir / sweep_module.PUBLISH_STATE_NAME).read_text())
    old = world.now - timedelta(minutes=31)
    record["published_at"] = old.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (state_dir / sweep_module.PUBLISH_STATE_NAME).write_text(json.dumps(record))

    tick(world, state_dir, world.now + timedelta(seconds=61))

    assert len(pairs(world)) == 4


@pytest.mark.parametrize("damage", ["missing", "garbage", "wrong-type"])
def test_a_publish_record_that_cannot_be_read_writes_a_new_pair(
    world,
    session,
    state_dir,
    damage,  # noqa: F811
):
    tick(world, state_dir, world.now)
    path = state_dir / sweep_module.PUBLISH_STATE_NAME
    if damage == "missing":
        path.unlink()
    elif damage == "garbage":
        path.write_text("{not json")
    else:
        path.write_text(
            json.dumps({"fingerprint": 1, "published_at": 2, "report_path": 3})
        )

    tick(world, state_dir, world.now + timedelta(seconds=61))

    assert len(pairs(world)) == 4


def test_a_report_that_was_removed_writes_a_new_pair(world, session, state_dir):  # noqa: F811
    first = tick(world, state_dir, world.now)
    Path(first.payload["report_path"]).unlink()

    tick(world, state_dir, world.now + timedelta(seconds=61))

    assert Path(latest(world)["report_path"]).is_file()
    assert latest(world)["report_path"] != first.payload["report_path"]


def stamped(folder: Path, stamp: str, *extensions: str) -> list[Path]:
    paths = [folder / f"{stamp}-sweep.{ext}" for ext in extensions]
    for path in paths:
        path.write_text("{}")
    return paths


def test_trim_history_keeps_the_newest_pair_when_it_is_older_than_the_retention(
    tmp_path, fixed_now
):
    old_pair = stamped(tmp_path, "20200101-000000", "md", "json")
    newest_pair = stamped(tmp_path, "20200101-000100", "md", "json")

    notes = commands._trim_history(
        tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
    )

    assert notes == ()
    assert not any(p.exists() for p in old_pair)
    assert all(p.exists() for p in newest_pair)


def test_trim_history_without_keep_newest_still_removes_every_old_pair(
    tmp_path, fixed_now
):
    pair = stamped(tmp_path, "20200101-000100", "md", "json")

    commands._trim_history(tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS)

    assert not any(p.exists() for p in pair)


def test_the_newest_pair_is_the_one_with_the_highest_suffix_of_the_latest_second(
    tmp_path, fixed_now
):
    first = stamped(tmp_path, "20200101-000100", "md", "json")
    second = [
        tmp_path / "20200101-000100-sweep-2.md",
        tmp_path / "20200101-000100-sweep-2.json",
    ]
    for path in second:
        path.write_text("{}")

    commands._trim_history(
        tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
    )

    assert not any(p.exists() for p in first)
    assert all(p.exists() for p in second)


def test_a_quiet_tick_keeps_its_pair_even_when_the_retention_has_passed(
    world,
    session,
    state_dir,
    monkeypatch,  # noqa: F811
):
    monkeypatch.setattr(commands, "HISTORY_RETENTION_SECONDS", 30)
    first = tick(world, state_dir, world.now)

    tick(world, state_dir, world.now + timedelta(seconds=61))

    assert Path(first.payload["report_path"]).is_file()
    assert Path(latest(world)["report_path"]).is_file()


def test_the_real_to_json_gives_equal_quiet_fingerprints_for_two_scans_at_different_times(
    world,
    session,
    tmp_path,  # noqa: F811
):
    one = tick(world, tmp_path / "a", world.now).payload["sweep"]
    two = tick(world, tmp_path / "b", world.now + timedelta(seconds=61)).payload[
        "sweep"
    ]

    assert one["observed_at"] != two["observed_at"]
    for path in contract.QUIET_FINGERPRINT_FIELDS:
        assert contract.field_values(one, path) == contract.field_values(two, path), (
            path
        )
    assert contract.fingerprint(one) == contract.fingerprint(two)


def test_sweep_run_still_writes_a_pair_on_every_run(world, session):  # noqa: F811
    for _ in range(2):
        assert run_sweep(world).exit_code == 0

    assert len(pairs(world)) == 4  # two runs, each a report and its json


def test_the_fingerprint_reads_only_the_listed_paths():
    data = {"window": "6h", "other": 1, "rows": [{"row_id": "a", "evidence": "x"}]}

    changed = {**data, "other": 2, "rows": [{"row_id": "a", "evidence": "y"}]}

    assert contract.fingerprint(data) == contract.fingerprint(changed)
    assert contract.fingerprint(data) != contract.fingerprint({**data, "window": "4h"})
