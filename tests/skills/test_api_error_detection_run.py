"""Issue 901: a SIMULATED coordinator run that shows API-error detection within minutes.

What this is: the contract's S12 rule (WORKER-CONTRACT.md) applied by a test-side
coordinator (``api_error_coordinator_sim``) to the real terminal and transcript
captures of 28 November 2026 (``fixtures/api_error_halt/``), on a simulated clock.
What it is not: a live production recovery. No real worker receives input; the
gateway behind the captures was scripted and its OK is request resumption, not
model reasoning.

Run with ``-s`` to see the sweep-by-sweep log and the deadline arithmetic.
"""

from __future__ import annotations

import json
import re
from datetime import timedelta
from pathlib import Path

import pytest

from tests.skills import api_error_coordinator_sim as sim

FIX = Path(__file__).parent / "fixtures" / "api_error_halt"
HALT_JSONL = FIX / "halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl"
FAILOVER_JSONL = FIX / "failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl"
HALT_SCREEN = (FIX / "halt-before.pty").read_bytes()
HALT_AFTER_SCREEN = (FIX / "halt-after.pty").read_bytes()
FAILOVER_SCREEN = (FIX / "failover-inflight.pty").read_bytes()
ERROR_RECORD_LINE = 11  # the synthetic assistant record, isApiErrorMessage true
# The error screen with an interrupt indicator drawn under it: a halt that looks busy.
HALT_THEN_BUSY_SCREEN = HALT_SCREEN + b"\r\nesc to interrupt\r\n$ "


def halt_until_error() -> list[dict]:
    return sim.load_transcript(HALT_JSONL, upto_line=ERROR_RECORD_LINE)


def error_time() -> "sim.datetime":
    return sim.parse_ts(halt_until_error()[-1]["timestamp"])


def make(tmp_path, screen, transcript, **kw):
    """A Coordinator on a simulated clock that starts at the error record's time."""
    sent: list[str] = []
    clock = sim.SimClock(error_time())
    coord = sim.Coordinator(
        clock=clock,
        read_screen=lambda: screen,
        read_transcript=lambda: transcript,
        send=sent.append,
        notes_path=tmp_path / "run-notes.jsonl",
        **kw,
    )
    return coord, sent


def states(coord) -> list[str]:
    return [
        ln.split("sweep: ")[1].split(" ")[0] for ln in coord.log if " sweep: " in ln
    ]


# --- the screen reduction (F1) ---------------------------------------------------


def test_current_screen_reduces_the_raw_halt_capture_to_the_final_frame():
    raw = HALT_SCREEN.decode("utf-8", "replace")
    assert (
        "esc to interrupt" in raw and "Flowing" in raw
    )  # erased frames are in the byte stream
    screen = sim.current_screen(HALT_SCREEN)
    assert "API Error: 500" in screen
    assert screen.splitlines()[-1].strip() == "$"  # an empty prompt
    assert "esc to interrupt" not in screen and "Flowing" not in screen


def test_current_screen_keeps_the_interrupt_indicator_of_the_busy_capture():
    screen = sim.current_screen(FAILOVER_SCREEN)
    assert "esc to interrupt" in screen and "Perambulating" in screen
    assert "API Error" not in screen


# --- criterion 1: detection within minutes ---------------------------------------


def test_halt_is_detected_within_minutes_on_a_simulated_clock(tmp_path, capsys):
    c = sim.load_constants()
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error())
    coord.run(c.report_deadline_min)  # sweeps at +0, +5, +10, +15 minutes
    detected = coord.detected_at_min
    line = (
        f"detected at +{detected:.0f} min after the error (first sweep at or after W={c.w_floor_min}; "
        f"sweeps every {c.sweep_min} min; transcript age {detected:.0f} min >= {c.transcript_age_min})"
    )
    print(
        "\nSIMULATED coordinator run (simulated clock, retained captures, no real worker):"
    )
    print("\n".join("  " + ln for ln in coord.log))
    print("  " + line)
    (tmp_path / "detection-run.txt").write_text(
        "\n".join(coord.log + [line]), encoding="utf-8"
    )
    assert detected == c.w_floor_min == 10
    assert (
        detected <= c.report_deadline_min
    )  # "within minutes": inside the 15-minute report deadline
    assert states(coord)[:3] == [
        "not-due",
        "not-due",
        "S12",
    ]  # nothing is sent before the deadlines
    assert len(sent) == 1
    assert line in (tmp_path / "detection-run.txt").read_text(encoding="utf-8")
    assert "detected at +10 min" in line  # the line is built from the run, not typed in
    with capsys.disabled():  # show it live under -s as well as in the captured report
        print("\n" + line)


