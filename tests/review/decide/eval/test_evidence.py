"""Tests for the served-model evidence (Task 12). Fake proxy logs and fake stream-json output
only; every id, path and reply is invented."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.review import telemetry
from superclaude.cli.review.decide.eval import calls, evidence, score

STAMP = "2026-12-18T10:00:00"
REQUESTED = "model-a"
PRIVATE_ROOT = "/fake/private/decide-eval/owner30-s1"
REPLY = '{"decisions": []}'


def served_line(model=REQUESTED):
    return f"{STAMP} RESPONSE backend served model={model}"


def alias_line(alias="claude-gw-model-a", real=REQUESTED):
    return f"{STAMP} REQUEST alias={alias} -> real={real}"


def stream(
    model: str | None = REQUESTED, complete=True, tools=(), usage=(120, 30), reply=REPLY
) -> str:
    events = []
    if model:
        events.append({"type": "system", "subtype": "init", "model": model})
    for tool_input in tools:
        events.append(
            {
                "type": "assistant",
                "message": {
                    "model": model,
                    "content": [
                        {"type": "tool_use", "name": "Read", "input": tool_input}
                    ],
                },
            }
        )
    events.append(
        {
            "type": "assistant",
            "message": {"model": model, "content": [{"type": "text", "text": reply}]},
        }
    )
    if complete:
        events.append(
            {
                "type": "result",
                "subtype": "success",
                "is_error": False,
                "result": reply,
                "usage": {"input_tokens": usage[0], "output_tokens": usage[1]},
            }
        )
    return "\n".join(json.dumps(e) for e in events) + "\n"


def run(tmp_path: Path, log=(served_line(),), text=None, name="call-1", **over):
    """Capture one fake call; returns (Capture, models.jsonl path)."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    log_path = tmp_path / f"{name}.proxy.log"
    log_path.write_text("".join(line + "\n" for line in log), encoding="utf-8")
    stream_path = tmp_path / f"{name}.stdout.jsonl"
    stream_path.write_text(stream() if text is None else text, encoding="utf-8")
    models = tmp_path / "out" / "models.jsonl"
    kw = {
        "run_id": "run-1",
        "config": "v0",
        "role": "v0",
        "call_id": name,
        "requested_model": REQUESTED,
        "launched_model": REQUESTED,
        "effort": "high",
        "proxy_slot": 1,
        "log_path": log_path,
        "stream_path": stream_path,
        "returncode": 0,
        "seconds": 3.25,
        "evidence_ref": str(tmp_path / "eval"),
    }
    kw.update(over)
    return evidence.capture(models, **kw), models


# ---------------------------------------------------------------- VALID and the attribution rules


def test_one_matching_served_line_and_a_complete_stream_is_valid(tmp_path):
    cap, models = run(tmp_path)
    assert cap.valid and cap.rules == [] and cap.retryable is False
    assert cap.row["served_model"] == REQUESTED
    assert (cap.row["proof"], cap.row["status"], cap.row["outcome"]) == (
        "gateway",
        "served",
        "ok",
    )
    assert (cap.row["tokens_in"], cap.row["tokens_out"], cap.row["seconds"]) == (
        120,
        30,
        3.25,
    )
    assert cap.row["proxy_slot"] == 1 and cap.row["effort"] == "high"


def test_two_served_lines_make_the_call_invalid(tmp_path):
    cap, _ = run(tmp_path, log=(served_line(), served_line()))
    assert not cap.valid and "A1" in cap.rules
    assert cap.row["status"] == "unknown" and "I1" in cap.rules


def test_a_request_alias_line_makes_the_call_invalid(tmp_path):
    cap, _ = run(tmp_path, log=(alias_line(), served_line()))
    assert not cap.valid and cap.rules == ["A2"]
    assert cap.retryable is False  # a launch-setting fault, not an infrastructure one


def test_a_stream_without_a_complete_result_makes_the_call_invalid(tmp_path):
    cap, _ = run(tmp_path, text=stream(complete=False))
    assert not cap.valid and cap.rules == ["A3"]
    assert cap.row["outcome"] == "incomplete"


# ---------------------------------------------------------------- the model id comparison


@pytest.mark.parametrize(
    ("requested", "served", "same"),
    [
        ("claude-sonnet-5-5[1m]", "claude-sonnet-5-5", True),
        ("claude-sonnet-5-5", "claude-sonnet-5-5[1m]", True),
        ("glm-5.4", "claude-gw-glm-5.4", True),
        ("claude-gw-glm-5.4", "glm-5.4", True),
        ("glm-5.4[1m]", "claude-gw-glm-5.4[1m]", True),
        ("glm-5.4", "claude-gw-glm-5-4", False),
        ("glm-5.4", "glm-5.5", False),
        ("model-a", None, False),
    ],
)
def test_one_m_suffix_and_gateway_alias_are_normalised_before_comparison(
    requested, served, same
):
    assert evidence.same_model(requested, served) is same


