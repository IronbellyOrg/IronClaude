"""Tests for the call readers and the run-state file (Task 9). All data is invented."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.review import telemetry
from superclaude.cli.review.decide.eval import calls


def row(call_id="call-1", **over):
    base = {
        "run_id": "run-1",
        "config": "v0",
        "role": "v0",
        "call_id": call_id,
        "requested_model": "model-a",
        "launched_model": "model-a",
        "served_model": "model-a",
        "proof": "gateway",
        "status": "served",
        "effort": "high",
        "proxy_slot": 1,
        "seconds": 3.5,
        "tokens_in": 10,
        "tokens_out": 5,
        "outcome": "ok",
        "evidence_ref": "/tmp/synthetic/evidence",
    }
    base.update(over)
    return base


def telemetry_record(**over):
    rec = {
        "schema_version": "review-telemetry/1",
        "kind": "reviewer_run",
        "record_id": "rec-1",
        "run_id": "run-t",
        "model": {"resolved": "model-b", "launch": "model-b-launch", "observed": None},
        "cost": {
            "tokens_in": 7,
            "tokens_cache_read": 0,
            "tokens_cache_write": 0,
            "tokens_out": 3,
            "wall_s": 1.25,
        },
        "call_evidence": {
            "served_model": "model-b",
            "proof": "gateway",
            "status": "served",
        },
    }
    rec.update(over)
    return rec


def write_lines(path: Path, objs) -> Path:
    path.write_text("\n".join(json.dumps(o) for o in objs) + "\n", encoding="utf-8")
    return path


# ---------------------------------------------------------------- models.jsonl


def test_read_calls_reads_the_fr_a_017_row_form(tmp_path):
    path = write_lines(
        tmp_path / "models.jsonl", [row("c1"), row("c2", role="chair", tokens_in=None)]
    )
    got = calls.read_calls(path)
    assert [r["call_id"] for r in got] == ["c1", "c2"]
    assert all(set(calls.ROW_FIELDS) <= set(r) for r in got)
    assert got[0]["form"] == "models.jsonl"
    assert got[1]["tokens_in"] is None


def test_read_calls_reads_review_telemetry_records_with_call_evidence(tmp_path):
    path = write_lines(tmp_path / "models.jsonl", [telemetry_record()])
    (got,) = calls.read_calls(path)
    assert got["form"] == "review-telemetry/1"
    assert (got["call_id"], got["requested_model"], got["launched_model"]) == (
        "rec-1",
        "model-b",
        "model-b-launch",
    )
    assert (got["served_model"], got["proof"], got["status"]) == (
        "model-b",
        "gateway",
        "served",
    )
    assert (got["seconds"], got["tokens_in"], got["tokens_out"]) == (1.25, 7, 3)
    assert set(calls.ROW_FIELDS) <= set(got) and got["effort"] is None


def test_read_calls_reads_both_forms_in_one_file_and_skips_records_without_evidence(
    tmp_path,
):
    bare = telemetry_record(record_id="rec-2")
    del bare["call_evidence"]
    path = write_lines(tmp_path / "m.jsonl", [row("c1"), telemetry_record(), bare])
    assert [r["call_id"] for r in calls.read_calls(path)] == ["c1", "rec-1"]


def test_read_calls_ignores_blank_lines(tmp_path):
    path = tmp_path / "m.jsonl"
    path.write_text(json.dumps(row()) + "\n\n   \n", encoding="utf-8")
    assert len(calls.read_calls(path)) == 1


@pytest.mark.parametrize(
    "bad",
    [
        {k: v for k, v in row().items() if k != "served_model"},
        row(proof="alias"),
        row(status="ok"),
        row(role="judge2"),
        row(tokens_out=-1),
        row(seconds="fast"),
        row(call_id=""),
    ],
)
def test_read_calls_refuses_a_bad_row(tmp_path, bad):
    path = write_lines(tmp_path / "m.jsonl", [bad])
    with pytest.raises(calls.CallsError) as err:
        calls.read_calls(path)
    assert err.value.code == "E-CALLS-ROW"


def test_read_calls_refuses_bad_json_and_a_missing_file(tmp_path):
    path = tmp_path / "m.jsonl"
    path.write_text("{not json}\n", encoding="utf-8")
    with pytest.raises(calls.CallsError):
        calls.read_calls(path)
    with pytest.raises(calls.CallsError) as err:
        calls.read_calls(tmp_path / "missing.jsonl")
    assert err.value.code == "E-CALLS-READ"


def test_telemetry_call_evidence_with_a_bad_status_is_refused(tmp_path):
    rec = telemetry_record(
        call_evidence={"served_model": "m", "proof": "gateway", "status": "fine"}
    )
    with pytest.raises(calls.CallsError):
        calls.read_calls(write_lines(tmp_path / "m.jsonl", [rec]))


def test_evidence_values_match_the_telemetry_module():
    assert calls.PROOFS == telemetry.EVIDENCE_PROOFS
    assert calls.STATUSES == telemetry.EVIDENCE_STATUSES
    assert calls.TELEMETRY_SCHEMA == telemetry.SCHEMA_VERSION


# ---------------------------------------------------------------- run-state file


def entry(
    call_id,
    state="complete-valid",
    unit="v0",
    attempt=1,
    arm="a1",
    case="c01",
    repeat=1,
):
    return {
        "call_id": call_id,
        "arm_id": arm,
        "case_id": case,
        "repeat": repeat,
        "unit": unit,
        "attempt": attempt,
        "state": state,
        "updated_at": "2026-01-01T00:00:00Z",
    }


def test_run_state_round_trips_and_is_written_atomically(tmp_path):
    state = calls.new_run_state("s1", "root-1")
    calls.record_call(state, entry("x1", "pending"))
    calls.record_call(
        state, entry("x1", "running")
    )  # same call id: replaced, not added
    calls.record_call(state, entry("x2", "complete-valid", unit="chair"))
    path = tmp_path / "sub" / calls.RUN_STATE_FILE
    calls.write_run_state(path, state)
    back = calls.read_run_state(path)
    assert (
        back == state
        and len(back["calls"]) == 2
        and back["calls"][0]["state"] == "running"
    )
    assert not list(path.parent.glob("*.tmp"))
    assert back["freeze_root"] == "root-1"


def test_run_state_states_are_the_five_named_ones():
    assert calls.CALL_STATES == (
        "pending",
        "running",
        "complete-valid",
        "complete-invalid",
        "interrupted",
    )


def test_missing_run_state_file_is_refused(tmp_path):
    with pytest.raises(calls.CallsError) as err:
        calls.read_run_state(tmp_path / "run-state.json")
    assert err.value.code == "E-NO-RUN-STATE"


@pytest.mark.parametrize(
    "mutate",
    [
        lambda s: s.update(schema="other/1"),
        lambda s: s.update(freeze_root=""),
        lambda s: s["calls"].append(entry("y1", state="done")),
        lambda s: s["calls"].append({"call_id": "y2"}),
        lambda s: s["calls"].append(entry("x1")),  # duplicate call id
        lambda s: s["calls"].append(entry("y3", attempt=0)),
        lambda s: s.update(calls="none"),
    ],
)
def test_invalid_run_state_is_refused(tmp_path, mutate):
    state = calls.new_run_state("s1", "root-1")
    state["calls"].append(entry("x1"))
    mutate(state)
    path = tmp_path / "run-state.json"
    path.write_text(json.dumps(state), encoding="utf-8")
    with pytest.raises(calls.CallsError) as err:
        calls.read_run_state(path)
    assert err.value.code == "E-RUN-STATE"
    with pytest.raises(calls.CallsError):
        calls.write_run_state(tmp_path / "other.json", state)


def test_effective_units_take_the_highest_attempt():
    state = calls.new_run_state("s1", "r")
    calls.record_call(state, entry("a1", "complete-invalid", attempt=1))
    calls.record_call(state, entry("a2", "complete-valid", attempt=2))
    calls.record_call(state, entry("s1", "complete-valid", unit="seat-1"))
    cells = calls.effective_units(state)
    units = cells[("a1", "c01", 1)]
    assert units["v0"]["call_id"] == "a2" and units["seat-1"]["call_id"] == "s1"


@pytest.mark.parametrize("state_name", ["pending", "running", "interrupted"])
def test_open_states_block(state_name):
    state = calls.new_run_state("s1", "r")
    calls.record_call(state, entry("a1", state_name))
    assert [e["call_id"] for e in calls.blocking_calls(state)] == ["a1"]


@pytest.mark.parametrize("state_name", ["complete-valid", "complete-invalid"])
def test_finished_states_do_not_block(state_name):
    state = calls.new_run_state("s1", "r")
    calls.record_call(state, entry("a1", state_name))
    assert calls.blocking_calls(state) == []


def test_an_interrupted_call_superseded_by_a_retry_does_not_block_but_a_running_one_always_does():
    state = calls.new_run_state("s1", "r")
    calls.record_call(state, entry("a1", "interrupted", attempt=1))
    calls.record_call(state, entry("a2", "complete-valid", attempt=2))
    assert calls.blocking_calls(state) == []
    calls.record_call(state, entry("a3", "running", attempt=3))
    assert [e["call_id"] for e in calls.blocking_calls(state)] == ["a3"]
    stale = calls.new_run_state("s1", "r")
    calls.record_call(stale, entry("b1", "running", attempt=1))
    calls.record_call(stale, entry("b2", "complete-valid", attempt=2))
    assert [e["call_id"] for e in calls.blocking_calls(stale)] == [
        "b1"
    ]  # any open entry blocks