def test_message_carries_the_incident_id_and_no_placeholder(tmp_path):
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error())
    coord.run(10)
    incident = halt_until_error()[-1]["uuid"]
    template = sim.load_constants().message_template
    assert sent == [template.replace("<incident>", incident)]
    assert "<incident>" not in sent[0] and incident in sent[0]


def test_young_transcript_entry_postpones_detection_to_the_15_minute_sweep(tmp_path):
    """F5: a later non-semantic entry (a system turn_duration record) resets only the transcript age."""
    entries = halt_until_error() + [
        {
            "type": "system",
            "subtype": "turn_duration",
            "timestamp": (error_time() + timedelta(minutes=9)).isoformat(),
        }
    ]
    coord, sent = make(tmp_path, HALT_SCREEN, entries)
    coord.run(15)
    assert states(coord) == [
        "not-due",
        "not-due",
        "not-due",
        "S12",
    ]  # +10: age 1 min < 5; +15: age 6 min
    assert coord.detected_at_min == 15 and len(sent) == 1


# --- negative cases: no detection and no input ----------------------------------


def assert_silent(coord, sent, expected_state, minutes=30, expected_reason=None):
    """No sweep allows a send, no send call happened, and every sweep names the expected state."""
    decisions = coord.run(minutes)
    assert not any(d.send_allowed for d in decisions), coord.log
    assert sent == [], "no message may be sent"
    assert set(states(coord)) == {expected_state}, coord.log
    if expected_reason:
        assert any(expected_reason in r for d in decisions for r in d.reasons), (
            coord.log
        )


def test_busy_failover_capture_is_not_detected(tmp_path):
    coord, sent = make(tmp_path, FAILOVER_SCREEN, sim.load_transcript(FAILOVER_JSONL))
    assert_silent(coord, sent, "busy")


def test_interrupt_indicator_with_an_error_record_is_not_detected(tmp_path):
    coord, sent = make(tmp_path, HALT_THEN_BUSY_SCREEN, halt_until_error())
    assert_silent(coord, sent, "busy")


def test_halt_screen_with_the_error_record_removed_is_not_detected(tmp_path):
    """Empty prompt alone: the halt screen with the synthetic error record removed from the transcript."""
    entries = [e for e in halt_until_error() if not sim.is_api_error(e)]
    coord, sent = make(tmp_path, HALT_SCREEN, entries)
    assert_silent(coord, sent, "busy", expected_reason="user entry")


def test_idle_prompt_after_a_completed_turn_is_the_generic_path(tmp_path):
    """An idle empty prompt after a completed non-error turn is the generic S3 path, never this message."""
    coord, sent = make(tmp_path, HALT_SCREEN, sim.load_transcript(FAILOVER_JSONL))
    coord.clock.start = coord.clock.now = sim.parse_ts("2026-11-28T21:51:36.582Z")
    decisions = coord.run(20)
    assert not any(d.send_allowed for d in decisions) and sent == []
    assert states(coord)[:2] == ["not-due", "not-due"] and "S3-no-api-error" in states(
        coord
    )


def test_old_error_followed_by_a_later_completed_turn_is_not_detected(tmp_path):
    full = sim.load_transcript(
        HALT_JSONL
    )  # error, retry user entry, later assistant end_turn
    coord, sent = make(tmp_path, HALT_AFTER_SCREEN, full)
    coord.clock.start = coord.clock.now = sim.parse_ts("2026-11-28T21:51:49.638Z")
    decisions = coord.run(30)
    assert not any(d.send_allowed for d in decisions) and sent == []
    assert "S12" not in states(coord) and "S3-no-api-error" in states(coord)