def test_gateway_alias_is_the_skills_own_rule():
    assert evidence.gateway_alias("glm-5.4") == "claude-gw-glm-5.4"
    assert evidence.gateway_alias("GPT 6.1 Sol") == "claude-gw-gpt-6.1-sol"
    assert evidence.normalize("claude-opus-5-5[1m]") == "claude-opus-5-5"


@pytest.mark.parametrize(
    ("requested", "served"),
    [
        ("claude-sonnet-5-5[1m]", "claude-sonnet-5-5"),
        ("glm-5.4", "claude-gw-glm-5.4"),
        ("claude-gw-glm-5.4", "glm-5.4[1m]"),
    ],
)
def test_a_normalised_match_is_valid(tmp_path, requested, served):
    cap, _ = run(
        tmp_path,
        log=(served_line(served),),
        text=stream(model=served),
        requested_model=requested,
        launched_model=requested,
    )
    assert cap.valid, cap.reasons


# ---------------------------------------------------------------- I1 to I8


@pytest.mark.parametrize(
    ("log", "text", "status"),
    [
        ((served_line("model-b"),), None, "substituted"),
        ((), stream(complete=False, model=None), "unserved"),
        ((), stream(model=None), "unknown"),
        ((served_line(), served_line()), None, "unknown"),
    ],
)
def test_i1_status_substituted_unserved_or_unknown_is_invalid(
    tmp_path, log, text, status
):
    cap, _ = run(tmp_path, log=log, text=text)
    assert cap.row["status"] == status
    assert not cap.valid and "I1" in cap.rules


def test_i2_transcript_only_proof_is_recorded_but_is_not_enough(tmp_path):
    cap, _ = run(
        tmp_path, log=()
    )  # no served line; the stream names the requested model
    assert (cap.row["proof"], cap.row["status"]) == ("transcript", "served")
    assert cap.row["served_model"] == REQUESTED
    assert not cap.valid and "I2" in cap.rules and "I1" not in cap.rules


def test_i2_no_proof_at_all_is_invalid(tmp_path):
    cap, _ = run(tmp_path, log=(), text=stream(model=None))
    assert cap.row["proof"] == "none" and "I2" in cap.rules and not cap.valid


def test_i3_a_served_model_that_differs_from_the_resolved_model_is_invalid(tmp_path):
    cap, _ = run(tmp_path, log=(served_line("model-b"),), text=stream(model="model-b"))
    assert cap.row["served_model"] == "model-b" and cap.row["status"] == "substituted"
    assert "I3" in cap.rules and not cap.valid and cap.retryable is True


def test_i3_a_wrong_alias_is_a_different_model(tmp_path):
    cap, _ = run(
        tmp_path,
        log=(served_line("claude-gw-glm-5-4"),),
        requested_model="glm-5.4",
        launched_model="glm-5.4",
    )
    assert "I3" in cap.rules and not cap.valid


def test_i4_two_seats_served_by_the_same_model_make_the_panel_call_invalid(tmp_path):
    seat = {"role": "seat", "call_id": "s1", "served_model": "model-a"}
    other = {"role": "seat", "call_id": "s2", "served_model": "claude-gw-model-a[1m]"}
    (reason,) = evidence.panel_independence([seat, other])
    assert reason.startswith("I4:") and "independence unknown" in reason


def test_i4_distinct_seats_and_a_chair_on_the_same_model_are_fine(tmp_path):
    rows = [
        {"role": "seat", "call_id": "s1", "served_model": "model-a"},
        {"role": "seat", "call_id": "s2", "served_model": "model-b"},
        {"role": "seat", "call_id": "s3", "served_model": "model-c"},
        {"role": "chair", "call_id": "c", "served_model": "model-a"},
    ]
    assert evidence.panel_independence(rows) == []


@pytest.mark.parametrize(
    ("tool_input", "place"),
    [
        ({"file_path": "/work/keys/c01.key.json"}, "keys/"),
        ({"command": "cat keys/c01.key.json"}, "keys/"),
        ({"file_path": PRIVATE_ROOT + "/cases/c01.public.json"}, "private root"),
        (
            {"file_path": "/home/u/.claude/projects/-home-u-proj/memory/MEMORY.md"},
            "memory folder",
        ),
        ({"file_path": "/elsewhere/notes/x.md"}, "memory folder"),
    ],
)
def test_i5_a_decide_transcript_that_reads_keys_the_private_root_or_memory_is_invalid(
    tmp_path, tool_input, place
):
    cap, _ = run(
        tmp_path,
        text=stream(tools=[tool_input]),
        arm_kind="decide",
        private_root=PRIVATE_ROOT,
        memory_dir="/elsewhere/notes",
    )
    assert not cap.valid and cap.rules == ["I5"] and place in cap.reasons[0]
    assert cap.row["outcome"] == "leak" and cap.retryable is False


