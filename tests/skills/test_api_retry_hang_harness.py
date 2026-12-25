"""Unit tests of the scripted gateway in the API retry hang harness (issue 1264)."""

from __future__ import annotations

import json
import socket
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from tests.skills.api_retry_hang_harness import (
    TOOL_CALLS,
    Gateway,
    Session,
    describe_hang,
    longest_gap_without_turn_record,
    main,
    terminal_busy,
)

CAPTURES = Path(__file__).parent / "fixtures" / "api_retry_hang"


def test_terminal_busy_reads_the_newest_status_line_of_the_kept_captures():
    # Escape writes no log record, so the second Escape is decided from the terminal
    assert terminal_busy((CAPTURES / "silent-2-hang.pty").read_bytes()) is True
    assert terminal_busy((CAPTURES / "silent-3-after-escape.pty").read_bytes()) is False
    assert terminal_busy((CAPTURES / "error-2-hang.pty").read_bytes()) is False
    assert terminal_busy(b"no status line yet") is None


@pytest.mark.parametrize("body", ["exit 0", "exec node /opt/claude/cli.js"])
def test_a_launcher_script_is_refused_before_anything_starts(
    tmp_path, monkeypatch, capsys, body
):
    launcher = tmp_path / "claude"
    launcher.write_text(f"#!/bin/sh\n{body}\n")
    launcher.chmod(0o755)
    out = tmp_path / "out"
    monkeypatch.setattr(
        "sys.argv", ["harness", "--out", str(out), "--claude", str(launcher)]
    )
    with pytest.raises(SystemExit) as stopped:
        main()
    assert stopped.value.code == 2
    assert "is a launcher script" in capsys.readouterr().err
    assert not out.exists()


@pytest.fixture
def gateway(tmp_path):
    control = tmp_path / "control"
    control.write_text("error")
    server = Gateway(control, slow_seconds=0.2, slow_piece_seconds=0.1).start()
    yield server
    server.stop()


def _post(gateway: Gateway, stream: bool = False, timeout: float = 5.0):
    request = urllib.request.Request(
        f"http://127.0.0.1:{gateway.port}/v1/messages",
        data=json.dumps({"model": "harness-model", "stream": stream}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode()


def test_control_file_switches_error_to_answer_without_restart(gateway):
    with pytest.raises(urllib.error.HTTPError) as caught:
        _post(gateway)
    assert caught.value.code == 500
    assert caught.value.headers["x-should-retry"] == "true"
    gateway.control.write_text("answer")
    assert json.loads(_post(gateway))["content"] == [{"type": "text", "text": "OK"}]
    assert [r["behaviour"] for r in gateway.requests] == ["error", "answer"]


def test_control_file_switches_silent_to_answer_without_restart(gateway):
    gateway.control.write_text("silent")
    with pytest.raises((socket.timeout, TimeoutError, urllib.error.URLError)):
        _post(gateway, timeout=1.0)
    gateway.control.write_text("answer")
    body = _post(gateway, stream=True)
    assert '"text": "OK"' in body
    assert "event: message_stop" in body


@pytest.mark.parametrize("word", ["bash", "question"])
def test_tool_request_returns_each_tool_call(gateway, word):
    gateway.control.write_text(f"tool_request {word}")
    name, tool_input = TOOL_CALLS[word]
    plain = json.loads(_post(gateway))
    assert plain["stop_reason"] == "tool_use"
    assert plain["content"][0]["name"] == name
    assert plain["content"][0]["input"] == tool_input
    streamed = _post(gateway, stream=True)
    assert f'"name": "{name}"' in streamed
    assert '"stop_reason": "tool_use"' in streamed


def test_slow_answer_is_valid_and_sent_in_pieces(gateway):
    gateway.control.write_text("slow")
    body = _post(gateway, stream=True)
    assert body.count('"text": "."') == 2
    assert "event: message_stop" in body


def test_unknown_behaviour_is_refused(gateway):
    gateway.control.write_text("anything-else")
    with pytest.raises(ValueError):
        gateway.behaviour()


def _record(kind: str, second: int, **extra) -> dict:
    return {
        "type": kind,
        "timestamp": f"2026-12-25T00:{second // 60:02d}:{second % 60:02d}Z",
        **extra,
    }


def test_describe_hang_reads_fixed_fields_only():
    base = 1798156800.0  # 2026-12-25T00:00:00Z
    retry = {
        "subtype": "api_error",
        "retryAttempt": 1,
        "maxRetries": 10,
        "retryInMs": 500,
    }
    records = [
        _record("user", 1),
        _record("system", 5, **retry),
        _record("system", 9, **dict(retry, retryAttempt=2)),
        _record(
            "system",
            12,
            subtype="api_error",
            retryAttempt="3",
            maxRetries=10,
            retryInMs=1,
        ),
    ]
    hang = describe_hang(
        records, [{"at": base + 2, "behaviour": "silent"}], base, base + 1000
    )
    assert (
        hang["retry_records"] == 2
    )  # a non-integer retry number is not a retry record
    assert hang["newest_retry"] == {
        "retryAttempt": 2,
        "maxRetries": 10,
        "retryInMs": 500,
    }
    assert hang["attempts"] == [
        {
            "behaviour": "silent",
            "silent_seconds": 3.0,
            "ended_by": "system/api_error",
            "request_timeout": True,
        }
    ]
    assert hang["client_ended_run"] is None
    assert hang["reaches_mark_run_age_900"] is True
    ended = describe_hang([*records, _record("assistant", 20)], [], base, base + 1000)
    assert ended["client_ended_run"] == "assistant"
    assert ended["reaches_mark_run_age_900"] is False


def test_longest_gap_without_turn_record():
    base = 1798156800.0
    records = [_record("user", 10), _record("system", 20), _record("assistant", 100)]
    assert longest_gap_without_turn_record(records, base, base + 100) == 90.0


def test_run_end_is_found_without_any_retry_record():
    base = 1798156800.0
    records = [_record("user", 1), _record("api-request", 2), _record("assistant", 181)]
    hang = describe_hang(records, [], base, base + 2400)
    assert hang["retry_records"] == 0
    assert hang["client_ended_run"] == "assistant"
    assert hang["client_ended_run_after_prompt_seconds"] == 181.0


def test_wait_quiet_counts_from_the_call_not_from_old_output():
    session = Session.__new__(Session)  # no process: only the wait is under test
    session.last_output_at = time.time() - 3600
    started = time.time()
    assert session.wait_quiet(0.4, 5.0) is True
    assert time.time() - started >= 0.4