def test_retry_event_after_the_error_is_not_detected(tmp_path):
    retry = {
        "type": "system",
        "subtype": "api_retry",
        "timestamp": error_time().isoformat(),
    }
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error() + [retry])
    assert_silent(coord, sent, "busy")


def test_pending_ask_is_not_detected(tmp_path):
    coord, sent = make(
        tmp_path, HALT_SCREEN, halt_until_error(), ask_pending=lambda: True
    )
    assert_silent(coord, sent, "pending-ask")


def test_worker_done_in_the_final_turn_is_not_detected(tmp_path):
    coord, sent = make(
        tmp_path, HALT_SCREEN, halt_until_error(), worker_done=lambda: True
    )
    assert_silent(coord, sent, "settled")


def test_person_prompt_on_screen_is_not_detected(tmp_path):
    screen = HALT_SCREEN + b"\r\nPermission Required: Accessing workspace:\r\n$ "
    coord, sent = make(tmp_path, screen, halt_until_error())
    assert_silent(coord, sent, "person-prompt")


def test_auto_mode_banner_alone_is_not_a_person_prompt():
    """N1: the banner that stays on the halt screen mentions permission prompts; it is not a prompt."""
    d = sim.classify(
        HALT_SCREEN, halt_until_error(), error_time() + timedelta(minutes=10)
    )
    assert d.state == "S12"


def test_unreadable_screen_is_unknown_and_reported(tmp_path):
    coord, sent = make(tmp_path, b"", halt_until_error())
    assert_silent(coord, sent, "S11-unknown", minutes=10)
    assert coord.l5_reports and "unknown evidence" in coord.l5_reports[0]["reason"]


def test_screen_without_the_error_but_with_an_error_record_is_unknown(tmp_path):
    screen = HALT_SCREEN.replace(
        b"API Error", b"Oops"
    )  # an idle empty prompt that shows no error
    coord, sent = make(tmp_path, screen, halt_until_error())
    decisions = coord.run(15)
    assert not any(d.send_allowed for d in decisions) and sent == []
    assert "S11-unknown" in states(coord)


# --- stale evidence: each of the two conditions is its own negative case ---------


def test_transcript_entry_younger_than_five_minutes_is_not_detected(tmp_path):
    young = {
        "type": "system",
        "subtype": "turn_duration",
        "timestamp": (error_time() + timedelta(minutes=9)).isoformat(),
    }
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error() + [young])
    c = sim.load_constants()
    # W has passed (+10) but the last transcript entry is 1 minute old, under 5
    d = sim.classify(
        HALT_SCREEN, coord.read_transcript(), error_time() + timedelta(minutes=10)
    )
    assert d.state == "not-due" and not d.send_allowed
    assert any(f"needs {c.transcript_age_min} min" in r for r in d.reasons)
    decisions = coord.run(10)  # sweeps at +0, +5, +10: none may send
    assert not any(x.send_allowed for x in decisions) and sent == []


def test_less_than_w_since_semantic_progress_is_not_detected(tmp_path):
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error())
    c = sim.load_constants()
    # the transcript entry is old enough (9 min >= 5) but only 9 minutes passed, under W=10
    d = sim.classify(
        HALT_SCREEN, coord.read_transcript(), error_time() + timedelta(minutes=9)
    )
    assert d.state == "not-due" and not d.send_allowed
    assert any(f"needs W={c.w_floor_min} min" in r for r in d.reasons)
    decisions = coord.run(9)  # sweeps at +0 and +5 only
    assert not any(x.send_allowed for x in decisions) and sent == []


# --- W and the report deadline run from the last real progress, not the error record


