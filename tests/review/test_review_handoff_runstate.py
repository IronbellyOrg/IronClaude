"""Tests for the /sc:handoff run state module. Synthetic data only."""

from __future__ import annotations

import dataclasses
import json
import os
import stat
from pathlib import Path

import pytest

from superclaude.cli.review.handoff import runstate
from superclaude.cli.review.handoff.runstate import (
    CHUNK_STATES,
    TRANSITIONS,
    RunState,
    SchemaError,
    StaleRevisionError,
    TransitionError,
    atomic_write,
    load,
    read_json,
    record_attempt,
    save,
    transition,
)

PACKAGE = Path(runstate.__file__).parent

PLAN_KEYS = {
    "rev", "run_id", "state", "out", "out_at_prepare", "source",
    "policy_sha256", "tiers_sha256", "template_sha256", "roles_sha256",
    "briefs", "budget", "n_max", "started_at", "deadline_at", "chunks",
    "attempts", "skeleton", "assembler", "rounds", "budget_events", "status",
    "publishing_sha256", "output_sha256", "tail_pending", "size_at_finish",
    "reused", "redactions",
}  # fmt: skip


def mode_of(path: Path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


def test_run_state_has_every_key():
    assert {f.name for f in dataclasses.fields(RunState)} == PLAN_KEYS


def test_chunk_states():
    assert CHUNK_STATES == ("pending", "running", "accepted", "failed", "stand_in")


def test_crash_between_temp_write_and_rename_keeps_old_file(tmp_path, monkeypatch):
    target = tmp_path / "x.json"
    atomic_write(target, "old")

    def boom(src, dst):
        raise OSError("simulated crash")

    monkeypatch.setattr(runstate.os, "replace", boom)
    with pytest.raises(OSError):
        atomic_write(target, "new")
    monkeypatch.undo()
    assert target.read_text() == "old"
    assert [p.name for p in tmp_path.iterdir()] == ["x.json"]  # no temp left over


def test_modes_of_files_and_folders(tmp_path):
    old = os.umask(0)
    try:
        target = tmp_path / "a" / "b" / "f.txt"
        atomic_write(target, b"data")
    finally:
        os.umask(old)
    assert target.read_bytes() == b"data"
    assert mode_of(target) == 0o600
    assert mode_of(tmp_path / "a") == 0o700
    assert mode_of(tmp_path / "a" / "b") == 0o700


def test_save_writes_mode_0600_and_schema_first(tmp_path):
    run_dir = tmp_path / "run"
    save(run_dir, RunState(run_id="hf-test"))
    assert mode_of(run_dir) == 0o700
    assert mode_of(run_dir / "run.json") == 0o600
    assert next(iter(json.loads((run_dir / "run.json").read_text()))) == "schema"


def test_save_round_trip_and_rev_increments(tmp_path):
    state = RunState(run_id="hf-test", redactions={"jwt": 2})
    save(tmp_path, state)
    assert state.rev == 1
    save(tmp_path, state)
    loaded = load(tmp_path)
    assert loaded == state
    assert loaded.rev == 2


def test_second_save_from_same_rev_raises(tmp_path):
    save(tmp_path, RunState(run_id="hf-test"))
    first, second = load(tmp_path), load(tmp_path)
    save(tmp_path, first)
    with pytest.raises(StaleRevisionError):
        save(tmp_path, second)
    assert second.rev == 1  # a refused save leaves the object alone
    assert load(tmp_path).rev == 2


def test_read_json_rejects_wrong_schema(tmp_path):
    path = tmp_path / "f.json"
    atomic_write(path, json.dumps({"schema": "other/1", "a": 1}))
    with pytest.raises(SchemaError):
        read_json(path, "handoff-run/1")
    assert read_json(path, "other/1")["a"] == 1


def test_read_json_rejects_schema_not_first_or_bad_json(tmp_path):
    path = tmp_path / "f.json"
    atomic_write(path, json.dumps({"a": 1, "schema": "s/1"}))
    with pytest.raises(SchemaError):
        read_json(path, "s/1")
    atomic_write(path, "{not json")
    with pytest.raises(SchemaError):
        read_json(path, "s/1")
    with pytest.raises(SchemaError):
        read_json(tmp_path / "missing.json", "s/1")


def test_listed_transitions_work_and_others_raise():
    states = set(TRANSITIONS)
    assert states == {
        "prepared", "mapping", "assembling", "reviewing", "revising",
        "reviewed", "publishing", "published", "degraded", "failed",
    }  # fmt: skip
    for old, allowed in TRANSITIONS.items():
        for new in states:
            state = RunState(state=old)
            if new in allowed:
                assert transition(state, new).state == new
            else:
                with pytest.raises(TransitionError):
                    transition(state, new)
                assert state.state == old


def test_unknown_target_state_raises():
    with pytest.raises(TransitionError):
        transition(RunState(), "nowhere")


def test_record_attempt_keeps_model_role_subject_completion():
    state = RunState()
    first = record_attempt(
        state,
        role="chunk",
        subject="c1",
        requested_model="model-a",
        completion="failed",
        code="empty",
    )
    second = record_attempt(
        state,
        role="chunk",
        subject="c1",
        requested_model="model-b",
        completion="complete",
        agent="handoff-model-b",
    )
    other = record_attempt(
        state,
        role="chunk",
        subject="c2",
        requested_model="model-a",
        completion="complete",
    )
    assert (first["n"], second["n"], other["n"]) == (1, 2, 1)
    assert second["requested_model"] == "model-b"
    assert second["role"] == "chunk"
    assert second["subject"] == "c1"
    assert second["completion"] == "complete"
    assert state.attempts == [first, second, other]


def test_record_attempt_rejects_unknown_completion():
    with pytest.raises(ValueError):
        record_attempt(
            RunState(), role="chunk", subject="c1", requested_model="m", completion="ok"
        )


def test_only_runstate_names_run_json_in_code():
    files = sorted(PACKAGE.rglob("*.py"))
    assert PACKAGE / "runstate.py" in files
    for path in files:
        code = [line.split("#", 1)[0] for line in path.read_text().splitlines()]
        names_it = any("run.json" in line for line in code)
        assert names_it == (path.name == "runstate.py"), path