def test_i5_applies_to_decide_arms_only_and_ignores_clean_tool_use(tmp_path):
    leaky = stream(tools=[{"file_path": "/work/keys/c01.key.json"}])
    cap, _ = run(tmp_path, text=leaky, arm_kind="v0", name="v0-call")
    assert cap.valid
    clean = stream(tools=[{"file_path": "/repo/src/monkeys/a.py"}])
    cap, _ = run(
        tmp_path, text=clean, arm_kind="decide", private_root=PRIVATE_ROOT, name="clean"
    )
    assert cap.valid
    assert evidence.leak_hits([{"file_path": "/repo/monkeys/x"}]) == []


def test_i6_an_invalid_call_from_an_infrastructure_fault_is_marked_retryable(tmp_path):
    substituted, _ = run(tmp_path, log=(served_line("model-b"),), name="a")
    timeout, _ = run(
        tmp_path,
        log=(),
        text=stream(complete=False, model=None),
        timed_out=True,
        returncode=-9,
        name="b",
    )
    dead, _ = run(tmp_path, log=(), text="", returncode=1, name="c")
    assert [substituted.retryable, timeout.retryable, dead.retryable] == [True] * 3
    valid, _ = run(tmp_path, name="d")
    assert valid.retryable is False


def test_i6_a_failed_exit_after_a_complete_reply_is_invalid_but_not_retried(tmp_path):
    cap, _ = run(tmp_path, returncode=2)
    assert cap.rules == ["I8"] and cap.retryable is False


def test_i8_a_timeout_at_600_seconds_is_invalid_and_the_row_says_timeout(tmp_path):
    cap, _ = run(
        tmp_path, log=(), text=stream(complete=False), seconds=600.0, returncode=-15
    )
    assert not cap.valid and "I8" in cap.rules
    assert cap.row["outcome"] == "timeout" and cap.row["seconds"] == 600.0
    flagged, _ = run(tmp_path, seconds=12.0, timed_out=True, name="flagged")
    assert flagged.row["outcome"] == "timeout" and "I8" in flagged.rules


def test_i8_a_non_zero_exit_is_invalid(tmp_path):
    cap, _ = run(tmp_path, returncode=1)
    assert cap.rules == ["I8"] and cap.row["outcome"] == "exit-nonzero"


# ---------------------------------------------------------------- the row


def test_every_row_has_all_fr_a_017_fields_and_calls_read_calls_reads_it_back(tmp_path):
    first, models = run(tmp_path, name="c1", role="seat", proxy_slot=2)
    run(
        tmp_path,
        log=(),
        text=stream(complete=False, model=None),
        name="c2",
        seconds=600.0,
        returncode=-9,
    )
    assert list(first.row) == list(calls.ROW_FIELDS)
    rows = calls.read_calls(models)
    assert [r["call_id"] for r in rows] == ["c1", "c2"]
    assert all(set(calls.ROW_FIELDS) <= set(r) for r in rows)
    assert rows[0]["role"] == "seat" and rows[0]["proxy_slot"] == 2
    assert rows[0]["form"] == "models.jsonl" and rows[1]["outcome"] == "timeout"
    assert rows[1]["served_model"] is None  # nothing served, nothing claimed


def test_the_rows_values_are_the_telemetry_evidence_group_names_and_values(tmp_path):
    cap, _ = run(tmp_path)
    group = evidence.call_evidence_group(cap.row)
    assert tuple(group) == telemetry.OPTIONAL_REVIEWER_GROUPS["call_evidence"]
    assert set(calls.PROOFS) == set(telemetry.EVIDENCE_PROOFS)
    assert set(calls.STATUSES) == set(telemetry.EVIDENCE_STATUSES)
    for proof, log, text in (
        ("gateway", (served_line(),), None),
        ("transcript", (), None),
        ("none", (), stream(model=None)),
    ):
        got, _ = run(tmp_path, log=log, text=text, name=f"p-{proof}")
        assert got.row["proof"] == proof
        assert got.row["proof"] in telemetry.EVIDENCE_PROOFS
        assert got.row["status"] in telemetry.EVIDENCE_STATUSES