def error_after_older_progress(minutes_before: float = 8) -> list[dict]:
    """The halt transcript with real progress (a tool turn and its result) ``minutes_before`` minutes
    before the error record: the CLI retried for minutes before the halt record was written."""
    t = error_time() - timedelta(minutes=minutes_before)
    work = [
        {
            "type": "assistant",
            "uuid": "a-old",
            "timestamp": t.isoformat(),
            "message": {
                "content": [
                    {"type": "tool_use", "id": "t1", "name": "Bash", "input": {}}
                ],
                "stop_reason": "tool_use",
            },
        },
        {
            "type": "user",
            "uuid": "u-tool",
            "timestamp": (t + timedelta(seconds=1)).isoformat(),
            "message": {
                "content": [
                    {"type": "tool_result", "tool_use_id": "t1", "content": "ok"}
                ]
            },
        },
    ]
    return work + [e for e in halt_until_error() if e.get("type") != "user"]


def test_detection_runs_from_the_last_real_progress_not_from_the_error_record(tmp_path):
    """Augment finding: progress 8 min before the error means W (10 min) is met at +5, the first sweep
    where the 5-minute transcript age is also met. Anchoring on the error record slips it to +10."""
    c = sim.load_constants()
    coord, sent = make(tmp_path, HALT_SCREEN, error_after_older_progress(8))
    coord.run(c.report_deadline_min)
    assert coord.detected_at_min == c.transcript_age_min == 5, coord.log
    assert states(coord)[:2] == ["not-due", "S12"] and len(sent) == 1


def test_report_deadline_runs_from_the_last_real_progress_after_the_send(tmp_path):
    """No resumed work after the one message: the 15-minute deadline from the last real progress
    (7 min after the error here) has passed by the next sweep, +10, not at +15 from the error record."""
    coord, sent = make(tmp_path, HALT_SCREEN, error_after_older_progress(8))
    coord.run(20)
    assert coord.detected_at_min == 5 and len(sent) == 1
    report = next(
        r
        for r in coord.l5_reports
        if "no progress by the report deadline" in r["reason"]
    )
    assert report["at_min"] == 10, coord.log


def test_control_without_the_progress_anchor_detection_and_report_slip(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(sim, "last_progress_before", lambda entries, idx: None)
    coord, sent = make(tmp_path, HALT_SCREEN, error_after_older_progress(8))
    coord.run(20)
    assert coord.detected_at_min == 10 and len(sent) == 1  # late: after the deadline
    report = next(
        r
        for r in coord.l5_reports
        if "no progress by the report deadline" in r["reason"]
    )
    assert report["at_min"] == 15


def test_typed_message_and_error_records_are_not_progress():
    """Sending the retry message does not reset the clock (contract), and neither does an error record."""
    t = error_time()
    entries = error_after_older_progress(8)
    old_progress = t - timedelta(minutes=8) + timedelta(seconds=1)
    typed = {
        "type": "user",
        "uuid": "u-typed",
        "timestamp": (t + timedelta(minutes=5)).isoformat(),
        "message": {
            "content": sim.load_constants().message_template.replace("<incident>", "x")
        },
    }
    error_b = {
        "type": "assistant",
        "uuid": "err-b",
        "isApiErrorMessage": True,
        "timestamp": (t + timedelta(minutes=6)).isoformat(),
        "message": {"content": [{"type": "text", "text": "API Error: 500"}]},
    }
    entries = entries + [typed, error_b]
    assert sim.last_progress_before(entries, len(entries) - 1) == old_progress
    assert sim.last_progress_before(entries, len(entries) - 2) == old_progress


def test_an_already_expired_deadline_is_reported_at_the_sweep_that_sends(tmp_path):
    """Codex finding: progress 20 min before the error means the 15-minute deadline passed before the
    halt was even eligible. The first eligible sweep (+5) sends and reports it; it must not wait for +10."""
    coord, sent = make(tmp_path, HALT_SCREEN, error_after_older_progress(20))
    coord.run(10)
    assert coord.detected_at_min == 5 and len(sent) == 1
    report = next(
        r
        for r in coord.l5_reports
        if "no progress by the report deadline" in r["reason"]
    )
    assert report["at_min"] == 5, coord.log


def test_recheck_that_finds_a_different_incident_vetoes_the_send(tmp_path):
    """Codex finding: error A is eligible on the first read, then work and an aged error B appear before
    the pre-send recheck. The message must not go out under A's id and accounting; B is handled at its own sweep."""
    t = error_time()
    a = halt_until_error()
    work = {
        "type": "assistant",
        "uuid": "a-work",
        "timestamp": (t + timedelta(milliseconds=200)).isoformat(),
        "message": {
            "content": [{"type": "text", "text": "OK"}],
            "stop_reason": "end_turn",
        },
    }
    error_b = {
        "type": "assistant",
        "uuid": "err-b",
        "isApiErrorMessage": True,
        "timestamp": (t + timedelta(minutes=6)).isoformat(),
        "message": {"content": [{"type": "text", "text": "API Error: 500"}]},
    }
    b = a + [work, error_b]
    reads = {"n": 0}

    def transcript():
        if coord.clock.minutes() >= 10:
            reads["n"] += 1
            return (
                a if reads["n"] == 1 else b
            )  # B appears between the read and the recheck
        return a

    sent: list[str] = []
    clock = sim.SimClock(t + timedelta(minutes=1))
    coord = sim.Coordinator(
        clock=clock,
        read_screen=lambda: HALT_SCREEN,
        read_transcript=transcript,
        send=sent.append,
        notes_path=tmp_path / "run-notes.jsonl",
    )
    coord.run(10)
    assert sent == [], "no message may go out under error A's identity"
    notes = [
        json.loads(ln) for ln in (tmp_path / "run-notes.jsonl").read_text().splitlines()
    ]
    assert any(n["event"] == "veto" for n in notes)
    coord.run(15)  # B is then its own incident, sent once under its own id
    assert len(sent) == 1 and "err-b" in sent[0] and a[-1]["uuid"] not in sent[0]


# --- the simulated run is pinned to the contract text ----------------------------

# What these simulated runs were written against. If the contract changes one of them, the
# run (and its "within minutes" claim) must be re-derived, so this fails instead of drifting.
PINNED = {
    "w_floor_min": 10,
    "sweep_min": 5,
    "transcript_age_min": 5,
    "report_deadline_min": 15,
    "l2_per_incident": 1,
    "l2_per_lineage": 2,
}
PINNED_MESSAGE = (
    "[coordinator API-error recovery <incident>] Your last turn ended on an API error. "
    "Retry the interrupted request and continue your existing brief from the first unfinished step. "
    "Verify any uncertain tool effect before repeating it; do not restart finished steps. "
    "If all Command: lines are done, send worker_done per WC-5."
)


def assert_pinned(constants) -> None:
    for name, value in PINNED.items():
        assert getattr(constants, name) == value, (
            f"{name}: contract says {getattr(constants, name)}, run pinned {value}"
        )
    assert constants.message_template == PINNED_MESSAGE, (
        "the fenced retry message changed"
    )


def contract_copy(tmp_path, old: str, new: str) -> Path:
    text = sim.CONTRACT_PATH.read_text(encoding="utf-8")
    assert old in text, f"{old!r} must occur in the contract"
    copy = tmp_path / "WORKER-CONTRACT.md"
    # the loader reads the first match of each pattern, so editing the first occurrence is the drift
    copy.write_text(text.replace(old, new, 1), encoding="utf-8")
    return copy


def test_simulated_run_matches_the_real_contract():
    assert_pinned(sim.load_constants())


@pytest.mark.parametrize(
    "old,new",
    [
        ("max(10 min", "max(12 min"),  # the W floor
        (
            "at most once every 5 minutes",
            "at most once every 3 minutes",
        ),  # the sweep line
        (
            "Retry the interrupted request and continue",
            "Retry and continue",
        ),  # the fenced message
    ],
    ids=["w-floor", "sweep-line", "retry-message"],
)
def test_drift_in_a_contract_copy_is_reported(tmp_path, monkeypatch, old, new):
    monkeypatch.setattr(sim, "CONTRACT_PATH", contract_copy(tmp_path, old, new))
    with pytest.raises(AssertionError):
        assert_pinned(
            sim.load_constants()
        )  # the module-level path is what the loader reads


def test_missing_contract_sections_are_reported_not_ignored(tmp_path):
    for old, new in (
        ("**API-error continuation.**", "**Something else.**"),
        ("Deadline W is `max(10 min", "Deadline W is `about(10 min"),
    ):
        with pytest.raises(sim.ContractMismatch):
            sim.load_constants(contract_copy(tmp_path, old, new))


# --- accounting order and refusal ----------------------------------------------


def test_run_notes_line_is_written_before_the_send(tmp_path):
    seen = {}
    notes = tmp_path / "run-notes.jsonl"

    def send(text):
        seen["notes_at_send"] = notes.read_text(encoding="utf-8")

    coord = sim.Coordinator(
        clock=sim.SimClock(error_time()),
        read_screen=lambda: HALT_SCREEN,
        read_transcript=halt_until_error,
        send=send,
        notes_path=notes,
        task_id="T7",
        dispatch_id="D9",
        lineage="L2",
    )
    coord.run(10)
    first = seen["notes_at_send"].splitlines()[0]
    for needle in (
        '"event": "intent"',
        '"task_id": "T7"',
        '"dispatch_id": "D9"',
        '"lineage": "L2"',
        '"allowance_spent": true',
    ):
        assert needle in first
    assert halt_until_error()[-1]["uuid"] in first
    assert (
        '"error_record_at": "2026-11-28T21:51:43.450Z"' in first
    )  # evidence times (F1.2)
    assert '"last_entry_at": "2026-11-28T21:51:43.450Z"' in first
    assert (
        notes.read_text(encoding="utf-8")
        .splitlines()[-1]
        .startswith('{"event": "receipt"')
    )


def test_sweeps_are_at_most_once_every_five_minutes(tmp_path):
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error())
    for minute in (0, 1, 4):
        coord.clock.set_minutes(minute)
        coord.sweep()
    assert (
        len(states(coord)) == 1
    )  # +1 and +4 minutes are too soon after the sweep at +0
    coord.clock.set_minutes(5)
    coord.sweep()
    assert len(states(coord)) == 2