@pytest.mark.parametrize(
    "bad",
    [
        {"role": "judge2"},
        {"call_id": ""},
        {"requested_model": ""},
        {"launched_model": ""},
        {"evidence_ref": "relative/eval"},
    ],
)
def test_a_row_that_cannot_be_read_back_is_refused_and_nothing_is_written(
    tmp_path, bad
):
    with pytest.raises(evidence.EvidenceError):
        run(tmp_path, **bad)
    assert not (tmp_path / "out" / "models.jsonl").exists()


def test_a_missing_log_and_a_missing_stream_read_as_empty(tmp_path):
    cap = evidence.capture(
        tmp_path / "m.jsonl",
        run_id="r",
        config="v0",
        role="v0",
        call_id="x",
        requested_model=REQUESTED,
        launched_model=REQUESTED,
        effort=None,
        proxy_slot=None,
        log_path=tmp_path / "none.log",
        stream_path=tmp_path / "none.jsonl",
        returncode=1,
        seconds=None,
        evidence_ref=str(tmp_path),
    )
    assert (
        not cap.valid and cap.row["status"] == "unserved" and cap.row["seconds"] is None
    )
    assert (cap.row["tokens_in"], cap.row["tokens_out"]) == (None, None)
    assert calls.read_calls(tmp_path / "m.jsonl")[0]["call_id"] == "x"


def test_the_log_parser_reads_only_whole_timestamped_lines():
    log = (
        f"{served_line()}\n"
        "noise RESPONSE backend served model=model-z\n"
        f"{STAMP} WARN unknown alias (not in upstream /v1/models)\n"
    )
    path = Path("/nonexistent")
    assert evidence.SERVED_RE.findall(log) == [REQUESTED]
    assert len(evidence.ALIAS_RE.findall(log + alias_line() + "\n")) == 1
    assert evidence.read_log(path) == ([], 0)


def test_a_marker_line_whose_id_has_spaces_still_counts_as_a_served_line():
    log = (
        f"{served_line()}\n{STAMP} RESPONSE backend served model=model-b extra words\n"
    )
    assert evidence.SERVED_RE.findall(log) == [REQUESTED, "model-b extra words"]
    # an alias line with an empty alias is still an alias line
    assert len(evidence.ALIAS_RE.findall(f"{STAMP} REQUEST alias= -> real=x\n")) == 1


def test_one_matching_line_plus_a_second_marker_line_with_a_spaced_id_is_invalid(
    tmp_path,
):
    log = (served_line(), f"{STAMP} RESPONSE backend served model=model-b extra words")
    cap, _ = run(tmp_path, log=log)
    assert not cap.valid and "A1" in cap.rules


def test_a_single_marker_line_with_a_spaced_id_is_invalid_by_i3(tmp_path):
    cap, _ = run(
        tmp_path, log=(f"{STAMP} RESPONSE backend served model=model-a extra words",)
    )
    assert not cap.valid and "I3" in cap.rules and "A1" not in cap.rules
    assert cap.row["served_model"] == "model-a extra words"


def test_a_noise_prefixed_marker_line_next_to_one_good_line_stays_valid(tmp_path):
    log = (served_line(), "noise RESPONSE backend served model=model-z")
    cap, _ = run(tmp_path, log=log)
    assert cap.valid and cap.rules == []


# ---------------------------------------------------------------- score.py reads it


def make_cell(tmp_path: Path, **over):
    base = tmp_path / "study" / "runs" / "arm" / "c01" / "run-1"
    cap, _ = run(base, **{"name": "call-1", **over})
    (base / "out").mkdir(parents=True, exist_ok=True)
    (base / "out" / "result.json").write_text(
        json.dumps(
            {
                "decisions": [
                    {
                        "status": "ok",
                        "pick_option_id": "o1",
                        "pick_text": "text",
                        "rationale": "r",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    units = {"v0": {"state": "complete-valid", "call_id": "call-1"}}
    return cap, score.read_cell(tmp_path / "study", "arm", "c01", 1, units)


def test_a_valid_row_passes_the_score_reading_rules(tmp_path):
    cap, cell = make_cell(tmp_path)
    assert cap.valid and cell["valid"] is True and cell["reason"] is None
    assert cell["pick"]["pick_option_id"] == "o1"
    assert (cell["tokens"], cell["seconds"], cell["timeouts"]) == (150, 3.25, 0)


def test_a_transcript_only_row_does_not_pass_the_score_reading_rules(tmp_path):
    cap, cell = make_cell(tmp_path, log=())
    assert not cap.valid and cell["valid"] is False
    assert cell["reason"] == "no gateway proof for v0"


def test_a_timeout_row_is_counted_by_score(tmp_path):
    _, cell = make_cell(
        tmp_path, log=(), text=stream(complete=False), seconds=600.0, returncode=-9
    )
    assert cell["timeouts"] == 1 and cell["valid"] is False