def test_no_send_when_the_allowance_accounting_cannot_be_read(tmp_path):
    notes = tmp_path / "run-notes.jsonl"
    notes.write_text("not json\n", encoding="utf-8")  # a corrupt notes file
    coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error())
    coord.run(10)
    assert sent == []
    assert any(
        "accounting could not be recovered" in r["reason"] for r in coord.l5_reports
    )


def test_no_send_when_the_run_notes_cannot_be_written(tmp_path):
    blocker = tmp_path / "a-file"
    blocker.write_text("x", encoding="utf-8")
    bad = (
        blocker / "run-notes.jsonl"
    )  # its parent is a file, so creating the notes file raises
    sent: list[str] = []
    coord = sim.Coordinator(
        clock=sim.SimClock(error_time()),
        read_screen=lambda: HALT_SCREEN,
        read_transcript=halt_until_error,
        send=sent.append,
        notes_path=bad,
    )
    coord.run(15)
    assert sent == []
    assert any(
        "run notes could not be written" in r["reason"] for r in coord.l5_reports
    )


def test_allowance_is_retained_across_a_coordinator_resume(tmp_path):
    first, sent1 = make(tmp_path, HALT_SCREEN, halt_until_error())
    first.run(10)
    resumed, sent2 = make(
        tmp_path, HALT_SCREEN, halt_until_error()
    )  # new object, same run notes
    resumed.run(10)
    assert len(sent1) == 1 and sent2 == []
    assert any("allowance exhausted" in r["reason"] for r in resumed.l5_reports)


def second_error_after_retry(*, with_work_between: bool) -> list[dict]:
    """The halt transcript, the retry user entry and a second terminal error record B."""
    t = error_time()
    entries = halt_until_error() + [
        {
            "type": "user",
            "uuid": "u-retry",
            "timestamp": (t + timedelta(minutes=10)).isoformat(),
            "message": {  # the coordinator's own typed message: not worker progress
                "content": sim.load_constants().message_template.replace(
                    "<incident>", "err-a"
                )
            },
        }
    ]
    if with_work_between:
        entries.append(
            {
                "type": "assistant",
                "uuid": "a-work",
                "timestamp": (t + timedelta(minutes=10, seconds=1)).isoformat(),
                "message": {
                    "content": [{"type": "text", "text": "OK"}],
                    "stop_reason": "end_turn",
                },
            }
        )
    entries.append(
        {
            "type": "assistant",
            "uuid": "err-b",
            "isApiErrorMessage": True,
            "timestamp": (t + timedelta(minutes=10, seconds=2)).isoformat(),
            "message": {
                "content": [{"type": "text", "text": "API Error: 500"}],
                "stop_reason": "stop_sequence",
            },
        }
    )
    return entries


def test_resumed_coordinator_still_reports_a_second_error_without_resumed_work(
    tmp_path,
):
    """Codex finding: a coordinator rebuilt on the same run notes must not send for error B."""
    first, sent1 = make(tmp_path, HALT_SCREEN, halt_until_error())
    first.run(10)  # incident A: one message sent, intent recorded in the run notes
    resumed, sent2 = make(
        tmp_path, HALT_SCREEN, second_error_after_retry(with_work_between=False)
    )
    decisions = resumed.run(30)  # error B becomes eligible by +25
    assert len(sent1) == 1 and sent2 == []
    assert any(d.state == "S12" and d.incident == "err-b" for d in decisions)
    assert len(resumed.l5_reports) == 1
    assert "repeated terminal API error" in resumed.l5_reports[0]["reason"]


def test_control_without_the_resume_guard_a_resumed_coordinator_would_send_twice(
    tmp_path, monkeypatch
):
    first, _ = make(tmp_path, HALT_SCREEN, halt_until_error())
    first.run(10)
    monkeypatch.setattr(
        sim.Coordinator, "_unresolved_before", lambda self, inc, entries: False
    )
    resumed, sent2 = make(
        tmp_path, HALT_SCREEN, second_error_after_retry(with_work_between=False)
    )
    resumed.run(30)
    assert (
        len(sent2) == 1
    )  # the guard is what keeps a resumed coordinator at one message


def test_resumed_coordinator_may_handle_a_new_incident_after_resumed_work(tmp_path):
    first, _ = make(tmp_path, HALT_SCREEN, halt_until_error())
    first.run(10)
    resumed, sent2 = make(
        tmp_path, HALT_SCREEN, second_error_after_retry(with_work_between=True)
    )
    resumed.run(
        30
    )  # substantive work sits between the two error records: a distinct new incident
    assert len(sent2) == 1
    assert not any(
        "repeated terminal API error" in r["reason"] for r in resumed.l5_reports
    )


# --- negative controls: removing a veto makes a detection test fail -------------


def test_control_without_the_busy_veto_the_failover_capture_would_be_sent(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(sim, "_BUSY", re.compile(r"(?!x)x"))
    coord, sent = make(tmp_path, HALT_THEN_BUSY_SCREEN, halt_until_error())
    coord.run(10)
    assert len(sent) == 1, "the busy veto is what keeps an interrupt indicator silent"


def test_control_without_the_person_prompt_veto_the_prompt_would_be_sent(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(sim, "_PERSON_PROMPT", re.compile(r"(?!x)x"))
    screen = HALT_SCREEN + b"\r\nPermission Required: Accessing workspace:\r\n$ "
    coord, sent = make(tmp_path, screen, halt_until_error())
    coord.run(10)
    assert len(sent) == 1


@pytest.mark.parametrize("removed", ["ask", "retry"])
def test_control_without_the_ask_or_retry_veto_would_send(
    tmp_path, monkeypatch, removed
):
    if removed == "ask":
        coord, sent = make(
            tmp_path, HALT_SCREEN, halt_until_error(), ask_pending=lambda: False
        )
        coord.run(10)
        assert len(sent) == 1  # sanity: with no ask the same evidence is sent
    else:
        retry = {
            "type": "system",
            "subtype": "api_retry",
            "timestamp": error_time().isoformat(),
        }
        monkeypatch.setattr(sim, "_BUSY", re.compile(r"(?!x)x"))
        coord, sent = make(tmp_path, HALT_SCREEN, halt_until_error() + [retry])
        coord.run(10)
        assert len(sent) == 0, (
            "the api_retry veto is separate from the busy screen veto"
        )
